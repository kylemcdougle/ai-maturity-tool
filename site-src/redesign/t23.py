"""Software map: every control, at 1280 and 390 px. Needs the test server on 8131. Data files come from the local copy."""
from playwright.sync_api import sync_playwright as S
import sys,json
DD='/home/claude/ai-maturity-tool/data/'
def serve(r):
    u=r.request.url.split('/data/')[1].split('?')[0]
    try:r.fulfill(status=200,content_type='application/json',headers={'access-control-allow-origin':'*'},body=open(DD+u,encoding='utf-8').read())
    except FileNotFoundError:r.fulfill(status=404,body='')
U=sys.argv[1] if len(sys.argv)>1 else 'http://localhost:8131/loc/permit-software-map.html'
with S() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for w,h,touch in((1280,900,False),(390,844,True)):
        c=b.new_context(viewport={'width':w,'height':h},has_touch=touch,is_mobile=touch,device_scale_factor=2 if touch else 1);g=c.new_page();er=[];g.on('pageerror',lambda e:er.append(str(e)[:200]))
        if 'localhost' in U:g.route('**/ai-maturity-tool/data/**',serve)
        g.goto(U);g.wait_for_timeout(1500);n='d' if w>500 else 'm'
        print(w,'status:',g.inner_text('#sn'),'| card:',g.inner_text('#sc')[:90].replace('\n',' / '),'| dots',g.locator('#sd circle').count(),'| rows',g.locator('#sr tr').count(),'| overflow',g.evaluate('document.documentElement.scrollWidth-innerWidth'),er)
        g.locator('#sw').scroll_into_view_if_needed();g.evaluate("document.querySelector('#sw').scrollIntoView()");g.wait_for_timeout(200);g.screenshot(path=f'/tmp/m1{n}.png')
        g.select_option('#sp',label=next(o for o in g.eval_on_selector_all('#sp option','a=>a.map(x=>x.textContent)') if o.startswith('Accela')));g.wait_for_timeout(200);print('accela',g.inner_text('#sn'),g.inner_text('#sc')[:120].replace('\n',' / '),g.evaluate('location.hash'));g.evaluate("document.querySelector('.top').scrollIntoView()");g.screenshot(path=f'/tmp/m2{n}.png')
        g.select_option('#sp','');g.select_option('#ss','OH');g.wait_for_timeout(1300);print('OH',g.inner_text('#sn'),g.inner_text('#sc')[:200].replace('\n',' / '),'labels',g.locator('#sl text').count());g.evaluate("document.querySelector('.top').scrollIntoView()");g.screenshot(path=f'/tmp/m3{n}.png')
        g.select_option('#ss','RI');g.wait_for_timeout(1300);print('RI',g.inner_text('#sn'),'labels',g.locator('#sl text').count());g.screenshot(path=f'/tmp/m4{n}.png')
        g.click('#sb');g.wait_for_timeout(900);g.click('[data-f=c]');g.wait_for_timeout(200);print('price',g.inner_text('#sn'),g.evaluate('location.hash'));g.evaluate("document.querySelector('.tb').scrollIntoView()");g.screenshot(path=f'/tmp/m5{n}.png')
        g.click('[data-f=""]');g.fill('#sq','honolulu');g.wait_for_timeout(200);print('search',g.inner_text('#sn'));g.click('#sr .lk');g.wait_for_timeout(1500);print('picked',g.inner_text('#sc').replace('\n',' / ')[:700]);g.screenshot(path=f'/tmp/m6{n}.png')
        print('errors',er);c.close()
    b.close()
