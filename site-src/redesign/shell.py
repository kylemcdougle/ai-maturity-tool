import hashlib,json
U='/wp-content/uploads/2026/12/'
IDS={'sky':[319,277,278,83,86,87,88,89,132,133,141,142,426,427],'mint':[111,112,103,104,105,106,107,108,109],'pink':[113,92,93,94,37,364],'gold':[119,120,121,122,123,125],'lilac':[22,28,26,25]}
PA={319:'brief',23:'ai',277:'software-map',278:'market',90:'tools',91:'mail',92:'desk',93:'stampgame',94:'quiz',364:'mail',103:'cloud',104:'ai',105:'aiwork',106:'aigov',107:'projects',108:'cert',109:'cert',110:'ready',112:'videos',118:'rfp',83:'deadline',86:'demo',87:'contract',88:'cost',89:'fees',119:'forum',120:'market',121:'projects',122:'deadline',123:'desk',125:'ai',28:'services',22:'about',26:'contact',25:'calendar'}
pa=lambda:'\n'.join(f'body.page-id-{i}{{--art:url({U}g3c-scene-{n}.webp)}}' for i,n in PA.items() if n!='tools')
ART={'canary':('tools','665/665'),'sky':('wait','1000/900'),'mint':('learn','544/682'),'pink':('play','642/584'),'gold':('hero','1000/659'),'ink':('hero','1000/659')}
sel=lambda k:','.join(f'body.page-id-{i}' for i in IDS[k])
ART_MAP='body.page-id-133'
CSS=f'''@import url("https://fonts.googleapis.com/css2?family=Dela+Gothic+One&family=Public+Sans:wght@400;500;700;800&display=swap");
:root,body{{--g-ink:#1d2170;--g-canary:#ffe14d;--g-pink:#ffa9c9;--g-mint:#c4e6d5;--g-sky:#bcd4ff;--g-gold:#ffb84d;--g-red:#d9342a;--copy:#ffe14d;--tint:#fff8d1;--band:var(--copy);--on:#1d2170;--art:url({U}g3c-walk-tools.webp);
--dela:"Dela Gothic One","Arial Black",Impact,sans-serif;--ps:"Public Sans",Arial,sans-serif;
--wp--preset--color--contrast:#1d2170;--wp--preset--color--secondary:#ffffff;--wp--preset--color--accent-2:var(--tint);--wp--preset--color--base:var(--band);--wp--preset--color--primary:var(--copy);--wp--preset--font-family--body:var(--ps);--wp--preset--font-family--poppins:var(--ps)}}
{sel('sky')}{{--copy:#bcd4ff;--tint:#eaf1ff;--art:url({U}g3c-walk-wait2.webp)}}
{sel('mint')}{{--copy:#c4e6d5;--tint:#edf8f2;--art:url({U}g3c-walk-learn.webp)}}
{sel('pink')}{{--copy:#ffa9c9;--tint:#ffeaf2;--art:url({U}g3c-walk-play.webp)}}
{sel('gold')}{{--copy:#ffb84d;--tint:#fff1db;--art:url({U}g3c-walk-hero.webp)}}
{sel('lilac')},body.error404{{--copy:#cfc2ff;--tint:#f3efff}}
body.parent-pageid-319{{--copy:#bcd4ff;--tint:#eaf1ff;--art:url({U}g3c-scene-brief.webp)}}body.parent-pageid-113{{--copy:#ffa9c9;--tint:#ffeaf2;--art:url({U}g3c-walk-play.webp)}}
{ART_MAP}{{--art:url({U}g3c-walk-map.webp)}}
{pa()}
body.error404{{--art:url({U}g3c-scene-lost.webp)}}
html{{scroll-behavior:smooth;scroll-padding-top:84px}}@media(prefers-reduced-motion:reduce){{html{{scroll-behavior:auto}}}}
body{{background:#fff;color:#1d2170;font-family:var(--ps);-webkit-font-smoothing:antialiased}}
#siteWrapper{{background:#fff;overflow:visible!important}}#siteWrapper,#siteWrapper *{{box-sizing:border-box;letter-spacing:normal}}
#page h1,#page h2{{font-family:var(--dela);font-weight:400;letter-spacing:-.012em;text-wrap:balance}}#page h3,#page h4{{font-family:var(--ps);font-weight:800;letter-spacing:-.01em}}
#page p,#page li,#page td,#page th,#page label,#page input,#page button,#page select,#page textarea,#page dt,#page dd{{font-family:var(--ps)}}
#page a:not([class]){{color:inherit;text-decoration-thickness:2px;text-underline-offset:3px;text-decoration-color:#d9342a}}#page a:not([class]):hover{{background:#ffe14d}}
#page :is(p,.wp-block-list li,td,h3) a:not([class]){{text-decoration-line:underline!important}}
#page :focus-visible{{outline:4px solid #d9342a;outline-offset:3px}}
#page .wp-block-button__link{{border-radius:6px!important;font-weight:800;background:#1d2170;color:#fff;border:0;transition:transform .08s}}#page .wp-block-button__link:hover{{background:#d9342a!important;color:#fff!important}}#page .wp-block-button__link:active{{transform:translateY(3px)}}
#page .wp-block-image img{{border-radius:8px!important}}
#page .wp-block-table table{{border-collapse:collapse;border:0}}#page .wp-block-table th{{text-align:left;border:0;border-bottom:3px solid #1d2170;padding:10px 12px 10px 0;font-weight:800}}#page .wp-block-table td{{border:0;border-bottom:1px solid #b9c0e4;padding:12px 12px 12px 0;vertical-align:top}}
/* page opener: one colored copy of the form, torn along the bottom */
body:not(.home) #page>.wp-block-group:first-child{{position:relative;z-index:1;background:var(--copy)!important;color:var(--on)!important;padding-top:64px!important;padding-bottom:92px!important;margin-bottom:-13px;-webkit-mask:radial-gradient(circle at 50% 100%,#0000 7.5px,#000 8px) 50% 100%/28px 100% repeat-x;mask:radial-gradient(circle at 50% 100%,#0000 7.5px,#000 8px) 50% 100%/28px 100% repeat-x}}
body:not(.home) #page>.wp-block-group:first-child h1{{color:var(--on)!important}}body:not(.home) #page>.wp-block-group:first-child .wp-block-image{{display:none}}
body:not(.home) #page>.wp-block-group:nth-child(2){{padding-top:72px!important}}
@media(min-width:1000px){{body:not(.home) #page>.wp-block-group:first-child{{min-height:500px;display:flex;flex-direction:column;justify-content:center}}body:not(.home) #page>.wp-block-group:first-child>*{{width:100%;max-width:1232px!important;padding-right:min(47vw,590px)}}
body:not(.home) #page>.wp-block-group:first-child::after{{content:"";position:absolute;width:min(44vw,560px);top:30px;bottom:34px;right:max(24px,calc(50vw - 616px));background:var(--art) right bottom/contain no-repeat;pointer-events:none;padding:0}}}}
@media(max-width:999px){{body:not(.home) #page>.wp-block-group:first-child{{padding-top:40px!important;padding-bottom:286px!important}}body:not(.home) #page>.wp-block-group:first-child::after{{content:"";position:absolute;height:240px;left:24px;right:24px;bottom:30px;background:var(--art) left bottom/contain no-repeat;pointer-events:none}}}}
/* lists that fill themselves */
#page .g3list .wp-block-post-template{{display:grid;grid-template-columns:repeat(auto-fill,minmax(min(100%,300px),1fr));gap:40px 32px;padding:0;margin:0;list-style:none}}#page .g3list li{{margin:0!important;width:auto!important}}
#page .g3list .wp-block-post-featured-image{{margin:0 0 16px}}#page .g3list img{{border-radius:8px;display:block;width:100%;height:auto;aspect-ratio:1200/630;object-fit:cover}}#page .g3list h3{{font-size:24px;line-height:1.25;margin:0 0 8px}}#page .g3list p{{font-size:17px;line-height:1.5;margin:0}}#page .g3list .wp-block-post-date{{font-size:15px;font-weight:700;margin-top:8px}}
/* sign-up */
#page .wp-block-jetpack-subscriptions input[type=email]{{border:3px solid #1d2170!important;border-radius:6px!important;background:#fff!important;color:#1d2170!important;font:500 18px var(--ps)!important;min-height:58px}}#page .wp-block-jetpack-subscriptions button{{border-radius:6px!important;background:#1d2170!important;color:#fff!important;font:800 18px var(--ps)!important;min-height:56px;padding:0 28px!important}}#page .wp-block-jetpack-subscriptions button:hover{{background:#d9342a!important}}
/* top bar */
#g3h{{position:sticky;top:0;z-index:60;background:#fff;color:#1d2170;border-bottom:3px solid #1d2170;font:700 16px/1.2 var(--ps)}}.admin-bar #g3h{{top:32px}}
div:has(>#g3h){{position:sticky;top:0;z-index:60;margin:0!important;max-width:none!important;padding:0!important}}
#g3h *{{box-sizing:border-box}}#g3h .in{{max-width:1280px;margin:0 auto;padding:0 24px;height:68px;display:flex;align-items:center;gap:20px}}
#g3h .lg{{font:400 24px/1 var(--dela);background:#1d2170;color:#ffe14d;padding:9px 12px 10px;border-radius:5px;text-decoration:none;margin-right:auto}}#g3h .lg:hover{{background:#d9342a;color:#fff}}
#g3h ul{{list-style:none;margin:0;padding:0}}#g3h nav>ul{{display:flex;align-items:center;gap:2px}}#g3h li{{margin:0;position:relative}}
#g3h a{{color:inherit;text-decoration:none}}#g3h nav>ul>li>a,#g3h summary{{display:block;padding:12px;border-radius:5px;cursor:pointer;list-style:none;white-space:nowrap}}#g3h summary::-webkit-details-marker{{display:none}}#g3h summary::after{{content:"";display:inline-block;width:7px;height:7px;border:solid currentColor;border-width:0 2.5px 2.5px 0;transform:rotate(45deg) translate(-2px,-2px);margin-left:9px}}#g3h details[open] summary::after{{transform:rotate(225deg) translate(-3px,-3px)}}
#g3h nav>ul>li>a:hover,#g3h summary:hover,#g3h details[open]>summary{{background:var(--c,#ffe14d)}}
#g3h details>ul{{position:absolute;top:calc(100% + 14px);left:-8px;width:310px;background:var(--c);border:3px solid #1d2170;border-radius:0 0 8px 8px;padding:10px;-webkit-mask:none}}#g3h details>ul a{{display:block;padding:8px 12px;border-radius:4px}}#g3h details>ul a:hover{{background:#fff}}#g3h small{{display:block;font:500 14px/1.35 var(--ps);margin-top:2px}}
#g3h details>ul.two{{width:640px;display:grid;grid-template-columns:1fr 1fr;align-items:start}}#g3h li:nth-last-child(-n+3) details>ul{{left:auto;right:-8px}}
#g3h .mail>a{{background:#d9342a!important;color:#fff;margin-left:8px;padding:12px 18px!important}}#g3h .mail>a:hover{{background:#1d2170!important}}
#g3h .mb{{display:none;font:inherit;background:#ffe14d;color:#1d2170;border:3px solid #1d2170;border-radius:6px;padding:9px 14px;min-height:44px;cursor:pointer}}
#g3h :focus-visible{{outline:4px solid #d9342a;outline-offset:2px}}
@media(max-width:1180px){{#g3h .mb{{display:block}}#g3h nav{{display:none;position:absolute;left:0;right:0;top:100%;background:#fff;border-bottom:3px solid #1d2170;max-height:calc(100vh - 71px);max-height:calc(100dvh - 71px);overflow:auto;padding:10px 24px 28px}}#g3h.open nav{{display:block}}#g3h nav>ul{{display:block}}#g3h nav>ul>li>a,#g3h summary{{font-size:20px;padding:15px 12px}}#g3h details>ul,#g3h details>ul.two{{position:static;display:block;width:auto;border-radius:6px;margin:2px 0 10px}}#g3h .mail>a{{margin:12px 0 0;text-align:center}}}}
.screen-reader-text+#siteWrapper{{margin-top:0}}
/* footer */
#g3f{{position:relative;z-index:3;background:#1d2170;color:#fff;font:500 17px/1.5 var(--ps);padding:84px 24px 40px;margin-top:-13px;-webkit-mask:radial-gradient(circle at 50% 0,#0000 7.5px,#000 8px) 50% 0/28px 100% repeat-x;mask:radial-gradient(circle at 50% 0,#0000 7.5px,#000 8px) 50% 0/28px 100% repeat-x}}
#g3f *{{box-sizing:border-box}}#g3f .in{{max-width:1232px;margin:0 auto}}#g3f .big{{font:400 clamp(54px,12.6vw,176px)/.95 var(--dela);color:#ffe14d;margin:0 0 44px;letter-spacing:-.02em}}
#g3f .c{{display:grid;grid-template-columns:repeat(auto-fit,minmax(170px,1fr));gap:32px}}#g3f h2{{font:800 17px/1.3 var(--ps);margin:0 0 10px;color:#ffe14d}}#g3f ul{{list-style:none;margin:0;padding:0}}#g3f a{{color:#fff;text-decoration:none;display:inline-block;padding:4px 0}}#g3f a:hover{{text-decoration:underline;text-decoration-color:#ffe14d;text-underline-offset:4px}}#g3f :focus-visible{{outline:4px solid #ffe14d;outline-offset:2px}}#g3f .s{{margin:44px 0 0;padding-top:20px;border-top:2px solid #5359a8;font-size:15px;max-width:none}}
@media print{{#g3h,#g3f{{display:none}}}}'''
NAV=[('Run your office','#ffe14d',[('Start with your job','/start-here/','Six desks, and what to do first'),('Permit report card','/permit-report-card/','Drop in your export, get one page'),('Messages to applicants','/permit-email-templates/','Tick what is missing, get the email'),('Checklist maker','/permit-application-checklist-maker/','A handout with your name on it'),('Due dates and laws','/permit-shot-clock-laws/','19 states and a date counter'),('Staffing calculator','/permit-staffing-calculator/','How many people it really takes'),('Outage kit','/permit-system-outage-plan/','Five pages for when the system is down'),('Permit fees','/permit-fee-cost-recovery/','What one permit costs you'),('AI maturity tool','/ai-maturity-assessment-tool/','13 questions, six scores'),('All tools and workbooks','/free-tools/','Everything in one place')]),
('Buy software','#c4e6d5',[('Project checkup','/permit-system-lessons-learned/','Five questions for each stage'),('Readiness check','/readiness-check/','12 questions before you start'),('Council memo builder','/council-memo-permit-software/','One page, five answers'),('RFP builder','/permit-software-rfp-builder/','Pick your needs, download the request'),('Score a demo','/score-permitting-software-demo/','Make sellers show real work'),('Reference calls','/software-reference-check-questions/','19 things to ask another town'),('Five-year cost','/permitting-software-total-cost/','Year one is only the start'),('Contract check','/software-contract-checklist-government/','26 questions, then what to ask for'),('Licensing board plan','/licensing-board-system-plan/','Dates, hours and a motion'),('Who uses what','/permit-software-map/','124 governments and their software'),('Software companies','/permit-software-companies/','Owners, installers and news')]),
('Research','#bcd4ff',[('One-minute briefs','/briefs/','One idea, checked and explained'),('Lessons from real projects','/permit-system-lessons-learned/','Ten lessons from nine projects'),('Permit wait times','/permit-wait-times/','14 places, ranked with real records'),('State rules map','/business-friendly-states-map/','Which states have the heaviest rules'),('Deadline laws','/permit-shot-clock-laws/','What 19 states say about late permits'),('Bills to watch','/permit-bills-to-watch-2027/','Seven bills, read and explained'),('Find open RFPs','/government-rfp-finder/','Match your company to government bids')]),
('Learn','#cfc2ff',[('Courses and certificates','/learn/','Short, free and in plain words'),('Cloud words','/cloud-computing-terms-government/','For people who do not run servers'),('AI words','/ai-terms-government/','What it is and what it is not'),('Use AI at work','/using-ai-at-work-government/','What is safe and what to skip'),('AI rules, first 90 days','/ai-governance-checklist-government/','A starter plan for your office'),('Videos','/videos/','Very short ones')]),
('Play','#ffa9c9',[('Please take a number','/please-take-a-number/','Survive the permit counter'),('Desk Town','/desk-town/','Walk around a giant desk'),('Stamp or send back?','/stamp-or-send-back/','Sort forms against the clock'),('What kind of office are you?','/permit-office-quiz/','A quick quiz'),('Say it like a person','/games/say-it-like-a-person/','Translate ten permit letters')]),
('Forum','/forum/',None),('Company','#ffe14d',[('Services','/services/','How we help'),('About','/about/','Who we are'),('Contact','/contact/','Send us a note'),('Schedule a chat','/calendar/','Pick a time')])]
def nav():
    o=''
    for n,c,k in NAV:
        if k is None:o+=f'<li><a href="{c}">{n}</a></li>';continue
        o+=f'<li style="--c:{c}"><details name="g3m"><summary>{n}</summary><ul{" class=two" if len(k)>7 else ""}>'+''.join(f'<li><a href="{u}">{t}<small>{d}</small></a></li>' for t,u,d in k)+'</ul></details></li>'
    return o+'<li class="mail"><a href="/subscribe/">Get new tools by email</a></li>'
JS='''(function(){var h=document.getElementById('g3h');var b=h.querySelector('.mb');b.addEventListener('click',function(){var o=h.classList.toggle('open');b.setAttribute('aria-expanded',o);b.textContent=o?'Close':'Menu'});
var shut=function(k){Array.prototype.forEach.call(h.querySelectorAll('details[open]'),function(d){if(d!==k)d.removeAttribute('open')})};
document.addEventListener('click',function(e){var d=e.target.closest?e.target.closest('#g3h details'):null;shut(d)});
document.addEventListener('keydown',function(e){if(e.key==='Escape'){var d=h.querySelector('details[open]');if(d){shut();d.querySelector('summary').focus()}}});})();'''
assert '&&' not in JS and '<' not in JS
HEADER=f'<!-- wp:html -->\n<style>{CSS}</style>\n<header id="g3h"><div class="in"><a class="lg" href="/" aria-label="G3C home">G3C</a><button type="button" class="mb" aria-expanded="false" aria-controls="g3n">Menu</button><nav id="g3n" aria-label="Main"><ul>{nav()}</ul></nav></div></header>\n<script>{JS}</script>\n<!-- /wp:html -->'
def fcol(t,l):return f'<div><h2>{t}</h2><ul>'+''.join(f'<li><a href="{u}">{n}</a></li>' for n,u in l)+'</ul></div>'
FOOTER='<!-- wp:html -->\n<footer id="g3f"><div class="in"><p class="big">Next, please.</p><div class="c">'+''.join(fcol(n,[(t,u) for t,u,_ in k]) for n,c,k in NAV if k)+fcol('Say hello',[('g3c@g3c.io','mailto:g3c@g3c.io'),('X: @G3Cio','https://x.com/G3Cio'),('Instagram: g3c.io','https://www.instagram.com/g3c.io/'),('Forum','/forum/'),('New tools by email','/subscribe/')])+'</div><p class="s">G3C helps city, county and state teams fix permits and licenses. We write with help from AI and check facts against the sources we list. This is general information, not legal advice.</p></div></footer>\n<!-- /wp:html -->'
if __name__=='__main__':
    for n,t in(('header',HEADER),('footer',FOOTER)):
        open(n+'.html','w').write(t);print(n,len(t.encode()),hashlib.sha256(t.encode()).hexdigest())
