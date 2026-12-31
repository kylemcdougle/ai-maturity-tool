# Services, About, Contact and Schedule a chat: realistic pictures that stack as you scroll
import hashlib,re,sys
if '--old' not in sys.argv:sys.exit('STOP: the words on these four pages changed on the live site on December 31, 2026. Edit p_about.html, p_contact.html and p_calendar.html by hand, and services.py for What I do. This script would bring back the older words. Add --old only to see how they were built.')
U='/wp-content/uploads/2026/12/g3c-photo-'
P3D=open('/home/claude/redesign/p3d.min.js').read()
assert '<' not in P3D and '&' not in P3D
W='<!-- wp:group {"anchor":"siteWrapper","className":"site-wrapper","style":{"spacing":{"blockGap":"0"}},"fontFamily":"body","layout":{"type":"default"}} -->\n<div id="siteWrapper" class="wp-block-group site-wrapper has-body-font-family"><!-- wp:template-part {"slug":"header-53de97adeb14","area":"header","tagName":"div","className":"www-g3c-io-template-part","theme":"www-g3c-io"} /-->\n\n<!-- wp:group {"tagName":"main","anchor":"page","style":{"spacing":{"blockGap":"0"}},"layout":{"type":"default"}} -->\n<main id="page" class="wp-block-group">'
Z='</main>\n<!-- /wp:group -->\n\n<!-- wp:template-part {"slug":"footer","area":"footer","tagName":"div","className":"www-g3c-io-template-part","theme":"www-g3c-io"} /--></div>\n<!-- /wp:group -->'
CSS='''.g3w{position:relative;z-index:0;background:#090b26;color:#fff;margin-top:-13px}.g3w *{box-sizing:border-box}
.g3w .sec{position:relative;height:200vh;height:200lvh;margin-bottom:calc(71px - 100vh);margin-bottom:calc(71px - 100lvh)}.g3w .sec:last-child{margin-bottom:0;height:130vh;height:130lvh}
.g3w .pin{position:sticky;top:71px;height:calc(100vh - 71px);height:calc(100lvh - 71px);overflow:hidden;background:#090b26;display:flex;align-items:center;padding:24px 24px calc(100lvh - 100svh + 24px);box-shadow:0 -18px 50px rgba(6,7,24,.55)}
.g3w .pic{position:absolute;inset:0;background:var(--p) var(--x) var(--y)/cover}.g3w .pic::after{content:"";position:absolute;inset:0;z-index:1;background:linear-gradient(90deg,rgba(6,7,24,.92) 0,rgba(6,7,24,.87) 22%,rgba(6,7,24,.78) 36%,rgba(6,7,24,.55) 47%,rgba(6,7,24,.25) 58%,rgba(6,7,24,.06) 70%,rgba(6,7,24,0) 80%)}
.g3w .tx{position:relative;z-index:2;width:min(44vw,580px);margin-left:max(0px,calc(50vw - 640px))}
#page .g3w h2{color:#fff;font-size:clamp(36px,4.5vw,68px);line-height:1.03;margin:0 0 20px}#page .g3w :is(p,li){font-size:clamp(18px,1.4vw,20px);line-height:1.55;margin:0 0 18px;max-width:44ch;color:#fff;font-weight:500}#page .g3w ul{margin:0 0 20px;padding-left:22px}#page .g3w li{margin:0 0 10px}#page .g3w li::marker{color:#ffe14d}
#page .g3w a.b{display:inline-block;font:800 18px/1.2 var(--ps);background:#ffe14d;color:#1d2170;border:3px solid #ffe14d;border-radius:6px;padding:15px 22px;text-decoration:none;margin-top:6px}#page .g3w a.b:hover{background:#d9342a;border-color:#d9342a;color:#fff}#page .g3w a:not([class]):hover{color:#1d2170}#page .g3w :focus-visible{outline-color:#ffe14d}
@media(max-width:899px) and (min-height:501px){.g3w .pin{align-items:flex-end;padding:0 20px calc(100lvh - 100svh + 26px)}.g3w .pic{inset:0 0 auto;height:62%;background-position:var(--m) 50%;--x:var(--m)!important}.g3w .pic::after{background:linear-gradient(180deg,rgba(9,11,38,0) 0,rgba(9,11,38,.06) 38%,rgba(9,11,38,.62) 74%,#090b26 100%)}.g3w .tx{width:100%;max-width:560px;margin:0 auto}#page .g3w h2{font-size:clamp(31px,8.8vw,46px);margin-bottom:12px}#page .g3w :is(p,li){font-size:17px;line-height:1.45;margin-bottom:13px}#page .g3w li{margin-bottom:7px}}
@media(min-width:600px) and (max-width:899px) and (min-height:641px){.g3w .pic{height:76%}.g3w .tx{margin:0;max-width:640px}#page .g3w :is(p,li){font-size:20px}}
@media(max-height:600px),(max-width:899px) and (max-height:640px){.g3w .sec,.g3w .sec:last-child{height:auto;margin-bottom:0}.g3w .pin{position:relative;top:0;height:auto;min-height:max(330px,calc(100vh - 71px));padding-top:48px;padding-bottom:48px}}
@media(max-width:899px) and (min-height:501px) and (max-height:640px){.g3w .pin{min-height:520px;padding-top:90px}}
@media(prefers-reduced-motion:reduce){.g3w .sec,.g3w .sec:last-child{height:auto;margin-bottom:0}.g3w .pin{position:relative;top:0;height:auto;min-height:min(90vh,760px);padding-top:80px;padding-bottom:60px}}'''
def sec(pic,x,y,m,h,body):return f'<section class="sec" data-p="{pic}"><div class="pin"><div class="pic" aria-hidden="true" style="--p:url({U}{pic}.webp);--x:{x}%;--y:{y}%;--m:{m}%"></div><div class="tx"><h2>{h}</h2>{body}</div></div></section>'
b=lambda t,u:f'<a class="b" href="{u}">{t}</a>'
def flow(op,secs):
    j=f'<script>window.G3OP="{op}";</script><script>{P3D}</script>'
    return '<!-- wp:html -->\n'+(f'<style>{CSS}</style>\n<div class="g3w">'+''.join(secs)+'</div>\n' if secs else '')+j+'\n<!-- /wp:html -->'
def opener(h,p):return f'''<!-- wp:group {{"style":{{"spacing":{{"padding":{{"top":"150px","right":"24px","bottom":"64px","left":"24px"}},"blockGap":"28px"}}}},"backgroundColor":"primary","textColor":"secondary","layout":{{"type":"constrained","contentSize":"1100px"}}}} -->
<div class="wp-block-group has-secondary-color has-primary-background-color has-text-color has-background" style="padding-top:150px;padding-right:24px;padding-bottom:64px;padding-left:24px"><!-- wp:heading {{"level":1,"style":{{"typography":{{"fontSize":"clamp(34px, 5.2vw, 60px)","lineHeight":"1.12"}}}},"textColor":"secondary"}} -->
<h1 class="wp-block-heading has-secondary-color has-text-color" style="font-size:clamp(34px, 5.2vw, 60px);line-height:1.12">{h}</h1>
<!-- /wp:heading -->

<!-- wp:paragraph {{"style":{{"typography":{{"fontSize":"clamp(18px, 2.1vw, 22px)","lineHeight":"1.6"}}}}}} -->
<p style="font-size:clamp(18px, 2.1vw, 22px);line-height:1.6">{p}</p>
<!-- /wp:paragraph --></div>
<!-- /wp:group -->'''
def groups(slug):
    """top-level blocks of the live page's main area, unchanged"""
    t=open(f'/home/claude/live_{slug}.html').read();t=t[t.index('<main id="page"'):];t=t[t.index('>')+1:t.rindex('</main>')];o=[];d=0;st=0
    for m in re.finditer(r'<!-- (/?)wp:([a-z/-]+)([^>]*?)(/?) ?-->',t):
        if m.group(1):d-=1
        elif m.group(4)!='/':
            if d==0:st=m.start()
            d+=1
        if d==0:o.append(t[st:m.end()]) if m.group(1) else None
    return o
def save(slug,parts):
    t=W+'\n\n'.join(parts)+Z;open(f'/home/claude/pages/p_{slug}.html','w').write(t);print(slug,len(t.encode()),hashlib.sha256(t.encode()).hexdigest())
S=groups('services');A=groups('about');C=groups('contact');K=groups('calendar')
assert [len(x) for x in(S,A,C,K)]==[4,4,2,3],[len(x) for x in(S,A,C,K)]
# ---------------- Services. The four services are the four stages of a project, so each gets its own scene
tools=S[2]
for a,c in(('<a href="/readiness-check/">Check your readiness</a> in about four minutes','<a href="/council-memo-permit-software/">Write the council memo</a>, one page with five answers'),('<a href="/score-permitting-software-demo/">Score a demo</a> the same way for every vendor','<a href="/software-reference-check-questions/">Call the references</a> with 19 questions to ask another town')):
    assert a in tools;tools=tools.replace(a,c)
save('services',[S[0],flow('services',[
 sec('stakes',60,50,78,'Preparation before you buy','<p>Many agencies buy technology first and plan for improvement later. We help you map how the work gets done today, fix what you can now and decide what a new system must do.</p>'+b('Check your readiness','/readiness-check/')),
 sec('rfp',62,55,74,'RFP creation','<p>We help turn your needs into clear requirements and a request for proposal (RFP) that vendors can answer and your team can score.</p>'+b('Try the RFP builder','/permit-software-rfp-builder/')),
 sec('bids',60,60,62,'Vendor selection','<p>We help you set up fair scoring, run useful demos and compare proposals side by side. The decision stays with you.</p>'+b('Score a demo','/score-permitting-software-demo/')),
 sec('clip',64,62,72,'Risk oversight for large projects','<p>Once the project starts, we watch scope, schedule, cost and quality. You get a plain view of what is on track, what is not and what needs a decision.</p>'+b('Check a project','/permit-system-lessons-learned/'))]),tools,S[3]])
# ---------------- About
end=A[2];i=end.index('<!-- wp:heading');j=end.index('<!-- wp:buttons')
end=end[:i]+'<!-- wp:heading {"style":{"typography":{"fontSize":"clamp(26px, 3.6vw, 38px)","lineHeight":"1.2"}}} -->\n<h2 class="wp-block-heading" style="font-size:clamp(26px, 3.6vw, 38px);line-height:1.2">What are you working on?</h2>\n<!-- /wp:heading -->\n\n<!-- wp:paragraph {"style":{"typography":{"fontSize":"18px","lineHeight":"1.6"}}} -->\n<p style="font-size:18px;line-height:1.6">See what we do, or tell us about your project.</p>\n<!-- /wp:paragraph -->\n\n'+end[j:]
save('about',[A[0],flow('stamps',[
 sec('town',60,58,60,'Where we come from','<p>Our background is in government technology projects: licensing, permitting, land management and asset management. We have worked as strategic advisors and in quality oversight, the role that asks whether a project is really on track.</p><p>Technology is only part of the job. Clear rules, simpler steps and good preparation can help before any software changes.</p>'),
 sec('counter',72,60,76,'How we work','<p>We ask plain questions, write in plain words and tell you when something is outside our experience. If we can\'t help, we\'ll try to refer you to someone who can.</p><p>We also like to keep it light. Try <a href="/please-take-a-number/">our game</a> about life behind the permit counter. You may know a Gary.</p>'),
 sec('books',62,50,58,'How we check facts','<ul><li>We go to the law, the audit, the budget or the raw data first.</li><li>We list the source on the page, so you can check us.</li><li>We say what we do not know.</li><li>We write with help from AI, and a claim without a source does not go up.</li></ul><p>Found a mistake? <a href="/contact/">Tell us</a> and we will fix it.</p>')]),end,A[3]])
save('contact',[C[0],C[1],flow('letter',[])])
save('calendar',[K[0],K[1],flow('calendar',[]),K[2]])
