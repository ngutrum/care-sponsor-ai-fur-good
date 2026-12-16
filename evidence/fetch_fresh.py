"""Download only Wikimedia sources with explicit CC BY 4.0 license declarations."""
import concurrent.futures, subprocess, re, html, json, pathlib, hashlib, urllib.parse
from lxml import html as lh
from PIL import Image,ImageOps
root=pathlib.Path(__file__).resolve().parent; dst=root.parent/'care-sponsor/assets/fresh';dst.mkdir(exist_ok=True)
sources=[
('ginger','Ginger_Cat.jpg','Firefly528'),('whiskers','Black_cat_with_white_whiskers.jpg','SWT666'),
('spitz','Mittelspitzblack.jpg','RoztomilouckaSpitz'),('black_outside','Random_Cat.jpg','MatMathew'),
('domestic_black','Domestic_Cat_Black.jpg','Anish Anilkumar'),('newfoundland','AdultBrownNewfoundlandDog.jpg','Adamshlossman'),
('white_facing','A_white_cat_facing.jpg','Maryam AlAkini'),('sleeping','Sleeping_Cat_Image.jpg','JBequio'),
('bengal','Bengal_cat_sleeping.jpg',None),('park','Cat_at_the_park.jpg',None)]
def get(x):
 key,name,author=x
 page='https://commons.wikimedia.org/wiki/File:'+urllib.parse.quote(name); info={'key':key,'title':name,'author':author,'page':page}
 try:
  raw=subprocess.check_output(['curl','-fsSL','--max-time','20',page]).decode()
  doc=lh.fromstring(raw)
  l=[' '.join(e.text_content().split()) for e in doc.xpath('//*[contains(concat(" ",normalize-space(@class)," ")," licensetpl ")]')]
  if not any('Creative Commons Attribution 4.0 International license' in t for t in l):raise ValueError('CC BY 4.0 file license absent')
  if not author:
   a=doc.xpath('//*[@id="fileinfotpl_aut"]/following-sibling::td')
   if not a:raise ValueError('author missing')
   author=' '.join(a[0].text_content().split())
  # Original file link from file description page.
  links=doc.xpath('//*[@class="fullImageLink"]//a/@href')
  if not links:raise ValueError('no file link')
  url=urllib.parse.urljoin(page,links[0])
  if not url.startswith('https://upload.wikimedia.org/'):raise ValueError('unexpected media host')
  rawbytes=subprocess.check_output(['curl','-fsSL','--max-time','30','--max-filesize','15000000',url])
  import io
  im=ImageOps.exif_transpose(Image.open(io.BytesIO(rawbytes))).convert('RGB'); im.thumbnail((960,960),Image.Resampling.LANCZOS)
  out=dst/(key+'.jpg'); im.save(out,quality=91)
  info.update(author=author,download=url,original_sha256=hashlib.sha256(rawbytes).hexdigest(),sha256=hashlib.sha256(out.read_bytes()).hexdigest(),license='CC BY 4.0',license_url='https://creativecommons.org/licenses/by/4.0/',file=str(out.relative_to(dst.parent.parent)),status='PASS',modifications='Resize max 960 px; strip metadata; JPEG re-encode; no content alteration.')
 except Exception as e:info.update(status='BLOCKED',reason=str(e))
 return info
with concurrent.futures.ThreadPoolExecutor(max_workers=5) as pool: rows=list(pool.map(get,sources))
(root/'fresh-acquisition.json').write_text(json.dumps(rows,indent=2));print(json.dumps(rows,indent=2))
