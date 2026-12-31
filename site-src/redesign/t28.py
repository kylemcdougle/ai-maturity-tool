import sys,re,json
from playwright.sync_api import sync_playwright
B='http://localhost:8131/loc/third-party-plan-review.html'
out=open('/tmp/t28.txt','w')
with sync_playwright() as p:
    b=p.chromium.launch();c=b.new_context(viewport={'width':1280,'height':1000},timezone_id='America/New_York');g=c.new_page();er=[]
    g.on('pageerror',lambda e:er.append(str(e)));g.on('console',lambda m:er.append(m.text) if m.type=='error' and 'net::' not in m.text else None)
    g.goto(B,wait_until='load');g.wait_for_timeout(700)
    g.fill('#tkD','2027-01-04')
    opts=g.eval_on_selector_all('#tkS option','e=>e.map(x=>x.value)');print(opts)
    for s in opts:
        g.select_option('#tkS',s);ps=g.eval_on_selector_all('#tkWp option','e=>e.map(x=>[x.value,x.textContent])')
        out.write(f"\n######## {s} | {g.inner_text('#tkB')} | {g.inner_text('#tkDu')} | {[x[1] for x in ps]}\n")
        for v,t in ps:
            g.select_option('#tkWp',v);o=g.eval_on_selector('#tkO','e=>e.textContent');out.write(f'\n--- {s} {t}\n{o}\n')
            for bad in('undefined','NaN','[object','<i>','&amp;','null'):
                if bad in o:print('BAD',s,t,bad)
    print('errors',er);b.close()
