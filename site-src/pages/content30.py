# /permit-software-grants/ (tool in build/grant.js, list in grants/build.py) and /permit-software-switches/ (list from map2/final.json). python3 content30.py
import sys,json,re,statistics as S
from kit2 import *
from gb import *
from kit2 import app
sys.path.insert(0,'/home/claude/grants')
D='January 1, 2027';GH='https://kylemcdougle.github.io/ai-maturity-tool/data/'
E_=html.escape
A=lambda t,u:f'<a href="{E_(u)}">{t}</a>'
G=json.load(open('/home/claude/grants/grants.json'));CMP=[g for g in G if g['cmp']];NG=len(G);MA=[g for g in G if g['s']=='MA']
m0=lambda n:f'${n:,.0f}'
SN=dict(AL='Alabama',AK='Alaska',AZ='Arizona',AR='Arkansas',CA='California',CO='Colorado',CT='Connecticut',DE='Delaware',DC='District of Columbia',FL='Florida',GA='Georgia',HI='Hawaii',ID='Idaho',IL='Illinois',IN='Indiana',IA='Iowa',KS='Kansas',KY='Kentucky',LA='Louisiana',ME='Maine',MD='Maryland',MA='Massachusetts',MI='Michigan',MN='Minnesota',MS='Mississippi',MO='Missouri',MT='Montana',NE='Nebraska',NV='Nevada',NH='New Hampshire',NJ='New Jersey',NM='New Mexico',NY='New York',NC='North Carolina',ND='North Dakota',OH='Ohio',OK='Oklahoma',OR='Oregon',PA='Pennsylvania',RI='Rhode Island',SC='South Carolina',SD='South Dakota',TN='Tennessee',TX='Texas',UT='Utah',VT='Vermont',VA='Virginia',WA='Washington',WV='West Virginia',WI='Wisconsin',WY='Wyoming')
DOS='https://dos.ny.gov/'
PG=[
('NY','o','Open now. Due January 29, 2027, at 4 pm','New York: Local Government Efficiency Grant',[
  'Two or more local governments apply together. Each one can get up to $250,000, and the group can get up to $1,250,000. You add 10%. For a study, each one can get up to $20,000, and you pay half.',
  'Technology projects and countywide code enforcement get extra points. In October 2026 the state gave Amherst and Williamsville $250,000 for shared technology. Schenectady, Albany and Richfield Springs got $675,000 for a shared code enforcement platform.',
  'You spend first. Then the state pays you back.'],
  [('Dates and forms',DOS+'local-government-efficiency-grant-program-2026-2027'),('The rules in short',DOS+'news/new-york-department-state-announces-8-million-local-government-efficiency-program-available'),('The 2026 winners',DOS+'news/8-million-awarded-for-local-governments-efficiency-and-shared-services-2026')]),
('CO','s','Opens March 1, 2027. Due March 31 at noon','Colorado: Local Planning Capacity Grant',[
  'The suggested top amount is $300,000, and you add 20%. You need an accepted Proposition 123 housing commitment. The work has to help you reach the state\'s housing goals. Permit work can count.',
  'In 2025 the town of Eagle got $212,000 for software that handles land use files. An online info session is set for January 28, 2027. Ask for a meeting before you apply.'],
  [('Program page','https://dlg.colorado.gov/local-planning-capacity-grant-program'),('The 2025 winners','https://cdola.colorado.gov/press-release/governor-polis-department-of-local-affairs-announce-latest-round-of-proposition-123')]),
('MA','s','Next round not announced yet','Massachusetts: Community Compact IT Grant',[
  f'Up to $200,000, and you do not have to add your own money. Since 2016, {len(MA)} grants have gone to permit systems.',
  'It pays for one-time work: the software, planning, design, set-up and first training. It does not pay for upkeep or support. You get 18 months to finish.',
  'The last round ran from January 5 to February 5, 2026. The state says details for the next one are coming. The link to apply goes to your mayor, manager or select board chair, so ask them to watch for it. Last time, places that won the year before could not apply.'],
  [('Program page','https://www.mass.gov/community-compact-it-grant-program'),('Questions and answers','https://www.mass.gov/info-details/community-compact-information-technology-grant-program-faq'),('What the form asks','https://www.mass.gov/how-to/apply-for-a-community-compact-it-grant'),('All winners','https://www.mass.gov/info-details/community-compact-it-grant-recipients')]),
('WA','c','Closed. More money is proposed','Washington: permit review grants',[
  'In 2024, 13 places got $30,000 to $375,000 to move from paper to digital permits. In 2026 the state got 60 requests for $3.7 million. It could fund eight, for up to $70,000 each.',
  'On December 17, 2026, the governor proposed $10 million for local permit systems. It is only a proposal. Lawmakers still have to pass it.'],
  [('The 2026 winners','https://www.commerce.wa.gov/commerce-awards-475000-to-help-eight-local-governments-speed-up-housing-permits/'),('The 2024 winners','https://www.commerce.wa.gov/commerce-awards-3-million-to-boost-housing-production-pipeline/'),('The governor\'s proposal','https://governor.wa.gov/news/2026/governor-ferguson-announces-capital-budget-proposal-historic-11-billion-investment-housing'),('Program page','https://www.commerce.wa.gov/growth-management/gma-topics/local-project-review/')]),
('CA','c','Closed. Winners must bill by April 30, 2027','California: online solar permits (CalAPP)',[
  'This one paid only for online solar permits, and it is closed to new requests. Did your city or county win one? Send your bills by April 30, 2027. The money runs out on June 30, 2027.'],
  [('Program page','https://www.energy.ca.gov/programs-and-topics/programs/california-automated-permit-processing-program-calapp')]),
('RI','s','A shared system instead of a grant','Rhode Island: one state permit site',[
  'The state runs an online permit site that cities and towns share. Ask about it before you buy your own.',
  'State law adds a small charge to building permits to help pay for it. It is 0.1% of the cost for commercial work and 0.2% for homes. A home with one to four units never pays more than $100.'],
  [('The state site','https://ribcc.ri.gov/forms-resources-and-e-permitting/statewide-e-permitting-portal'),('Read the law','https://webserver.rilegislature.gov/Statutes/TITLE23/23-27.3/23-1/23-27.3-108.2.htm')]),
('US','c','Closed for now','Federal: two HUD programs',[
  'In 2026 HUD offered $3 million to test automated permit systems. It planned about six awards, from $300,000 to $1.5 million. That closed on July 13, 2026. We did not find a list of winners.',
  'PRO Housing helps places remove what slows down home building. It closed on August 3, 2026. We did not find a new date for either one.'],
  [('The permit system offer','https://simpler.grants.gov/opportunity/362362'),('PRO Housing','https://www.hud.gov/hud-partners/community-prohousing')])]
def cards():
    return '<!-- wp:html -->\n<div class="pgs">'+''.join(f'<div class="pgc" id="p-{k}"><p class="tag {c}">{t}</p><h3>{n}</h3>'+''.join(f'<p>{x}</p>' for x in b)+'<p class="ln">'+''.join(A(a,u) for a,u in l)+'</p></div>' for k,c,t,n,b,l in PG)+'</div>\n<!-- /wp:html -->'
def sizes():
    o=''
    for lo,hi,t in((0,5000,'Under 5,000'),(5000,10000,'5,000 to 9,999'),(10000,25000,'10,000 to 24,999'),(25000,1e9,'25,000 or more')):
        z=[g['a'] for g in CMP if lo<=g['n']<hi];o+=f'<tr><td>{t}<td>{len(z)}<td>{m0(min(z))}<td><strong>{m0(S.median(z))}</strong><td>{m0(max(z))}'
    return '<!-- wp:html -->\n<div><figure class="fg"><table class="gt5 sz"><thead><tr>'+''.join(f'<th scope="col">{x}</th>' for x in('People in the place','Grants','Smallest','Middle','Largest'))+f'</tr></thead><tbody>{o}</tbody></table></figure></div>\n<!-- /wp:html -->'
def allrows():
    R=sorted(G,key=lambda g:(not g['cmp'],g['n'] or 0));o=''
    for g in R:o+=f'<tr{" data-c" if g["cmp"] else ""}><td>{E_(g["g"])}, {g["s"]}<td>{format(g["n"],",") if g["n"] and g["cmp"] else "Shared or other"}<td>{m0(g["a"])}<td>{g["y"]}<td>{E_(g["what"])}'
    return f'<!-- wp:html -->\n<details class="swd"><summary>See all {NG} grants, from the smallest place up</summary><div><figure class="fg"><table class="gt5 al" id="gaAll"><thead><tr>'+''.join(f'<th scope="col">{x}</th>' for x in('Place','People','Grant','Year','What for'))+f'</tr></thead><tbody>{o}</tbody></table></figure></div></details>\n<!-- /wp:html -->'
TCSS='''.gt5{width:100%;border-collapse:collapse;font:500 16px/1.4 var(--ps)}.gt5 th{text-align:left;font-weight:800;border-bottom:3px solid #1d2170;padding:8px 14px 8px 0}.gt5 td{border-bottom:1px solid #1d2170;padding:9px 14px 9px 0;vertical-align:top}.fg{margin:0!important;max-width:none!important}.swd{border-bottom:3px solid #1d2170}.swd summary{cursor:pointer;font:800 20px/1.3 var(--ps);padding:16px 0}.swd summary:focus-visible{outline:4px solid #1d2170;outline-offset:2px}'''
CSS30=TCSS+'''.pgs{display:grid;grid-template-columns:repeat(auto-fit,minmax(min(100%,440px),1fr));gap:22px}.pgc{background:#fff;color:#1d2170;border:3px solid #1d2170;border-radius:8px;padding:22px 24px 14px;font:500 17px/1.5 var(--ps)}.pgc h3{font:800 22px/1.25 var(--ps);margin:0 0 10px}.pgc p,#gaPg p{margin:0 0 12px}.tag{display:inline-block;font:800 15px/1.25 var(--ps);border-radius:5px;padding:7px 11px;background:#ffe14d;color:#1d2170}.tag.o{background:#c4e6d5}.tag.c,.tag.n{background:#ffa9c9}.ln a{display:inline-block;padding:5px 0;margin-right:18px;font-weight:700;color:#1d2170}
#tk #gaPg{background:#eef3ff;border-radius:6px;padding:18px 20px 8px;margin:0 0 20px;font-size:17px;line-height:1.45}#tk .ph{font:800 19px/1.3 var(--ps)}#tk h3{font:800 20px/1.3 var(--ps);margin:24px 0 8px}#tk .mi{font-size:16px;font-weight:600;margin:0 0 10px}
@media(max-width:600px){.al thead,.sz thead{display:none}.al tr,.sz tr{display:block;padding:12px 0;border-bottom:2px solid #1d2170}.al td,.sz td{display:block;border:0;padding:0 0 5px}.al td:first-child,.sz td:first-child{font-weight:800;font-size:18px}.al td:nth-child(2):before{content:"People: "}.al td:nth-child(3):before{content:"Grant: "}.al td:nth-child(4):before{content:"Year: "}.sz td:first-child:after{content:" people"}.sz td:nth-child(2):before{content:"Grants: "}.sz td:nth-child(3):before{content:"Smallest: "}.sz td:nth-child(4):before{content:"Middle: "}.sz td:nth-child(5):before{content:"Largest: "}}'''
def tool_():
    st=sel('gaS','State',[('','Pick your state')]+sorted(SN.items(),key=lambda x:x[1])).replace('value="MA"','value="MA" selected')
    F='<div class="w"><div><h2>Fill in the blanks</h2>'+ST+'<div id="gaPull" hidden></div>'+\
    fs('1. Who are you?','<div class="g">'+tx('gaP','Your city, town or county','Sampletown',O('place'))+st+tx('gaN','How many people live there?','8,500',N)+tx('gaX','A neighbor applying with you, if any','',' placeholder="Town of Elm"')+'</div>')+\
    smp('2. What is wrong today?',ck('why',['People apply on paper or by email','People call or visit just to learn their status','Staff type the same facts into more than one place','Only one person knows how it works','The system is old or losing support','We cannot report how long a permit takes'],(0,1,2)))+\
    '<div class="g">'+tx('gaQ','Permits a year','600',N)+tx('gaD','Days a normal permit takes today','21',N)+tx('gaG','Days you want it to take','10',N)+'</div>'+\
    fs('3. What will it cost?','<div class="g">'+tx('gaO','One-time cost','$40,000',N)+tx('gaY','Price each year after that','$15,000',N)+tx('gaM','Months to finish','12',N)+tx('gaU','Where does the price come from?','',' placeholder="A written quote, May 2027"')+'</div>'+sel('gaW','Who pays the yearly price?',[('','Not sure yet'),('A small technology fee on each permit pays for it.','A technology fee on permits'),('The general fund pays for it. It goes in our budget each year.','The general fund'),('Permit fees pay for it.','Permit fees')]))+\
    smp('4. What would the money buy?',ck('part',['The software and its set-up','Moving old records to the new system','Training for staff','Testing with real permits before launch','Scanning paper files'],(0,1,2)))+'</div>'+\
    '<div class="ou"><h2>Your first draft</h2><p class="big" id="tkB"></p><h3>In your state</h3><div id="gaPg"></div><h3>Places your size</h3><p class="mi" id="gaMid"></p><table class="gt5"><thead><tr><th scope="col">Place<th scope="col">People<th scope="col">Grant<th scope="col">Year</tr></thead><tbody id="gaNr"></tbody></table><h3>Your draft</h3><pre id="tkO" tabindex="0" aria-label="Your grant draft"></pre>'+btn('tkX','Copy the draft',0)+btn('tkZ','Print or save as PDF')+btn('tkR','Download for Word')+'<p class="m" id="tkM" role="status"></p></div></div>'
    return app('permit-software-grants',F,open('/home/claude/build/grant.js').read(),CSS30,mini=True)
def grants():
    a=[g['a'] for g in CMP];tot=sum(g['a'] for g in G)
    B=page('Find money for your permit system',f'{NG} state grants for permit systems went to towns, cities and counties in four states. See what places your size got. Then let this page write the first draft of your request.',tool_()+'\n\n'+
     grp(h('What is open, and what is closed')+'\n\n'+p(f'We read each program\'s own page on {D}. Money for permit systems hides under three names: technology, shared services and housing. Look for all three in your state.')+'\n\n'+cards(),bg='secondary',size='1100px')+'\n\n'+
     grp(h('How much did they get?')+'\n\n'+p(f'The middle grant was {m0(S.median(a))}. Half of these {len(CMP)} places got more, and half got less. The smallest was {m0(min(a))} and the largest was {m0(max(a))}.')+'\n\n'+sizes()+'\n\n'+allrows()+'\n\n'+
      p(f'Want to sort it yourself? {A("Get the list as a spreadsheet",GH+"permit-software-grants.csv")}, with a link to the record on every row.'),size='980px')+'\n\n'+
     grp(h('No grant? Three other ways to pay')+'\n\n'+ls([
      f'<strong>Add a small technology fee.</strong> Ouray County, Colorado {A("adds 4% to building permits","https://ouraycountyco.gov/DocumentCenter/View/20684/D-1-----2024-037-Revised-Land-Use-Fee-Schedule-FINAL")} to cover its online system. In 2025 Sacramento County, California {A("proposed 6.5%","https://development.saccounty.gov/content/cd/us/en/building-permits-inspection/news/technology-fee-notice-2025.html")}, up from 4.5%, with a limit of $850. Fee rules differ by state, so ask your attorney first.',
      '<strong>Share with a neighbor.</strong> Blandford and Chester, two small Massachusetts towns, split one $15,360 grant. Splitting a yearly price works the same way.',
      '<strong>Ask your lawmakers.</strong> In September 2026 Washington said it could fund 8 of 60 requests. In December the governor asked for $10 million. Lawmakers cannot fix a need they never hear about.'])+'\n\n'+btns([('Check your permit fees','/permit-fee-cost-recovery/'),('Work out your five-year cost','/permitting-software-total-cost/')]),bg='secondary')+'\n\n'+
     grp(h('What reviewers ask')+'\n\n'+p(f'The draft above follows {A("the questions on the Massachusetts form","https://www.mass.gov/how-to/apply-for-a-community-compact-it-grant")}. Other programs use their own forms, so move the parts around to match.')+'\n\n'+ls([
      '<strong>What do you need, and why?</strong> Name one problem a resident would notice.',
      '<strong>What gets better?</strong> Faster answers, fewer trips, less retyping.',
      '<strong>Who pays when the grant is gone?</strong> This is the one people forget. Have an answer before you apply.',
      '<strong>How will you prove it worked?</strong> Write down today\'s number first. You cannot show a change without it.',
      '<strong>What is in the budget?</strong> Use a written quote, split by task.',
      '<strong>When will you finish?</strong> Leave time to test. Something will break.'],True)+'\n\n'+btns([('Find your permit times','/permit-wait-times/'),('Write the council memo','/council-memo-permit-software/')]))+'\n\n'+
     grp(h('Common questions')+'\n\n'+
      det('Can a grant pay the yearly price?',f'Do not count on it. Massachusetts does not pay for upkeep or support. {A("Its question page","https://www.mass.gov/info-details/community-compact-information-technology-grant-program-faq")} also says that online software fees can count, so ask. Either way, plan to pay the yearly price yourself.')+'\n\n'+
      det('Is the grant the full price?','Not always. The lists show what the state gave. A place may have added its own money, and a grant may cover more than software.')+'\n\n'+
      det('We are tiny. Is it worth the work?','Maybe so. Colrain, Massachusetts has about 1,600 people and got $5,000. That state says a small request can win if it makes a big difference for the town.')+'\n\n'+
      det('Do we have to pick a system first?','No, but you need a real price. Ask two or three companies for a written quote. Asking is not picking. Follow your purchasing rules when it is time to choose.'),bg='secondary')+'\n\n'+
     grp(h('How we counted')+'\n\n'+ls([
      f'<strong>Where it comes from.</strong> Each row is from a state\'s own list or award notice: {len(MA)} from Massachusetts, {sum(g["s"]=="WA" for g in G)} from Washington, 3 from New York and 1 from Colorado.',
      '<strong>What we kept.</strong> Grants to start, replace or share a permit or code enforcement system, and two for add-on tools. We left out jobs that only touched permits, such as fire software and scanning old files.',
      f'<strong>What we compared.</strong> The sizes and middles use {len(CMP)} of the {NG}. We left out shared and add-on projects, because they are not the same kind of job. The one shared by Blandford and Chester is in, with both towns\' people added together.',
      '<strong>What it leaves out.</strong> Other states may have grants we did not find. We did not look at the places that asked and lost.',
      'Massachusetts years are budget years. The number of people is from the 2020 Census.'])+'\n\n'+p(f'Programs change. We checked these pages on {D}. Read the program\'s own page before you apply. This is general information, not legal or financial advice.')+'\n\n'+btns([('Tell us about a grant','/contact/'),('See what other offices run','/permit-software-map/')])))
    B=slim(B)
    for m in re.findall(r'href="(/[^"#]*)["#]',B):assert m.endswith('/'),m
    open('/home/claude/pages/p_permit-software-grants.html','w',encoding='utf-8').write(B);print('grants page',len(B.encode()),'bytes')
L=json.load(open('/home/claude/map2/final.json'))
FAM=[('Accela',r'^Accela'),('AMANDA',r'AMANDA'),('CentralSquare or TRAKiT',r'TRAKiT|^CentralSquare'),('Citizenserve',r'^Citizenserve'),('GeoTMS',r'^GeoTMS'),('Hansen or Infor',r'Hansen|^Infor'),('iWorQ',r'iWorQ'),('KIVA',r'KIVA'),('OpenGov or ViewPermit',r'^OpenGov|ViewPermit'),('PERMITS Plus',r'(?i)permits plus'),('PG Govern',r'^PG'),('POSSE',r'POSSE'),('Tidemark',r'Tidemark'),('Paper or PDF forms',r'^(Paper|PDF)'),('A system the office built',r'built|mainframe|the city.s older')]
def fam(w):return next((n for n,r in FAM if re.search(r,w)),'Another system')
def switches():
    R=sorted([d for d in L if d['was']],key=lambda d:(d['pop'] or 10**9,d['g']));n=len(R);o='';bs=set();ns=set()
    for d in R:
        b,w=fam(d['was']),d['grp'];bs.add(b);ns.add(w);k='1' if d['pop'] and d['pop']<10000 else '2' if d['pop'] and d['pop']<50000 else '3' if d['pop'] and d['pop']<250000 else '4' if d['pop'] else 's'
        t=d['since'] or 'No date found';who=f"{d['pop']:,} people" if d['pop'] else 'State office'
        o+=f'<tr data-b="{E_(b)}" data-n="{E_(w)}" data-z="{k}"><td><b>{E_(d["g"])}'+('' if d['k']=='State' else ', '+d['s'])+f'</b><small>{who}</small><td>{E_(d["was"])}<td>{E_(d["sw"])}'+(f'<small>{E_(d["cost"])}</small>' if d['cost'] else '')+f'<td>{E_(t)}<td>'+''.join(A(E_(a),u) for a,u in d['src'][:2])
    opt=lambda a:''.join(f'<option value="{E_(v)}">{E_(t)}</option>' for v,t in a)
    last=lambda s:sorted(s,key=lambda x:(x.startswith(('Another','A system','Paper','Other','Built')),x.lower()))
    F='<div class="sf"><label>They used to have<select id="wb"><option value="">Anything</option>'+opt((x,x) for x in last(bs))+'</select></label><label>They have now<select id="wn"><option value="">Anything</option>'+opt((x,x) for x in last(ns))+'</select></label><label>Size<select id="wz">'+opt([('','Any size'),('1','Under 10,000 people'),('2','10,000 to 50,000'),('3','50,000 to 250,000'),('4','Over 250,000'),('s','State offices')])+'</select></label></div><p id="wc" role="status">'+f'All {n} places.</p>'
    J="""var t=document.getElementById('wt'),R=Array.prototype.slice.call(t.tBodies[0].rows),q=function(i){return document.getElementById(i).value},go=function(){var b=q('wb'),n=q('wn'),z=q('wz'),k=0;R.forEach(function(r){var y=(!b||r.dataset.b===b)&&(!n||r.dataset.n===n)&&(!z||r.dataset.z===z);r.hidden=!y;if(y)k++});document.getElementById('wc').textContent=b||n||z?k?k+(k===1?' place fits.':' places fit.'):'No place fits all of that. Take one choice away.':'All '+R.length+' places.';t.parentNode.hidden=!k};['wb','wn','wz'].forEach(function(i){document.getElementById(i).addEventListener('change',go)});go()"""
    C=TCSS+'''#sww{max-width:1232px;margin:0 auto}.sf{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:14px;background:#c4e6d5;border-radius:8px;padding:18px 20px}.sf label{font:700 16px/1.35 var(--ps);color:#1d2170}.sf select{display:block;width:100%;margin-top:6px;font-family:var(--ps);font-weight:500;font-size:17px;line-height:1.35;color:#1d2170;background:#ffe14d;border:3px solid #1d2170;border-radius:6px;padding:9px 10px;min-height:50px}.sf select:focus-visible{outline:4px solid #1d2170;outline-offset:2px}#wc{font:800 20px/1.3 var(--ps);margin:22px 0 8px}#sww small{display:block;font-size:15px;line-height:1.4;font-weight:500;margin-top:2px}#sww tr[hidden]{display:none}#sww td a{display:block;padding:3px 0;font-weight:700;color:#1d2170}#sww td:nth-child(3){font-weight:800}@media(min-width:761px){#sww td:nth-child(1){width:19%}#sww td:nth-child(2){width:20%}#sww td:nth-child(3){width:24%}#sww td:nth-child(5){width:17%}}
@media(max-width:760px){.sf{grid-template-columns:1fr}#sww thead{display:none}#sww tr{display:block;padding:14px 0;border-bottom:3px solid #1d2170}#sww tr[hidden]{display:none}#sww tbody td{display:block;width:auto;border:0;padding:0 0 7px}#sww td:first-child{font-size:19px}#sww td:nth-child(2):before{content:"Before: ";font-weight:800}#sww td:nth-child(3):before{content:"Now: "}#sww td:nth-child(4):before{content:"When: ";font-weight:800}}'''
    T='<!-- wp:html -->\n<style>'+C+'</style>\n<div id="sww">'+F+'<div><figure class="fg"><table class="gt5" id="wt"><thead><tr>'+''.join(f'<th scope="col">{x}</th>' for x in('Place','Before','Now, with the price or grant','When','Read it yourself'))+f'</tr></thead><tbody>{o}</tbody></table></figure></div></div>\n<script>(function(){{{plain(J,"permit-software-switches",True)}}})();</script>\n<!-- /wp:html -->'
    B=page('Who changed permit software?',f'{n} offices that left one system for another, left paper, or are about to. See the old one, the new one, when it happened and the record. Then call the one most like yours.',
     grp(T,size='1232px',bot='80px')+'\n\n'+
     grp(h('Ask them these five things')+'\n\n'+ls(['What made you start looking?','Which old records moved, and which did you leave behind?','How long did you run both systems?','What did you pay that was not in the contract?','What would you do in a different order next time?'],True)+'\n\n'+btns([('Print 19 more questions','/software-reference-check-questions/'),('Find money for a new system','/permit-software-grants/')]),bg='secondary')+'\n\n'+
     grp(h('Before you quote this list')+'\n\n'+ls([
      '<strong>A switch is not a grade.</strong> Products get retired, contracts end and states step in. The records rarely say why an office moved.',
      '<strong>It is not a score.</strong> We list what we could prove, so do not count wins and losses.',
      '<strong>Some of it is old.</strong> "In a 2002 federal survey" and "in a 2007 state guide" tell you what the office ran back then. There may have been another system in between.',
      '<strong>Planned is not done.</strong> Read the "When" column before you say that a place has moved.',
      '<strong>Prices differ in kind.</strong> Some cover one year and some cover ten. A grant is what the state gave, not the full price.',
      f'We checked these on {D}. Links marked Citizen Portal and Civic IQ are not official. The number of people is from the 2020 Census.'])+'\n\n'+btns([('See them on the map','/permit-software-map/'),('Fix or add a place','/contact/')])))
    B=lean2(B)
    for m in re.findall(r'href="(/[^"#]*)["#]',B):assert m.endswith('/'),m
    open('/home/claude/pages/p_permit-software-switches.html','w',encoding='utf-8').write(B);print('switches page',len(B.encode()),'bytes',n,'places')
def lean2(B):
    """Same idea as slim() in kit2, for a page whose tool is not #tk."""
    K=r'<!-- wp:(?:paragraph|heading|list)(?: [^\n]*?)? -->\n(?:<p[ >]|<h[23][ >]|<[uo]l[ >])(?:(?!<!-- /?wp:(?!list-item)).)*?<!-- /wp:(?:paragraph|heading|list) -->'
    i=B.index('</script>');T=B[i:]
    def one(m):
        t=re.sub(r'<!-- /?wp:[^\n]*?-->\n?','',m.group(0));return '<!-- wp:html -->\n'+re.sub(r'\n\s*\n+','\n',t).strip()+'\n<!-- /wp:html -->'
    return B[:i]+re.sub(K+r'(?:\s*'+K+')*',one,T,flags=re.S)
if __name__=='__main__':
    grants();switches()
