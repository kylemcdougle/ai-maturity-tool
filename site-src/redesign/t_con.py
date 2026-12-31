# worst contrast of the words over the film. usage: t_con.py W H [slug]
import sys,io,numpy as np
from PIL import Image
from playwright.sync_api import sync_playwright as S
w,h=int(sys.argv[1]),int(sys.argv[2]);slug=sys.argv[3] if len(sys.argv)>3 else 'services';lin=lambda c:np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4)
lum=lambda a:(lin(a/255.)@np.array([.2126,.7152,.0722]))
with S() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);g=b.new_page(viewport={'width':w,'height':h})
    for q in('**/g3c.io/**','**/fonts.g*/**'):g.route(q,lambda r:r.abort())
    g.goto(f'http://localhost:8131/loc/{slug}.html');g.wait_for_timeout(2500)
    H=g.evaluate("(()=>{var o=[...document.querySelectorAll('#tour .stop')].map(s=>s.offsetTop);o.push(document.querySelector('#tour').offsetHeight-innerHeight+71);return o})()")
    g.add_style_tag(content='.hid #tour .stop{opacity:0}');worst={}
    N=len(H)-1
    for k in range(N):
        for f in(0,.15,.3,.45,.6,.75,.9,.99) if k==N-1 else (0,.2,.4,.6,.8):
            y=H[k]+(H[k+1]-H[k])*f;g.evaluate(f"window.scrollTo({{top:{y},behavior:'instant'}});document.body.classList.add('hid')");g.wait_for_timeout(900)
            im=np.asarray(Image.open(io.BytesIO(g.screenshot())).convert('RGB')).astype(float)
            R=g.evaluate("""[...document.querySelectorAll('#tour .slip :is(h1,h2,p,label)')].filter(e=>+(e.closest('.slip').dataset.o||1)>.9).flatMap(e=>{var r=document.createRange();r.selectNodeContents(e);return [...r.getClientRects()].map(q=>[e.tagName+(e.id||''),q.left,q.top,q.right,q.bottom])})""")
            for t,x0,y0,x1,y1 in R:
                x0,y0,x1,y1=map(int,(max(0,x0),max(74,y0),min(w,x1),min(h,y1)))
                if y1-y0<8 or x1-x0<8:continue
                L=np.percentile(lum(im[y0:y1,x0:x1]),97);c=1.05/(L+.05);key=(k,t)
                if c<worst.get(key,(99,))[0]:worst[key]=(round(float(c),2),f)
    for k,v in sorted(worst.items(),key=lambda x:x[1][0])[:12]:print(k,v)
    b.close()
