from tk import *
with tab('permit-report-card') as g:
    T=lambda i:g.inner_text(i)
    g.select_option('#oW','w');print([x for x in T('#rc').split('\n') if 'oldest' in x or 'Middle wait by' in x]);g.click('#bC');g.wait_for_timeout(80);print([x for x in g.clip().split('\n') if 'day' in x][:5])
    g.click('#bP');g.fill('#pT','Permit\tAddress\tApplied\tIssued\n1\t"5 Oak, Elm"\t1/5/2026\t1/9/2026\n2\t6 Oak, Elm\t1/6/2026\t1/19/2026\n3\t7 Oak\t1/7/2026\t');g.click('#bG');print('pasted:',T('#rc h2'),'|',T('#rc .hd p >> nth=0'),'|',g.input_value('#oN'))
    g.set_input_files('#fI','/home/claude/redesign/tests/locked.xlsx');g.wait_for_timeout(500);print('locked:',T('#tkM'),g.is_visible('#gR'));g.is_visible('#gC')
with tab('permit-email-templates') as g:
    T=lambda i:g.inner_text(i)
    for k,v in{'tkN':'Pat','tkK':'fence','tkI':'F-1','tkD':'May 2','tkP':'Elm Falls','tkS':'Kay','tkF':'555-0142'}.items():g.fill('#'+k,v)
    g.locator('#tkTi label').nth(5).click();g.click('#tkX');g.wait_for_timeout(80);print(T('#tkM'))
    seen=[];g.on('dialog',lambda d:(seen.append(d.message),d.dismiss()));g.fill('#tkN','Lee');g.evaluate("navigator.clipboard.writeText('x')");g.click('#tkX');g.wait_for_timeout(100);print(seen,g.clip()[:20])
    g.click('#tkNx');print({i:g.input_value('#'+i) for i in('tkN','tkK','tkI','tkD','tkL','tkP','tkS')})
with tab('permit-software-rfp-builder') as g:
    T=lambda i:g.inner_text(i)
    for k,v in{'bP':'Pine County','fSt':'9','dQ':'2027-02-01','dA':'2027-01-01','bB':'$90k'}.items():g.fill('#'+k,v)
    g.click('#tkSt button');print('kept:',[g.input_value('#'+k) for k in('bP','fSt','dQ','bB','fIn')])
    g.fill('#tU','99,9');g.click('#tkX');print(T('#tkM'));g.fill('#tU','999');g.fill('#wD','50');g.click('#tkX');print(T('#tkGt')[:260]);g.locator('input[name=t_access][value=s]').check();print(T('#bLong'));print(T('#tkO').split('OUR DATA AND AI')[1][:330])
    g.on('dialog',lambda d:d.accept());g.click('#tkSt button');print('reset:',g.is_checked('input[name=t_access][value=m]'),g.input_value('#tU'),repr(g.input_value('#bP')))
with tab('licensing-board-system-plan') as g:
    print(g.inner_text('#tkB'),g.inner_text('.t').replace('\n',' '))
