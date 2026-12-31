"""Permit clock: due dates against a separate day-by-day count, with the federal holidays typed in from opm.gov."""
from playwright.sync_api import sync_playwright as S
import datetime as D,random,csv,io,re,sys,json
K='permit-deadline-tracker';U=f'http://localhost:8131/loc/{K}.html';bad=[];d=D.date
def ck(n,ok,got=''):
    print(('ok   ' if ok else 'FAIL ')+n,'' if ok else repr(got)[:500])
    if not ok:bad.append(n)
# opm.gov/policy-data-oversight/pay-leave/federal-holidays, read December 28, 2026
H={x:n for n,l in {"New Year's Day":[d(2026,1,1),d(2027,1,1),d(2027,12,31)],'Martin Luther King Jr. Day':[d(2026,1,19),d(2027,1,18),d(2028,1,17)],"Presidents' Day":[d(2026,2,16),d(2027,2,15),d(2028,2,21)],'Memorial Day':[d(2026,5,25),d(2027,5,31),d(2028,5,29)],'Juneteenth':[d(2026,6,19),d(2027,6,18),d(2028,6,19)],'Independence Day':[d(2026,7,3),d(2027,7,5),d(2028,7,4)],'Labor Day':[d(2026,9,7),d(2027,9,6),d(2028,9,4)],'Columbus Day':[d(2026,10,12),d(2027,10,11),d(2028,10,9)],'Veterans Day':[d(2026,11,11),d(2027,11,11),d(2028,11,10)],'Thanksgiving':[d(2026,11,26),d(2027,11,25),d(2028,11,23)],'Christmas':[d(2026,12,25),d(2027,12,24),d(2028,12,25)]}.items() for x in l}
ONE=D.timedelta(1)
class C:  # the separate count
    def __init__(s,today,skip=(),closed=(),roll=False):s.t=today;s.h={x for x,n in H.items() if n not in skip}|set(closed);s.roll=roll
    def off(s,x):return x.weekday()>4 or x in s.h
    def due(s,a,n,k,pz,dec):
        x=a;left=n;pz=[(p,q if q else dec) for p,q in pz]
        for _ in range(6000):
            x+=ONE
            pause=any(p<x and (q is None or x<=q) for p,q in pz)
            if pause:
                if any(p<x and q is None for p,q in pz):return None,left
                continue
            if k=='w' and s.off(x):continue
            left-=1
            if left==0:break
        while s.roll and s.off(x):x+=ONE
        return x,0
    def status(s,a,n,k,pz,dec):
        x,left=s.due(a,n,k,pz,dec)
        if x is None:return 'Waiting on the applicant',None
        if dec:return ('Decided on time' if dec<=x else 'Decided late'),x
        if x<s.t:return 'Late',x
        e=s.t+ONE*(7-(s.t.weekday()+1)%7)
        return ('Due this week' if x<=e else 'Due next week' if x<=e+7*ONE else 'Later'),x
def make(r,today,n):
    o=[]
    for i in range(n):
        a=today-ONE*r.randrange(0,160);k=r.choice('cw');m=r.choice([5,10,14,20,30,45,60]);pz=[];x=a
        for _ in range(r.choice([0,0,1,1,2,3])):
            p=x+ONE*r.randrange(0,25)
            if p>today:break
            q=p+ONE*r.randrange(0,30)
            if q>today:pz.append((p,None));break
            pz.append((p,q));x=q
        dec=None
        if r.random()<.25:
            dec=a+ONE*r.randrange(0,90)
            if dec>today or any((q or p)>dec for p,q in pz):dec=None
        o.append((f'T-{i:03}',a,m,k,pz,dec))
    return o
HEAD=['Permit','What','Clock started','Deadline','Days','Days that count','Who has it','Pauses','Decided','Note','Due']
def tocsv(o):
    f=io.StringIO();w=csv.writer(f);w.writerow(HEAD)
    for n,a,m,k,pz,dec in o:w.writerow([n,'Thing',a,f'{m}{k}',m,'Workdays only' if k=='w' else 'Every day','Sam','; '.join(f'{p} to {q or ""}' for p,q in pz),dec or '','',''])
    return f.getvalue()
with S() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    def page(today,w=1280,h=900):
        c=b.new_context(viewport={'width':w,'height':h},accept_downloads=True,permissions=['clipboard-read','clipboard-write'],timezone_id='America/Los_Angeles');g=c.new_page();g.er=[];g.on('pageerror',lambda e:bad.append('script error: '+str(e)));g.on('dialog',lambda x:x.accept())
        for q in('**/g3c.io/**','**/fonts.g*/**','**/*googletag*/**'):g.route(q,lambda r:r.abort())
        g.clock.install(time=D.datetime(today.year,today.month,today.day,15,30));g.goto(U);g.wait_for_timeout(150);return g
    T=lambda g,i:g.inner_text(i)
    def groups(g):
        g.evaluate("document.querySelectorAll('#kL details').forEach(d=>d.open=true)")
        while g.locator('#kL .mo button').count():g.locator('#kL .mo button').first.click()
        g.evaluate("document.querySelectorAll('#kL details').forEach(d=>d.open=true)")
        return dict(g.evaluate("[...document.querySelectorAll('#kL ul')].flatMap(u=>{const h=(u.previousElementSibling||u.parentNode.querySelector('h3')).textContent.replace(/ \\([\\d,]+\\)$/,'');return [...u.children].filter(l=>l.dataset.i).map(l=>[l.querySelector('.wh b').textContent,h==='Decided'?l.querySelector('.dl b').textContent:h])})"))
    def saved(g):
        with g.expect_download() as x:g.click('#kC')
        return {r['Permit']:r for r in csv.DictReader(io.StringIO(open(x.value.path(),encoding='utf-8-sig').read()))}
    def bring(g,text):
        if not g.locator('#iV').is_visible():g.click('text=Bring in a spreadsheet >> nth=0')
        g.fill('#iV',text);g.click('#iB');g.wait_for_timeout(60)
    r=random.Random(2027);tot=0
    for today,kw in((d(2026,12,28),{}),(d(2027,1,3),{}),(d(2027,7,6),{}),(d(2027,12,31),{}),(d(2026,11,28),dict(skip=('Columbus Day','Veterans Day'))),(d(2027,3,13),dict(closed=(d(2027,3,1),d(2026,12,24)))),(d(2027,10,13),dict(roll=True))):
        g=page(today);o=make(r,today,150);c=C(today,**kw);bring(g,tocsv(o));g.click('text=Your deadlines and days off >> nth=0')
        for s_ in kw.get('skip',()):g.uncheck(f'input[name=kh][value="{s_}"]')
        if 'closed' in kw:g.fill('#kCl','March 1, 2027\n12/24/2026')
        if 'roll' in kw:g.select_option('#kRo','next')
        gr=groups(g);sv=saved(g);wrong=[]
        for n,a,m,k,pz,dec in o:
            st,x=c.status(a,m,k,pz,dec);due=str(x) if x else ''
            if gr.get(n)!=st or sv[n]['Due']!=due:wrong.append((n,str(a),m,k,[(str(u),str(v)) for u,v in pz],str(dec),'want',st,due,'got',gr.get(n),sv[n]['Due']))
        tot+=len(o);ck(f'{today} {kw or ""}: 150 permits, '+', '.join(f'{sum(v==z for v in gr.values())} {z.lower()}' for z in sorted(set(gr.values()))),not wrong,wrong[:3]);g.context.close()
    print(tot,'permits compared')
    # everyday use
    t=d(2026,12,28);g=page(t);ck('starts with a sample','made-up sample' in T(g,'#tkSt') and g.locator('#kL li').count()==6);g.click('#tkZ');ck('print warns about the sample','made-up sample' in T(g,'#tkGt'),T(g,'#tkM'));g.click('#tkGt button >> nth=0')
    g.click('#tkSt button');ck('own list starts empty',T(g,'#tkB')=='Add your first permit.' and g.input_value('#rd0')=='',T(g,'#tkB'));g.fill('#kN','B-1');g.click('#kA');ck('asks for the days first','type the days' in T(g,'#kM3').lower() and 'needs a date' in T(g,'#kWh'),(T(g,'#kM3'),T(g,'#kWh')))
    g.fill('#rd0','30 days');ck('days typed as "30 days" work','Due Wed, Jan 27, 2027' in T(g,'#kL'),T(g,'#kL'));g.fill('#rd0','abc');ck('odd days get a red note',g.locator('#kRl .er').count()==1);g.fill('#rd0','30');g.fill('#kN','b-1');g.press('#kN','Enter');ck('same number twice is caught','already on the list' in T(g,'#kM3'),T(g,'#kM3'))
    g.fill('#kN','B-2');g.fill('#kW','9 Elm <b>shed</b>');g.fill('#kS','2026-11-20');g.fill('#kH','Pat');g.press('#kH','Enter');ck('late one shows','Was due Sun, Dec 20' in T(g,'#kL') and 'Late by 8 days' in T(g,'#kL') and g.locator('#kL .wh b b').count()==0,T(g,'#kL'))
    ck('a late permit has no pause button',g.locator('[aria-label="Pause B-2"]').count()==0);g.click('[aria-label="Pause B-1"]');ck('pause',"Waiting on the applicant (1)" in T(g,'#kL') and '30 days left when it restarts' in T(g,'#kL'),T(g,'#kL'));g.click('[aria-label="Restart B-1"]');ck('restart the same day leaves no trace','Paused' not in T(g,'#kL'),T(g,'#kL'))
    g.click('[aria-label="Edit B-1"]');g.fill('#eS','2026-12-01');g.click('text=Add a pause');g.fill('#eP0','2026-12-10');g.fill('#eQ0','2026-12-05');g.click('.ed >> text=Done');ck('backward pause is stopped','ends before it starts' in T(g,'#tkM'),T(g,'#tkM'));g.fill('#eQ0','2026-12-20');g.click('.ed >> text=Done');ck('ten paused days move the date ten days','Due Sun, Jan 10, 2027' in T(g,'#kL') and 'Paused 10 days so far' in T(g,'#kL'),T(g,'#kL'))
    g.click('[aria-label="Decided B-1"]');ck('decided',"Decided on time" in T(g,'#kL') and T(g,'#k4')=='100%',T(g,'#kL'));g.reload();g.wait_for_timeout(150);ck('reload keeps it',"Decided on time" in T(g,'#kL') and g.input_value('#rd0')=='30');g.click('[aria-label="Undo B-1"]');ck('undo',"Decided" not in g.evaluate("[...document.querySelectorAll('#kL h3')].map(x=>x.textContent).join()"))
    # Monday: a city export, twice
    head='Permit Report,,,,,\nRun by: Someone,12/28/2026,,,,\nPermit #,Applied Date,Issued Date,Permit Type,Address,Assigned To,Status\n'
    w1=head+'B-1,12/1/2026,,Fence,"1 Oak, Rear",Ann,In Review\nB-3,12/7/2026,,Deck,2 Oak,Ann,In Review\nB-4,10/1/2026,10/9/2026,Deck,3 Oak,Bo,Issued\nB-5,12/9/2026,,Roof,4 Oak,Bo,Withdrawn\nB-6,,,Roof,5 Oak,Bo,In Review\nB-7,12/14/2026,,Sign,=cmd,Bo,Approval pending\n'
    bring(g,w1);print('   columns:',[g.eval_on_selector('#'+i,'e=>e.selectedOptions[0].textContent') for i in('iA','iN','iW','iH','iX','iT')]);g.click('#iG');print('  ',T(g,'#kM3'),'|',T(g,'#iL'))
    ck('import adds two, keeps one, leaves out two, skips one',all(x in T(g,'#kM3') for x in('Added 2 open','1 permit you already','Left out 2','Skipped 1 row')) and 'B-2' in T(g,'#iL'),T(g,'#kM3'));sv=saved(g);ck('import kept the pause on B-1',sv['B-1']['Pauses']=='2026-12-10 to 2026-12-20',sv['B-1']);ck('a cell that starts with = is made safe',sv['B-7']['What']=="'=cmd",sv['B-7'])
    bring(g,head+'B-1,12/1/2026,12/28/2026,Fence,1 Oak,Ann,Issued\nB-3,12/7/2026,,Deck,2 Oak,Cy,In Review\nB-7,12/14/2026,,Sign,x,Bo,Withdrawn\n');g.click('#iG');print('  ',T(g,'#kM3'),'|',T(g,'#iL'));ck('second week: decision, new name, closed and missing',"now has a decision" in T(g,'#kM3') and '2 open permits on your list are closed or missing' in T(g,'#iL') and 'Cy has it' in T(g,'#kL'),(T(g,'#kM3'),T(g,'#iL')));g.click('#iL button');ck('removes them','B-7' not in T(g,'#kL') and 'B-2' not in T(g,'#kL') and 'B-1' in T(g,'#kL'))
    # round trip
    a=saved(g);txt=io.StringIO();ww=csv.DictWriter(txt,HEAD);ww.writeheader();[ww.writerow(x) for x in a.values()];g.click('#tkSt button');ck('clear everything',g.locator('#kL li').count()==0);bring(g,txt.getvalue());ck('saved list comes back the same',saved(g)==a,(saved(g),a))
    # no heading row, tab separated, straight from Excel
    g.click('#tkSt button');bring(g,'P-1\t1 Main\t12/20/2026\nP-2\t2 Main\t12/21/2026\n');g.click('#iG');ck('asks for the days before it adds','how many days' in T(g,'#kM3') and g.locator('#kL li').count()==0,T(g,'#kM3'));g.fill('#kd0','30');g.click('#iG');ck('rows with no headings','P-1' in T(g,'#kL') and '1 Main' in T(g,'#kL') and 'Added 2' in T(g,'#kM3'),(T(g,'#kM3'),T(g,'#kL')))
    g.click('#tkSt button');g.evaluate("navigator.clipboard.writeText('No\\tFiled\\tAddress\\nP-1\\t12/20/2026\\t1 Main\\nP-2\\t12/21/2026\\t2 Main')");g.click('#iV');g.keyboard.press('Control+v');g.wait_for_timeout(100);ck('a real paste is read at once',g.is_visible('#iP') and g.input_value('#iV')=='',T(g,'#kM3'));g.click('#iG');g.click('#iG');ck('a second tap adds them without dates','Added 2' in T(g,'#kM3') and T(g,'#tkB')=='We cannot count yet.',(T(g,'#kM3'),T(g,'#tkB')))
    g.fill('#rd0','10');g.fill('#rn0','Fence');g.select_option('#rk0','w');g.click('#tkX');g.wait_for_timeout(80);print(g.evaluate('navigator.clipboard.readText()'))
    with g.expect_download() as x:g.click('#kI')
    ics=open(x.value.path(),newline='').read();ck('calendar file',ics.count('BEGIN:VEVENT')==2 and '\r\n' in ics and 'DTSTART;VALUE=DATE:20270106' in ics,ics[:400])
    g.click('#tkZ');g.wait_for_timeout(100);g.clock.run_for(400);fr=[f for f in g.frames if f.parent_frame];h=fr[-1].content() if fr else '';open('o/clock_print.html','w').write(h);ck('print copy',h.count('<table')>=1 and 'P-1' in h)
    # the report card's own test files
    for f in('us.csv','x.xlsx','eu.csv','long.tsv'):
        import os
        if not os.path.exists('/tmp/rc/'+f):continue
        g.click('#tkSt button');g.set_input_files('#iF','/tmp/rc/'+f);g.wait_for_selector('#iP:not([hidden])');g.click('#iG');g.click('#iG') if 'tap the button again' in T(g,'#kM3') else 0;print('  ',f,T(g,'#kM3'))
    import time,os;os.makedirs('/tmp/rc',exist_ok=True);g.click('#tkSt button');open('/tmp/rc/huge.csv','w').write('\n'.join(['Permit #,Applied Date,Address']+[f'Q-{i},12/{1+i%28}/2026,{i} Main' for i in range(3200)]));s=time.time();g.set_input_files('#iF','/tmp/rc/huge.csv');g.wait_for_selector('#iP:not([hidden])');g.fill('#kd0','30');g.click('#iG');s=time.time()-s;ck(f'3,200 rows in {s:.1f} seconds, and it says what did not fit','did not fit' in T(g,'#kM3') and s<12,T(g,'#kM3'));s=time.time();g.locator('#kL li button').first.click();s=time.time()-s;ck(f'one tap on a list of 3,000 takes {s:.1f} seconds',s<3)
    print('FAILED:',bad if bad else 'none');b.close();sys.exit(1 if bad else 0)
