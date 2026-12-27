from playwright.sync_api import sync_playwright as S
import re,json
s=open('/home/claude/build/card.full.js').read();css=json.loads(re.match(r'var PCSS=(".*?");\n',s,re.S).group(1))
with S() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);g=b.new_page(viewport={'width':1280,'height':900})
    for q in('**/g3c.io/**','**/fonts.g*/**'):g.route(q,lambda r:r.abort())
    g.goto('http://localhost:8131/loc/permit-report-card.html');h=g.eval_on_selector('#rc','e=>e.outerHTML');g.set_content(f'<style>{css}</style>{h}');g.pdf(path='o/rc.pdf',format='Letter',prefer_css_page_size=True);b.close()
