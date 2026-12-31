# The portfolio page (page 636). Kyle asked for it on December 31, 2026, and the same day for the building film to move here from the home page.
# python3 portfolio.py writes p_portfolio.html. Facts about Kyle: only what he approved for the site (see the handoff notes).
import sys,hashlib,re
sys.path.insert(0,'/home/claude/pages');sys.path.insert(0,'/home/claude/redesign')
R='/home/claude/redesign/';PH='/wp-content/uploads/2026/12/g3c-photo-';U='/wp-content/uploads/2026/12/g3c-film-';PACK='https://kylemcdougle.github.io/ai-maturity-tool/media/g3c-film-'
js=open(R+'film.min.js').read();assert '<' not in js and '&' not in js and ']]>' not in js
G1='linear-gradient(90deg,rgba(6,7,24,.90) 0,rgba(6,7,24,.86) 18%,rgba(6,7,24,.78) 30%,rgba(6,7,24,.60) 41%,rgba(6,7,24,.34) 51%,rgba(6,7,24,.13) 60%,rgba(6,7,24,.03) 68%,rgba(6,7,24,0) 74%)';G2='linear-gradient(0deg,rgba(6,7,24,.95) 0,rgba(6,7,24,.86) 36%,rgba(6,7,24,.42) 54%,rgba(6,7,24,0) 70%)'
FILM=f'''#page{{position:relative}}#pf{{position:relative;z-index:2}}
#tour{{position:relative;z-index:0;isolation:isolate;background:#090b26;color:#fff}}
#tour *{{box-sizing:border-box}}#tourbg{{position:sticky;top:71px;width:100%;height:calc(100vh - 71px);height:calc(100lvh - 71px);margin-bottom:calc(71px - 100vh);margin-bottom:calc(71px - 100lvh);z-index:0;pointer-events:none;overflow:hidden}}
#tourcv{{position:absolute;inset:0;width:100%;height:100%;display:block;background:url({U}hero.webp) 62% 45%/cover}}#tourbg::after{{content:"";position:absolute;inset:0;background:{G1}}}
#tour .stop{{position:relative;z-index:1;padding:0 24px}}
#tour .slip{{position:sticky;top:71px;min-height:calc(100vh - 71px);min-height:calc(100svh - 71px);display:flex;flex-direction:column;justify-content:center;align-items:flex-start;width:min(46vw,650px);margin-left:max(0px,calc(50vw - 640px));padding:20px 0 28px}}
#page #tour h1,#page #tour h2{{color:#fff}}#page #tour h1{{font-size:clamp(42px,min(4.4vw,9vh),74px);line-height:1.04;margin:0 0 22px}}#page #tour h2{{font-size:clamp(38px,4.7vw,72px);line-height:1.02;margin:0 0 18px}}
#tour p{{font-size:clamp(19px,1.55vw,23px);line-height:1.5;margin:0 0 22px;max-width:38ch;font-weight:500;color:#fff}}#tour p.hint{{font-size:17px;font-weight:700;margin:22px 0 0;color:#ffe14d}}
#tour .go{{display:flex;flex-wrap:wrap;gap:12px;margin:0}}#tour .b{{font:800 18px/1.2 var(--ps);background:#ffe14d;color:#1d2170;border:3px solid #ffe14d;border-radius:6px;padding:15px 22px;text-decoration:none;min-height:56px}}#tour .b.o{{background:rgba(9,11,38,.45);color:#fff;border-color:#fff}}#tour .b:hover{{background:#d9342a;border-color:#d9342a;color:#fff}}#tour .b:active{{transform:translateY(3px)}}#page #tour :focus-visible{{outline-color:#ffe14d}}
#tour.flat #tourbg,#tour.flat .hint{{display:none}}#tour.flat .stop{{min-height:0!important;background:{G1},var(--p) 62% 45%/cover}}#tour.flat .slip{{position:relative;top:0;min-height:max(70vh,460px)}}
@media(max-width:1200px){{#tourbg::after{{background:linear-gradient(90deg,rgba(6,7,24,.90) 0,rgba(6,7,24,.82) 44%,rgba(6,7,24,.58) 56%,rgba(6,7,24,0) 80%)}}}}
@media(max-width:899px){{#tourbg::after{{background:{G2}}}#tour .stop{{display:flex;flex-direction:column;justify-content:flex-end;padding:0 20px}}#tour .slip{{position:sticky;top:auto;bottom:0;min-height:0;width:100%;max-width:560px;margin:0 auto;padding:22px 0 30px}}
#page #tour h1{{font-size:clamp(34px,10vw,56px);margin-bottom:12px}}#page #tour h2{{font-size:clamp(32px,9.2vw,50px);margin-bottom:10px}}#tour p{{font-size:18px;line-height:1.42;margin-bottom:16px}}#tour p.hint{{margin:16px 0 0;font-size:16px}}#tour .b{{min-height:52px;padding:13px 18px;font-size:17px}}
#tour.flat .stop{{background:{G2},var(--q) 50% 30%/cover}}#tour.flat .slip{{min-height:max(76vh,480px);justify-content:flex-end;bottom:auto}}}}
@media(max-width:1000px) and (max-height:560px){{#tourbg::after{{background:linear-gradient(0deg,rgba(6,7,24,.92) 0,rgba(6,7,24,.72) 60%,rgba(6,7,24,.62) 100%)}}}}
@media(max-aspect-ratio:86/100){{#tourcv{{background:url({U}hero-tall.webp) 50% 30%/cover}}}}
@media print{{#tour{{background:#fff}}#tourbg,#tour .go,#tour .hint{{display:none}}#tour .stop{{min-height:0!important;background:none!important}}#tour .slip{{position:static;min-height:0;width:auto;margin:0;padding:6px 0;opacity:1!important}}#page #tour :is(h1,h2,p){{color:#1d2170}}#page #tour h1{{font-size:34px}}#page #tour h2{{font-size:20px;margin:0 0 4px}}#tour p{{font-size:16px;margin:0;max-width:none}}#pf .hd,#page #pf h2{{break-after:avoid;break-inside:avoid}}#page #pf a.b{{background:none;color:#1d2170;border:2px solid #1d2170;padding:6px 10px}}#page>.wp-block-group{{display:none}}}}'''
PF=open('/home/claude/pages/portfolio.css').read()
def stop(n,h,title,body,tag='h2',i=''):
    return f'<section class="stop"{i} style="--p:url({U}{n}.webp);--q:url({U}{n}-tall.webp);min-height:{h}vh"><div class="slip"><{tag}>{title}</{tag}>{body}</div></section>'
a=lambda t,u,o='':f'<a class="b{o}" href="{u}">{t}</a>'
TOUR=f'<div id="tour" data-name="Kyle McDougle" data-wide="{PACK}wide.bin" data-tall="{PACK}tall.bin" data-stamp="{U}stamp.png"><div id="tourbg" aria-hidden="true"><canvas id="tourcv"></canvas></div>'+''.join([
stop('hero',125,'Kyle McDougle: things I have built','<p>I work where government, software and AI meet. This site is my portfolio. Every tool on it is live and free, so try one.</p><div class="go">'+a('See the projects','#projects')+a('Contact me','/contact/',' o')+'</div><p class="hint">Or scroll to see how I build.</p>','h1'),
stop('wait',122,'It starts with a problem','<p>A blank page. A long wait. A file that no one reads. I pick the problem, the reader and the rules.</p>'),
stop('rules',122,'Then, the groundwork','<p>Claude, an AI tool, does much of the research, code and first drafts.</p>'),
stop('work',122,'Facts hold it up','<p>Facts link to their source, so anyone can check them.</p>'),
stop('class',122,'Then, the inspection','<p>Tools are tested at phone and computer width before they go up.</p>'),
stop('lunch',122,'Then, the upkeep','<p>A weekly check looks for broken links, old facts and bugs.</p>'),
stop('done',210,'Approved','<p>Ten projects are open. Pick the kind of work you care about.</p><div class="go">'+a('Advising','#advising')+a('Sales','#sales')+a('AI and products','#products')+'</div>')])+'</div>'
FACTS=[('Now','Senior consultant at Gartner, state and local government'),('Focus','Licensing, permitting, vendor oversight and AI advice'),('Service','Captain, Army National Guard'),('School','MBA. USC alumnus.')]
# section: id, color, heading, line, then (address, picture, name, the problem, what I built, what it shows)
S=[('advising','#ffe14d','Consulting and advising','Turn a messy problem into a plan a team can act on.',[
('/permit-software-rfp-builder/','rfp','RFP builder','It is hard to write a software request from a blank page.','You pick what you need and add your numbers. It writes a request you can download.','Requirements, buying rules and plain writing.'),
('/software-contract-checklist-government/','contract','Contract check','It is easy to sign a contract with no price ceiling and no way out.','Answer 26 plain questions. Get a list of what to fix first. It draws on a $96 million licensing project.','Contract risk and vendor oversight.'),
('/permit-system-lessons-learned/','clip','Lessons from nine real projects','Official project reviews run long, and few people have time for them.','Ten lessons from nine official reviews. Five questions point you to the ones you need.','Research and keeping a project on track.')]),
('sales','#c4e6d5','Sales and accounts','Know the market, the buyer and what the buyer has to prove.',[
('/permit-software-map/','town','Who uses what','It is hard to see which government runs which permit software.','A map of 124 governments and their software, with a link to an official page for each.','Market research and account planning.'),
('/government-rfp-finder/','bids','Open bid finder','Open bids are spread across many websites.','Say what your company does. It sorts open city, county and state bids by how well they fit.','Finding and sorting leads.'),
('/council-memo-permit-software/','letter','Council memo builder','A buyer often needs a vote before a purchase.','Fill in the blanks. Get a one-page memo that answers five questions a council is likely to ask.','Building the business case with a buyer.')]),
('products','#bcd4ff','AI and products','Take an idea all the way to something people can open and use.',[
('/ai-maturity-assessment-tool/','learn','AI maturity assessment','An agency hears a lot about AI and does not know where it stands.','Answer 13 questions. Get a score in six areas and see what to work on first.','AI advice and product design.'),
('/permit-report-card/','laptop','Permit report card','Permit data often sits in an export that no one reads.','Drop in the file and get a one-page report. The file never leaves your computer.','Data work, testing and privacy.'),
('/permit-wait-times/','lot','Permit wait times','People ask how long a permit takes, and guess.','I had 7,632 public records from 14 places counted and ranked.','Public data and clear charts.'),
('/please-take-a-number/','counter','Please take a number','Permits are a dry subject.','A pixel art game about a day behind the permit counter.','Story, humor and getting people to care.')])]
li=lambda u,i,n,p,w,s:f'<li><a class="im" href="{u}" tabindex="-1" aria-hidden="true"><img src="{PH}{i}.webp" alt="" width="800" height="450" loading="lazy" decoding="async"></a><div class="tx"><h3>{n}</h3><p><b>The problem:</b> {p}</p><p><b>What I built:</b> {w}</p><p class="s"><b>What it shows:</b> {s}</p><a class="b" href="{u}" aria-label="Try it: {n}">Try it</a></div></li>'
sec=lambda i,k,h,p,l:f'<section class="cp" id="{i}" style="--k:{k}"><div class="w"><div class="hd"><h2>{h}</h2><p>{p}</p></div><ul class="g{" four" if len(l)==4 else ""}">'+''.join(li(*x) for x in l)+'</ul></div></section>'
ME='<section class="me" id="projects"><div class="w"><dl>'+''.join(f'<div><dt>{t}</dt><dd>{x}</dd></div>' for t,x in FACTS)+'</dl></div></section>'
HIRE='<section class="cp" style="--k:#ffffff"><div class="w two"><div><h2>Hiring? Let us talk.</h2></div><div><p style="margin:0">Tell me about the role or the problem you need solved. You can also write to <a href="mailto:g3c@g3c.io?subject=Your%20portfolio">g3c@g3c.io</a>.</p><div class="bt"><a class="b" href="/contact/">Contact me</a><a class="b" href="/calendar/">Schedule a chat</a><a class="b" href="/about/">About me</a></div><p class="nt">G3C is my own project. The views here are mine. They are not the views of Gartner, the Army or the National Guard.</p></div></div></section>'
MORE='<section class="cp" style="--k:#cfc2ff"><div class="w two"><div><h2>There is more</h2></div><div><p style="margin:0">These ten are a sample. The site also has guides, courses, a podcast and more games.</p><div class="bt"><a class="b" href="/free-tools/">See all the tools</a><a class="b" href="/briefs/">Read the briefs</a><a class="b" href="/briefs/dark-history-of-permits/#listen">Hear the podcast</a></div></div></div></section>'
LD='<script type="application/ld+json">{"@context":"https://schema.org","@type":"ProfilePage","mainEntity":{"@type":"Person","name":"Kyle McDougle","url":"https://g3c.io/portfolio/","description":"Works where government, software and AI meet.","knowsAbout":["Government licensing and permitting","Vendor oversight","AI in government"]}}</script>'
def body():
    return '<style>'+FILM+'\n'+PF+'</style>\n'+TOUR+'\n<noscript><style>#tour .stop{min-height:70vh!important;background:linear-gradient(rgba(9,11,38,.7),rgba(9,11,38,.7)),var(--p) center/cover}#tourbg,#tour .hint{display:none!important}</style></noscript>\n<script>'+js+'</script>\n<div id="pf">'+ME+''.join(sec(*s) for s in S)+MORE+HIRE+'</div>\n'+LD
def page():
    old=open('/home/claude/pages/portfolio.shell.html').read()   # the WordPress wrapper: header, sign-up box and footer
    return old.replace('@@BODY@@',body())
if __name__=='__main__':
    t=page();open('/home/claude/pages/p_portfolio.html','w').write(t);print('portfolio',len(t.encode()),hashlib.sha256(t.encode()).hexdigest())
