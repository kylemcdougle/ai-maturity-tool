from playwright.sync_api import sync_playwright as S
import cv2,numpy as np
A=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'];f=[]
def sh(g,n):g.screenshot(path='o/tmp.png');i=cv2.imread('o/tmp.png');i=cv2.resize(i,(int(i.shape[1]*400/i.shape[0]),400));cv2.putText(i,n,(10,390),0,.6,(0,255,255),2);f.append(i)
with S() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=A)
    def go(k,y,n,js=True,rm=None,block=None):
        x=b.new_context(viewport={'width':1280,'height':720},java_script_enabled=js,reduced_motion=rm);g=x.new_page();er=[];g.on('pageerror',lambda e:er.append(str(e)))
        for q in('**/g3c.io/**','**/fonts.g*/**')+((block,) if block else ()):g.route(q,lambda r:r.abort())
        g.goto(f'http://localhost:8131/loc/{k}.html');g.wait_for_timeout(600);g.mouse.move(600,400);g.mouse.wheel(0,y);g.wait_for_timeout(1500);sh(g,n);print(n,er,g.evaluate("[document.querySelectorAll('canvas').length,document.documentElement.scrollHeight]") if js else '');x.close()
    go('services',700,'reduced motion',rm='reduce');go('services',760,'no javascript',js=False);go('services',760,'depth map missing',block='**/*-depth.webp');go('about',0,'no js opener',js=False);go('desk-town',0,'game');go('games',0,'games')
    # smoothness
    for w,h in((1440,810),(390,780)):
        x=b.new_context(viewport={'width':w,'height':h});g=x.new_page()
        for q in('**/g3c.io/**','**/fonts.g*/**'):g.route(q,lambda r:r.abort())
        g.goto('http://localhost:8131/loc/services.html');g.wait_for_timeout(1500)
        print(w,g.evaluate('''async()=>{const t=[];let l=performance.now(),n=0;const H=document.documentElement.scrollHeight-innerHeight;document.documentElement.style.scrollBehavior='auto';await new Promise(r=>{function k(q){t.push(q-l);l=q;n++;scrollTo(0,H*n/300);n==300?r():requestAnimationFrame(k)}requestAnimationFrame(k)});t.sort((a,b)=>a-b);return{median:t[150],p95:t[285],max:t[299]}}'''));x.close()
    b.close()
cv2.imwrite('o/fall.jpg',np.vstack([np.hstack(f[:3]),np.hstack(f[3:])]))
