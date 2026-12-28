"""New permit technician plan. Needs the test server on 8131."""
from playwright.sync_api import sync_playwright as S
U='http://localhost:8131/loc/permit-technician-training-plan.html'
with S() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);c=b.new_context(viewport={'width':1280,'height':1000},accept_downloads=True);g=c.new_page();er=[];g.on('pageerror',lambda e:er.append(str(e)));g.goto(U);g.wait_for_timeout(300)
    print('SAMPLE',g.inner_text('#tkB'),'|',[g.inner_text('#h%d'%i) for i in(1,2,3)]);print(g.inner_text('#hiT'));print(g.inner_text('#tkO'))
    g.fill('#hiD','2027-01-16');print('SAT START:',g.inner_text('#hiT').replace('\n',' / '))
    g.fill('#hiD','2027-01-04');print('MON START:',g.inner_text('#hiT').replace('\n',' / '))
    g.fill('#hiH','0.5');print(g.inner_text('#tkB'));g.fill('#hiH','abc');print(g.inner_text('#tkB'),g.locator('.er').all_inner_texts())
    g.select_option('#hiW','0');g.select_option('#hiX','2');g.fill('#hiH','2');g.fill('#hiB','');t=g.inner_text('#tkO');print(g.inner_text('#tkB'));print(t[:900]);assert 'undefined' not in t and 'NaN' not in t
    for k in g.locator('input[name=hw]').all():k.uncheck()
    t=g.inner_text('#tkO');print('NONE:',g.inner_text('#tkB'),[l for l in t.split('\n') if 'Follow' in l]);print('errors',er)
    g.goto(U);g.wait_for_timeout(200);g.screenshot(path='/tmp/h1.png',full_page=False);m=c.new_page();m.set_viewport_size({'width':390,'height':844});m.goto(U);m.wait_for_timeout(300);m.locator('.ou').scroll_into_view_if_needed();m.screenshot(path='/tmp/h2.png');b.close()
