from playwright.sync_api import sync_playwright as S
import datetime as D,random,csv,math,statistics as st,re,time
import openpyxl
random.seed(7)
T=['Fence','Deck, covered','ROOF REPAIR','New "tiny" house']
def rows(n,fmt=None):
    o=[]
    for i in range(n):
        a=D.date(2025,9,1)+D.timedelta(random.randrange(440));w=int(random.expovariate(1/random.choice([5,20,60])))
        b=a+D.timedelta(w);s='Issued'
        if b>D.date(2026,11,30) or random.random()<.08:b=None;s=random.choice(['In Review','Withdrawn','Application Complete','Denied'])
        if i%97==5:b=a-D.timedelta(3);s='Issued'
        o.append([f'BP-{i:05}',random.choice(T),a,b,s])
    return o
def truth(o,goal=30,wk=False):
    last=max([r[2] for r in o]+[r[3] for r in o if r[3]]);y,m=last.year,last.month-11
    if m<1:y-=1;m+=12
    fr=D.date(y,m,1)
    def wd(a,b):
        n=0;d=a
        while d<b:
            d+=D.timedelta(1);n+=d.weekday()<5
        return n
    f=(lambda a,b:wd(a,b)) if wk else (lambda a,b:(b-a).days)
    d=[f(r[2],r[3]) for r in o if r[3] and r[3]>=r[2] and r[3]>=fr]
    op=[f(r[2],last) for r in o if not r[3] and r[4] not in('Withdrawn','Denied')]
    s=sorted(d)
    return dict(n=len(d),m=st.median(d),p=s[math.ceil(.9*len(s))-1],pc=math.floor(100*sum(x<=goal for x in d)/len(d)+.5),o=len(op),l=sum(x>goal for x in op))
def wcsv(p,o,f,delim=',',pre=(),head=('Permit #','Permit Type','Applied Date','Issued Date','Permit Status')):
    with open(p,'w',newline='',encoding='utf-8-sig') as h:
        w=csv.writer(h,delimiter=delim)
        for x in pre:w.writerow(x)
        w.writerow(head)
        for r in o:w.writerow([r[0],r[1],f(r[2]),f(r[3]) if r[3] else '',r[4]])
us=lambda d:f'{d.month}/{d.day}/{d.year}';iso=lambda d:d.isoformat()+'T00:00:00.000';eu=lambda d:f'{d.day:02}/{d.month:02}/{d.year}';lng=lambda d:f'{d:%b} {d.day}, {d.year} 08:15 AM'
o1,o2,o3,o4,o5=rows(900),rows(500),rows(400),rows(350),rows(40000)
wcsv('/tmp/rc/us.csv',o1,us);wcsv('/tmp/rc/iso.csv',o2,iso,pre=[['Permit Report'],['Run by: County, State','','']]);wcsv('/tmp/rc/eu.csv',o3,eu,';');wcsv('/tmp/rc/long.tsv',o4,lng,'\t',head=('Record Number','Record Type','Date Submitted','Date Issued','Status'));wcsv('/tmp/rc/big.csv',o5,us)
wb=openpyxl.Workbook();ws=wb.active;ws.title='Notes';ws['A1']='Hello';w2=wb.create_sheet('Permits');w2.append(['City of Sample']);w2.append([]);w2.append(['Permit Number','Work Class','Application Date','Issue Date','Status'])
for r in o1:w2.append(r)
wb.save('/tmp/rc/x.xlsx')
with S() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);c=b.new_context(viewport={'width':1280,'height':900},accept_downloads=True,permissions=['clipboard-read','clipboard-write']);g=c.new_page();er=[];g.on('pageerror',lambda e:er.append(str(e)))
    for q in('**/g3c.io/**','**/fonts.g*/**'):g.route(q,lambda r:r.abort())
    U='http://localhost:8131/loc/permit-report-card.html';g.goto(U)
    def got():
        t=g.eval_on_selector_all('#rc .tl div','a=>a.map(x=>[x.firstChild.textContent,x.lastChild.textContent])');n=int(re.search(r'([\d,]+) permits',g.inner_text('#rc .hd h2+p')).group(1).replace(',',''))
        f=lambda s:float(s.replace(',','').replace('%',''));l=re.search(r'([\d,]+) past',t[3][1]);return dict(n=n,m=f(t[0][0]),p=f(t[1][0]),pc=f(t[2][0]),o=f(t[3][0]),l=int(l.group(1).replace(',','')) if l else 0)
    print('sample',got(),g.inner_text('#tkM'));print(g.inner_text('#rc')[:900])
    for f,o in(('us.csv',o1),('iso.csv',o2),('eu.csv',o3),('long.tsv',o4),('x.xlsx',o1),('big.csv',o5)):
        s=time.time();g.set_input_files('#fI','/tmp/rc/'+f);g.wait_for_function("document.getElementById('fN').textContent.indexOf('%s')===0"%f);e=time.time()-s
        a,t=got(),truth(o);print(f,'OK' if all(abs(a[k]-t[k])<1e-9 for k in t) else 'BAD',a,t if a!=t else '',round(e,2),'s',[g.eval_on_selector('#'+i,'e=>e.selectedOptions[0].textContent') for i in('cA','cI','cT','cN','cS')])
        if f in('us.csv','eu.csv'):
            g.select_option('#oW','w');g.fill('#oG','10');a,t=got(),truth(o,10,True);print('  workdays','OK' if a==t else 'BAD',a,t);g.select_option('#oW','c');g.fill('#oG','30')
    g.set_input_files('#fI','/tmp/rc/us.csv');g.wait_for_timeout(300);print(g.inner_text('#rc .nt >> nth=-1'));print(g.inner_text('#bL'))
    with g.expect_download() as d:g.click('#bL')
    L=open(d.value.path()).read().split('\r\n');print(len(L)-1,L[:3])
    with g.expect_download() as d:g.click('#bW')
    g.click('#bC');g.wait_for_timeout(100);print(g.evaluate('navigator.clipboard.readText()')[:500])
    # odd input
    g.click('#bP');g.fill('#pT','a,b\n1,2\n3,4');g.click('#bG');print('no dates:',g.inner_text('#tkM'),g.is_visible('#gR'))
    g.fill('#pT','Permit\tApplied\tIssued\nA1\t1/5/2026\t1/9/2026\nA2\t1/6/2026\t');g.click('#bG');print('tiny:',g.is_visible('#gR'),got(),g.inner_text('#tkM'))
    open('/tmp/rc/bad.xlsx','w').write('nope');g.set_input_files('#fI','/tmp/rc/bad.xlsx');g.wait_for_timeout(200);print('bad file:',g.inner_text('#tkM'));open('/tmp/rc/o.xls','w').write('x');g.set_input_files('#fI','/tmp/rc/o.xls');print(g.inner_text('#tkM'))
    print('errors',er)
    for w,h in((1280,900),(390,844)):
        g.set_viewport_size({'width':w,'height':h});g.goto(U);g.wait_for_timeout(300);g.screenshot(path=f'o/rc_{w}.png',full_page=True)
    b.close()
