from tk import *
with tab('council-memo-permit-software') as g:
    T=lambda i:g.inner_text(i)
    print('sample:',T('#tkB'),'|',T('#cmPg'));g.click('#tkSt button')
    for i,v in{'cmP':'Pine County','cmB':'Board of Supervisors','cmA':'Dana Ruiz','cmF':'IT Manager','cmDt':'2027-01-19','cmG':'May 2028','cmH':'22','cmR':'$61.50','cmS':'1.2 million','cmY':'96,000','cmI':'4','cmN':'5,400','cmT':'900','cmC1':'Town of Elm'}.items():g.fill('#'+i,v)
    print('called without lesson:',T('#cmQ li:last-child'));g.fill('#cmL1','Clean the records first');print('with:',T('#cmQ li:last-child'))
    g.select_option('#cmW',index=4);print('grant:',T('#cmQ li:nth-child(2)'))
    for n in('why','opt','met','rsk'):
        for x in g.query_selector_all(f'input[name={n}]'):x.check()
    print(T('#tkB'),T('#cmPg'),'|',T('.t').replace('\n',' '));g.click('#tkX');g.wait_for_timeout(100);print(T('#tkM'));print(g.clip()[:1900])
    for n in('why','met'):
        for x in g.query_selector_all(f'input[name={n}]')[3:]:x.uncheck()
    print(T('#cmPg'));g.fill('#cmY','300,000-350,000');g.click('#tkR');print(T('#tkM'));g.fill('#cmY','96k')
    with g.expect_download() as d:g.click('#tkR')
    d.value.save_as('/tmp/memo.rtf')
    print('60 weeks math',22*61.5*52,96000*1.04,1200000+sum(96000*1.04**k for k in range(5)))
import subprocess,re
def pg(f):
    subprocess.run(['soffice','--headless','--convert-to','pdf','--outdir','/tmp',f],capture_output=True);return re.search(r'Pages:\s+(\d+)',subprocess.run(['pdfinfo',f.replace('.rtf','.pdf')],capture_output=True,text=True).stdout).group(1)
with tab('council-memo-permit-software') as g:
    for m,o_,r,k in((2,2,0,1),(3,2,2,2),(4,3,3,2),(5,3,4,3),(7,4,5,5)):
        for n,c in(('why',m),('opt',o_),('rsk',r),('met',k)):
            for i,x in enumerate(g.query_selector_all(f'input[name={n}]')):x.set_checked(i<c)
        g.click('#tkR');
        with g.expect_download() as d:g.click('#tkGt button.o')
        d.value.save_as('/tmp/m1.rtf');print(m,r,k,g.inner_text('#cmPg')[:42],'| Word pages:',pg('/tmp/m1.rtf'),round(g.evaluate('document.querySelector("#tkO").textContent.length')))
