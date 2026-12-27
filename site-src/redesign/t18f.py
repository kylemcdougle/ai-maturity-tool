from tk import *
with tab('licensing-board-system-plan') as g:
    T=lambda i:g.inner_text(i)
    print('sample:',T('#tkB'),'|',T('.t').replace('\n',' '));g.click('#tkSt button')
    for i,v in{'bdN':'Board of Example Trades','bdL':'31,250','bdT':'9','bdS':'2.5','bdA':'11','bdW':'Rosa Diaz','bdH':'6','bdD':'2027-01-11','bdM':'2027-04-20','bdP':'The newsletter'}.items():g.fill('#'+i,v)
    for x in('compact','messy','Complaints'):g.locator('#tk label.k',has_text=x).click()
    g.locator('.mo label',has_text='Dec').click();print(T('#tkB'),'|',T('.t').replace('\n',' '));print(T('#bdTb'));g.click('#tkX');g.wait_for_timeout(80);print(T('#tkM'));print(g.clip())
    g.fill('#bdH','3');print(T('#tkB'),T('#t3'));g.fill('#bdL','500');g.fill('#bdT','1');g.fill('#bdS','1');print(T('.t').replace('\n',' '))
