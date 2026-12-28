from playwright.sync_api import sync_playwright as S
import base64
with S() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    def pg(**k):
        c=b.new_context(accept_downloads=True,**k);g=c.new_page();g.er=[];g.on('pageerror',lambda e:g.er.append(str(e)))
        for q in('**/g3c.io/**','**/fonts.g*/**'):g.route(q,lambda r:r.abort())
        return g
    # 1 real scrolling, frame pace, save
    for nm,k in(('desk',dict(viewport={'width':1440,'height':810})),('phone',dict(viewport={'width':390,'height':780},device_scale_factor=3,is_mobile=True,has_touch=True))):
        g=pg(**k);g.goto('http://localhost:8131/loc/home.html');g.wait_for_timeout(1500);g.fill('#town','Bernalillo County, New Mexico')
        r=g.evaluate("""()=>new Promise(res=>{document.documentElement.style.scrollBehavior='auto';var H=document.querySelector('#tour').offsetHeight-innerHeight+71,t0=performance.now(),d=[],l=t0,D=14000;(function f(n){d.push(n-l);l=n;var k=(n-t0)/D;scrollTo(0,H*Math.min(1,k));if(k<1.05)requestAnimationFrame(f);else{d.sort((a,b)=>a-b);res({frames:d.length,median:d[d.length>>1],p95:d[Math.floor(d.length*.95)],took:document.querySelector('#took').innerText})}})(t0)})""")
        g.wait_for_timeout(1500);print(nm,r,g.er);g.screenshot(path=f'o/e_{nm}.jpg',type='jpeg')
        if nm=='desk':
            with g.expect_download(timeout=15000) as d:g.click('#save')
            d.value.save_as('o/saved.png');print('saved',d.value.suggested_filename)
        print('overflow',g.evaluate('document.documentElement.scrollWidth-innerWidth'))
    # 2 reduced motion
    g=pg(viewport={'width':1280,'height':800},reduced_motion='reduce');g.goto('http://localhost:8131/loc/home.html');g.wait_for_timeout(1200);print('still',g.evaluate("document.querySelector('#tour').className"),g.er);g.screenshot(path='o/still.jpg',type='jpeg',full_page=True)
    # 3 film file missing
    g=pg(viewport={'width':390,'height':780});g.route('**/*.bin',lambda r:r.abort());g.goto('http://localhost:8131/loc/home.html');g.wait_for_timeout(1500);print('missing file',g.evaluate("document.querySelector('#tour').className"),g.er);g.screenshot(path='o/miss.jpg',type='jpeg',full_page=True)
    # 4 no javascript
    c=b.new_context(java_script_enabled=False,viewport={'width':1280,'height':800});g=c.new_page();g.goto('http://localhost:8131/loc/home.html');g.wait_for_timeout(800);g.screenshot(path='o/nojs.jpg',type='jpeg');b.close()
