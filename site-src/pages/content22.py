"""Demo scorecard on /score-permitting-software-demo/ (page 86), and the new home of the 18F guide.
  python3 content22.py demo    writes p_score-permitting-software-demo.html
  python3 content22.py f18     points every page at the guide's working address
"""
from content18 import *
import bidtopics
X='https://g3c.io/wp-content/uploads/2026/12/G3C-vendor-scorecard.xlsx'
K='score-permitting-software-demo'
# default weight for permits and for licenses: 2 counts double, 1 counts once, 0 skip. None means the task is not on that list.
WT={'apply':(2,2),'status':(1,1),'pay':(1,1),'find':(0,1),'review':(2,0),'plans':(0,None),'clock':(2,1),'inspect':(2,0),'code':(0,2),'license':(0,2),'files':(0,0),'gis':(1,None),'money':(0,0),'parcel':(0,None),'report':(1,1),'self':(2,2),'access':(2,2),'secure':(0,0),'ai':(0,0)}
LQ={'apply':'Apply for a license on a phone. Then send it back with one item missing.','find':'Look up one license the way the public would. Is it active? Is there any discipline?','review':'Send one application to two staff members and a board member. Show us where it is stuck.','files':'Find the first version of a form that was changed twice.','report':'Build this report from scratch: middle (median) days to decide, by license type, last 12 months.','self':'Add a new license type in front of us. We will time it.','access':'Apply for a license with only a keyboard. No mouse.'}
LN={'find':'Look up a permit or license'}
TASKS=[[k,LN.get(k,n),show,None if WT[k][1] is None else LQ.get(k,show),WT[k][0],WT[k][1] or 0] for k,g,n,d,needs,show in bidtopics.TOP]
MUST=[['We can export all of our data, any time and at the end.','Ask to see an export file opened in Excel.'],
['Three governments like ours use it now and will take our call.','Ask for names, dates and the first budget.'],
['The price lists licenses and labor on separate lines.','Ask for the itemized sheet, not a total.'],
['Normal upgrades still work after our changes.','Ask what happened at the last upgrade.'],
['It meets our security and accessibility rules in writing.','Ask for the latest test reports.']]
DX='<div data-x>'
def demo():
    F='<div class="w"><div><h2>Before the demo</h2>'+ST+\
    fs('1. Who is coming in?',DX+sel('dK','What will it handle?',[('p','Permits, or permits and licenses'),('l','Licenses only')])+'<div class="g">'+tx('dN0','First seller','',' placeholder="Company name"')+tx('dN1','Second seller')+tx('dN2','Third seller, if any')+'</div></div>'+tx('dMin','Minutes for each demo','120',N+OK+' data-u="min"'))+\
    fs('2. What must they show?','<p class="hint" id="dNt"></p>'+'<button type="button" id="dRf" class="o" hidden>Use the tasks from my RFP</button>'+'<details class="dt"><summary>Change the tasks</summary><div id="dPk" data-x></div></details>'+btn('dCt','Copy the task list for sellers',0)+btn('dPr','Print blank score sheets')+'<p class="m" id="dM1" role="status"></p>')+\
    '<h2>During the demo</h2><p class="n" style="margin-bottom:14px">Tap what you saw, not what you heard. <b>Showed it</b> means it works today, at no extra cost. <b>Needs setup</b> means part of it works. <b>Only talked</b> means slides or promises. They are worth 5, 3, 1 and 0 points.</p>'+DX+'<div id="dTb" class="tb" role="group" aria-label="Pick a seller"></div><p class="pg" id="dWho" aria-live="polite"></p><div id="dR"></div></div>'+\
    '<h2 id="team" style="margin-top:34px">Put the team\'s scores together</h2><p class="n" style="margin-bottom:14px">Everyone scores alone first. Then one person, the team lead, pastes in the sheets. Nothing goes to us. The scores travel in your own email.</p>'+\
    fs('Team lead: before the demo',btn('dCs','Copy the setup for my team'))+\
    fs('Everyone: after the demo',DX+tx('dMe','Your name')+'</div>'+btn('dCm2','Copy my scores for the team lead'))+\
    fs('Got a setup or a score sheet?',DX+'<label>Paste the whole message here<textarea id="dPa" rows="3"></textarea></label></div>'+btn('dAd','Add it',0)+'<ul id="dMt" class="mt" hidden></ul><p class="m" id="dM2" role="status"></p>')+'<div class="vh" aria-hidden="true"><pre id="dSe"></pre></div></div>'+\
    '<div class="ou"><h2>How they did</h2><p class="big" id="tkB"></p><p class="hint" id="dWh"></p><div id="dB" class="cb"></div><div id="dCm" class="cm" tabindex="0" role="region" aria-label="Scores side by side" hidden></div><div id="dTa" hidden><p class="th" id="dTh"></p><ol class="tl" id="dTl"></ol></div><pre id="tkO" tabindex="0" aria-label="Score notes"></pre>'+btn('tkX','Copy my notes',0)+btn('tkZ','Print or save as PDF')+btn('tkR','Download for Word')+f'<p class="m" id="tkM" role="status"></p><p class="hint" style="margin-top:14px">Rather use a spreadsheet? <a href="{X}" style="color:#1d2170">Get the Excel version</a>. It holds five sellers. Writing to your council? <a href="/council-memo-permit-software/" style="color:#1d2170">The memo builder</a> can use these scores.</p></div></div>'
    css=c12.DCSS+'''#tk .tb{display:flex;flex-wrap:wrap;gap:8px;margin:0 0 10px}#tk .tb button{margin:0;min-height:48px;padding:10px 16px;font-size:16px;max-width:100%}#tk :is(.tb button,.cr b,.cm th,.pin span,.pg,.big,.hint,.tl){overflow-wrap:anywhere}#tk .tg{display:block;font:700 14px/1.3 var(--ps);color:#4a509c;margin:0 0 4px}#tk .q1 .hint{margin:-6px 0 10px;font-weight:500}
#tk .dt{margin:0 0 16px}#tk .dt summary{font:800 17px/1.3 var(--ps);cursor:pointer;padding:12px 0;min-height:48px}#tk label.pk{display:grid;grid-template-columns:minmax(0,1fr) 172px;gap:14px;align-items:center;border-top:1px solid #b9c0e4;margin:0;padding:8px 0;font-weight:500}#tk .pk select{margin:0;font-size:16px;min-height:46px;padding:8px 10px}#tk .pk+label:not(.pk){margin-top:16px}
#tk .cm{overflow:auto;max-height:46vh;border:3px solid #1d2170;border-radius:6px;margin:0 0 16px}#tk .cm table{border-collapse:collapse;width:100%;font-size:15px;line-height:1.3}#tk .cm th{font:800 15px/1.25 var(--ps);text-align:left;padding:9px 10px;position:sticky;top:0;background:#1d2170;color:#fff}#tk .cm th.rh{position:static;background:#fff;color:#1d2170;font-weight:500;border-top:1px solid #b9c0e4}#tk .cm td{padding:9px 10px;border-top:1px solid #b9c0e4;min-width:92px;font-weight:800}
#tk .cr{display:grid;grid-template-columns:1fr auto;gap:2px 10px;margin:0 0 14px;font-size:17px}#tk .cr span{font-weight:800}#tk .cr p{grid-column:1/-1;font:700 15px/1.3 var(--ps);color:#b92a1f;margin:2px 0 0}#tk .cg{grid-column:1/-1;height:24px;border:3px solid #1d2170;border-radius:6px;overflow:hidden;background:#fff}#tk .cg i{display:block;height:100%}
#tk .th{font:800 18px/1.3 var(--ps);margin:0 0 8px}#tk .tl{margin:0 0 18px;padding:0 0 0 24px;font-size:16px;line-height:1.4}#tk .tl li{margin:0 0 7px}#tk .mt{list-style:none;margin:4px 0 14px;padding:0}#tk .mt li{display:flex;justify-content:space-between;align-items:center;gap:12px;border-top:1px solid #b9c0e4;padding:8px 0;font:700 17px/1.3 var(--ps)}#tk .mt button{margin:0;min-height:44px;padding:8px 14px;font-size:15px}@media(max-width:520px){#tk label.pk{grid-template-columns:minmax(0,1fr)}#tk .rt label{flex:1 1 40%}}'''
    blk=app(K,F,open('/home/claude/build/demo.js').read(),css,{'TASKS':TASKS,'MUST':MUST})
    t=open(P+K+'.html').read()
    if 'id="tk"' in t:swap(K,blk);return
    m=re.search(r'<!-- wp:group \{[^\n]*"backgroundColor":"accent-2"',t);assert m,'second group';t=t[:m.start()]+blk+'\n\n'+t[m.start():]
    def rr(a,b):
        nonlocal t
        assert t.count(a)==1,(t.count(a),a[:70]);t=t.replace(a,b)
    rr('Decide what matters before the demo, make the vendor use your own permit, and score each answer from 0 to 5. The free scorecard does the math.','Pick the tasks, make every seller do them live, and tap a score as you watch. Then put your team\'s scores together and see where you disagree.')
    rr(f'href="{X}" style="border-radius:300px;padding-top:16px;padding-right:32px;padding-bottom:16px;padding-left:32px;font-size:17px">Get the free scorecard (Excel)','href="#tk" style="border-radius:300px;padding-top:16px;padding-right:32px;padding-bottom:16px;padding-left:32px;font-size:17px">Start the scorecard')
    rr('One "no" takes a vendor out of the lead.','One "no" takes a seller out of the lead.')
    rr('Set the weights before proposals arrive.</strong> It is hard to be fair about what matters after you have met a charming sales team.','Set the weights before proposals arrive.</strong> It is hard to be fair about what matters after you have met a charming sales team. In the scorecard, a task counts once, counts double or gets skipped.')
    rr('Give every vendor the same tasks, in the same order, with the same time.','Give every seller the same tasks, in the same order, with the same time. The button above copies the list for you.')
    rr('Each person fills in a sheet before anyone speaks. The loudest voice should not be the first voice.','Each person fills in a sheet before anyone speaks. The loudest voice should not be the first voice. State buyers in Arkansas must score this way by law, and then the scores are averaged.')
    rr('<!-- wp:heading {"style":{"typography":{"fontSize":"clamp(26px, 3.6vw, 38px)","lineHeight":"1.2"}}} -->\n<h2 class="wp-block-heading" style="font-size:clamp(26px, 3.6vw, 38px);line-height:1.2">Swap these questions</h2>',
       h('Keep your score sheets')+'\n\n'+p('Your notes may become public. In North Dakota, for example, anything a reviewer writes on a state score sheet is a public record once the contract is awarded. So write what you saw, and keep it fair. Ask your purchasing office how long to keep the sheets.')+'\n\n<!-- wp:heading {"style":{"typography":{"fontSize":"clamp(26px, 3.6vw, 38px)","lineHeight":"1.2"}}} -->\n<h2 class="wp-block-heading" style="font-size:clamp(26px, 3.6vw, 38px);line-height:1.2">Swap these questions</h2>')
    rr('The vendor must write new code to meet your needs.','The seller must write new code to meet your needs.')
    rr('The vendor will not list labor costs line by line.','The seller will not list labor costs line by line.')
    rr('Open the scorecard and replace the sample vendors with yours. Then change one weight and see if the leader changes. If a small change flips the winner, your vendors are close, and those customer calls matter most.','Pick your tasks now, before the first sales call. Copy the list and send the same one to every seller. After the demos, check if the leader changes when every task counts the same. The scorecard tells you. If it does, your weights made the choice, so talk that through before you sign anything.')
    rr('>Get the scorecard</a>','>Get the Excel version</a>')
    m=re.search(r'<!-- wp:list-item -->\n<li><a[^>]*18f-derisking-guide.*?</li>\n<!-- /wp:list-item -->',t,re.S);assert m,'src'
    U=' style="text-decoration:underline"'
    li=lambda x:f'<!-- wp:list-item -->\n<li>{x}</li>\n<!-- /wp:list-item -->'
    t=t[:m.end()]+li(f'<a{U} href="https://sas.arkansas.gov/wp-content/uploads/Evaluation-Score-Sheets.pdf">Evaluation score sheets</a>, Arkansas Office of State Procurement, 2023')+li(f'<a{U} href="https://www.omb.nd.gov/request-proposal-rfp-evaluators-guide">Request for proposal evaluator\'s guide</a>, North Dakota Office of Management and Budget')+t[m.end():]
    rr('on December 25, 2026. Check your purchasing rules','on December 28, 2026. Check your purchasing rules')
    save(K,t)
OLD='https://guides.18f.gov/assets/derisking-government-tech/dist/18f-derisking-guide.pdf';NEW='https://guides.18f.org/assets/derisking-government-tech/dist/18f-derisking-guide.pdf'
def f18():
    import glob
    for f in sorted(glob.glob(P+'*.html')):
        t=open(f).read()
        if OLD in t:save(f[len(P):-5],re.sub(re.escape(OLD)+r'(">[^<]*</a>, 18F, (?:U\.S\. General Services Administration, )?September 2024)(?=</li>)',lambda m:NEW+m.group(1)+' (unofficial archive)',t))
if __name__=='__main__':
    import sys
    for f in sys.argv[1:]:globals()[f]()
