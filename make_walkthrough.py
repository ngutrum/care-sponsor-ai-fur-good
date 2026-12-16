"""Create a captioned walkthrough from tested UI screenshots and actual output clips."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont,ImageOps
import subprocess as sp, tempfile, textwrap
R=Path(__file__).resolve().parent
W,H=1280,720; bg='#133a31';cream='#f1f3ec';accent='#f1b875';white='#fffdf7'
font='/usr/share/fonts/truetype/dejavu/DejaVuSans.ttf'; bold='/usr/share/fonts/truetype/dejavu/DejaVuSans-Bold.ttf'
def f(s,b=False):return ImageFont.truetype(bold if b else font,s)
def txt(d,xy,text,size,color=white,b=False):d.text(xy,text,font=f(size,b),fill=color)
def wrap(d,xy,text,n,size=27,color=white):
 x,y=xy
 for t in textwrap.wrap(text,n):
  txt(d,(x,y),t,size,color);y+=size+9
 return y
def fit(im,box):
 return ImageOps.contain(im,box,Image.Resampling.LANCZOS)
def frame(title,subtitle,shot=None,body=None):
 im=Image.new('RGB',(W,H),bg);d=ImageDraw.Draw(im)
 txt(d,(36,22),'CARE SPONSOR   /   AI FUR GOOD',23,accent,True)
 txt(d,(36,59),title,40,white,True)
 if shot:
  pic=fit(Image.open(shot).convert('RGB'),(940,535))
  im.paste(pic,((W-pic.width)//2,116))
 else:
  if body:
   y=145
   for line in body:
    y=wrap(d,(48,y),line,70,30)+22
 txt(d,(36,672),subtitle,19,cream)
 return im
def ff(args):sp.run(['ffmpeg','-hide_banner','-loglevel','error','-y',*map(str,args)],check=True)
with tempfile.TemporaryDirectory() as tmp:
 T=Path(tmp);parts=[]
 def still(im,duration):
  p=T/f'{len(parts)}.png';out=T/f'{len(parts)}.mp4';im.save(p)
  ff(['-loop','1','-i',p,'-t',duration,'-vf','fps=25','-c:v','libx264','-preset','fast','-crf','22','-pix_fmt','yuv420p','-threads','2',out]);parts.append(out)
 def footage(src,title,caption,seconds):
  im=frame(title,caption);p=T/f'{len(parts)}.png';out=T/f'{len(parts)}.mp4';im.save(p)
  ff(['-loop','1','-i',p,'-stream_loop','-1','-i',src,'-filter_complex',"[1:v]scale=1040:500:force_original_aspect_ratio=decrease,fps=25[v];[0:v][v]overlay=(W-w)/2:126+(500-h)/2",'-t',seconds,'-c:v','libx264','-preset','fast','-crf','21','-pix_fmt','yuv420p','-an','-threads','2',out]);parts.append(out)
 cover=Image.new('RGB',(W,H),bg);d=ImageDraw.Draw(cover)
 pic=ImageOps.fit(Image.open(R/'assets/black.jpg').convert('RGB'),(580,620))
 cover.paste(pic,(660,50))
 txt(d,(48,70),'AI FUR GOOD  /  COMPETITION PROTOTYPE',19,accent,True)
 txt(d,(48,155),'Care Sponsor',60,white,True)
 wrap(d,(48,255),'See the pet you help thrive.',21,45)
 wrap(d,(48,410),'Monthly care. Personal video. Daily treat and play.',31,29,cream)
 txt(d,(48,640),'Recorded simulation · Real CPU vision',21,accent,True)
 cover.save(R/'Cover.jpg',quality=94)
 still(cover,6)
 S=R/'results/screens'
 still(frame('Choose a pet, support monthly','Actual tested UI · fictional profiles and prices',S/'01-home.png'),7)
 footage(R/'assets/room.mp4','One shared camera, two enrolled pets','Actual licensed footage, composited with virtual fixed tray tags; not a live shelter feed',12)
 still(frame('Run the real AI on a CPU','Actual AI run · visual matching, uncertainty rejection and silent motion clips',S/'03-ai.png'),7)
 footage(R/'results/room/1.mp4','Noor’s selected motion highlight','Actual AI output · crop held if subject is uncertain · no sound',5)
 footage(R/'results/room/2.mp4','Luna’s selected motion highlight','Actual AI output · motion is not a semantic behavior or emotion label',5)
 still(frame('Only the supported pet has a replay','Actual UI snapshot · simulated sponsor entitlement, not production authentication',S/'02-sponsor.png'),6)
 still(frame('Adoption ends support, not the connection','Actual UI snapshot · old support cancelled; a new record can reuse the tray tag',S/'04-adoption.png'),6)
 still(frame('The shelter controls monthly pricing','Actual calculator · USD1/pet/month target and 3–4 sponsors are assumptions',S/'05-economics.png'),7)
 still(frame('Measured results, not a promise','Small correlated frame-level proxy; same two cats and backgrounds',body=['Later five-second synthetic challenge: 28 / 40 expected animal-frames accepted, zero observed wrong among accepted.','Fixed nearest-tray baseline: 11 / 31 wrong assignments.','Two unfamiliar clips, 48 sampled frames each: zero accepted subjects.','No real shelter or 10–20-pet load validation.']),12)
 still(frame('Prototype, not a deployed shelter system','Source credits and licenses are included in MEDIA.md',body=['No real payments, cameras, microphones or physical fulfillment.','Media: Dzkouslavia (CC0), Learnerktm, Joaquim Baeta and Nesnad (CC BY 4.0). Derived excerpts and crops; some clips composited.','OpenCV Zoo NanoDet — Apache-2.0.','Demo assembled from actual tested UI screenshots and real recorded model outputs.']),9)
 manifest=T/'list.txt';manifest.write_text(''.join(f"file '{p}'\n" for p in parts))
 ff(['-f','concat','-safe','0','-i',manifest,'-c','copy','-movflags','+faststart',R/'Walkthrough.mp4'])
