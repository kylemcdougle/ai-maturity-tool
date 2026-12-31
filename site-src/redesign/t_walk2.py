# the permit walk: real scrolling, saving, tapping the permit, less motion, no WebGL, script blocked, no JavaScript
from playwright.sync_api import sync_playwright as S
from t_walk import block
A=['--no-sandbox','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist']
with S() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=A)
    def pg(**k):
        c=b.new_context(accept_downloads=True,**k);g=c.new_page();g.er=[];g.on('pageerror',lambda e:g.er.append(str(e)));block(g);return g
    for nm,k in(('desk',dict(viewport={'width':1280,'height':720})),('phone',dict(viewport={'width':390,'height':664},is_mobile=True,has_touch=True))):
        g=pg(**k);g.goto('http://localhost:8131/loc/home.html');g.wait_for_timeout(3000);g.fill('#town','Doña Ana County')
        r=g.evaluate("""()=>new Promise(res=>{document.documentElement.style.scrollBehavior='auto';var H=document.querySelector('#tour').offsetHeight-innerHeight+71,t0=performance.now(),d=[],l=t0,D=16000;(function f(n){d.push(n-l);l=n;var k=(n-t0)/D;scrollTo(0,H*Math.min(1,k));if(k<1.05)requestAnimationFrame(f);else{d.sort((a,b)=>a-b);res({frames:d.length,median:Math.round(d[d.length>>1]),took:document.querySelector('#took').innerText,rd1:document.querySelector('#rd1').innerText,rd2:document.querySelector('#rd2').innerText})}})(t0)})""")
        g.wait_for_timeout(2500);print(nm,r,g.er)
        with g.expect_download(timeout=20000) as d:g.click('#save')
        d.value.save_as(f'o/walk_saved_{nm}.png');print('saved',d.value.suggested_filename,'overflow',g.evaluate('document.documentElement.scrollWidth-innerWidth'))
    # tap the permit: it hops and talks
    g=pg(viewport={'width':1280,'height':720});g.goto('http://localhost:8131/loc/home.html');g.wait_for_timeout(3000);g.mouse.click(830,330);g.wait_for_timeout(500);print('bubble:',g.evaluate("[document.querySelector('#bub').hidden,document.querySelector('#bub').textContent]"),g.er);g.screenshot(path='o/walk_bub.jpg',type='jpeg')
    # keyboard focus order in the first stop
    print('focus:',[(g.keyboard.press('Tab'),g.evaluate("document.activeElement.id||document.activeElement.textContent.slice(0,24)"))[1] for _ in range(14)])
    # less motion
    g=pg(viewport={'width':1280,'height':720},reduced_motion='reduce');g.goto('http://localhost:8131/loc/home.html');g.wait_for_timeout(2500);print('less motion:',g.evaluate("document.querySelector('#tour').className"),g.er);g.evaluate("window.scrollTo(0,2600)");g.wait_for_timeout(900);g.screenshot(path='o/walk_still.jpg',type='jpeg')
    # the 3D library cannot load
    for nm,k in(('desk',dict(viewport={'width':1280,'height':720})),('phone',dict(viewport={'width':390,'height':664}))):
        g=pg(**k);g.unroute('**/cdn.jsdelivr.net/npm/three@0.160.1/**');g.route('**/cdn.jsdelivr.net/**',lambda r:r.abort());g.goto('http://localhost:8131/loc/home.html');g.wait_for_timeout(2500);print('blocked library',nm,g.evaluate("document.querySelector('#tour').className"),g.er);g.screenshot(path=f'o/walk_flat_{nm}.jpg',type='jpeg',full_page=False)
        g.evaluate("window.scrollTo(0,document.querySelector('#wait').offsetTop)");g.wait_for_timeout(500);g.screenshot(path=f'o/walk_flat2_{nm}.jpg',type='jpeg')
    # no JavaScript
    c=b.new_context(java_script_enabled=False,viewport={'width':1280,'height':720});g=c.new_page();g.goto('http://localhost:8131/loc/home.html');g.wait_for_timeout(600);g.screenshot(path='o/walk_nojs.jpg',type='jpeg');b.close()
