# python3 shotv.py SLUG WIDTH HEIGHT SCROLLTO(css) OUT [js]  -> what a visitor sees at that spot
import sys
from playwright.sync_api import sync_playwright as S
k,w,h,q,o=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),sys.argv[4],sys.argv[5];js=sys.argv[6] if len(sys.argv)>6 else ''
with S() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);g=b.new_page(viewport={'width':w,'height':h})
    for u in('**/g3c.io/**','**/fonts.g*/**','**/*.jsdelivr.net/**','**/github.io/**'):g.route(u,lambda r:r.abort())
    g.goto(f'http://localhost:8131/loc/{k}.html',wait_until='domcontentloaded');g.wait_for_timeout(700)
    if js:g.evaluate(js);g.wait_for_timeout(300)
    g.add_style_tag(content='html{scroll-behavior:auto!important}');g.evaluate('q=>{const e=document.querySelector(q);window.scrollTo(0,e.getBoundingClientRect().top+scrollY-90)}',q);g.wait_for_timeout(300);g.screenshot(path=o,type='jpeg',quality=80);b.close()
