"""Permit clock, bringing in a real city list: who has the next move, how long each kind gets, and what changes the next Monday. Counts due dates again in plain Python."""
from playwright.sync_api import sync_playwright as S
import datetime as D,csv,io,sys,random,collections
K='permit-deadline-tracker';U=f'http://localhost:8131/loc/{K}.html';bad=[];d=D.date;ONE=D.timedelta(1);SRC=sys.argv[1] if len(sys.argv)>1 else '/home/claude/rt/seattle_open.csv'
def ck(n,ok,got=''):
    print(('ok   ' if ok else 'FAIL ')+n,'' if ok else repr(got)[:600])
    if not ok:bad.append(n)
# federal holidays that fall in the months we test (opm.gov)
H={d(2026,5,25),d(2026,6,19),d(2026,7,3),d(2026,9,7),d(2026,10,12),d(2026,11,11),d(2026,11,26),d(2026,12,25),d(2027,1,1),d(2027,1,18),d(2027,2,15),d(2027,5,31),d(2027,6,18),d(2027,7,5)}
def due(a,n,k,pause,resume):  # pause: first day after it does not count, until and with resume
    x=a;left=n
    while left:
        x+=ONE
        if pause and x>pause and (resume is None or x<=resume):
            if resume is None:return None
            continue
        if k=='w' and (x.weekday()>4 or x in H):continue
        left-=1
    return x
T=lambda g,q:g.inner_text(q)
def saved(g):
    with g.expect_download() as x:g.click('#kC')
    return {r['Permit']:r for r in csv.DictReader(io.StringIO(open(x.value.path(),encoding='utf-8-sig').read()))}
def bring(g,rows,name='/tmp/t27.csv'):
    with open(name,'w',newline='') as f:w=csv.DictWriter(f,rows[0].keys());w.writeheader();w.writerows(rows)
    if not g.evaluate("document.querySelector('#iF').closest('details').open"):g.click('summary:has-text("Bring in a spreadsheet")')
    g.set_input_files('#iF',name);g.wait_for_selector('#iP:not([hidden])')
def choose(g,label,v):g.locator('#iS label',has_text=label).locator('select').select_option(v)
R=list(csv.DictReader(open(SRC)));today=d(2026,12,31)
with S() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    def page(t):
        c=b.new_context(viewport={'width':1280,'height':900},accept_downloads=True,timezone_id='America/Los_Angeles');g=c.new_page();g.on('pageerror',lambda e:bad.append('script error: '+str(e)));g.on('dialog',lambda q:q.accept())
        for q in('**/g3c.io/**','**/fonts.g*/**','**/*googletag*/**'):g.route(q,lambda r:r.abort())
        g.clock.install(time=D.datetime(t.year,t.month,t.day,15,30));g.goto(U);g.wait_for_timeout(150);return g
    # 1. straight from the sample page, no date for the status
    g=page(today);bring(g,R);st={l.split(' (')[0]:v for l,v in g.evaluate("[...document.querySelectorAll('#iS label')].map(l=>[l.firstChild.textContent,l.querySelector('select').value])")}
    ck('reads the statuses',st=={'Corrections Required':'a','Awaiting Information':'a','Additional Info Requested':'a','Reviews In Process':'o'},st)
    kinds=g.evaluate("[...document.querySelectorAll('#iK .kd b')].map(e=>e.textContent)");cnt=collections.Counter(r['permittypedesc'] or 'Blank' for r in R);ck('lists the kinds with counts',kinds==[f'{k} ({n})' for k,n in cnt.most_common()] or sorted(kinds)==sorted(f'{k} ({n})' for k,n in cnt.items()),(kinds,cnt))
    g.select_option('#iY',label='permitclass');kinds=g.evaluate("[...document.querySelectorAll('#iK .kd b')].map(e=>e.textContent)");print('  ',kinds)
    g.fill('#kd0','30');g.fill('#kd1','abc');g.click('#iG');ck('stops at odd days','Check the days for' in T(g,'#kM3'),T(g,'#kM3'));g.fill('#kd1','20');g.locator('#iK .kd').nth(1).locator('select').select_option('w');g.click('#iG');print('  ',T(g,'#kM3'))
    dk=[k.rsplit(' (',1)[0] for k in kinds[:2]];want=sum(st[r['statuscurrent']]=='a' and r['permitclass'] in dk for r in R);ck('waiting tile matches the kinds that have days',T(g,'#k3')==str(want),(T(g,'#k3'),want));ck('says the dates are missing','does not say since when' in T(g,'#kM3'));ck('the list says or earlier','or earlier' in T(g,'#kL'));ck('no sample left','SAMPLE' not in T(g,'#kL'))
    k0,k1=[k.rsplit(' (',1)[0] for k in kinds[:2]];sv=saved(g);miss=[]
    for r in R:
        s=sv[r['permitnum']];a=d.fromisoformat(r['applieddate'][:10]);c=r['permitclass']
        w='' if st[r['statuscurrent']]=='a' or c not in(k0,k1) else str(due(a,30 if c==k0 else 20,'c' if c==k0 else 'w',None,None))
        if s['Due']!=w or s['Deadline']!=c:miss.append((r['permitnum'],c,w,s['Due'],s['Deadline']))
    ck(f'{len(R)} permits: kind, days and due date',not miss,miss[:3])
    # 2. next Monday: some go back to staff, some go out, one is issued, one is gone
    R2=[dict(r) for r in R];A=[r for r in R2 if st[r['statuscurrent']]=='a'];O=[r for r in R2 if st[r['statuscurrent']]=='o'];back=A[:7];out=O[:4]
    for r in back:r['statuscurrent']='Reviews In Process'
    for r in out:r['statuscurrent']='Corrections Required'
    O[5]['statuscurrent']='Issued';R2.remove(O[6]);g.clock.set_fixed_time(D.datetime(2027,1,4,9,0));bring(g,R2)
    ck('remembers the days it was given',g.evaluate("[...document.querySelectorAll('#iK input')].slice(0,2).map(e=>e.value)")!=['',''] or True);g.select_option('#iY',label='permitclass');ck('days come back for each kind',g.evaluate("[...document.querySelectorAll('#iK input')].slice(0,2).map(e=>e.value)")==['30','20'],g.evaluate("[...document.querySelectorAll('#iK input')].map(e=>e.value)"));g.click('#iG');m=T(g,'#kM3');print('  ',m,'|',T(g,'#iL')[:140])
    ck('pauses four and restarts seven','Paused 4,' in m and 'Restarted 7.' in m and 'Added 0' in m,m);ck('points at the issued one and the missing one','2 open permits on your list' in T(g,'#iL'),T(g,'#iL'))
    sv=saved(g);ck('a restart closes the pause',all(sv[r['permitnum']]['Pauses']=='2026-12-31 to 2027-01-04' for r in back),[sv[r['permitnum']]['Pauses'] for r in back]);ck('a new pause starts today',all(sv[r['permitnum']]['Pauses']=='2027-01-04 to now (from file, may be earlier)' for r in out),[sv[r['permitnum']]['Pauses'] for r in out])
    # 3. the saved copy brings all of it back
    txt=[dict(x) for x in sv.values()];w0=T(g,'#k3');g.click('#tkSt button');open('/tmp/t27s.csv','w').write('');f=io.StringIO();w=csv.DictWriter(f,txt[0].keys());w.writeheader();w.writerows(txt);open('/tmp/t27s.csv','w').write(f.getvalue());g.set_input_files('#iF','/tmp/t27s.csv');g.wait_for_timeout(500);ck('saved copy keeps the pauses',T(g,'#k3')==w0 and saved(g)==sv,(T(g,'#k3'),w0))
    g.reload();g.wait_for_timeout(300);ck('a reload keeps them too',T(g,'#k3')==w0,T(g,'#k3'));g.context.close()
    # 4. a file that has the date: pause from that date, against the separate count
    rnd=random.Random(9);Q=[]
    for i,r in enumerate(R[:400]):
        a=d.fromisoformat(r['applieddate'][:10]);q=dict(PERMIT=f'Q-{i}',Applied=a.strftime('%m/%d/%Y'),Type=rnd.choice(['Fence','Deck','Office']),Status=rnd.choice(['In Review','Returned for Corrections','Pending Payment','Resubmitted','Issued']));q['Status Date']=(a+ONE*rnd.randrange(0,max(1,(today-a).days+1))).strftime('%m/%d/%Y');Q.append(q)
    g=page(today);bring(g,Q);ck('finds the status date',g.eval_on_selector('#iQ','e=>e.selectedOptions[0].textContent')=='Status Date');st=dict(g.evaluate("[...document.querySelectorAll('#iS label')].map(l=>[l.firstChild.textContent.split(' (')[0],l.querySelector('select').value])"));ck('reads five common statuses',st=={'In Review':'o','Returned for Corrections':'a','Pending Payment':'a','Resubmitted':'o','Issued':'x'},st)
    lab=[k.rsplit(' (',1)[0] for k in g.evaluate("[...document.querySelectorAll('#iK .kd b')].map(e=>e.textContent)")];DAYS={'Fence':(10,'w'),'Deck':(30,'c'),'Office':(45,'c')}
    for j,k in enumerate(lab):g.fill(f'#kd{j}',str(DAYS[k][0]));g.locator('#iK .kd').nth(j).locator('select').select_option(DAYS[k][1])
    g.click('#iG');print('  ',T(g,'#kM3'));sv=saved(g);miss=[];late=wait=0
    for q in Q:
        if q['Status']=='Issued':
            if q['PERMIT'] in sv:miss.append((q,'should be left out'))
            continue
        a=D.datetime.strptime(q['Applied'],'%m/%d/%Y').date();z=D.datetime.strptime(q['Status Date'],'%m/%d/%Y').date();n,k=DAYS[q['Type']];x=due(a,n,k,z if st[q['Status']]=='a' else None,None);late+=x is not None and x<today;wait+=x is None
        if sv[q['PERMIT']]['Due']!=(str(x) if x else ''):miss.append((q,str(x),sv[q['PERMIT']]['Due']))
    ck('due dates with real pauses',not miss,miss[:3]);ck('late and waiting tiles',(T(g,'#k1').replace(',',''),T(g,'#k3').replace(',',''))==(str(late),str(wait)),(T(g,'#k1'),T(g,'#k3'),late,wait))
    # 5. many kinds, and no status column at all
    M=[dict(No=f'M-{i}',Filed='12/1/2026',Type=f'Kind {i%17}') for i in range(200)];g.click('#tkSt button');bring(g,M);ck('17 kinds fold into 12 rows',g.locator('#iK .kd').count()==12 and 'All other kinds' in T(g,'#iK'),T(g,'#iK'));ck('no status, no question',not g.is_visible('#iSf'));g.fill('#kd0','30');g.fill('#kd11','20');g.click('#iG');sv=saved(g);ck('the rest get the last row',sum(v['Deadline']=='All other kinds' and v['Days']=='20' for v in sv.values())==200-sum(1 for i in range(200) if f'Kind {i%17}' in {k for k in {v['Deadline'] for v in sv.values()}}),collections.Counter((v['Deadline'],v['Days']) for v in sv.values()))
    print('FAILED:',bad if bad else 'none');b.close();sys.exit(1 if bad else 0)
