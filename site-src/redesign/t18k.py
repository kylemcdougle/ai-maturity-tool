from tk import *
def five(one,yr,i,h1,h2,r,ov=.5):
    c=one+sum(yr*(1+i)**k for k in range(5));s=(h1+5*h2)*r;return round(c+s),round(one+yr+(h1+h2)*r),round(c+s+one*ov)
with tab('permitting-software-total-cost') as g:
    T=lambda i:g.inner_text(i)
    print('sample:',T('#tkB'),'|',T('#cWh'));print(T('#cT'));print('check A',five(70000,42000,.07,300,120,45),'B',five(133000,27000,.03,400,100,45))
    g.click('#tkX');print(T('#tkGt')[:200]);g.click('#tkSt button');print('cleared:',T('#tkB'))
    V={'nmA':'Keep what we have','neA':'52k','ngA':'9','niA':'600','nmB':'New system','naB':'$110,000','nbB':'25,000','neB':'48,000','ngB':'4','nhB':'700','niB':'150','fR':'61.50','fN':'5,400','fP':'Pine County'}
    for k,v in V.items():g.fill('#'+k,v)
    print(T('#tkB'),'|',T('#cWh'));print('check',five(0,52000,.09,0,600,61.5),five(135000,48000,.04,700,150,61.5));g.click('#tkX');g.wait_for_timeout(80);print(T('#tkM'));print(g.clip())
    g.fill('#naB','100-120k');g.click('#tkX');print(T('#tkM'));g.fill('#naB','110k')
    g.evaluate("document.querySelector('.ou').scrollIntoView()");g.screenshot(path='o/cost.png');print(T('#cU'));g.route('**/council-memo-permit-software/**',lambda r:r.abort());g.click('#cU');g.wait_for_timeout(300)
    g.go('council-memo-permit-software');print(T('#cmPull'));g.click('#cmPull button');print([g.input_value('#'+i) for i in('cmS','cmY','cmI','cmT','cmR','cmN')]);print(T('#cm1'),T('#cm5'))
with tab('permitting-software-total-cost',390,844) as g:
    g.evaluate("document.querySelector('.hd3').scrollIntoView({block:'start'});window.scrollBy(0,-90)");g.wait_for_timeout(300);g.screenshot(path='o/cost2.png')
