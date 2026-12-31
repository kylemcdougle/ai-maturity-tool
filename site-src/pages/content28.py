# /third-party-plan-review/ : outside plan checkers and inspectors. Facts in outside_data.py, tool in build/outside.js, notes in outside/SOURCES.md
import sys
from kit2 import *
from gb import *
from gb import app as _a
from kit2 import app
from outside_data import ST as SD,GR,ROWS
D='December 31, 2026';SLUG='third-party-plan-review'
A=lambda t,u:f'<a href="{html.escape(u)}">{t}</a>'
def card(k,v):
    return f'<details id="s-{k}"><summary><b>{v["n"]}</b> <span>{v["s"]}</span></summary><dl>'+''.join(f'<dt>{t}</dt><dd>{v[f]}</dd>' for t,f in ROWS)+'<dt>Read it</dt><dd>'+', '.join(A(a,b) for a,b in v['l'])+'</dd></dl></details>'
CSS28='''#tk .ct{max-width:1232px;margin:64px auto 0}#tk .ct h2{margin:0 0 8px}#tk .ct h3{font:800 20px/1.3 var(--ps);margin:30px 0 4px}#tk details{border-bottom:2px solid #1d2170}#tk summary{cursor:pointer;padding:14px 0;font-size:17px;line-height:1.35}#tk summary b{font:800 20px/1.3 var(--ps);margin-right:8px}#tk summary span{font-weight:500}#tk summary:focus-visible{outline:4px solid #1d2170;outline-offset:2px}#tk dl{display:grid;grid-template-columns:150px minmax(0,1fr);gap:9px 20px;margin:2px 0 22px;font-size:17px;line-height:1.5}#tk dt{font-weight:800}#tk dd{margin:0}#tk dd i{font-style:normal}#tk .ou dl{display:block;margin:0 0 16px}#tk .ou dd{margin:0 0 10px}#tk .du{list-style:none;margin:0 0 14px;padding:0;font-size:17px;line-height:1.45;font-weight:700}#tk .du li{margin:0 0 6px}#tk .go{display:inline-block;margin:0 0 18px;font-size:17px;font-weight:700;color:#1d2170;text-decoration-color:#d9342a}#tk .ou label{margin-bottom:12px}#tk pre{max-height:520px}@media(max-width:620px){#tk .ct dl{display:block}#tk .ct dd{margin:0 0 11px}}'''
def tool_():
    opts=[(k,v['n']) for k,v in sorted(SD.items(),key=lambda x:x[1]['n'])]+[('XX','Another state, or our own program')]
    st=sel('tkS','State',opts).replace('value="FL"','value="FL" selected')
    ownf='<div id="tkOwn" hidden><p class="hint" style="margin-top:12px">No state law here? Set your own rules.</p><div class="g">'+sel('tkOt','When can someone use one?',[('a','Any time'),('l','Only when we are late')])+sel('tkOk','For what work?',[('pi','Plans and inspections'),('p','Plans only'),('i','Inspections only')])+'</div>'+sel('tkOq','Who qualifies?',[('An engineer or architect with a state license.','Licensed engineers and architects'),('An engineer or architect with a state license, or someone certified for that kind of plan or inspection.','Also certified plan checkers and inspectors')])+'<div class="g">'+tx('tkOd','Workdays to act on a report','10',N+OK)+tx('tkOc','Percent off your fee','25',N+OK)+tx('tkOi','Insurance per claim','$1 million',OK)+'</div></div>'
    F='<div class="w"><div><h2>Pick your state</h2>'+ST+fs('1. Where are you?',st+ownf)+\
    fs('2. Your office','<div class="g">'+tx('tkO1','Your office','Sample Town Building Department',O('office'))+tx('tkW','Who is in charge of this? Name and title','Dana Lee, Building Official',O('sign'))+tx('tkC','Phone or email','555-0100',O('phone'))+tx('tkAp','Who hears appeals?','the Building Board of Appeals')+tx('tkIn','Insurance you ask for, per claim','$1,000,000',OK).replace('<label>','<label id="tkInL" hidden>')+sel('tkSp','Accepted reports you will read again',[('10','1 in 10'),('5','1 in 5'),('1','All of them'),('0','None for now')]).replace('<label>','<label id="tkSpL">')+'</div>')+\
    fs('3. Is one on your desk now?',dt('tkD','Day the report or request came in',x=OK))+'</div>'+\
    '<div class="ou"><h2>What to do</h2><p class="big" id="tkB"></p><ul class="du" id="tkDu"></ul><dl id="tkF"><dt>Have this ready</dt><dd id="tkF6"></dd><dt>Also know</dt><dd id="tkF7"></dd></dl><a class="go" id="tkGo" href="#states">See everything</a>'+sel('tkWp','Which paper do you need?',[])+'<pre id="tkO" tabindex="0" aria-label="Your paper"></pre>'+btn('tkX','Copy this paper',0)+btn('tkZ','Print or save as PDF')+btn('tkR','Download for Word')+btn('tkAll','Get every paper in one Word file')+'<p class="m" id="tkM" role="status"></p></div></div>'
    C='<div class="ct" id="states"><h2>All 13 states</h2><p class="hint">Open a state to see what its law says. "You" means the permit office. Workdays skip weekends and holidays.</p>'+''.join(f'<h3>{g}</h3>'+''.join(card(k,v) for k,v in sorted(SD.items(),key=lambda x:x[1]['n']) if v['g']==i) for i,g in enumerate(GR))+'</div>'
    data={k:{f:v[f] for f in('k','b','d','p','z','e') if f in v} for k,v in SD.items()}
    return app(SLUG,F+C,open('/home/claude/build/outside.js').read(),CSS28,{'SD':data},mini=True)
MAN=[('Tampa','https://www.tampa.gov/sites/default/files/document/2026/private-provider-audit-plan-review_ada.pdf'),('Fort Lauderdale','https://www.fortlauderdale.gov/files/assets/public/v/3/development-services/documents/dsd-documents-amp-forms/sop-for-auditing-private-providers-r3.pdf'),('Albuquerque','https://documents.cabq.gov/planning/BuildingSafety/Third-Party%20Plan%20Review%20Docs/CABQ%20THIRD%20PARTY%20PLAN%20REVIEW%20MANUAL.pdf')]
def outside():
    B=page('When an applicant brings their own plan checker','In at least 13 states, a private engineer, architect or inspector can do part of your work. Pick your state. See what the law asks of you, then copy a policy, a notice and a checklist.',tool_()+'\n\n'+
     grp(h('What the laws have in common')+'\n\n'+ls([
      '<strong>Some want a paper from you first.</strong> Virginia wants a written policy. North Carolina wants a certification form. Indiana wants a schedule that tells applicants they can do this. Florida and New Hampshire want audit steps. Arizona and Utah want a list of firms.',
      '<strong>Ten workdays is the usual clock.</strong> Arkansas, California, Florida and Tennessee use it. North Carolina gives you 3 workdays, New Hampshire 14 days and Georgia 30 days. Indiana wants the permit out the next workday.',
      '<strong>Silence often means yes.</strong> In Arkansas, Florida, Georgia and New Hampshire, a late answer can approve the permit. In California it does when the sworn statement says the plans comply.',
      '<strong>You cannot always add rules.</strong> Florida, Georgia, Indiana and New Hampshire do not let an office go past what the law asks.',
      '<strong>Nobody checks their own work.</strong> Most of the laws keep out anyone who designed the job, built it or has money in it.']))+'\n\n'+
     grp(h('Before the first one lands')+'\n\n'+ls([
      '<strong>Give one person the job.</strong> When two people each think the other one has it, ten workdays go by fast.',
      '<strong>Post the policy and the notice.</strong> People will ask. A web page answers at midnight.',
      '<strong>Start a log.</strong> Write down the day it came in, the day your answer is due, who checked it and what you said.',
      '<strong>Practice once.</strong> Take a permit you already finished and walk it through the checklist.',
      '<strong>Look back every quarter.</strong> Which reports did you send back, and why? Fix the form that causes it.'],True)+'\n\n'+
      btns([('Track every due date','/permit-deadline-tracker/')]),bg='secondary')+'\n\n'+
     grp(h('Common questions')+'\n\n'+
      det('Do outside checkers make permits faster?',f'We do not know, and we did not study it for this page. We did look at what happened after three states put a price on late permits. {A("The results were mixed","/do-penalties-make-permits-faster/")}.')+'\n\n'+
      det('Are we on the hook if they miss something?','Several of these laws protect the office. Arkansas, Arizona, California, Florida, Indiana, North Carolina and Utah each say something about it, and each says it differently. Ask your attorney what it means for you.')+'\n\n'+
      det('Can we still check the plans ourselves?','It depends on the state. Florida says no for the building code, but you still check local rules, flood rules and the site. Several other laws let you send a report back when something does not meet the code. Name the rule every time.')+'\n\n'+
      det('Our state is not on the list. Can we still do this?',f'Maybe. In Arizona, cities may also {A("set up their own program","https://www.azleg.gov/ars/9/00500-49.htm")} for registered architects and engineers. Your state may allow something like it. Ask your attorney first. Then pick "Another state, or our own program" in the tool.')+'\n\n'+
      det('Are more laws like this coming?',f'Maybe. New Hampshire and Wyoming have bills for 2027. {A("See the bills we watch","/permit-bills-to-watch-2027/")}.'))+'\n\n'+
     grp(h('How sure we are')+'\n\n'+ls([
      f'<strong>High for what each law says.</strong> We read all 13 in text from the state itself on {D}.',
      '<strong>Medium for how it works day to day.</strong> State rules, handbooks and court cases can add to a law. We did not search for them.',
      '<strong>The list may be short.</strong> We searched bills from 2022 on and added older laws we knew about. A missing state may still have a rule.',
      f'<strong>Not counted: Hawaii.</strong> There, the professional already on the job can take over after 60 workdays. {A("See Hawaii in our deadline laws","/permit-shot-clock-laws/")}.',
      '<strong>Ours, not the law:</strong> the share of reports you read again, the 10-workday steps in the audit paper, and the 2-workday due date for reports in Virginia. Change them to fit your office.',
      '<strong>What would change our minds:</strong> a court case, a state handbook or a new rule. If you know of one, tell us.']),bg='secondary')+'\n\n'+
     foot(['Each state card links to its law.','Public manuals that shaped the policy and the forms: '+', '.join(A(a,b) for a,b in MAN)+'.','Bills: '+A('Open States','https://openstates.org/')+'.'],'The papers are drafts for you to change. This is general information, not legal advice.',D))
    B=slim(B)
    # rules in the shared style that this page has no use for
    for q in [r'#tk \.n\{[^}]*\}',r'#tk label\.k\{[^}]*\}',r'#tk input\[type=checkbox\],#tk input\[type=radio\]\{[^}]*\}',r'#tk textarea\{resize[^}]*\}',r'#tk \.t\{[^}]*\}',r'#tk \.t div\{[^}]*\}',r'#tk \.t strong\{[^}]*\}']:
        B,n=re.subn(q,'',B);assert n==1,(q,n)
    save(SLUG,B)
if __name__=='__main__':outside()
