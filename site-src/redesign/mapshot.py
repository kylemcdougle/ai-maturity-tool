import sys,os
from playwright.sync_api import sync_playwright as S
with S() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for w,h,hs,o in((1280,900,'#MA','/tmp/m1.jpg'),(390,844,'#MA','/tmp/m2.jpg')):
        g=b.new_page(viewport={'width':w,'height':h})
        for u in('**/g3c.io/**','**/fonts.g*/**','**/*.jsdelivr.net/**'):g.route(u,lambda r:r.abort())
        def gh(r):
            f='/home/claude/ai-maturity-tool/data/'+r.request.url.split('/data/')[-1].split('?')[0]
            r.fulfill(status=200,content_type='application/json',headers={'access-control-allow-origin':'*'},body=open(f,encoding='utf-8').read()) if os.path.isfile(f) else r.abort()
        g.route('**/kylemcdougle.github.io/**',gh)
        g.goto('http://localhost:8131/loc/permit-software-map.html'+hs,wait_until='domcontentloaded');g.wait_for_timeout(1500);g.add_style_tag(content='html{scroll-behavior:auto!important}');g.evaluate("()=>{const e=document.querySelector('#sw .mp');window.scrollTo(0,e.getBoundingClientRect().top+scrollY-90)}");g.wait_for_timeout(300);g.screenshot(path=o,type='jpeg',quality=82)
    b.close()
