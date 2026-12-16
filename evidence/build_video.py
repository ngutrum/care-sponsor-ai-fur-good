"""Generate captioned video using actual verified UI screenshots and processed clip."""
from pathlib import Path
from PIL import Image,ImageDraw,ImageFont,ImageOps
import subprocess as sp, json, textwrap
R=Path(__file__).resolve().parents[1]
S=R/'evidence/screens'; D=R/'evidence/video-frames'; D.mkdir(exist_ok=True)
font_dir=Path('/usr/share/fonts/truetype/dejavu')
font=lambda size,bold=False:ImageFont.truetype(str(font_dir/('DejaVuSans-Bold.ttf' if bold else 'DejaVuSans.ttf')),size)
bg='#f1f4ec'; ink='#123c32'; light='#dce7d8'; gold='#bc7540'; muted='#40584e'
slides=[
(12,'A little care. A closer connection.','Turn a monthly sponsorship into a personal, staff-approved pet moment.','01-home.png','A real AI prototype. Fictional pets, payments and care records.'),
(15,'Two features. One monthly gift.','Choose a pet. Share its approved moments. Support a daily Treat & Play routine.','02-pending.png','RM20/month is an example; the shelter decides the price.'),
(17,'One camera, local AI.','NanoDet detects animals. Appearance, species and continuity checks refuse uncertain matches.','07-fresh.png','Fresh uploads run locally and never attach to sponsor profiles.'),
(17,'When uncertain, HOLD.','A candidate is NOT a sponsor replay. Staff must confirm identity and that no other pet or person is visible.','03-review-hold.png','A simulated reviewer can also revoke an approved replay.'),
(13,'A personal moment.','Sponsor A and B may share the same pet. Only approved, subscribed demo profiles receive the replay.','05-approved.png','Actual processed motion highlight from the public fixture; no sound.'),
(15,'The care routine is simple.','Two fixed care windows: noon and 5:30 pm Malaysia time. Staff record enrichment or mark it unsuitable.','04-care.png','Every animal receives appropriate basic care, sponsored or not.'),
(13,'Celebrate an adoption.','End the old mock subscription. Reuse the marker for a new waiting pet. Choose again or stop.','06-adoption.png','No silent transfer of subscriptions or clips.'),
(24,'Measured results, honest trade-off.','',None,'Sampled / correlated observations; no independent identity or privacy guarantee.'),
(19,'Economics must work at low scale.','',None,'Scenario assumptions, not real deployment, donor conversion or measured electricity.'),
(15,'Help a shelter care consistently.','Start with one controlled pilot after the competition. Verify identity, review time and actual cost before scaling.','09-mobile.png','Two source streams only. No pilot, signed sponsor, real payment or $1 cost guarantee.'),
]
def wrap(draw,t,f,maxw):
 out=[]; line=''
 for w in t.split():
  trial=(line+' '+w).strip()
  if draw.textlength(trial,font=f)>maxw and line:out.append(line);line=w
  else:line=trial
 if line:out.append(line)
 return out
def txt(draw,t,x,y,f,fill,maxw,leading=None):
 if not t:return y
 for l in wrap(draw,t,f,maxw):
  draw.text((x,y),l,font=f,fill=fill);y+=leading or f.size+9
 return y
def fit(im,box):
 im=im.convert('RGB'); return ImageOps.contain(im,box,Image.Resampling.LANCZOS)
for i,(duration,title,body,screen,foot) in enumerate(slides):
 im=Image.new('RGB',(1280,720),bg); d=ImageDraw.Draw(im)
 d.text((48,26),'CARE SPONSOR',font=font(21,True),fill=ink)
 d.text((1000,30),'AI FUR GOOD  ·  v0.2',font=font(17),fill=muted)
 d.rectangle((48,66,1232,68),fill=light)
 d.rectangle((48,66,48+round(1184*(i+1)/len(slides)),68),fill=gold)
 if i in (7,8):
  d.text((48,94),title,font=font(42,True),fill=ink)
  if i==7:
   cards=[('Fresh source photos','4/13 → 0/13','Unexpected accepts, legacy → strict'),('Known development clips','26/185 → 0/185','Prior inspected sources'),('Room coverage','83% → 26%','Fewer clips; strong HOLD trade-off')]
   for j,(name,value,desc) in enumerate(cards):
    x=48+j*397;d.rounded_rectangle((x,180,x+382,360),22,fill='white')
    txt(d,name,x+18,198,font(23,True),ink,350);txt(d,value,x+18,240,font(41,True),gold,350);txt(d,desc,x+18,300,font(20),muted,350)
   txt(d,'Room: zero wrong IDs among 20 accepted source-slot proxy matches. Later same-source slice: zero among 11. One of ten new photos had no detection.',48,392,font(26),ink,1150)
   txt(d,'Synthetic 10/15/20 tile stress: no accepted matches; copies of two animals, NOT distinct pets. No learned ReID or semantic behavior benchmark.',48,490,font(25,True),muted,1165)
  else:
   cards=[('Example: 1,000 MAU','200 sponsors','100 pets, RM20/share, 10 pets/camera'),('Gross per month','RM 4,000','Fees RM342 • tech RM514 • review RM188'),('Before care','RM 2,956','At 2% conversion: −RM336')]
   for j,(name,value,desc) in enumerate(cards):
    x=48+j*397;d.rounded_rectangle((x,180,x+382,372),22,fill='white')
    txt(d,name,x+18,198,font(23,True),ink,346);txt(d,value,x+18,240,font(37,True),gold,346);txt(d,desc,x+18,297,font(20),muted,346)
   txt(d,'Estimated technology: 2 pets/camera $6.15 per pet-month; 10 pets $1.23; 20 pets $0.61. High-density deployment is unvalidated.',48,402,font(26),ink,1160)
   txt(d,'No actual funds collected. Cash spent on local prototype work: $0.',48,507,font(26,True),muted,1160)
 else:
  y=txt(d,title,48,106,font(42,True),ink,390,51)
  y=txt(d,body,48,y+27,font(26),muted,385,36)
  if i==4:
   # overlay real footage in this rectangle later, screenshot above not needed
   d.rounded_rectangle((470,110,1232,570),20,fill='#133d32')
   d.text((495,126),'Actual AI output • silent cropped replay',font=font(23,True),fill='white')
  else:
   a=Image.open(S/screen)
   # Browser screenshot content centered at 1440-wide; trim unused edges. For reviewer crop right panel.
   if screen=='03-review-hold.png':a=a.crop((690,55,1270,950))
   elif screen=='09-mobile.png': pass
   elif screen in ['04-care.png','05-approved.png','06-adoption.png','07-fresh.png','02-pending.png']:a=a.crop((170,55,1270,850))
   elif screen=='01-home.png':a=a.crop((170,55,1270,940))
   a=fit(a,(765,500)); x=470+(765-a.width)//2; y=91+(500-a.height)//2
   d.rounded_rectangle((x-5,y-5,x+a.width+5,y+a.height+5),12,fill='white',outline=light,width=2);im.paste(a,(x,y))
 d.rounded_rectangle((48,610,1232,694),14,fill=light)
 txt(d,foot,68,628,font(20,True),ink,1145,27)
 if i==9:
  d.text((48,583),'Media: Dzkouslavia (CC0) • Learnerktm (CC BY 4.0); full links in MEDIA.md.',font=font(16),fill=muted)
 im.save(D/f'{i:02}.png')
# Intro frame can serve as cover
Image.open(D/'00.png').save(R/'Cover-v0.2.jpg',quality=92)
segments=[]
for i,(dur,*_) in enumerate(slides):
 out=D/f'{i:02}.mp4';cmd=['ffmpeg','-loglevel','error','-y','-loop','1','-framerate','24','-i',str(D/f'{i:02}.png')]
 if i==4:
  cmd+=['-stream_loop','-1','-i',str(R/'care-sponsor/results/room/2.mp4'),'-filter_complex_threads','1','-filter_complex','[1:v]scale=700:364:force_original_aspect_ratio=decrease:force_divisible_by=2,pad=700:364:(ow-iw)/2:(oh-ih)/2:color=0x133d32[c];[0:v]format=yuv420p[bg];[bg][c]overlay=500:184[v]','-map','[v]']
 else:cmd+=['-map','0:v']
 cmd+=['-t',str(dur),'-an','-c:v','libx264','-preset','fast','-crf','23','-pix_fmt','yuv420p','-threads','2',str(out)]
 sp.run(cmd,check=True);segments.append(out)
listing=D/'concat.txt';listing.write_text(''.join("file '"+str(x)+"'\n" for x in segments))
target=R/'Care-Sponsor-Demo-v0.2.mp4'
sp.run(['ffmpeg','-loglevel','error','-y','-f','concat','-safe','0','-i',str(listing),'-c','copy','-movflags','+faststart',str(target)],check=True)
print(target, sum(x[0] for x in slides),'seconds')
(R/'evidence/video-timeline.json').write_text(json.dumps([{'duration':d,'headline':t,'caption':b,'screenshot':s,'footer':f} for d,t,b,s,f in slides],indent=2))
