"""Hard questions: guess, reveal, now you, final list. Needs the test server on 8131."""
from playwright.sync_api import sync_playwright as S
U='http://localhost:8131/loc/permit-office-hard-questions.html'
with S() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);c=b.new_context(viewport={'width':1280,'height':1000});g=c.new_page();er=[];g.on('pageerror',lambda e:er.append(str(e)));g.goto(U);g.wait_for_timeout(300);g.screenshot(path='/tmp/q1.png')
    for i in range(8):
        print(g.inner_text('#ht'),'|',g.inner_text('#hp'));B=g.locator('#hc button');B.nth(0 if i%2 else 1).click();print('   ',g.inner_text('#hv'),'|',g.inner_text('#hf'),'|',g.inner_text('#hs'),'|',g.inner_text('#hy'))
        if i==0:g.wait_for_timeout(200);g.screenshot(path='/tmp/q2.png')
        g.keyboard.press('Tab');g.click('#hN' if i<3 else '#hY')
    print(g.inner_text('#he'));g.wait_for_timeout(300);g.screenshot(path='/tmp/q3.png')
    g.reload();g.wait_for_timeout(300);print('after reload:',g.inner_text('#hh'));g.click('#hA');print('again:',g.inner_text('#ht'));print('errors',er)
    m=b.new_context(viewport={'width':390,'height':844}).new_page();m.goto(U);m.locator('#hq').scroll_into_view_if_needed();m.locator('#hc button').nth(1).click();m.wait_for_timeout(300);m.locator('#hr').scroll_into_view_if_needed();m.screenshot(path='/tmp/q4.png');b.close()
