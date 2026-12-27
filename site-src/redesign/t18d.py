from tk import *
with tab('permit-application-checklist-maker') as g:
    T=lambda i:g.inner_text(i)
    print(T('#tkB'),'|',T('#tkSt'));g.click('#tkX');print(T('#tkGt'));g.click('#tkSt button')
    g.fill('#tkP','Elm Falls');g.fill('#tkW','elmfalls.example/permits.');g.fill('#tkD','1');g.fill('#tkC','Kay at the counter, 555-0142');g.fill('#tkFe','$85');g.fill('#tkOp','Monday to Thursday, 9 to 3')
    g.click('#tkA');g.locator('.it textarea').last.fill('A letter from your HOA, if you have one');n=g.locator('.it').count()
    g.select_option('#tkT','deck');print('deck rows',g.locator('.it').count());g.select_option('#tkT','fence');print('fence kept:',g.locator('.it').count()==n,g.locator('.it textarea').last.input_value())
    g.click('input[name=mis] >> nth=0');g.click('#tkX');g.wait_for_timeout(80);print(T('#tkM'));print(g.clip());g.go();print('reload kept:',g.locator('.it').count()==n,g.input_value('#tkT'))
    g.set_viewport_size({'width':1280,'height':900});g.screenshot(path='o/ck.png',full_page=True)
    # messages in the same browser
    g.go('permit-email-templates');print(T('#tkSn'),'| office carried:',repr(g.input_value('#tkP')))
    for i,v in{'tkN':'Jordan Fox','tkK':'Fence','tkI':'F-22','tkD':'January 9','tkP':'Elm Falls Permit Desk','tkS':'Kay Lin, Clerk','tkF':'555-0142'}.items():g.fill('#'+i,v)
    g.locator('#tkTi label',has_text='HOA').click();g.locator('#tkTi label').nth(2).click();print(repr(g.input_value('#tkL')))
    g.click('#tkX');g.wait_for_timeout(80);print(T('#tkM'));print(T('#tkBj'));print(g.clip());print(T('#tkY'))
    g.fill('#tkL','\u2022 Site plan\n- Insurance');print(T('#tkO').split('need:')[1][:40])
    g.select_option('#tkT','no');print('visible boxes:',[x.inner_text().split('\n')[0] for x in g.query_selector_all('.g label') if x.is_visible()]);g.fill('#tkL','Too close to the lot line');g.click('#tkX');print(T('#tkGt'))
    g.select_option('#tkT','missing');print('list kept:',repr(g.input_value('#tkL')));g.go('permit-email-templates');print('after reload:',g.input_value('#tkN'),g.input_value('#tkS'))
    g.select_option('#tkT','got');print([x.inner_text().split('\n')[0] for x in g.query_selector_all('.g label') if x.is_visible()])
    g.go('permit-email-templates');g.set_viewport_size({'width':390,'height':844});g.screenshot(path='o/ml.png',full_page=True)
