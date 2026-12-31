# the building film at the top of a page: every stop, real scrolling, less motion, film missing, no JavaScript, print. python3 t_pf.py [page]
from playwright.sync_api import sync_playwright as S
from PIL import Image
import io,sys
K=sys.argv[1] if len(sys.argv)>1 else 'services';U=f'http://localhost:8131/loc/{K}.html'
with S() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    def pg(**k):
        c=b.new_context(**k);g=c.new_page();g.er=[];g.on('pageerror',lambda e:g.er.append(str(e)))
        for q in('**/g3c.io/**','**/fonts.g*/**','**/*.googletagmanager.com/**'):g.route(q,lambda r:r.abort())
        return g
    for nm,k in(('desk',dict(viewport={'width':1440,'height':810})),('phone',dict(viewport={'width':390,'height':664},device_scale_factor=2,is_mobile=True,has_touch=True))):
        g=pg(**k);g.goto(U);g.wait_for_timeout(2500);im=[Image.open(io.BytesIO(g.screenshot(type='jpeg',quality=85)))]
        tops=g.evaluate("[...document.querySelectorAll('#tour .stop')].map(s=>[s.offsetTop,s.offsetHeight])")
        for i,(t,h) in enumerate(tops):
            if i==0:continue
            y=t+(h-k['viewport']['height'])*(.95 if i==len(tops)-1 else .5);g.evaluate(f"window.scrollTo({{top:{y},behavior:'instant'}})");g.wait_for_timeout(1500);im.append(Image.open(io.BytesIO(g.screenshot(type='jpeg',quality=85))))
        g.evaluate("scrollTo({top:document.querySelector('#tour').offsetTop+document.querySelector('#tour').offsetHeight-71,behavior:'instant'})");g.wait_for_timeout(1500);im.append(Image.open(io.BytesIO(g.screenshot(type='jpeg',quality=85))))
        W,H=((640,360) if nm=='desk' else (236,402));cc=3 if nm=='desk' else 8;m=Image.new('RGB',(W*cc,H*((len(im)+cc-1)//cc)),'#222')
        for i,x in enumerate(im):m.paste(x.resize((W,H)),((i%cc)*W,(i//cc)*H))
        m.save(f'/home/claude/look/pf_{nm}.jpg',quality=84)
        g.evaluate("scrollTo({top:0,behavior:'instant'})");g.wait_for_timeout(500)
        r=g.evaluate("""()=>new Promise(res=>{document.documentElement.style.scrollBehavior='auto';var H=document.querySelector('#tour').offsetHeight-innerHeight+71,t0=performance.now(),d=[],l=t0,D=9000;(function f(n){d.push(n-l);l=n;var k=(n-t0)/D;scrollTo(0,H*Math.min(1,k));if(k<1.05)requestAnimationFrame(f);else{d.sort((a,b)=>a-b);res({frames:d.length,median:d[d.length>>1],p95:d[Math.floor(d.length*.95)]})}})(t0)})""")
        print(nm,r,g.er,'overflow',g.evaluate('document.documentElement.scrollWidth-innerWidth'),'screens of film:',round(g.evaluate("document.querySelector('#tour').offsetHeight")/k['viewport']['height'],1))
    g=pg(viewport={'width':1280,'height':800},reduced_motion='reduce');g.goto(U);g.wait_for_timeout(1000);print('less motion:',g.evaluate("document.querySelector('#tour').className"),g.er);g.screenshot(path='o/pf_still.jpg',type='jpeg',full_page=True)
    g=pg(viewport={'width':390,'height':780});g.route('**/*.bin',lambda r:r.abort());g.goto(U);g.wait_for_timeout(1500);print('film missing:',g.evaluate("document.querySelector('#tour').className"),g.er);g.screenshot(path='o/pf_miss.jpg',type='jpeg')
    c=b.new_context(java_script_enabled=False,viewport={'width':1280,'height':800});g=c.new_page();g.goto(U);g.wait_for_timeout(700);g.screenshot(path='o/pf_nojs.jpg',type='jpeg')
    g=pg(viewport={'width':1280,'height':800});g.goto(U);g.wait_for_timeout(1500);g.emulate_media(media='print');g.pdf(path='o/pf.pdf',format='Letter',print_background=False);b.close()
