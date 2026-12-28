"""Shared footer: forward bar and the table download, on every page. Needs the test server on 8131."""
from playwright.sync_api import sync_playwright as S
import glob,os,csv,io
with S() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);c=b.new_context(viewport={'width':1280,'height':900},accept_downloads=True);c.grant_permissions(['clipboard-read','clipboard-write'],origin='http://localhost:8131')
    for f in sorted(glob.glob('loc/*.html')):
        k=os.path.basename(f);g=c.new_page();er=[];g.on('pageerror',lambda e:er.append(str(e)[:120]));g.goto('http://localhost:8131/loc/'+k);g.wait_for_timeout(150)
        n=g.eval_on_selector_all('.g3dl',"a=>a.map(x=>[x.textContent,x.previousElementSibling?x.previousElementSibling.tagName+'.'+x.previousElementSibling.className:'?'])")
        ok='mailto:?subject=' in (g.get_attribute('#g3e','href') or '')
        if n or er or not ok:print(k,n,er,'' if ok else 'NO MAILTO')
        for i in range(len(n)):
            with g.expect_download() as d:g.locator('.g3dl').nth(i).click()
            t=open(d.value.path(),encoding='utf-8-sig',newline='').read();r=list(csv.reader(io.StringIO(t)))
            w={len(x) for x in r[:-2]};print('   ',d.value.suggested_filename,len(r)-3,'rows, columns',w,r[0],'|',[x[:40] for x in r[1]])
        g.close()
    g=c.new_page();g.goto('http://localhost:8131/loc/permit-report-card.html');g.click('#g3s');g.wait_for_timeout(100);print(g.inner_text('#g3w'),g.evaluate('navigator.clipboard.readText()'));print(g.get_attribute('#g3e','href'))
    g.locator('#g3f .fw').screenshot(path='/tmp/fw.png');g.set_viewport_size({'width':390,'height':844});g.locator('#g3f .fw').screenshot(path='/tmp/fwm.png')
    g.set_viewport_size({'width':1280,'height':900});g.goto('http://localhost:8131/loc/permit-software-map.html');g.locator('.g3dl').first.scroll_into_view_if_needed();g.wait_for_timeout(300);g.screenshot(path='/tmp/dl.png');b.close()
