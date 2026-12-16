/* SPDX-License-Identifier: Apache-2.0
   In-memory demonstration only. No genuine authentication or financial activity. */
window.CareSandbox=(()=>{
let s,attempts=0,running=false,upload=null;
const seed=()=>({actor:'A',pets:{'1':{name:'Noor',status:'waiting',tag:1,version:1},'2':{name:'Luna',status:'waiting',tag:2,version:1}},subs:{A:[],B:[]},rates:{A:20,B:20},ledger:[],seen:new Set(),price:20,discount:10,clock:'12:00',results:null,room_result:null,sandbox:true});
s=seed();
function state(){return {...s,total:Math.round(s.subs[s.actor].length*s.rates[s.actor]*100)/100}}
function act(v){
 let a=s.actor,p=v.pet;
 if(!v.nonce)throw Error('Missing request ID');if(s.seen.has(v.nonce))return state();if(s.seen.size>=300)throw Error('Session action limit. Reset the demo.');
 if(v.kind==='actor'){if(!['A','B'].includes(v.value))throw Error('Unknown viewer');s.actor=v.value}
 else if(v.kind==='price'){if(Object.values(s.subs).some(x=>x.length))throw Error('Cancel subscriptions before changing price');if(!Number.isFinite(v.price)||v.price<1||v.price>100||!Number.isFinite(v.discount)||v.discount<0||v.discount>50)throw Error('Invalid price');s.price=v.price;s.discount=v.discount}
 else if(['sponsor','switch'].includes(v.kind)){
  if(s.pets[p]?.status!=='waiting')throw Error('Pet unavailable');let list=[...s.subs[a]];if(v.kind==='switch')list=list.filter(id=>id!==v.old);if(!list.includes(p))list.push(p);if(list.length>4)throw Error('Demo limit');let n=list.length,total=Math.round(n*s.price*(n>1?1-s.discount/100:1)*100)/100;if(v.confirm!==total)throw Error('Confirm quote');if(v.fail)s.ledger.push({actor:a,type:'simulated failed charge',rm:0});else{s.subs[a]=list;s.rates[a]=Math.round(total/n*100)/100;s.ledger.push({actor:a,type:'simulated monthly authorization',rm:total})}
 }else if(v.kind==='cancel'){s.subs[a]=s.subs[a].filter(id=>id!==p);s.ledger.push({actor:a,type:'simulated cancellation',rm:0})}
 else if(v.kind==='adopt'){
  let old=s.pets[p];if(!old||old.status!=='waiting')throw Error('Pet unavailable');let tag=old.tag;old.tag=null;old.status='adopted';old.version++;
  for(let a of ['A','B'])s.subs[a]=s.subs[a].filter(id=>id!==p);
  if(s.room_result?.highlights)delete s.room_result.highlights[p];
  let id=String(Math.max(...Object.keys(s.pets).map(Number))+1);s.pets[id]={name:'New arrival '+id,status:'waiting',tag,version:1};s.ledger.push({actor:'staff',type:'adopted '+p+'; tag '+tag+' reassigned to '+id,rm:0});
 }else if(v.kind==='clock'){if(!['12:00','17:30'].includes(v.value))throw Error('Unknown window');s.clock=v.value}
 else if(v.kind==='reset'){if(running)throw Error('Wait for current analysis');if(upload){URL.revokeObjectURL(upload.src);upload=null;}s=seed();attempts=0;}
 else throw Error('Unknown action');
 s.seen.add(v.nonce);return state();
}
async function route(url,opt={}){
 const v=typeof opt.body==='string'?JSON.parse(opt.body):{};
 if(url==='/api/state')return state();
 if(url==='/api/action')return act(v);
 if(url==='/api/progress')return {running,state:state()};
 if(url==='/api/upload'){
  if(running)throw Error('The model is busy');const file=opt.body.get('file');
  if(!file||!file.size||file.size>12*1024*1024||!file.type.startsWith('video/'))throw Error('Choose a video up to 12 MB');
  if(upload)URL.revokeObjectURL(upload.src);let src=URL.createObjectURL(file);
  running=true;try{const r=await CareVision.inspect(src);upload={id:crypto.randomUUID(),src};return {upload:upload.id,...r}}catch(e){URL.revokeObjectURL(src);upload=null;throw e}finally{running=false}
 }
 if(url==='/api/analyze'){
  if(running)throw Error('AI is busy');if(attempts>=5)throw Error('Five attempts per demo session; reset to continue');
  let kind=v.sample,src=kind==='upload'?(v.upload===upload?.id?upload.src:null):['room','cats','puppies'].includes(kind)?'media-'+kind+'.webm':null;
  if(!src)throw Error('Select and inspect a video first');
  if(['room'].includes(kind)&&['1','2'].some(k=>s.pets[k].status!=='waiting'))throw Error('Reset the demo before re-enrolling adopted pets');
  let version=Object.fromEntries(['1','2'].map(k=>[k,s.pets[k].version])),current=s;running=true;attempts++;
  CareVision.analyze(src,kind,v.indices,(n,total)=>{document.getElementById('status').textContent='On-device CPU inference: '+n+' / '+total+' sampled frames…'}).then(r=>{
   if(current!==s||['1','2'].some(k=>s.pets[k].version!==version[k]))return;
   r.versions=version;r.run=crypto.randomUUID();s.results=r;if(kind==='room')s.room_result=r;
  }).catch(e=>{s.results={status:'error',error:String(e.message||e)}}).finally(()=>{if(kind==='upload'&&upload?.src===src){URL.revokeObjectURL(src);upload=null;}running=false});
  return {job:'browser'};
 }
 throw Error('Unsupported demo operation');
}
function replay(h){
 const host=document.createElement('div'),im=document.createElement('img'),button=document.createElement('button');host.className='replay';im.className='video';im.alt='Silent AI-selected crop sequence';im.src=h.images[0];im.style.display='block';im.style.objectFit='contain';button.className='outline small';button.textContent='Play silent replay';let i=0,t=null;
 button.onclick=()=>{if(t){clearInterval(t);t=null;button.textContent='Play silent replay';return;}button.textContent='Pause replay';t=setInterval(()=>{if(!host.isConnected){clearInterval(t);t=null;return;}i=(i+1)%h.images.length;im.src=h.images[i];},250)};
 host.append(im,button);return host
}
return {route,replay};
})();
