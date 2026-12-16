import subprocess,sys,time,json,urllib.request,pathlib
from playwright.sync_api import sync_playwright
r=pathlib.Path(__file__).resolve().parents[1]
p=subprocess.Popen([sys.executable,'-m','uvicorn','app:app','--host','127.0.0.1','--port','17861'],cwd=r/'care-sponsor',stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL)
try:
 for _ in range(50):
  try:
   if urllib.request.urlopen('http://127.0.0.1:17861/').status==200:break
  except:time.sleep(.2)
 with sync_playwright() as pw:
  b=pw.chromium.launch(executable_path=__import__('os').environ.get('CHROMIUM_PATH','/tmp/chromium'),headless=True,args=['--no-sandbox'])
  q=b.new_page(viewport={'width':1440,'height':960});errors=[];q.on('pageerror',lambda e:errors.append(str(e)))
  q.goto('http://127.0.0.1:17861/');q.get_by_role('heading',name='Noor').wait_for()
  q.locator('#scenario').scroll_into_view_if_needed()
  assert 'RM 2956.48' in q.locator('#scenario-result').inner_text()
  q.locator('#conversion').select_option('.02')
  assert 'RM -335.72' in q.locator('#scenario-result').inner_text()
  assert not errors, errors
  q.screenshot(path=r/'evidence/python-ui-smoke.png')
  b.close()
 print(json.dumps({'status':'PASS','checks':['Python-hosted UI loads','funding example matches','low case matches','no page errors']}))
finally:p.terminate();p.wait(timeout=10)
