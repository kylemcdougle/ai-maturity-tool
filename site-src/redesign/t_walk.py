# the permit walk on the home page. usage: t_walk.py [out prefix]
import sys
from playwright.sync_api import sync_playwright as S
pre=sys.argv[1] if len(sys.argv)>1 else 'wk'
THREE=open('node_modules/three/build/three.module.min.js').read()
def block(g):
    for q in('**/g3c.io/**','**/fonts.g*/**','**/*.googletagmanager.com/**','**/accounts.google.com/**'):g.route(q,lambda r:r.abort())
    g.route('**/cdn.jsdelivr.net/npm/three@0.160.1/**',lambda r:r.fulfill(body=THREE,content_type='text/javascript',headers={'access-control-allow-origin':'*'}))
if __name__=='__main__':
    with S() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
        for nm,k in(('desk',dict(viewport={'width':1440,'height':810})),('phone',dict(viewport={'width':390,'height':664},device_scale_factor=2,is_mobile=True,has_touch=True))):
            c=b.new_context(**k);g=c.new_page();er=[];g.on('pageerror',lambda e:er.append(str(e)));g.on('console',lambda m:er.append(m.text) if m.type=='error' and 'ERR_FAILED' not in m.text else None);block(g)
            g.goto('http://localhost:8131/loc/home.html');g.wait_for_timeout(4000);print(nm,'class:',g.evaluate("document.querySelector('#tour').className"),er)
            g.fill('#town','Bernalillo County');g.wait_for_timeout(300);g.screenshot(path=f'o/{pre}_{nm}_0.jpg',type='jpeg',quality=80)
            tops=g.evaluate("[...document.querySelectorAll('#tour .stop')].map(s=>[s.offsetTop,s.offsetHeight])")
            for i,(t,h) in enumerate(tops):
                if i==0:continue
                y=t+(h-k['viewport']['height'])*.55
                g.evaluate(f"window.scrollTo({{top:{y},behavior:'instant'}})");g.wait_for_timeout(3500);g.screenshot(path=f'o/{pre}_{nm}_{i}.jpg',type='jpeg',quality=80)
            print(nm,'overflow',g.evaluate('document.documentElement.scrollWidth-innerWidth'),er);c.close()
        b.close()
