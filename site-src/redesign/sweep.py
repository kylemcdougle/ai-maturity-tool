import sys,glob,os,re
from playwright.sync_api import sync_playwright as S
ks=sys.argv[1:] or sorted(os.path.basename(f)[:-5] for f in glob.glob('loc/*.html'))
with S() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for k in ks:
        out=[]
        for w,h in((390,844),(1280,800)):
            c=b.new_context(viewport={'width':w,'height':h});g=c.new_page();er=[]
            g.on('pageerror',lambda e:er.append(str(e)[:90]))
            for q in('**/g3c.io/**','**/fonts.g*/**','**/*.jsdelivr.net/**','**/kylemcdougle.github.io/**'):g.route(q,lambda r:r.abort())
            g.goto(f'http://localhost:8131/loc/{k}.html',wait_until='domcontentloaded');g.wait_for_timeout(500)
            ov=g.evaluate('document.documentElement.scrollWidth-innerWidth')
            if ov>0:out.append(f'{w}:overflow {ov}')
            small=g.evaluate("""()=>[...document.querySelectorAll('#page button,#page a.wp-block-button__link,#page input:not([type=checkbox]):not([type=radio]),#page select')].filter(e=>{const r=e.getBoundingClientRect();return r.width>0&&r.height>0&&r.height<40}).length""")
            if small:out.append(f'{w}:{small} small targets')
            nolab=g.evaluate("""()=>[...document.querySelectorAll('#page input:not([type=hidden]),#page select,#page textarea')].filter(e=>!(e.labels&&e.labels.length)&&!e.getAttribute('aria-label')&&!e.placeholder).length""")
            if nolab:out.append(f'{w}:{nolab} unlabeled')
            if er:out.append(f'{w}:{er[:2]}')
            c.close()
        print(k,'OK' if not out else out)
    b.close()
