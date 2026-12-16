"""Local desktop/mobile walkthrough, captured from actual running app."""
from playwright.sync_api import sync_playwright
from pathlib import Path
import json
base='http://127.0.0.1:8765'
p=Path('results/screens');p.mkdir(parents=True,exist_ok=True)
with sync_playwright() as pw:
    browser=pw.chromium.launch(executable_path=__import__('os').environ.get('CHROMIUM_PATH','/usr/bin/chromium'),headless=True,args=['--no-sandbox','--disable-dev-shm-usage'])
    page=browser.new_page(viewport={'width':1440,'height':950},device_scale_factor=1)
    errors=[];page.on('pageerror',lambda e:errors.append(str(e)))
    page.goto(base);page.get_by_role('heading',name='Noor').wait_for()
    page.screenshot(path=p/'01-home.png')
    page.get_by_role('button',name='Sponsor · RM 20.00/mo').first.click()
    page.get_by_role('button',name='Simulate success').click()
    page.get_by_text('Your monthly total · RM 20.00').wait_for()
    page.get_by_role('button',name='Run AI analysis').click()
    page.get_by_text('Completed 39 sampled frames.',exact=False).wait_for(timeout=90000)
    page.locator('#pets').scroll_into_view_if_needed();page.screenshot(path=p/'02-sponsor.png')
    page.locator('#run').scroll_into_view_if_needed();page.screenshot(path=p/'03-ai.png')
    page.locator('#actor').select_option('B');page.get_by_text('Your monthly total · RM 0.00').wait_for()
    assert page.locator('#pets video').count()==0
    page.locator('#actor').select_option('A');page.get_by_text('Your monthly total · RM 20.00').wait_for()
    page.get_by_text('Staff controls').click()
    page.on('dialog',lambda d:d.accept())
    page.get_by_role('button',name='Mark Noor adopted').click()
    page.get_by_role('heading',name='New arrival 3').wait_for()
    page.locator('#pets').scroll_into_view_if_needed();page.screenshot(path=p/'04-adoption.png')
    assert page.locator('#pets video').count()==0
    page.locator('#economics').scroll_into_view_if_needed();page.screenshot(path=p/'05-economics.png')
    m=browser.new_page(viewport={'width':390,'height':844},device_scale_factor=1,is_mobile=True,has_touch=True)
    m.goto(base);m.get_by_role('heading',name='Noor').wait_for();m.screenshot(path=p/'06-mobile.png')
    assert m.evaluate('document.documentElement.scrollWidth <= innerWidth+1')
    assert not errors,errors
    print(json.dumps({'desktop':'PASS','mobile_layout':'PASS','js_errors':errors}))
    browser.close()
