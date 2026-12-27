from tk import *
with tab('software-contract-checklist-government') as g:
    T=lambda i:g.inner_text(i)
    print(T('#tkB'),'|',T('#tkSt'),g.locator('.q1').count());g.click('#tkX');print(T('#tkM'))
    A=['Yes','No','Partly','Not sure'];P={'Yes':0,'Partly':.5,'No':1,'Not sure':1};import json
    pick=[A[(k*7+k//3)%4] for k in range(26)]
    for k,v in enumerate(pick):g.locator('.q1').nth(k).locator('label',has=g.locator(f'input[value="{v}"]')).click()
    g.fill('#cn2','Section 4.2');g.fill('#ctN','Permit software agreement');w=g.evaluate("1");print(T('#tkB'),T('.t').replace('\n',' '))
    g.click('#tkX');g.wait_for_timeout(80);print(T('#tkM'));print(g.clip()[:1500]);print('gaps expected',sum(v!='Yes' for v in pick),g.locator('#ctL li').count())
    g.go();print('reload:',T('#tkB'),g.input_value('#cn2'));g.screenshot(path='o/cc.png',clip={'x':0,'y':0,'width':1280,'height':900});g.evaluate("document.querySelector('#tk').scrollIntoView()");g.wait_for_timeout(300);g.screenshot(path='o/cc2.png')
    g.go('council-memo-permit-software');print(T('#cmPull'))
