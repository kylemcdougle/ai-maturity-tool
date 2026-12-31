import sys,re,json,datetime as dt
from playwright.sync_api import sync_playwright
B='http://localhost:8131/loc/third-party-plan-review.html';ok=bad=0
def T(n,c,x=''):
    global ok,bad
    if c:ok+=1
    else:bad+=1;print('FAIL',n,x)
def hol(y):
    f=lambda m,d:dt.date(y,m,d)
    nth=lambda m,w,n:[f(m,1)+dt.timedelta(i) for i in range(31) if (f(m,1)+dt.timedelta(i)).month==m and (f(m,1)+dt.timedelta(i)).weekday()==w][n]
    S={nth(1,0,2),nth(2,0,2),nth(5,0,-1),nth(9,0,0),nth(10,0,1),nth(11,3,3)}
    for yy in(y,y+1):
        for m,d in((1,1),(6,19),(7,4),(11,11),(12,25)):
            x=dt.date(yy,m,d);S.add(x-dt.timedelta(1) if x.weekday()==5 else x+dt.timedelta(1) if x.weekday()==6 else x)
    return S
H=set().union(*[hol(y) for y in range(2026,2032)])
def due(d,n,u):
    if u=='c':return d+dt.timedelta(n)
    while n:
        d+=dt.timedelta(1)
        if d.weekday()<5 and d not in H:n-=1
    return d
import sys;sys.path.insert(0,'/home/claude/pages')
import importlib.util
sp=importlib.util.spec_from_file_location('od','/home/claude/pages/outside_data.py');od=importlib.util.module_from_spec(sp);sp.loader.exec_module(od)
with sync_playwright() as p:
    b=p.chromium.launch();c=b.new_context(viewport={'width':1280,'height':1000},timezone_id='America/Los_Angeles',accept_downloads=True);c.grant_permissions(['clipboard-read','clipboard-write'],origin='http://localhost:8131');g=c.new_page();er=[]
    g.on('pageerror',lambda e:er.append(str(e)));g.goto(B,wait_until='load');g.wait_for_timeout(500)
    # due dates against a separate count
    n=0
    for s,v in od.ST.items():
        g.select_option('#tkS',s)
        for ds in('2026-12-24','2027-01-04','2027-05-27','2027-07-01','2027-11-08','2028-02-10','2029-12-28','2030-06-14'):
            g.fill('#tkD',ds);L=g.eval_on_selector_all('#tkDu li','e=>e.map(x=>x.textContent)');D=dt.date.fromisoformat(ds)
            for i,(w,k,u) in enumerate(v['d']):
                e=due(D,k,u);want=e.strftime('%A, %B ')+str(e.day);n+=1;T('due '+s+ds,L[i].endswith('act by '+want+'.'),(L[i],want))
    print('due dates',n)
    # letter dates
    g.select_option('#tkS','GA');g.fill('#tkD','2027-01-04');g.select_option('#tkWp','l');T('GA letter','February 3, 2027' in g.inner_text('#tkO'))
    # copy asks about the sample first, then copies
    g.click('#tkX');T('gate',g.locator('#tkGt').count()==1);print(g.inner_text('#tkGt')[:260].replace('\n',' | '));g.click('#tkGt button.o');g.wait_for_timeout(200);T('copied','ABOUT YOUR PERMIT' in g.evaluate('navigator.clipboard.readText()'))
    # start with my own keeps the state, clears the names
    g.click('#tkSt button');T('cleared',g.input_value('#tkO1')=='' and g.input_value('#tkS')=='GA' and g.input_value('#tkD')=='2027-01-04');T('blanks','[your office]' in g.inner_text('#tkO'))
    g.fill('#tkO1','Pinecrest Building Office');g.fill('#tkW','Ana Ruiz, Building Official');g.fill('#tkC','ana@example.gov');g.fill('#tkAp','the Town Board')
    # every state, every paper: no stray marks, right words
    for s in list(od.ST)+['XX']:
        g.select_option('#tkS',s)
        for v in g.eval_on_selector_all('#tkWp option','e=>e.map(x=>x.value)'):
            g.select_option('#tkWp',v);o=g.eval_on_selector('#tkO','e=>e.textContent')
            T('clean '+s+v,not re.search(r'undefined|NaN|\[object|<|&|null|\.\.|  \.',o.replace('[  ]','')),o[:200])
            T('office '+s+v,'Pinecrest' in o and 'Sample' not in o)
            if v=='n':T('notice voice '+s,not re.search(r'\b[Tt]hey\b(?! designed| must)|the applicant',o.replace('Not the applicant','')),re.findall(r'.*\b[Tt]hey\b.*|.*the applicant.*',o))
            if v=='p':T('policy voice '+s,not re.search(r'\b[Yy]ou\b|\b[Yy]our\b',re.sub(r'Have your attorney.*|\[Say who.*','',o)),re.findall(r'.*\b[Yy]ou.*',o))
    # own program
    g.select_option('#tkS','XX');g.wait_for_timeout(100);T('own shown',g.is_visible('#tkOwn') and not g.is_visible('#tkF'))
    g.fill('#tkOd','5');g.fill('#tkOc','40');g.fill('#tkOi','');g.select_option('#tkOt','l');g.select_option('#tkOk','p');g.select_option('#tkWp','p');o=g.inner_text('#tkO');None
    g.select_option('#tkWp','n');o=g.inner_text('#tkO');T('own notice','5 workdays' in o and '40%' in o and 'Insurance' not in o,o[:600])
    g.fill('#tkOd','soon');T('bad number',g.get_attribute('#tkOd','aria-invalid')=='true');g.fill('#tkOd','5')
    # Word files
    with g.expect_download() as d:g.click('#tkR')
    x=open(d.value.path()).read();T('word one',x.startswith('{\\rtf1') and 'Pinecrest' in x,x[:80]);print(d.value.suggested_filename)
    g.select_option('#tkS','CA')
    g.click('#tkAll');T('asks about blanks',g.locator('#tkGt').count()==1)
    with g.expect_download() as d:g.click('#tkGt button.o')
    x=open(d.value.path()).read() if d else '';T('word all',x.count('Pinecrest')>=6,x.count('Pinecrest'));print(d.value.suggested_filename,len(x))
    g.reload();g.wait_for_timeout(500);T('kept',g.input_value('#tkO1')=='Pinecrest Building Office' and g.input_value('#tkS')=='CA')
    g.click('#tkGo');g.wait_for_timeout(300);T('card opens',g.evaluate("document.querySelector('#s-CA').open"))
    print('errors',er);b.close()
print('ok',ok,'bad',bad)
