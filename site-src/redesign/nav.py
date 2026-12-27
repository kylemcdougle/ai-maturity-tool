from tk import *
with tab('start-here',1280,900) as g:
    for i in(0,1,2):
        g.click(f'#g3n>ul>li:nth-child({i+1}) summary');g.wait_for_timeout(150);g.screenshot(path=f'o/nv{i}.png',clip={'x':0,'y':0,'width':1280,'height':560})
        b=g.eval_on_selector(f'#g3n>ul>li:nth-child({i+1}) details>ul','e=>{const r=e.getBoundingClientRect();return [r.left,r.right,r.bottom]}');print(b)
    for w in(1061,1100,1180,1440):
        g.set_viewport_size({'width':w,'height':800});print(w,g.evaluate("[document.documentElement.scrollWidth-innerWidth,document.querySelector('#g3h .in').getBoundingClientRect().height,[...document.querySelectorAll('#g3n>ul>li')].map(x=>Math.round(x.getBoundingClientRect().height)).join()]"))
    g.set_viewport_size({'width':390,'height':844});g.click('.mb');g.click('#g3n>ul>li:nth-child(1) summary');g.wait_for_timeout(200);g.screenshot(path='o/nvm.png')
