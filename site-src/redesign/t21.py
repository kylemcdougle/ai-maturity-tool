"""Lessons page: stage tabs, answers, list, copy text, saving, Word file. Needs the test server on 8131."""
from playwright.sync_api import sync_playwright as S
import re
U='http://localhost:8131/loc/permit-system-lessons-learned.html'
with S() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);c=b.new_context(viewport={'width':390,'height':844},accept_downloads=True);c.grant_permissions(['clipboard-read','clipboard-write'],origin='http://localhost:8131')
    g=c.new_page();er=[];g.on('pageerror',lambda e:er.append(str(e)));g.on('dialog',lambda d:d.accept());g.goto(U);g.wait_for_timeout(300)
    vis=lambda:g.eval_on_selector_all('.q1',"a=>a.filter(x=>x.offsetParent).length")
    assert vis()==5
    assert g.inner_text('#tkB').startswith('Answer any'),g.inner_text('#tkB')
    g.click('#tkX');assert 'Fill in' in g.inner_text('#tkM')
    q=lambda n,v:g.check(f'input[name=c{n}][value="{v}"]')
    q(1,'Not yet');q(2,'Yes');q(3,'Not sure')
    assert g.inner_text('#tkB')=='2 things to fix, from 3 answers.',g.inner_text('#tkB')
    g.click('#lsN');assert vis()==5 and g.get_attribute('#tb button[data-k="1"]','aria-pressed')=='true'
    q(9,'Not yet');g.click('#tb button[data-k="4"]');q(22,'Not yet');assert g.inner_text('#lsN')=='Back to the first stage'
    assert g.eval_on_selector_all('#lsL li','a=>a.length')==4
    g.click('#tkX');assert 'Still blank' in g.inner_text('#tkGt');g.click('#tkGt button >> text=Fix it')
    g.fill('#lsP','Sampletown permits');g.click('#tkX');g.wait_for_timeout(200);t=g.evaluate('navigator.clipboard.readText()');print(t)
    assert t.count('Who: ___')==4 and '[' not in t
    with g.expect_download() as d:g.click('#tkR')
    d.value.save_as('/tmp/pc.rtf')
    g.reload();g.wait_for_timeout(300);assert g.input_value('#lsP')=='Sampletown permits' and g.eval_on_selector_all('#lsL li','a=>a.length')==4 and g.get_attribute('#tb button[data-k="4"]','aria-pressed')=='true'
    g.click('#tkSt button');assert g.eval_on_selector_all('#lsL li','a=>a.length')==0 and vis()==5 and g.get_attribute('#tb button[data-k="0"]','aria-pressed')=='true'
    # all yes
    for n in range(1,26):g.evaluate(f"document.querySelector('input[name=c{n}][value=Yes]').click()")
    print(g.inner_text('#tkB'));assert not er,er
    # 25 gaps: print length
    for n in range(1,26):g.evaluate(f"document.querySelector('input[name=c{n}][value=\"Not yet\"]').click()")
    g.fill('#lsP','X');g.click('#tkX');g.wait_for_timeout(200);t=g.evaluate('navigator.clipboard.readText()');print('lines',len(t.splitlines()),'words',len(t.split()))
    print(g.evaluate("[...document.querySelectorAll('#page a[href^=\"/\"]')].map(a=>a.getAttribute('href')).filter((x,i,a)=>a.indexOf(x)===i).join(' ')"))
    g.goto(U);g.wait_for_timeout(300);g.click('#tkSt button');g.wait_for_timeout(200)
    for s,w,h in(('ph',390,844),('dk',1280,900)):
        for k in('permit-system-lessons-learned','permit-bills-to-watch-2027'):
            g.set_viewport_size({'width':w,'height':h});g.goto(f'http://localhost:8131/loc/{k}.html');g.wait_for_timeout(500);g.screenshot(path=f'/tmp/{k[7:12]}_{s}.png',full_page=True)
    b.close()
print('PASS')
