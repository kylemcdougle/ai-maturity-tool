"""Demo scorecard (page 86): math against a separate count, team codes, odd input, saving, copies, layout."""
from tk import *
import random,re,json,sys
K='score-permitting-software-demo';PTS=[5,3,1,0];bad=[]
def ck(name,ok,got=''):
    print(('ok   ' if ok else 'FAIL ')+name,'' if ok else repr(got)[:400]);
    if not ok:bad.append(name)
def keys(g):return g.evaluate("[...document.querySelectorAll('#dR .q1[data-k]')].map(d=>d.dataset.k)")
def weights(g):return g.evaluate("Object.fromEntries([...document.querySelectorAll('#dPk select')].map(s=>[s.id.slice(2),+s.value]))")
def pick(g,i):g.locator('#dTb button').nth(i).click()
def score(g,vals,must='Yes'):
    for k,v in vals.items():g.locator(f'input[name="d_{k}"][value="{v}"]').check()
    if must:
        for j in range(5):g.locator(f'input[name="m_{j}"][value="{must}"]').check()
def want(vals,w):return sum(w[k]*v for k,v in vals.items())/sum(w[k]*5 for k in vals)*100
def shown(g):return {b.split('\n')[0]:b.split('\n')[1] for b in g.evaluate("[...document.querySelectorAll('#dB .cr')].map(c=>c.children[0].textContent+'\\n'+c.children[1].textContent)")}
T=lambda g,i:g.inner_text(i)
rnd=random.Random(412)
with tab(K) as g:
    ck('empty start',T(g,'#tkB')=='Tap your first score.',T(g,'#tkB'));g.click('#tkX');ck('nothing to copy yet',T(g,'#tkM')=='Fill in a few boxes first.',T(g,'#tkM'))
    ks=keys(g);w=weights(g);ck('ten permit tasks',len(ks)==10,ks);print('   ',T(g,'#dNt'))
    g.fill('#dN0','Alder');g.fill('#dN1','Birch');ck('tabs use names',T(g,'#dTb').split()==['Alder','Birch'],T(g,'#dTb'))
    for r_ in range(12):
        A={k:rnd.choice(PTS) for k in ks};B={k:rnd.choice(PTS) for k in ks};pick(g,0);score(g,A);pick(g,1);score(g,B);a,b=want(A,w),want(B,w);s=shown(g)
        ok=s=={'Alder':str(int(a+.5)),'Birch':str(int(b+.5))};hd=T(g,'#tkB');hi,lo=max(a,b),min(a,b)
        exp='Too close to call.' if hi-lo<5 else f"{'Alder' if a>b else 'Birch'} leads with {int(hi+.5)} out of 100."
        fa,fb=want(A,{k:1 for k in ks}),want(B,{k:1 for k in ks});flip=hi-lo>=5 and abs(fa-fb)>1e-9 and (fa>fb)!=(a>b)
        ck(f'round {r_+1}: {a:.1f} {b:.1f}',ok and hd==exp and (('would lead' in T(g,'#dWh'))==flip),(s,hd,T(g,'#dWh'),a,b,fa,fb))
    # a missing must-have beats a high score
    score(g,{k:5 for k in ks},'Yes');g.locator('input[name="m_2"][value="No"]').check();ck('one No takes the top seller out',T(g,'#tkB').startswith('Alder is the only one'),T(g,'#tkB'))
    pick(g,0);g.locator('input[name="m_0"][value="No"]').check();ck('both miss',T(g,'#tkB')=='Every seller misses a must-have.',T(g,'#tkB'))
    g.locator('input[name="m_0"][value="Not sure"]').check();ck('not settled is said','Not settled yet: 1 must-have for Alder' in T(g,'#dWh'),T(g,'#dWh'))
    g.fill('#dN2','Cedar');ck('third seller waits',T(g,'#tkB')=='Still to see: Cedar.',T(g,'#tkB'));pick(g,2);score(g,{ks[0]:3},None);ck('counts what is left',T(g,'#tkB')=='9 scores to go.',T(g,'#tkB'))
    g.locator('#dn_apply').fill('It froze twice <b>& "quit"</b>');g.go();g.wait_for_timeout(200);pick(g,2);ck('reload keeps notes',g.input_value('#dn_apply')=='It froze twice <b>& "quit"</b>');ck('reload keeps tabs',T(g,'#dTb').split()==['Alder','Birch','Cedar'])
    g.click('#tkX');g.wait_for_timeout(80);c=g.clip();ck('note in the copy','It froze twice <b>& "quit"</b>' in c and 'CEDAR' in c,c[:300]);print(c[:900])
    g.click('.dt summary');g.select_option('#w_status','0');ck('skipping a task drops it','status' not in keys(g),keys(g));g.fill('#dc0','Print a sign');g.locator('#dc0').blur();ck('own task shows','c0' in keys(g),keys(g));g.locator('input[name="d_c0"][value="1"]').check();g.fill('#dc0','Print a big sign');g.locator('#dc0').blur();ck('own task keeps its score',g.locator('input[name="d_c0"][value="1"]').is_checked())
    g.fill('#dMin','30');ck('tight time',"less than five minutes" in T(g,'#dNt'),T(g,'#dNt'));g.fill('#dMin','two hours');g.click('#dCt');ck('odd minutes stop the copy','could not read' in T(g,'#tkM'),T(g,'#tkM'));g.fill('#dMin','120');g.click('#dCt');g.wait_for_timeout(80);print(g.clip())
    g.on('dialog',lambda d:d.accept());g.click('#tkSt button');ck('clear everything',T(g,'#tkB')=='Tap your first score.' and g.input_value('#dN0')=='',T(g,'#tkB'))
    g.select_option('#dK','l');ck('license list','license' in keys(g) and 'inspect' not in keys(g) and len(keys(g))==10,keys(g));ck('no fence permit for licenses','fence' not in T(g,'#dR').lower())
    # team
    g.select_option('#dK','p');g.click('#dCs');ck('setup needs a name','first seller' in T(g,'#dM2'),T(g,'#dM2'));g.fill('#dN0','Alder & Sons');g.fill('#dN1','Birch');g.select_option('#w_status','2') if g.locator('#w_status').is_visible() else None;g.click('#dCs');g.wait_for_timeout(80);SET=g.clip();ck('setup code','G3C-DEMO.' in SET and '.END' in SET,SET[-80:]);w=weights(g);ks=keys(g)
    LA={k:rnd.choice(PTS) for k in ks};LB={k:rnd.choice(PTS) for k in ks};g.fill('#dMe','Kim');pick(g,0);score(g,LA);pick(g,1);score(g,LB)
    sheets=[]
    for who in('Pat','Lee \u00d1u\u00f1ez'):
        c2=g.context.browser.new_context(viewport={'width':390,'height':844},permissions=['clipboard-read','clipboard-write'],has_touch=True);m=c2.new_page();m.on('pageerror',lambda e:bad.append(str(e)))
        for q in('**/g3c.io/**','**/fonts.g*/**'):m.route(q,lambda r:r.abort())
        m.goto(f'http://localhost:8131/loc/{K}.html');m.fill('#dPa','Hi all,\r\n> '+SET.replace('.END','.END\r\n')+'\r\nThanks');m.click('#dAd');ck(who+' gets the setup',T(m,'#dTb').split('\n')[0].startswith('Alder & Sons') and weights(m)==w and keys(m)==ks,(T(m,'#dTb'),T(m,'#dM2')))
        m.click('#dCm2');ck('needs a name',T(m,'#dM2')=='Type your name first.',T(m,'#dM2'));m.fill('#dMe',who);A={k:rnd.choice(PTS) for k in ks};B={k:rnd.choice(PTS) for k in ks};pick(m,0);score(m,A);pick(m,1);score(m,B);m.click('#dCm2');m.wait_for_timeout(100);t=m.evaluate('navigator.clipboard.readText()');sheets.append((who,A,B,t));c2.close()
    for who,A,B,t in sheets:
        body=re.sub(r'(G3C-DEMO\.\S{60})',r'\1\r\n',t);g.fill('#dPa',body);g.click('#dAd');ck('added '+who,T(g,'#dM2')=='Added '+who+'.',T(g,'#dM2'))
    avg=lambda j:{k:sum(x[k] for x in([LA,LB][j],sheets[0][1+j],sheets[1][1+j]))/3 for k in ks}
    ck('team average',shown(g)=={'Alder & Sons':str(int(want(avg(0),w)+.5)),'Birch':str(int(want(avg(1),w)+.5))},(shown(g),want(avg(0),w),want(avg(1),w)))
    n=sum(1 for j in(0,1) for k in ks if max(x[k] for x in([LA,LB][j],sheets[0][1+j],sheets[1][1+j]))-min(x[k] for x in([LA,LB][j],sheets[0][1+j],sheets[1][1+j]))>=3);ck(f'{n} splits found',g.locator('#dTl li').count()==min(6,n),g.locator('#dTl li').count());print(T(g,'#dTa'))
    g.fill('#dPa',sheets[0][3]);g.click('#dAd');ck('same person replaces',T(g,'#dM2').startswith('Replaced') and g.locator('#dMt li').count()==2,T(g,'#dM2'))
    for name,t,exp in(('cut off',sheets[0][3][:-30],'Part of the code is missing'),('garbage','hello there','could not find a code'),('broken','G3C-DEMO.%%%%.END','Part of the code'),('empty','','Paste their message')):
        g.fill('#dPa',t);g.click('#dAd');ck(name,exp in T(g,'#dM2'),T(g,'#dM2'))
    import base64
    def code(o):return 'G3C-DEMO.'+base64.urlsafe_b64encode(json.dumps(o).encode()).decode().rstrip('=')+'.END'
    for name,o,exp in(('wrong seller name',dict(v=1,y='me',k='p',me='Zed',n=['Aldr','',''],a=[dict(m=[],t={ks[0]:5},n={}),{},{}]),'not on your list'),('license sheet',dict(v=1,y='me',k='l',me='Zed',n=['Birch','',''],a=[dict(m=[],t={ks[0]:5},n={}),{},{}]),'other task list'),('own sheet',dict(v=1,y='me',k='p',me=' kim ',n=['Birch'],a=[dict(t={ks[0]:5})]),'your own sheet'),('hostile values',dict(v=1,y='me',k='p',me='<img src=x onerror=alert(1)>',n=['Birch','',''],a=[dict(m=['Maybe',7],t={ks[0]:99,ks[1]:5,'__proto__':5},n={ks[1]:'<script>'}),'x',None]),'Added')):
        g.fill('#dPa',code(o));g.click('#dAd');ck(name,exp in T(g,'#dM2'),T(g,'#dM2'))
    ck('no markup from a code',g.locator('#tk img').count()==0 and g.locator('#dMt li').count()==3);g.locator('#dMt li button').last.click();ck('remove works',g.locator('#dMt li').count()==2)
    g.go();g.wait_for_timeout(200);ck('team survives a reload',g.locator('#dMt li').count()==2);g.click('#tkX');g.wait_for_timeout(80);print(g.clip()[:1500])
    with g.expect_download() as d:g.click('#tkR')
    d.value.save_as('o/demo-scores.rtf')
    # the printed copies
    g.evaluate("window.__p=[];HTMLIFrameElement.prototype.__x=1");g.click('#dPr');g.wait_for_timeout(500);fr=[f for f in g.frames if f!=g.main_frame and f.name!=''or f.parent_frame];html=fr[-1].content() if fr else '';open('o/sheet.html','w').write(html);ck('one blank sheet for each seller',html.count('<section')==2,html[:200])
    g.click('#tkZ');g.wait_for_timeout(500);fr=[f for f in g.frames if f.parent_frame];html=fr[-1].content();open('o/scores.html','w').write(html);ck('print has the table','SIDE BY SIDE' in html and '<table' in html)
    print('script errors on the page:',g.er)
    # reader test, December 28, 2026: a split must-have, a lead who only collects, hours typed as minutes, a lost tap, long names
    g.evaluate("localStorage.clear()");g.go();g.wait_for_timeout(200);g.fill('#dN0','Alder');g.fill('#dN1','Birch');g.fill('#dMe','Lead');ks=keys(g)
    for who,ans in(('Pat','Yes'),('Sam','Yes'),('Ana','No')):
        g.fill('#dPa',code(dict(v=1,y='me',k='p',me=who,n=['Alder','Birch',''],a=[dict(m=[ans]+['Yes']*4,t={k:5 for k in ks},n={}),dict(m=['Yes']*5,t={k:3 for k in ks},n={}),{}])));g.click('#dAd')
    ck('a split must-have is not a miss',T(g,'#tkB')=='Settle the must-haves first.' and '1 of 3 people said no' in T(g,'#dWh') and '(1 of 3 said no)' in T(g,'#tkO'),(T(g,'#tkB'),T(g,'#dWh')));ck('lead is not listed as a scorer','Scored by Pat, Sam and Ana.' in T(g,'#tkO'),T(g,'#tkO')[:120])
    g.fill('#dMin','1.5 hrs');ck('hours are read as hours','About 7 minutes' in T(g,'#dNt'),T(g,'#dNt'))
    g.go('council-memo-permit-software');g.wait_for_timeout(200);ck('memo waits while people are split',g.locator('#cmPull button',has_text='demo scores').count()==0);g.go();g.wait_for_timeout(200);g.locator('#dMt li button').last.click()
    g.go('council-memo-permit-software');g.wait_for_timeout(200);b=g.locator('#cmPull button',has_text='demo scores');b.click();ck('memo gets the demo','Two people scored them' in T(g,'#tkO') and 'The top score was 100 out of 100. The next was 60.' in T(g,'#tkO') and 'Alder' not in T(g,'#tkO'),g.input_value('#cmDm'));print('   ',g.input_value('#cmDm'))
    g.evaluate("localStorage.clear()");g.go();g.wait_for_timeout(200);g.fill('#dN0','Alder');g.click('.dt summary');g.locator('#dc0').click();g.keyboard.type('Print a sign');b=g.locator('input[name="d_apply"][value="5"]');b.scroll_into_view_if_needed();x=b.bounding_box();g.mouse.move(x['x']+8,x['y']+8);g.mouse.down();g.wait_for_timeout(60);g.mouse.up();ck('first tap after typing a task counts',g.locator('input[name="d_apply"][value="5"]').is_checked())
    # RFP hand-off
    g.evaluate("localStorage.clear()");g.go('permit-software-rfp-builder');g.wait_for_timeout(300);g.fill('#bP','Pine County');must=g.evaluate("[...document.querySelectorAll('input[name^=t_]:checked')].filter(x=>x.value==='m').map(x=>x.name.slice(2))");g.go(K);g.wait_for_timeout(300);ck('RFP button shows',g.locator('#dRf').is_visible());g.click('#dRf');ck('RFP tasks come over',sorted(keys(g))==sorted(must),(keys(g),must))
    g.go();g.wait_for_timeout(200);g.evaluate("document.querySelector('#tk').scrollIntoView()");g.wait_for_timeout(200)
with tab(K) as g:
    g.fill('#dN0','Seller One');g.fill('#dN1','Seller Two');ks=keys(g)
    for i in(0,1):pick(g,i);score(g,{k:PTS[(j*(i+2)+i)%4] for j,k in enumerate(ks)})
    g.screenshot(path='o/demo_full.png',full_page=True);g.evaluate("document.querySelector('#dR').scrollIntoView();window.scrollBy(0,-160)");g.wait_for_timeout(300);g.screenshot(path='o/demo_d.png')
with tab(K,390,844,True) as g:
    g.fill('#dN0','A very long company name '*4);g.fill('#dN1','Nospaces'*9);ck('long names fit a phone',g.evaluate('document.documentElement.scrollWidth-innerWidth')<=0)
    g.fill('#dN0','Seller One');g.fill('#dN1','Seller Two');ks=keys(g)
    for i in(0,1):pick(g,i);score(g,{k:PTS[(j*(i+2)+i)%4] for j,k in enumerate(ks)})
    g.add_style_tag(content='html{scroll-behavior:auto!important}');g.evaluate("document.querySelector('#tk').scrollIntoView()");g.wait_for_timeout(300);g.screenshot(path='o/demo_m1.png');g.evaluate("document.querySelector('#dTb').scrollIntoView();window.scrollBy(0,-80)");g.wait_for_timeout(300);g.screenshot(path='o/demo_m2.png');g.evaluate("document.querySelector('.ou').scrollIntoView();window.scrollBy(0,-80)");g.wait_for_timeout(300);g.screenshot(path='o/demo_m3.png');g.click('.dt summary');g.evaluate("document.querySelector('.dt').scrollIntoView();window.scrollBy(0,-80)");g.wait_for_timeout(300);g.screenshot(path='o/demo_m4.png')
print('\nFAILED:',bad if bad else 'none');sys.exit(1 if bad else 0)
