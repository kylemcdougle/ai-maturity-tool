from tk import *
with tab('software-reference-check-questions') as g:
    T=lambda i:g.inner_text(i)
    print(T('#tkB'),'|',T('#tkTb').replace('\n',' / '));g.click('#tkX');print('empty copy:',T('#tkM'))
    g.click('#tkCq');print(T('#tkGt'));g.click('#tkGt button.o');g.wait_for_timeout(80);print(g.clip()[:420])
    g.fill('#tkP','Town of Elm');g.fill('#tkV','System A');q=g.locator('.q1')
    for i,v in((0,'Good'),(1,'Good'),(7,'Worry'),(17,'Worry')):q.nth(i).locator(f'input[value={v}]').check()
    q.nth(7).locator('textarea').fill('Payments stopped for two days');q.nth(17).locator('textarea').fill('No')
    print(T('#tkB'),'|',T('#tkWh'));g.click('#tkTb button:last-child');g.fill('#tkP','Pine County');q.nth(0).locator('input[value=Mixed]').check();q.nth(17).locator('input[value=Good]').check()
    print(T('#tkB'),'|',T('#tkTb').replace('\n',' / '));print(T('#tkCm'))
    g.click('#tkX');g.wait_for_timeout(80);print(T('#tkM'));print(g.clip());g.go();print('reload:',T('#tkTb').replace('\n',' / '))
    g.go('council-memo-permit-software');print('memo offers:',T('#cmPull'));g.click('#cmPull button');print(g.input_value('#cmC1'),'|',g.input_value('#cmL1'),'|',g.input_value('#cmC2'))
