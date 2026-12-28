from playwright.sync_api import sync_playwright as S
from sw import SW
J='''async()=>{const seg=[];const H=document.documentElement.scrollHeight-innerHeight;document.documentElement.style.scrollBehavior='auto';for(let s=0;s<6;s++){const t=[];let l=performance.now(),n=0;await new Promise(r=>{function k(q){t.push(q-l);l=q;n++;scrollTo(0,H*(s*60+n)/360);n==60?r():requestAnimationFrame(k)}requestAnimationFrame(k)});t.sort((a,b)=>a-b);seg.push([Math.round(t[30]),Math.round(t[57]),document.querySelectorAll('canvas').length])}return seg}'''
with S() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-gl=angle','--use-angle=swiftshader','--enable-unsafe-swiftshader'])
    for f in(0,1):
        for w,h in((1440,810),(390,780)):
            x=b.new_context(viewport={'width':w,'height':h});g=x.new_page();er=[];g.on('pageerror',lambda e:er.append(str(e)))
            if f:g.add_init_script(SW)
            for q in('**/g3c.io/**','**/fonts.g*/**'):g.route(q,lambda r:r.abort())
            g.goto('http://localhost:8131/loc/services.html');g.wait_for_timeout(1500);print('effect forced on' if f else 'as published',w,'[median ms, 95%, canvases] per sixth of the page',g.evaluate(J),er);x.close()
    b.close()
