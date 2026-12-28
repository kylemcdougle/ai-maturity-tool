import sys
from tk import *
from playwright.sync_api import sync_playwright as S
w,h,tag=int(sys.argv[1]),int(sys.argv[2]),sys.argv[3];stops=[float(x) for x in sys.argv[4].split(',')]
with S() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);c=b.new_context(viewport={'width':w,'height':h},device_scale_factor=2 if w<600 else 1,has_touch=w<600,is_mobile=w<600);g=c.new_page();er=[];g.on('pageerror',lambda e:er.append(str(e)));g.on('console',lambda m:er.append(m.text) if m.type=='error' else None)
    for q in('**/g3c.io/**','**/fonts.g*/**'):g.route(q,lambda r:r.abort())
    g.goto('http://localhost:8131/loc/home.html');g.wait_for_timeout(1500);g.fill('#town','Bend, Oregon') if len(sys.argv)>5 else None
    H=g.evaluate("(()=>{var o=[...document.querySelectorAll('#tour .stop')].map(s=>s.offsetTop);o.push(document.querySelector('#tour').offsetHeight-innerHeight+71);return o})()")
    for i,s in enumerate(stops):
        k=int(s);y=H[k]+(H[k+1]-H[k])*(s-k);g.evaluate(f"window.scrollTo({{top:{y},behavior:'instant'}})");g.wait_for_timeout(2200);g.screenshot(path=f'o/f_{tag}{i}.jpg',type='jpeg',quality=85)
    print('on',g.evaluate("document.querySelector('#tour').className"),'overflow',g.evaluate('document.documentElement.scrollWidth-innerWidth'),er[:5]);b.close()
