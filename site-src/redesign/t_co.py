import sys
from sw import SW
from playwright.sync_api import sync_playwright as S
import cv2,numpy as np
k,w,h,c=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]);fr=[float(x) for x in sys.argv[5].split(',')]
with S() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader']);x=b.new_context(viewport={'width':w,'height':h},device_scale_factor=2 if w<600 else 1,is_mobile=w<600,has_touch=w<600);g=x.new_page();g.add_init_script(SW);er=[];g.on('pageerror',lambda e:er.append(str(e)));g.on('console',lambda m:er.append(m.text) if m.type in('error','warning') else None)
    for q in('**/g3c.io/**','**/fonts.g*/**'):g.route(q,lambda r:r.abort())
    g.goto(f'http://localhost:8131/loc/{k}.html');g.wait_for_timeout(1500);f=[]
    for i,v in enumerate(fr):
        g.evaluate(f"window.scrollTo({{top:{v}*innerHeight,behavior:'instant'}})");g.wait_for_timeout(1300);g.screenshot(path=f'o/co{i}.jpg',type='jpeg',quality=86);f.append(cv2.imread(f'o/co{i}.jpg'))
    print(g.evaluate("[document.documentElement.scrollHeight/innerHeight,document.documentElement.scrollWidth-innerWidth,document.querySelectorAll('canvas').length]"),er[:4]);b.close()
while len(f)%c:f.append(f[0]*0)
cv2.imwrite('o/co.jpg',np.vstack([np.hstack(f[i:i+c]) for i in range(0,len(f),c)]))
