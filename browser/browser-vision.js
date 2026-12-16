/* SPDX-License-Identifier: Apache-2.0
   Browser translation of the NanoDet/appearance pipeline, using ONNX Runtime Web MIT.
   Independently tested client variant; actual AprilTag decoding and Python benchmark remain in the notebook. */
window.CareVision=(()=>{
'use strict';
const FPS=4,SIZE=416,MAX=15,CONF=.27,DIST=.52,MARGIN=.07,STRICT_DIST=.22,STRICT_MARGIN=.20;
const canvas=(w,h)=>Object.assign(document.createElement('canvas'),{width:w,height:h});
const clamp=(x,max)=>Math.max(0,Math.min(x,max));
let sessionPromise;
function model(){
 if(!sessionPromise){
  ort.env.logLevel='error';ort.env.wasm.numThreads=1;ort.env.wasm.wasmPaths=new URL('./',location.href).href;
  sessionPromise=ort.InferenceSession.create(new URL('nanodet.onnx',location.href).href,{executionProviders:['wasm']}).catch(e=>{sessionPromise=null;throw Error('CPU model failed to load: '+e.message)});
 }
 return sessionPromise;
}
function onceEvent(obj,name,ms=10000){
 return new Promise((res,rej)=>{
  let t=setTimeout(()=>{clean();rej(Error('Video could not be decoded'))},ms);
  function clean(){clearTimeout(t);obj.removeEventListener(name,done);obj.removeEventListener('error',bad)}
  function done(){clean();res()}function bad(){clean();rej(Error('Unsupported or invalid video file'))}
  obj.addEventListener(name,done,{once:true});obj.addEventListener('error',bad,{once:true});
 });
}
async function openVideo(src){
 const v=document.createElement('video');v.muted=true;v.playsInline=true;v.preload='auto';v.src=src;
 if(v.readyState<2)await onceEvent(v,'loadeddata');
 if(!Number.isFinite(v.duration)||v.duration<=0||v.videoWidth*v.videoHeight>1920*1080||!v.videoWidth)throw Error('Choose a short video up to 1080p.');
 return v;
}
async function frame(v,t){
 t=Math.min(t,Math.max(0,v.duration-.03));
 if(Math.abs(v.currentTime-t)>.001){let ready=onceEvent(v,'seeked');v.currentTime=t;await ready;}
 let scale=Math.min(1,960/Math.max(v.videoWidth,v.videoHeight));
 let c=canvas(Math.round(v.videoWidth*scale),Math.round(v.videoHeight*scale));
 c.getContext('2d',{willReadFrequently:true}).drawImage(v,0,0,c.width,c.height);return c;
}
const area=b=>Math.max(0,b[2]-b[0])*Math.max(0,b[3]-b[1]);
const overlap=(a,b)=>Math.max(0,Math.min(a[2],b[2])-Math.max(a[0],b[0]))*Math.max(0,Math.min(a[3],b[3])-Math.max(a[1],b[1]));
const iou=(a,b)=>overlap(a,b)/Math.max(1,area(a)+area(b)-overlap(a,b));
const center=b=>[(b[0]+b[2])/2,(b[1]+b[3])/2];
const dxy=(a,b)=>Math.hypot(a[0]-b[0],a[1]-b[1]);
async function detect(c){
 const m=await model(), w=c.width,h=c.height, sc=416/Math.max(w,h);
 const nw=Math.round(w*sc),nh=Math.round(h*sc),x=Math.floor((416-nw)/2),y=Math.floor((416-nh)/2);
 const a=canvas(416,416),ctx=a.getContext('2d',{willReadFrequently:true});ctx.fillStyle='#000';ctx.fillRect(0,0,416,416);ctx.drawImage(c,x,y,nw,nh);
 const rgb=ctx.getImageData(0,0,416,416).data, n=416*416, input=new Float32Array(3*n);
 for(let i=0;i<n;i++){input[i]=(rgb[i*4]-103.53)/57.375;input[i+n]=(rgb[i*4+1]-116.28)/57.12;input[i+2*n]=(rgb[i*4+2]-123.675)/58.395;}
 const out=await m.run({[m.inputNames[0]]:new ort.Tensor('float32',input,[1,3,416,416])});
 const ts=Object.values(out);const props=[];
 for(const st of [8,16,32]){
  const f=Math.floor(416/st), count=f*f;
  const cls=ts.find(z=>z.dims.at(-2)===count&&z.dims.at(-1)===80), reg=ts.find(z=>z.dims.at(-2)===count&&z.dims.at(-1)===32);
  if(!cls||!reg)throw Error('Unexpected detector output shape');
  let rows=[];
  for(let i=0;i<count;i++){
   let k=0,s=cls.data[i*80];for(let j=1;j<80;j++)if(cls.data[i*80+j]>s){s=cls.data[i*80+j];k=j;}
   if(s>=.18)rows.push([s,k,i]);
  }
  rows.sort((a,b)=>b[0]-a[0]);rows=rows.slice(0,1000);
  for(const [s,k,i] of rows){
   let r=[];
   for(let side=0;side<4;side++){
    let mx=-Infinity;for(let j=0;j<8;j++)mx=Math.max(mx,reg.data[i*32+side*8+j]);
    let a=0,b=0;for(let j=0;j<8;j++){let e=Math.exp(reg.data[i*32+side*8+j]-mx);a+=e*j;b+=e;}r.push(st*a/b);
   }
   let cx=(i%f)*st+(st-1)/2,cy=Math.floor(i/f)*st+(st-1)/2;
   let b=[clamp(cx-r[0],416),clamp(cy-r[1],416),clamp(cx+r[2],416),clamp(cy+r[3],416)];
   props.push({box:b,score:s,k});
  }
 }
 props.sort((a,b)=>b.score-a.score);let kept=[];
 for(const d of props){if(!kept.some(z=>iou(z.box,d.box)>.45))kept.push(d)}
 let result=[];
 for(const d of kept){if(![0,15,16].includes(d.k))continue;let b=d.box.map((v,i)=>Math.round(clamp((v-(i%2?y:x))/sc,i%2?h:w)));
  if(b[2]-b[0]<15||b[3]-b[1]<15)continue;
  if(result.some(z=>(z.k===0)===(d.k===0)&&iou(z.box,b)>.65))continue;
  result.push({box:b,score:d.score,k:d.k,class:{0:'person',15:'cat',16:'dog'}[d.k]});
 }
 return result;
}
const lin=v=>{v/=255;return v>.04045?((v+.055)/1.055)**2.4:v/12.92};
const fLab=v=>v>.008856?Math.cbrt(v):7.787*v+16/116;
function lab(r,g,b){
 r=lin(r);g=lin(g);b=lin(b);const x=fLab((.4124564*r+.3575761*g+.1804375*b)/.95047),y=fLab(.2126729*r+.7151522*g+.072175*b),z=fLab((.0193339*r+.119192*g+.9503041*b)/1.08883);
 return [Math.round(clamp((116*y-16)*2.55,255)),Math.round(clamp(500*(x-y)+128,255)),Math.round(clamp(200*(y-z)+128,255))];
}
function desc(c,b){
 let [x,y,X,Y]=b,w=X-x,h=Y-y;
 let q=canvas(32,32),ctx=q.getContext('2d',{willReadFrequently:true});let ix=Math.floor(.15*w),iy=Math.floor(.15*h),iw=Math.max(1,Math.floor(.85*w)-ix),ih=Math.max(1,Math.floor(.85*h)-iy);
 ctx.drawImage(c,x+ix,y+iy,iw,ih,0,0,32,32);
 let p=ctx.getImageData(0,0,32,32).data,hist=new Float32Array(64);
 for(let i=0;i<1024;i++){let [l,a,b]=lab(p[i*4],p[i*4+1],p[i*4+2]);hist[Math.floor(l*16/256)]++;hist[16+Math.floor(a*24/256)]++;hist[40+Math.floor(b*24/256)]++;}
 return hist.map(v=>Math.sqrt(v/3072));
}
function dist(a,b){let s=0;for(let i=0;i<a.length;i++)s+=(a[i]-b[i])**2;return Math.sqrt(s/2)}
function bestId(q,refs){let ranks=Object.entries(refs).map(([id,rr])=>[id,Math.min(...rr.map(r=>dist(q,r)))]).sort((a,b)=>a[1]-b[1]);if(!ranks.length)return [null,1,0];let [id,d]=ranks[0],gap=(ranks[1]?.[1]??1)-d;return [d<=DIST&&gap>=MARGIN?id:null,d,gap]}
function crop(c,b){
 const q=canvas(240,240),ctx=q.getContext('2d');ctx.fillStyle='#1c1c1c';ctx.fillRect(0,0,240,240);
 let w=b[2]-b[0],h=b[3]-b[1],s=240/Math.max(w,h),nw=Math.max(1,Math.round(w*s)),nh=Math.max(1,Math.round(h*s));ctx.drawImage(c,b[0],b[1],w,h,(240-nw)/2,(240-nh)/2,nw,nh);
 let small=canvas(32,32),sc=small.getContext('2d',{willReadFrequently:true});sc.drawImage(q,0,0,32,32);let d=sc.getImageData(0,0,32,32).data,gray=new Uint8Array(1024);for(let i=0;i<1024;i++)gray[i]=Math.round(.299*d[i*4]+.587*d[i*4+1]+.114*d[i*4+2]);
 return {img:q.toDataURL('image/jpeg',.85),gray};
}
function choose(arr){
 let seqs=[],cur=[];for(let z of arr){if(cur.length&&cur.at(-1).idx!==z.idx-1){seqs.push(cur);cur=[];}cur.push(z)}if(cur.length)seqs.push(cur);
 let best=null;
 for(let r of seqs){if(r.length<6)continue;for(let i=0;i<Math.max(1,r.length-11);i++){let a=r.slice(i,i+12),motion=0;for(let j=1;j<a.length;j++)for(let p=0;p<1024;p++)motion+=Math.abs(a[j].gray[p]-a[j-1].gray[p]);motion=motion/((a.length-1)*1024*255)*Math.min(1,a.length/12);if(!best||motion>best.motion)best={motion,start:a[0].t,end:a.at(-1).t+.25,frames:a.length,images:a.map(z=>z.img)}}}
 return best;
}
async function inspect(src){
 let v=await openVideo(src);try{let c=await frame(v,0),det=(await detect(c)).filter(z=>z.k!==0&&z.score>=CONF).sort((a,b)=>a.box[0]-b.box[0]);if(!det.length)throw Error('No confident pet in the first frame. Choose a clip beginning with visible pets.');
 let ctx=c.getContext('2d');ctx.strokeStyle='#1ea65c';ctx.fillStyle='#1ea65c';ctx.lineWidth=3;ctx.font='26px sans-serif';det.forEach((z,i)=>{let [x,y,X,Y]=z.box;ctx.strokeRect(x,y,X-x,Y-y);ctx.fillText(String(i+1),x,y+25);});
 return {pets:det,preview:c.toDataURL('image/jpeg',.8)};
 }finally{v.removeAttribute('src');v.load()}
}
async function analyze(src,kind,indices,progress=()=>{}){
 let v=await openVideo(src);let t0=performance.now(),refs={},species={},rows={},events=[],prev={},start=kind==='room'?2.25:.25;
 try{
 if(kind==='room'){species={'1':'cat','2':'cat'};for(let t of [0,1,2]){let c=await frame(v,t);for(let z of await detect(c)){if(z.k===0||z.score<CONF)continue;let id=center(z.box)[0]<c.width/2?'1':'2';(refs[id]??=[]).push(desc(c,z.box))}}if(!refs['1']||!refs['2'])throw Error('Cannot enroll both demonstration pets.')}
 else {let c=await frame(v,0),ds=(await detect(c)).filter(z=>z.k!==0&&z.score>=CONF).sort((a,b)=>a.box[0]-b.box[0]);let ids=indices?.length?indices:ds.slice(0,2).map((_,i)=>i);if(!ids.length||ids.length>2||new Set(ids).size!==ids.length||ids.some(i=>!ds[i]))throw Error('Select one or two confident pets.');ids.forEach((i,j)=>{let key=String(j+1);refs[key]=[desc(c,ds[i].box)];species[key]=ds[i].class;});}
 for(let id of Object.keys(refs))rows[id]=[];
 let count=0;
 for(let t=start;t<Math.min(v.duration,MAX)-.001;t+=1/FPS){
  let c=await frame(v,t),ds=await detect(c),items=[];
  for(let z of ds){if(z.k===0)continue;
   let [id,d,gap]=bestId(desc(c,z.box),refs),b=z.box;
   let status='accepted';if(z.score<CONF)status='low confidence';else if(ds.some(o=>o!==z&&overlap(o.box,[b[0]-4,b[1]-4,b[2]+4,b[3]+4])>0))status='overlap';else if(!id)status='uncertain';else if(!species[id]||species[id]!==z.class)status='species mismatch or unknown';else if(d>STRICT_DIST||gap<STRICT_MARGIN)status='strict open-set hold';else if(prev[id]&&dxy(center(b),center(prev[id]))>Math.max(c.width,c.height)*.24)status='discontinuity';
   items.push({id,distance:d,margin:gap,status,box:b,class:z.class});
  }
  for(let e of items)if(e.id&&items.filter(z=>z.id===e.id).length>1)e.status='duplicate identity';
  prev={};for(let e of items)if(e.status==='accepted'){prev[e.id]=e.box;rows[e.id].push({idx:count,t,...crop(c,e.box)});}
  events.push({time:t,detections:items});count++;progress(count,Math.ceil((Math.min(v.duration,MAX)-start)*FPS));await new Promise(r=>setTimeout(r,0));
 }
 let highlights={};for(let [id,arr] of Object.entries(rows)){let b=choose(arr);if(b)highlights[id]=b;}
 return {frames:count,seconds:((performance.now()-t0)/1000).toFixed(2),accepted:Object.fromEntries(Object.entries(rows).map(([k,v])=>[k,v.length])),highlights,events,source:kind,status:'complete'};
 }finally{v.removeAttribute('src');v.load()}
}
return {analyze,inspect,openVideo,detect,frame};
})();
