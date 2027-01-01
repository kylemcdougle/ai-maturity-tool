# python3 shot.py SLUG WIDTH OUT [full|css selector]  -> a picture of a local page
import sys,os
from playwright.sync_api import sync_playwright as S
k,w,o=sys.argv[1],int(sys.argv[2]),sys.argv[3];q=sys.argv[4] if len(sys.argv)>4 else 'full'
with S() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);g=b.new_page(viewport={'width':w,'height':900});er=[];g.on('pageerror',lambda e:er.append(str(e)[:200]))
    for u in('**/g3c.io/**','**/fonts.g*/**','**/*.jsdelivr.net/**','**/github.io/**'):g.route(u,lambda r:r.abort())
    g.goto(f'http://localhost:8131/loc/{k}.html',wait_until='domcontentloaded');g.wait_for_timeout(700)
    if q=='full':g.screenshot(path=o,full_page=True,type='jpeg',quality=70)
    else:g.locator(q).first.screenshot(path=o,type='jpeg',quality=80)
    print(er,g.evaluate('document.documentElement.scrollWidth-innerWidth'));b.close()
