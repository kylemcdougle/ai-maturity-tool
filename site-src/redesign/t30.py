# tests for the grants page: python3 t30.py
from playwright.sync_api import sync_playwright as S
U='http://localhost:8131/loc/permit-software-grants.html'
with S() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for w in(1280,390):
        c=b.new_context(viewport={'width':w,'height':900},accept_downloads=True);g=c.new_page();er=[];g.on('pageerror',lambda e:er.append(str(e)[:200]))
        for u in('**/g3c.io/**','**/fonts.g*/**','**/*.jsdelivr.net/**','**/github.io/**'):g.route(u,lambda r:r.abort())
        g.goto(U,wait_until='domcontentloaded');g.wait_for_timeout(600);T=lambda q:g.locator(q).inner_text()
        print(w,'|',T('#tkB'),'|',T('#gaMid'),'| rows',g.locator('#gaNr tr').count(),'| over',g.evaluate('document.documentElement.scrollWidth-innerWidth'))
        for s in('NY','CO','WA','CA','RI','TX','DC',''):
            g.select_option('#gaS',s);print('  ',s or 'none','|',T('#gaPg').replace('\n',' ')[:170],'...',T('#gaPg').replace('\n',' ')[-60:])
        g.select_option('#gaS','NY');g.click('#tkX');print('  gate:',T('#tkGt').replace('\n',' | ')[:420])
        g.click('#tkGt button:has-text("Fix it")')
        for v in('0','1200000','400','abc',''):
            g.fill('#gaN',v);print('   people',v or 'blank','|',T('#tkB'),'|',T('#gaMid')[:90])
        g.click('#tkSt button');print('  cleared:',T('#tkB'),'| why',g.locator('input[name=why]:checked').count());t=T('#tkO');print('  blank draft:',t[:600].replace('\n',' / '))
        for i,v in(('gaP','Elk Falls'),('gaN','3,100'),('gaQ','240'),('gaD','30'),('gaG','12'),('gaO','$28k'),('gaY','9000'),('gaM','9'),('gaU','Our written quote from May 2027.'),('gaX','Elm County')):g.fill('#'+i,v)
        g.select_option('#gaS','MA');g.select_option('#gaW',index=1);g.check('input[name=why]>>nth=5');g.check('input[name=part]>>nth=0');g.check('input[name=part]>>nth=3')
        print('  full draft:\n'+T('#tkO'))if w==1280 else None
        with g.expect_download() as d:g.click('#tkR')
        print('  saved',d.value.suggested_filename,'|',T('#tkM'),'| errors',er)
        g.reload();g.wait_for_timeout(500);print('  kept after reload:',g.input_value('#gaP'),g.input_value('#gaO'),g.locator('input[name=part]:checked').count());c.close()
    b.close()
