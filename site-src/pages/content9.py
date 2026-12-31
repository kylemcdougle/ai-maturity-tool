from gb import *
import hashlib,re
def qlist(parent,empty,qid):
    return f'''<!-- wp:query {{"queryId":{qid},"query":{{"perPage":24,"pages":0,"offset":0,"postType":"page","order":"desc","orderBy":"date","author":"","search":"","exclude":[],"sticky":"","inherit":false,"parents":[{parent}]}},"className":"g3list"}} -->
<div class="wp-block-query g3list"><!-- wp:post-template -->
<!-- wp:post-featured-image {{"isLink":true}} /-->

<!-- wp:post-title {{"level":3,"isLink":true}} /-->

<!-- wp:post-excerpt {{"showMoreOnNewLine":false,"excerptLength":45}} /-->

<!-- wp:post-date /-->
<!-- /wp:post-template -->

<!-- wp:query-no-results -->
<!-- wp:paragraph -->
<p>{empty}</p>
<!-- /wp:paragraph -->
<!-- /wp:query-no-results --></div>
<!-- /wp:query -->'''
SCENE='<!-- wp:html -->\n<style>body.page.page{--art:url(/wp-content/uploads/2026/12/g3c-scene-{{SCENE}}.webp)}</style>\n<!-- /wp:html -->'
NOTE='G3C wrote this with help from AI and checked the facts against the sources above on {{DATE}}. This is general information, not legal advice. See something wrong? <a href="/contact/">Tell us</a> and we will fix it.'
hub=page('One-minute briefs','One idea for people who run permits and licenses. Checked against the source, explained in plain words, done before your coffee cools.',
 grp(h('Newest first')+'\n\n'+qlist(319,'The first brief is at the printer. The printer is having a day.',319),size='1100px'))
src='<!-- wp:list {"style":{"typography":{"fontSize":"16px","lineHeight":"1.6"}}} -->\n<ul style="font-size:16px;line-height:1.6" class="wp-block-list">{{SOURCES}}</ul>\n<!-- /wp:list -->'
brief=page('{{TITLE}}','{{OPENING}}',SCENE+'\n\n'+grp('{{CORE}}')+'\n\n'+grp(h('Do this next')+'\n\n'+p('{{CLOSING}}')+'\n\n'+btns([('{{BUTTON_TEXT}}','{{BUTTON_LINK}}'),('More briefs','/briefs/')]),bg='secondary')+'\n\n'+grp(h('Sources',size='26px')+'\n\n'+src+'\n\n'+p(NOTE,'16px')))
work=page('{{TITLE}}','{{LEAD}}',SCENE+'\n\n'+grp(h('What it helps you decide')+'\n\n{{DECIDES}}\n\n'+btns([('Download the Excel file','{{FILE_URL}}'),('More free tools','/free-tools/')]))+'\n\n'+grp(h('How to use it')+'\n\n'+ls(['{{STEP_1}}','{{STEP_2}}','{{STEP_3}}'],True),bg='secondary')+'\n\n'+grp(h('Sources',size='26px')+'\n\n'+src+'\n\n'+p(NOTE,'16px')))
game=page('{{TITLE}}','{{LEAD}}','<!-- wp:html -->\n<style>#page .gwrap{background:#1d2170;padding:24px 12px}</style>\n<div class="gwrap">\n'+app('g3game','{{TITLE}}','{{GAME}}',height='min(820px,calc(100svh - 90px))',minh='560px',maxw='1000px',bg='#1d2170').replace('<!-- wp:html -->\n','').replace('\n<!-- /wp:html -->','')+'\n</div>\n<!-- /wp:html -->\n\n'+grp(h('How to play')+'\n\n{{HOW}}\n\n'+btns([('More games','/games/')])))
# first brief, made from the template
def fill(t,d):
    for k,v in d.items():t=t.replace('{{'+k+'}}',v)
    assert '{{' not in t,re.findall(r'\{\{\w+\}\}',t);return t
li=lambda t:f'<!-- wp:list-item -->\n<li>{t}</li>\n<!-- /wp:list-item -->'
OPEN='On January 1, Tennessee puts a legal clock on development plan reviews. Miss a deadline and the plan is approved as submitted, even if it breaks local standards. Your front counter just became very important.'
CORE=['The law covers preliminary subdivision plats, site plans and other development plans sent in on or after January 1, 2027. It sets two clocks. Staff have 30 business days to send written comments. They have 60 to approve the plan or add it to the next available agenda.',
'Both clocks start when the plan is submitted, not when your office accepts it. So a missing page is a day-one problem. Staff can reject an incomplete plan in writing within the 30 days. A new clock starts when a complete plan comes back.',
'There is also a limit on back and forth. Staff can send two written notices about problems. After that, they must deny the plan, approve it with conditions or send it on.',
'Building, fire, mechanical, plumbing and electrical permits are not covered. Those fall under other laws.']
CLOSE='Write a one-page list of what makes a plan complete. Check every new plan against it the day it arrives. Not in Tennessee? Do it anyway. Our free permit clock workbook counts the days for you.'
for n,t,a,b in(('open',OPEN,25,40),('core',' '.join(CORE),120,160),('close',CLOSE,25,50)):print(n,len(t.split()),a<=len(t.split())<=b)
B1=fill(brief,dict(SCENE='deadline',TITLE='Tennessee puts plan reviews on a clock',OPENING=OPEN,CORE='\n\n'.join(p(x) for x in CORE),CLOSING=CLOSE,BUTTON_TEXT='Get the permit clock (Excel)',BUTTON_LINK='/wp-content/uploads/2026/12/G3C-permit-clock.xlsx',SOURCES=li('<a href="https://www.mtas.tennessee.edu/system/files/mrln/books/main/PC_1044_FAQ.pdf">Public Chapter 1044 questions and answers</a>, University of Tennessee, 2026. This is guidance on the law, not the law itself.')+li('<a href="/permit-shot-clock-laws/">Five state deadline laws, side by side</a>, G3C'),DATE='December 26, 2026'))
OUT={'briefs':hub,'tpl_brief':brief,'tpl_workbook':work,'tpl_game':game,'brief_tn':B1}
# hub sections that fill themselves
def addlist(slug,parent,title,empty):
    t=open(f'p_{slug}.html').read();s=grp(h(title)+'\n\n'+qlist(parent,empty,parent),size='1100px',bg='secondary');m=subband();t=t.replace(m.replace(',"anchor":"mail"}','}').replace(' id="mail"',''),m);assert t.count(m)==1,(slug,t.count(m));return t.replace(m,s+'\n\n'+m)
OUT['free-tools']=addlist('free-tools',90,'New every month','We add a new workbook each month. It will show up right here.')
OUT['games']=addlist('games',113,'New every month','We add a new game each month. It will show up right here.')
for k,t in OUT.items():open(f'q_{k}.html','w').write(t);print(k,len(t.encode()),hashlib.sha256(t.encode()).hexdigest())
