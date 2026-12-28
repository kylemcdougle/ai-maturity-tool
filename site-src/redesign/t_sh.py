import sys
from playwright.sync_api import sync_playwright as S
import cv2,numpy as np
# args: out, then page:w:h:scroll-in-px-or-#sec
f=[];o=sys.argv[1]
with S() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
    for a in sys.argv[2:]:
        k,w,h,v=a.split(':');w,h=int(w),int(h);x=b.new_context(viewport={'width':w,'height':h},is_mobile=w<900,has_touch=w<900);g=x.new_page()
        for q in('**/g3c.io/**','**/fonts.g*/**'):g.route(q,lambda r:r.abort())
        g.goto(f'http://localhost:8131/loc/{k}.html');g.wait_for_timeout(700)
        y=g.evaluate(f"document.querySelector('.sec[data-p={v[1:]}]').getBoundingClientRect().top+scrollY-71") if v[0]=='#' else float(v)
        g.evaluate(f"window.scrollTo({{top:{y},behavior:'instant'}})");g.wait_for_timeout(1500);g.screenshot(path='o/tmp.png');i=cv2.imread('o/tmp.png');f.append(cv2.resize(i,None,fx=600/h,fy=600/h,interpolation=cv2.INTER_AREA));x.close()
    b.close()
cv2.imwrite(o,np.hstack(f))
