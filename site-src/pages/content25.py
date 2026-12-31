# Two law briefs: California's four new permit laws for 2027, and Tennessee's plan review clock (rewritten from the act). python3 content25.py
import re
from kit import *
CHK='December 31, 2026'
L=lambda t,u:'<a href="'+u.replace('&','&amp;')+f'">{t}</a>'
LEG='https://leginfo.legislature.ca.gov/faces/'
CA=dict(sec=LEG+'codes_displaySection.xhtml?lawCode=GOV&sectionNum=65913.3.',act=LEG+'billTextClient.xhtml?bill_id=202520260AB1621',old=LEG+'billTextClient.xhtml?bill_id=202520260AB301',
 one=LEG+'codes_displaySection.xhtml?lawCode=GOV&sectionNum=65905.5.',pvt=LEG+'codes_displaySection.xhtml?lawCode=HSC&sectionNum=17960.3.',ins=LEG+'codes_displaySection.xhtml?lawCode=HSC&sectionNum=17970.3.',
 ana='https://alcl.assembly.ca.gov/system/files/2026-03/ab-1621-wilson.pdf')
TN=dict(act='https://publications.tnsosfiles.com/acts/114/pub/pc1044.pdf',faq='https://www.mtas.tennessee.edu/system/files/mrln/books/main/PC_1044_FAQ.pdf')
note=lambda t='':p(f'G3C wrote this with help from AI and checked the facts against the sources above on {CHK}. {t}This is general information, not legal advice. See something wrong? <a href="/contact/">Tell us</a> and we will fix it.','16px')
strip=lambda t:html.unescape(re.sub('<[^>]+>','',t))
def words(name,open_,core,close):
    for n,t,a,b in(('open',open_,25,40),('core',' '.join(core),120,160),('close',close,25,50)):
        k=len(strip(t).split());print(f'  {name} {n}: {k} words',a<=k<=b);assert a<=k<=b,(name,n,k)

# ---------- California: four laws that start January 1, 2027 ----------
CA.update(a2418=LEG+'billTextClient.xhtml?bill_id=202520260AB2418',a1693=LEG+'billTextClient.xhtml?bill_id=202520260AB1693',s1014=LEG+'billTextClient.xhtml?bill_id=202520260SB1014')
C_OPEN='Four new laws change how California permit offices check plans, inspect work and ask for improvements. All four start January 1, 2027. Here is the one-minute version, then the details and what to fix first.'
C_CORE=['<strong>Housing plans get two checks.</strong> After two rounds on a building permit, you approve it or deny it. You cannot ask for a third. Even one house counts.',
'<strong>Housing permits need one list.</strong> Within 30 workdays of a complete application, list every improvement you will require, such as streets, water or sewer. If it is not on the list, you mostly cannot ask for it later.',
'<strong>Slow reviews of small office remodels bring in outside help.</strong> If your check takes more than 30 workdays, or you expect it to, the applicant can ask you to hire a private plan checker.',
'<strong>Store remodels can come in already certified.</strong> A qualified architect or engineer signs off on the plans. You then have 20 workdays to say yes or no.',
'<strong>Finished commercial jobs get an inspection within 10 workdays.</strong> The count starts when you get notice that the work is done.']
C_CLOSE='This week, pull three housing permits that took more than two rounds. Write down what the last letter asked for. Could round one have said it? That list is your training plan. Then count your next due date with our free counter.'
C_JOB=[['<strong>Building permit for housing</strong>, even one house','No more than two plan checks','The same as before: 15 to say it is complete, then 30 or 60 to review it','<a href="#ab1621">AB&nbsp;1621</a>'],
['<strong>Any permit for a housing project</strong>','A list of every improvement you will require','30 after the application is complete','<a href="#sb1014">SB&nbsp;1014</a>'],
['<strong>Small office remodel</strong> (Group B, 1 to 3 stories, up to 49 people)','An estimate of your review time. If you are slow, a private plan checker when the applicant asks','30 before the applicant can ask','<a href="#ab2418">AB&nbsp;2418</a>'],
['<strong>Store remodel</strong>, inside an existing building','The applicant may have the plans certified','20 to approve or deny, then 10 for each corrected set','<a href="#ab1693">AB&nbsp;1693</a>'],
['<strong>Finished work in a nonresidential building</strong> (Group A, B, E, F, M, S or U)','An inspection','10 after you get notice that the work is done','<a href="#ab2418">AB&nbsp;2418</a>'],
['<strong>Your website</strong>','A fee schedule for nonresidential building permits','Due from day one','<a href="#ab2418">AB&nbsp;2418</a>']]
C_ROWS=[['<strong>Rounds of plan checks</strong>','No limit in this section','Two for a building permit, each with its own 30 or 60 workdays. After that, you can deny plans that still do not meet the rules. The applicant may ask for more rounds.'],
['<strong>When the clock stops</strong>','While an outside party reviews the plans','Only while another public agency does a review that state or federal law requires before you can act. A private plan check company does not stop it.'],
['<strong>Telling the applicant</strong>','Within three workdays when the clock stops, and again when it starts','No change'],
['<strong>Changes an inspector asks for</strong>','Not covered in this section','You cannot ask for work that departs from the approved plans, unless you write findings backed by evidence. The two reasons are below.'],
['<strong>Time to decide an appeal</strong>','60 workdays for 25 homes or fewer, 90 for 26 or more','30 workdays for 25 homes or fewer, 45 for 26 or more'],
['<strong>Who hears the appeal</strong>','The governing body, the planning commission or both','The governing body. The words about the planning commission are gone.'],
['<strong>If the appeal is denied, late or not offered</strong>','Not covered in this section','The applicant can ask a court to order the approval'],
['<strong>What breaks the Housing Accountability Act</strong>','Missing a time limit','Breaking any rule in parts (b) through (e) of the section, not only a time limit']]
C_FIX=['<strong>Post your nonresidential permit fees online.</strong> It is the one item on this page you can finish today.',
'<strong>Make round one complete.</strong> The law already asks for a full set of comments. Get fire, planning and public works into the same letter.',
'<strong>Count the rounds.</strong> Add a field to your permit system that says round one or round two.',
'<strong>Write one list of improvements.</strong> Ask public works, fire and your utilities now for the things they always require.',
'<strong>Line up a private plan checker before somebody asks for one.</strong> Then read the contract you have. On housing permits, that company\'s days now count as yours. Does its turnaround fit inside 30 workdays?',
'<strong>Put a 10-workday date on every notice that work is done.</strong>',
'<strong>Pick who does the audits.</strong> Both remodel laws ask you to check at least one in five.',
'<strong>Fix your appeal page, and talk to your inspectors.</strong> If the approved plans show it, asking for something else now takes written findings.']
C_LET=[('When the clock stops','Permit [number]: our review clock stopped on [date]',['Hello [name],','[Name of the law] says [agency] must review your plans before we can act. We sent them on [date], so our clock stopped that day. We have [number] workdays left. We will write to you within three workdays after we get the plans back.','Questions? Call [name] at [phone].']),
('When it starts again','Permit [number]: our review clock started again on [date]',['Hello [name],','[Agency] sent your plans back on [date]. Our clock started again that day. We have [number] workdays left, so you will hear from us by [date].','Questions? Call [name] at [phone].'])]
LET='<!-- wp:html -->\n<style>#page .lt{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(320px,100%),1fr));gap:20px}#page .lt div{background:#fff8d1;color:#1d2170;border:3px solid #1d2170;border-radius:6px;padding:22px 22px 8px;font-size:16px;line-height:1.55}#page .lt h3{font-size:20px;line-height:1.25;margin:0 0 12px}#page .lt p{margin:0 0 14px}</style>\n<div class="lt">'+''.join(f'<div><h3>{t}</h3><p><strong>Subject:</strong> {s}</p>'+''.join(f'<p>{x}</p>' for x in b)+'</div>' for t,s,b in C_LET)+'</div>\n<!-- /wp:html -->'
cls=lambda t,c:t.replace('<!-- wp:table {','<!-- wp:table {"className":"'+c+'",',1).replace('class="wp-block-table"','class="wp-block-table '+c+'"',1)
# on phones each table row becomes a small card
CARD='<!-- wp:html -->\n<style>@media(max-width:700px){#page .cards thead{display:none}#page .cards table,#page .cards tbody,#page .cards tr,#page .cards td{display:block;width:100%}#page .cards tr{border-bottom:2px solid #b9c0e4;padding:16px 0 10px}#page .cards td{border:0;padding:0 0 8px;font-size:16px}#page .cards td:first-child{font-size:18px}#page .cards td:not(:first-child):before{font-weight:800}#page .job td:nth-child(2):before{content:"New: "}#page .job td:nth-child(3):before{content:"Workdays: "}#page .job td:nth-child(4):before{content:"Law: "}#page .then td:nth-child(2):before{content:"Before: "}#page .then td:nth-child(3):before{content:"Now: "}}</style>\n<!-- /wp:html -->'
CAL=page('California\u2019s new permit rules for 2027',C_OPEN,sc('deadline')+'\n\n'+CARD+'\n\n'+
grp('\n\n'.join(p(x) for x in C_CORE))+'\n\n'+
grp(h('Which rule fits the job?')+'\n\n'+cls(table(['The job','What is new','Your workdays','Law'],C_JOB),'cards job')+'\n\n'+p('We write workdays where the laws say business days.','16px'),size='1000px',bg='secondary')+'\n\n'+
grp(h('Housing: two plan checks, then decide (AB 1621)',anchor='ab1621')+'\n\n'+p(f'This law changes {L("Government Code 65913.3",CA["sec"])}, the section that sets the clock for permits on housing projects.')+'\n\n'+cls(table(['What','Before','From January 1, 2027'],C_ROWS),'cards then')+'\n\n'+
 p('<strong>The two reasons an inspector can ask for a change:</strong> no reasonable person could read the approved plans as meeting the rules, or the change is needed to stop a specific danger to public health or safety.')+'\n\n'+
 p('<strong>Easy to mix up:</strong> 45 workdays is the new limit for an appeal on a big project. The review itself is still 60. Also, an early version of the bill let an office ask for a third check with written safety findings. The final law dropped that.')+'\n\n'+
 p('<strong>Why it matters:</strong> under the Housing Accountability Act, a court can order the office to act, and it can make the office pay the other side\'s legal fees.'),size='1000px')+'\n\n'+
grp(h('Housing: one list of improvements (SB 1014)',anchor='sb1014')+'\n\n'+p('You have 30 workdays after a housing permit application is complete. In that time, give the applicant an itemized list of every improvement you will require, on the site or off it. The word covers a lot: streets, water, sewer, fire, parks, energy and more.')+'\n\n'+
 p('If something is not on the list, you cannot require it later. There are three exceptions.')+'\n\n'+ls(['You find, with solid evidence, that it is needed to avoid a specific danger to public health or safety.','The builder changes the project, and the new item fits that change.','The permit is discretionary, and the state\'s environmental law (CEQA) calls for the item.'])+'\n\n'+
 p('An applicant can also ask for an early estimate with the first application. You have 30 workdays to send that too. It names the kinds of improvements and gives a good faith cost for any the city will build. It is not binding.'),bg='secondary')+'\n\n'+
grp(h('Small office remodels: help when you are slow (AB 2418)',anchor='ab2418')+'\n\n'+p('This covers remodels in a business building (Group B) with one to three stories and room for up to 49 people. Health facilities and public buildings are out.')+'\n\n'+ls([
 '<strong>Give an estimate.</strong> When the application is complete, tell the applicant how long your review will take.',
 '<strong>Bring in help if you are slow.</strong> Past 30 workdays, or if your estimate is longer than that, the applicant can ask for a private plan checker. You have to hire one. The old limit was 50 days. You can charge the applicant for the cost.',
 '<strong>If you find that nobody is available,</strong> the applicant can hire and pay for a private engineer or architect. You then have 10 workdays to act on that report.',
 '<strong>Audit the results.</strong> Each year, check at least one in five of the permits you issue that way.',
 '<strong>You can set some limits.</strong> You may cap the size of the building, as long as the cap is not under 10,000 square feet, or name the kinds of business that qualify.',
 '<strong>Keep your people.</strong> The law says you may not cut budgeted building department jobs, or leave them empty, because of private checkers.'])+'\n\n'+
 p('Two more parts reach further than small offices. You must post your fee schedule for nonresidential building permits on your website. And you have 10 workdays to inspect after you get notice that the work is done. That covers building groups A, B, E, F, M, S and U, such as offices, stores, factories and storage. The state\'s own summary says it is for new buildings. The words of the law do not, so ask your attorney about remodels.')+'\n\n'+p('The plan check part runs through 2031.','16px'))+'\n\n'+
grp(h('Store remodels: certified plans (AB 1693)',anchor='ab1693')+'\n\n'+p('This covers changes inside an existing building for a store that sells to the public. Places that prepare and serve food are out. They got their own rule in 2025.')+'\n\n'+ls([
 '<strong>The applicant may have the plans certified.</strong> The certifier is a licensed architect or engineer with five years of commercial design or plan review work and at least $2 million in liability insurance.',
 '<strong>You have 20 workdays to approve or deny.</strong> After a denial, you have 10 workdays for each corrected set. You can check only the problems you named the first time.',
 '<strong>Audit at least one in five</strong> of the certified remodels sent in each week. Start within five workdays after the permit is issued. If you find serious problems, send a correction notice within 10 workdays of starting.',
 '<strong>You can still charge permit fees.</strong> By ordinance, you can also ask certifiers to register, take training or pay a fee. The same limits on size and kind of business are allowed.']),bg='secondary')+'\n\n'+
grp(h('Fix these eight things first')+'\n\n'+ls(C_FIX,True))+'\n\n'+
grp(h('Two notes you can copy')+'\n\n'+p('When the clock on a housing permit stops or starts again, you have three workdays to send the applicant an email. If your website shows permit status, post it there too.')+'\n\n'+LET,size='1000px',bg='secondary')+'\n\n'+
grp(h('Two rules you may have missed')+'\n\n'+p('These two were already law. They cover new homes-only buildings with 1 to 10 homes and no living floor above 40 feet, plus some additions.')+'\n\n'+ls([
 f'<strong>Private plan checks for small housing jobs.</strong> You owe each applicant an estimate of your review time. If it is more than 30 workdays, or 30 workdays pass with no approval, the applicant can hire a private engineer or architect. You then have 10 workdays to act on the report. If you do nothing and the report says the plans comply, the permit counts as approved. {L("Health and Safety Code 17960.3",CA["pvt"])}.',
 f'<strong>Final inspections.</strong> You have 10 workdays to inspect after you get notice that the work is done. {L("Health and Safety Code 17970.3",CA["ins"])}.',
 '<strong>A count to start now.</strong> From April 1, 2027, your yearly housing report to the state must say how many of these permits you reviewed, how many a private checker reviewed, and how many full-time jobs go into them.']))+'\n\n'+
grp(h('Do this next')+'\n\n'+p(C_CLOSE)+'\n\n'+btns([('Count a due date','/permit-shot-clock-laws/'),('Write clearer messages','/permit-email-templates/'),('More briefs','/briefs/')]),bg='secondary')+'\n\n'+
grp(h('Sources',size='26px')+'\n\n'+p('We read each law on California Legislative Information, the state\'s own site. It gives January 1, 2027 as the start date for all four.','16px')+'\n\n'+ls([
 L('Assembly Bill 1621',CA['act'])+', Chapter 780 of 2026. We compared '+L('the new section 65913.3',CA['sec'])+' word by word with '+L('the 2025 version',CA['old'])+'.',
 L('Senate Bill 1014',CA['s1014'])+', Chapter 806 of 2026.',
 L('Assembly Bill 2418',CA['a2418'])+', Chapter 828 of 2026.',
 L('Assembly Bill 1693',CA['a1693'])+', Chapter 827 of 2026.',
 L('Government Code 65905.5',CA['one'])+'. It says a housing project includes one house.',
 L('Committee analysis of the March 2026 version of AB 1621',CA['ana'])+' (PDF), Assembly Committee on Local Government.'],size='16px')+'\n\n'+
 p('<strong>What we could not find:</strong> AB 1621 does not say what happens to plans already in review on January 1. We looked for state guidance on it and did not find any yet. Other new laws change planning, fees and small-lot projects. We did not cover those here.','16px')+'\n\n'+
 p('<strong>What we are not sure about:</strong> how far two of these rules reach. The state\'s definition starts with housing projects. Then it adds every building permit under the state building code. The review days and the two-check limit are written for housing. The 15-workday check and the list of improvements do not repeat that limit. Ask your city attorney or county counsel.','16px')+'\n\n'+note()))
words('CA',C_OPEN,C_CORE,C_CLOSE)

# ---------- Tennessee ----------
T_OPEN='From January 1, 2027, Tennessee puts a legal clock on development plan reviews. Miss a deadline and the plan is approved as submitted, even if it breaks local standards. Your front counter just became very important.'
T_CORE=['The law covers site plans, plats and other development plans, plus their site inspections. It sets two clocks. Staff have 30 business days to send written comments or ask for what is missing. They have 60 to approve the plan or add it to the next available agenda.',
'Both clocks start when the plan is submitted, not when your office accepts it. So a missing page is a day-one problem.',
'There is a limit on back and forth. Staff can send two written reports of problems. After that, they must deny the plan, approve it with conditions or put it on an agenda. A denial needs written reasons and a refund of half the review fees.',
'Once the developer shows that every problem is fixed, you have 30 business days to act.',
'Building, fire, mechanical, plumbing and electrical permits are not covered. Those fall under other laws.']
T_CLOSE='Write a one-page list of what makes a plan complete. Check every new plan against it the day it arrives. Not in Tennessee? Do it anyway. Our free permit clock shows what is due this week.'
TEN=page('Tennessee puts plan reviews on a clock',T_OPEN,sc('deadline')+'\n\n'+grp('\n\n'.join(p(x) for x in T_CORE))+'\n\n'+
grp(h('Three lines that are easy to miss')+'\n\n'+ls(['<strong>Emergencies pause the count.</strong> A day your office is closed during a state of emergency does not count as a business day.',
 '<strong>An incomplete notice is not one of your two reports.</strong> You have 30 business days to send it, in writing.',
 '<strong>Bonds get a clock too.</strong> When an independent engineer reports that the work is done, you have 20 business days to say in writing why you will not release the bond. Otherwise, release it or put it on an agenda within 120.']))+'\n\n'+
grp(h('Do this next')+'\n\n'+p(T_CLOSE)+'\n\n'+btns([('Open the permit clock','/permit-deadline-tracker/'),('Make a checklist','/permit-application-checklist-maker/'),('More briefs','/briefs/')]),bg='secondary')+'\n\n'+
grp(h('Sources',size='26px')+'\n\n'+ls([L('Public Chapter 1044',TN['act'])+' (PDF), Tennessee Secretary of State, 2026. This is the law itself.',
 L('Questions and answers on Public Chapter 1044',TN['faq'])+' (PDF), University of Tennessee, 2026. This is guidance, not the law. The lines about building permits, about plans that break local standards and about what the clock covers come from here.',
 L('Permit deadline laws, state by state','/permit-shot-clock-laws/')+', G3C'],size='16px')+'\n\n'+note()))
words('TN',T_OPEN,T_CORE,T_CLOSE)
if __name__=='__main__':
    for k,t in(('california-permit-laws-2027',CAL),('tennessee-plan-review-clock',TEN)):save(k,t)
