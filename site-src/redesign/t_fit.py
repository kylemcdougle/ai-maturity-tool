from playwright.sync_api import sync_playwright as S
J='''async()=>{const o=[];for(const s of document.querySelectorAll('.g3w .sec')){const y=s.getBoundingClientRect().top+scrollY;window.scrollTo({top:y-71,behavior:'instant'});await new Promise(r=>setTimeout(r,250));const k=[...s.querySelectorAll('h2,p,li,a,.wp-block-button')];const b=Math.max(...k.map(e=>e.getBoundingClientRect().bottom)),t=Math.min(...k.map(e=>e.getBoundingClientRect().top));const pin=s.querySelector('.pin')||s;const c=getComputedStyle(pin);o.push([s.dataset.p,Math.round(t),Math.round(b),innerHeight,Math.round(s.getBoundingClientRect().height),c.position])}return o}'''
with S() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for w,h in((1440,810),(1280,620),(1024,768),(844,390),(390,780),(390,664),(360,600),(320,568)):
        for k in('services','about'):
            x=b.new_context(viewport={'width':w,'height':h},is_mobile=w<900,has_touch=w<900);g=x.new_page()
            for q in('**/g3c.io/**','**/fonts.g*/**'):g.route(q,lambda r:r.abort())
            g.goto(f'http://localhost:8131/loc/{k}.html');g.wait_for_timeout(500)
            print(w,h,k,[(r[0],'top',r[1],'bot',r[2],'OVER' if r[2]>r[3] or r[1]<71 else 'ok',r[4],r[5]) for r in g.evaluate(J)]);x.close()
    b.close()
