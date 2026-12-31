# run the page exactly as WordPress serves it, in a browser with 3D. usage: t_served.py FILE OUTPREFIX
import sys,os
from playwright.sync_api import sync_playwright as S
H=open(sys.argv[1]).read();THREE=open('node_modules/three/build/three.module.min.js').read()
def route(r):
    u=r.request.url
    if u.startswith('https://g3c.io/') and r.request.resource_type=='document':return r.fulfill(body=H,content_type='text/html; charset=utf-8')
    if 'three@0.160.1' in u:return r.fulfill(body=THREE,content_type='text/javascript',headers={'access-control-allow-origin':'*'})
    n=u.split('?')[0].split('/')[-1]
    if n and os.path.exists('o/'+n):return r.fulfill(path='o/'+n,headers={'access-control-allow-origin':'*'})
    if 'dela' in u or 'DelaGothic' in u:pass
    return r.abort()
with S() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    for nm,k in(('desk',dict(viewport={'width':1440,'height':810})),('phone',dict(viewport={'width':390,'height':664},is_mobile=True,has_touch=True))):
        c=b.new_context(**k);g=c.new_page();er=[];g.on('pageerror',lambda e:er.append(str(e)[:200]));g.route('**/*',route)
        g.goto('https://g3c.io/?count=off');g.wait_for_timeout(5000);print(nm,'tour class:',g.evaluate("(document.querySelector('#tour')||{}).className"),er);g.screenshot(path=f'o/{sys.argv[2]}_{nm}.jpg',type='jpeg');c.close()
    b.close()
