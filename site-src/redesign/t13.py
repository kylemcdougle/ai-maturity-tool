from playwright.sync_api import sync_playwright as S
import datetime as D
def hol(y):
    def nth(m,w,n):
        d=D.date(y,m,1);return d+D.timedelta((w-d.weekday())%7+7*(n-1))
    l=D.date(y,5,31);L=[D.date(y,1,1),D.date(y+1,1,1),nth(1,0,3),nth(2,0,3),l-D.timedelta(l.weekday()),D.date(y,6,19),D.date(y,7,4),nth(9,0,1),nth(10,0,2),D.date(y,11,11),nth(11,3,4),D.date(y,12,25)]
    return {d-D.timedelta(1) if d.weekday()==5 else d+D.timedelta(1) if d.weekday()==6 else d for d in L}
def due(s,n,w):
    d=s
    if w=='c':return d+D.timedelta(n)
    while n:
        d+=D.timedelta(1)
        if (w=='h' or d.weekday()<5) and d not in hol(d.year):n-=1
    return d
with S() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    c=b.new_context(viewport={'width':1280,'height':900},accept_downloads=True,permissions=['clipboard-read','clipboard-write'],timezone_id='America/Los_Angeles');g=c.new_page();er=[];g.on('pageerror',lambda e:er.append(str(e)))
    for q in('**/g3c.io/**','**/fonts.g*/**'):g.route(q,lambda r:r.abort())
    U='http://localhost:8131/loc/permit-shot-clock-laws.html';tx=lambda i:g.inner_text(i)
    g.goto(U);print(tx('#tkN'),'|',tx('#d2'),'|',tx('#tkD'),'|',tx('#tkE'))
    bad=0;t=0
    for s in g.eval_on_selector_all('tr[data-s]','a=>a.map(x=>[x.dataset.s,x.dataset.r])'):
        import json
        g.click(f'button.st[data-s={s[0]}]')
        for i,(l,n,w) in enumerate(json.loads(s[1])):
            g.select_option('#tkL',str(i))
            for st in('2026-12-20','2027-05-10','2027-06-10','2027-10-25','2027-11-01','2028-02-28'):
                g.fill('#tkF',st);e=due(D.date.fromisoformat(st),n,w);e=f'{e:%A, %B} {e.day}, {e.year}';t+=1
                if tx('#tkD')!=e:bad+=1;print('BAD',s[0],l,st,tx('#tkD'),e)
    print('due dates checked',t,'bad',bad)
    g.click('button.st[data-s=UT]');g.fill('#tkF','2026-12-18');g.fill('#tkP','3');print(tx('#tkD'),'|',tx('#tkE'));g.click('#tkX');g.wait_for_timeout(100);print(g.evaluate('navigator.clipboard.readText()'))
    with g.expect_download() as d:g.click('#tkI')
    print(open(d.value.path()).read())
    g.click('button.st[data-s=KS]');g.fill('#tkP','0');g.fill('#tkF','2027-05-10');print('KS',tx('#tkD'),'|',tx('#tkE'));g.click('#tkX');g.wait_for_timeout(100);print(g.evaluate('navigator.clipboard.readText()'));g.fill('#tkF','2027-03-01');print('KS none',tx('#tkD'),'|',tx('#tkE'))
    for k in('HI','ID','IN','KS','MA','VT'):
        g.click(f'#tkMap path[data-s={k}]',force=True);print(k,'|',tx('#tkN'),'|',g.get_attribute('#d5 a','href')[:70])
    g.click('button.st[data-s=AZ]');print('AZ',g.eval_on_selector('#tkL','e=>e.selectedOptions[0].textContent'),g.input_value('#tkA'))
    g.fill('#tkF','');print(tx('#tkD'));g.fill('#tkF','2027-01-04');g.fill('#tkA','');print(tx('#tkD'))
    g.goto(U);g.click('#tkMap path[data-s=TX]');print('map click',tx('#tkN'));print('errors',er)
    for w,h in((1280,900),(390,844)):
        g.set_viewport_size({'width':w,'height':h});g.goto(U);g.wait_for_timeout(300);g.screenshot(path=f'o/dl_{w}.png',full_page=True)
    b.close()
