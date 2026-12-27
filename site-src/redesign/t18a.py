from tk import *
with tab('permit-staffing-calculator') as g:
    T=lambda i:g.inner_text(i)
    print('sample:',T('#tkB'),'|',T('#tkWh'),'|',T('#tkSt'))
    g.click('#tkX');print('gate:',T('#tkGt'))
    g.fill('#w0c','15-20');print('range:',g.inner_text('.er'));g.click('#tkX');print('say:',T('#tkM'));g.fill('#w0c','15')
    g.click('#tkSt button');print('cleared:',T('#tkB'),'| strip',T('#tkSt'))
    for i,v in{'w0b':'650','w3b':'700','w4b':'5,200','tkH':'2','tkCo':'40','tkCp':'1','tkFd':'11','tkR2':'-3','tkK':'78k','tkP':'Elm Falls'}.items():g.fill('#'+i,v)
    print('small town:',T('#tkB'),'|',T('#tkWh'),T('.t'));g.click('#tkX');print(g.locator('#tkGt').count() and T('#tkGt'))
    g.fill('#tkTr','A clearer fence checklist.');g.click('#tkX');g.wait_for_timeout(100);print(T('#tkM'));print(g.clip())
    g.fill('#tkH','1');print('one person:',T('#tkB'));print(T('#tkO').split('WHAT IT COSTS')[1][:260])
    g.fill('#w0c','1.5 hrs');g.go();print('after reload:',g.input_value('#w0c'),g.input_value('#tkP'),T('#tkSt'))
with tab('permit-staffing-calculator',390,844) as g:
    g.evaluate("document.querySelector('#tkH').scrollIntoView({block:'center'})");g.wait_for_timeout(400);g.screenshot(path='o/st1.png');g.click('.pin button');g.wait_for_timeout(900);g.screenshot(path='o/st2.png');print('pin hidden at answer:',g.eval_on_selector('.pin','e=>e.hidden'))
