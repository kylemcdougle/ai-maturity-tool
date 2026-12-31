# frames between two stops. usage: t_walk3.py W H from to n
import sys
from playwright.sync_api import sync_playwright as S
from t_walk import block
from PIL import Image
import io
w,h=int(sys.argv[1]),int(sys.argv[2]);a,z=float(sys.argv[3]),float(sys.argv[4]);n=int(sys.argv[5])
with S() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    c=b.new_context(viewport={'width':w,'height':h},is_mobile=w<900,has_touch=w<900);g=c.new_page();block(g);g.goto('http://localhost:8131/loc/home.html');g.wait_for_timeout(3000)
    tops=g.evaluate("[...document.querySelectorAll('#tour .stop')].map(s=>[s.offsetTop,s.offsetHeight])");im=[]
    for i in range(n):
        Y=a+(z-a)*i/(n-1);k=min(6,int(Y));y=tops[k][0]+tops[k][1]*(Y-k)-min(.55*h,9999)+71*0
        g.evaluate(f"window.scrollTo({{top:{y},behavior:'instant'}})");g.wait_for_timeout(2200);im.append(Image.open(io.BytesIO(g.screenshot(type='jpeg',quality=85))))
    b.close()
W=1900//min(n,5 if w>h else 8);H=int(h*W/w);cc=5 if w>h else 8
m=Image.new('RGB',(W*cc,H*((n+cc-1)//cc)),'#222')
for i,x in enumerate(im):m.paste(x.resize((W,H)),((i%cc)*W,(i//cc)*H))
m.save('/home/claude/look/fr.jpg',quality=84)
