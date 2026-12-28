# worst contrast behind the words in openers and scenes: hide the words, photograph, measure the brightest 2% under each line
import sys,glob,os
from playwright.sync_api import sync_playwright as S
import cv2,numpy as np
def L(a):
    a=a[...,::-1]/255.;a=np.where(a<=.03928,a/12.92,((a+.055)/1.055)**2.4);return a@np.array([.2126,.7152,.0722])
RECT='''r=>{const o=[];for(const e of r.querySelectorAll('h1,h2,p,li')){const c=getComputedStyle(e).color;const w=document.createTreeWalker(e,4);let n;while(n=w.nextNode()){if(!n.data.trim()||n.parentElement.closest('.b,.wp-block-button__link'))continue;const g=document.createRange();g.selectNodeContents(n);for(const q of g.getClientRects())if(q.width>4)o.push([q.x,q.y,q.width,q.height,parseFloat(getComputedStyle(n.parentElement).fontSize),n.data.trim().slice(0,30),c])}}return o}'''
only=sys.argv[1].split(',') if len(sys.argv)>1 else None
ks=sorted(os.path.basename(f)[:-5] for f in glob.glob('loc/*.html'));ks=[k for k in ks if k not in('index','home') and (not only or k in only)]
W=[(1440,810),(1920,1000),(1100,700),(820,1180),(390,780),(844,390)];R=[]
with S() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
    for w,h in W:
        x=b.new_context(viewport={'width':w,'height':h},is_mobile=w<900);g=x.new_page()
        for q in('**/g3c.io/**','**/fonts.g*/**'):g.route(q,lambda r:r.abort())
        for k in ks:
            g.goto(f'http://localhost:8131/loc/{k}.html');g.wait_for_timeout(250)
            t=['#page>.wp-block-group:first-child']+[f'.g3w .sec:nth-of-type({i+1})' for i in range(g.evaluate("document.querySelectorAll('.g3w .sec').length"))]
            for s in t:
                y=g.evaluate("s=>Math.max(0,document.querySelector(s).getBoundingClientRect().top+scrollY-71)",s)
                for d in((0,.35) if '.sec' in s else (0,)):
                    g.evaluate("y=>window.scrollTo({top:y,behavior:'instant'})",y+d*h);g.wait_for_timeout(900 if k in('services','about','contact','calendar') else 60)
                    rs=g.eval_on_selector(s,RECT);st=g.add_style_tag(content='#page h1,#page h2,#page p,#page li,#page a{-webkit-text-fill-color:transparent!important;text-decoration-color:transparent!important}#page li::marker{color:transparent!important}')
                    g.screenshot(path='o/tmp.png');st.evaluate('e=>e.remove()');im=L(cv2.imread('o/tmp.png').astype(float))
                    for q in rs:
                        X,Y,A,B=[int(v) for v in q[:4]]
                        if Y<72 or Y+B>h-2:continue
                        # skip lines the next panel already covers
                        if '.sec' in s and g.evaluate("([x,y,s])=>{const e=document.elementFromPoint(x,y);return !e||!document.querySelector(s).contains(e)}",[X+A/2,Y+B/2,s]):continue
                        c=im[max(0,Y):Y+B,max(0,X):X+A]
                        if c.size:
                            v=[float(z) for z in q[6][q[6].index('(')+1:-1].split(',')[:3]];f=float(L(np.array(v[::-1])));m=float(np.percentile(c,98));n=float(np.percentile(c,2));bg=m if f>.3 else n
                            cr=(max(f,bg)+.05)/(min(f,bg)+.05);R.append((round(cr,2),4.5 if q[4]<24 else 3,w,k,s[-14:],q[5]))
        x.close()
    b.close()
R.sort();print(len(R),'lines; under the limit:',sum(r[0]<r[1] for r in R))
for r in [r for r in R if r[0]<r[1]][:25] or R[:8]:print(r)
