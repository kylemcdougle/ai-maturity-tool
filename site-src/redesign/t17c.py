from playwright.sync_api import sync_playwright as S
import sys,csv,statistics as st,datetime as D,math
def go(files):
  with S() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);g=b.new_page(viewport={'width':1280,'height':900})
    for q in('**/g3c.io/**','**/fonts.g*/**'):g.route(q,lambda r:r.abort())
    g.goto('http://localhost:8131/loc/permit-report-card.html')
    for f in files:
        g.set_input_files('#fI',f);g.wait_for_timeout(500);print(f,[g.eval_on_selector('#'+i,'e=>e.selectedOptions[0].textContent') for i in('cA','cI','cT','cN','cS')],g.inner_text('#tkM'));
        if g.is_visible('#gR'):print(g.inner_text('#rc')[:1500]);print(g.inner_text('#rc .nt >> nth=-1'))
    b.close()
go(sys.argv[1:])
