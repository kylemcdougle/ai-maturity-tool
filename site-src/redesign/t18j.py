from tk import *
import subprocess,re
with tab('permit-software-rfp-builder') as g:
    T=lambda i:g.inner_text(i)
    print(T('#tkB'),T('.t').replace('\n',' '),'|',T('#bLong'),'|',T('#bTot'));print(T('#bMs').replace('\n',' / '));print(T('#tkO'))
    g.click('#tkSt button');print('cleared:',T('#tkB'),g.input_value('#tU'))
    V={'bP':'Elm Falls','bC':'Kay Lin, kay@elmfalls.example','bS':'A 2009 system we host','bT':'Maps and finance','bB':'$180,000','bG':'May 2028','fSt':'5','fIn':'2','fVi':'8','fPe':'640','fVs':'900','fTy':'18','fFe':'2','fRc':'22,000','fGb':'60 GB','fRp':'6','dQ':'2027-02-05','dA':'2027-02-12','dP':'2027-03-05','dD':'2027-03-23','dW':'2027-05-04'}
    for i,v in V.items():g.fill('#'+i,v)
    g.locator('#tk label.k').nth(1).click();g.fill('#wD','40');print(T('#tkB'),'|',T('#bTot'));g.fill('#wD','30')
    g.locator('input[name=t_plans][value=m]').check();g.locator('input[name=t_gis][value=s]').check()
    with g.expect_download() as d:g.click('#tkR')
    d.value.save_as('/tmp/rfp.rtf')
    with g.expect_download() as d:g.click('#tkA')
    d.value.save_as('/tmp/ans.csv')
    import csv;R=list(csv.reader(open('/tmp/ans.csv',encoding='utf-8-sig')));print(len(R)-1,R[0][:4],R[1][:4],R[-1][:4]);print('must',T('#b1'),'nice',T('#b2'),'pages',T('#b3'))
    g.go();print('reload',g.input_value('#fPe'),g.is_checked('input[name=t_gis][value=s]'))
    g.evaluate("document.querySelector('#tk').scrollIntoView()");g.wait_for_timeout(300);g.screenshot(path='o/bid.png')
