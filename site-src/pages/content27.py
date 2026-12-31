# Permit wait times (30 places) and the brief "Approve the house plan once". Numbers come from ../waits/waits.json and ../waits/plans.json
# python3 content27.py waits   builds /permit-wait-times/ from ../waits/page.base.html
# python3 content27.py plans   builds /briefs/approve-house-plans-once/
import json,re
from kit import *
CHK='December 31, 2026'
W=json.load(open('/home/claude/waits/waits.json'));P=W['places'];N=len(P);T=W['permits']
PL=json.load(open('/home/claude/waits/plans.json'))
L=lambda t,u:'<a href="'+u.replace('&','&amp;')+f'">{t}</a>'
days=lambda n:f'{n:,} day' if n==1 else f'{n:,} days'
M={r['place']:r for r in P}
# the words lean on these numbers, so stop if they ever change
assert N==30 and T==27131 and len({r['place'][-2:] for r in P})==18
assert sum(r['mid']<=69 for r in P)==24 and sum(r['mid']<=23 for r in P)==11 and min(r['mid'] for r in P if r['mid']>69)==135
assert [M[k]['mid'] for k in('San Antonio, TX','Nashville, TN','Orlando, FL','Los Angeles, CA')]==[9,34,55,265]
assert M['Los Angeles, CA']['slow']==1378 and [M[k]['n'] for k in('San Francisco, CA','New York City, NY','Detroit, MI')]==[22,26,64] and M['San Antonio, TX']['left_out']==20
mc,cc=PL['Maricopa County, AZ'],PL['Cape Coral, FL']
assert [mc['repeat']['mid'],mc['other']['mid'],cc['repeat']['mid'],cc['other']['mid']]==[24,135,26,57]
assert (mc['months_faster'],mc['months'],cc['months_faster'],cc['months'])==(12,12,10,11)
# ---------- two bars per place: a plan already on file, and every other new home ----------
AB='''<style>#ab{color:#1d2170;display:grid;grid-template-columns:repeat(auto-fit,minmax(min(320px,100%),1fr));gap:20px}#ab *{box-sizing:border-box}#ab>div{background:#fff;border:3px solid #1d2170;border-radius:6px;padding:20px 20px 10px}#ab h3{font-size:21px;line-height:1.2;margin:0 0 14px}#ab p{margin:0 0 14px;font-size:16px;line-height:1.35}#ab .t{display:flex;align-items:center;gap:10px;margin-top:5px}#ab .t b{display:block;height:24px;border-radius:0 4px 4px 0;background:#2370cd;width:calc((100% - 92px)*var(--w)/135);min-width:4px}#ab .f .t b{background:#1d2170}#ab .t strong{font-size:20px;white-space:nowrap}@media print{#ab b{-webkit-print-color-adjust:exact;print-color-adjust:exact}}</style>
<div id="ab">'''+''.join(f'<div><h3>{k}</h3><p class="f">Plan already on file<span class="t"><b style="--w:{v["repeat"]["mid"]}"></b><strong>{v["repeat"]["mid"]} days</strong></span></p><p>Other new homes<span class="t"><b style="--w:{v["other"]["mid"]}"></b><strong>{v["other"]["mid"]} days</strong></span></p></div>' for k,v in PL.items())+'</div>'
H=lambda t:'<!-- wp:html -->\n'+t+'\n<!-- /wp:html -->'

def waits():
    s=open('/home/claude/waits/page.base.html').read()
    def r(a,b,n=1):
        nonlocal s
        assert s.count(a)==n,(s.count(a),a[:90]);s=s.replace(a,b)
    def cut(a,b,new):
        nonlocal s
        i=s.index(a);j=s.index(b,i);s=s[:i]+new+s[j:]
    r('It depends on the city. Half of new-home permits took 49 days or less in Austin, 69 in Chicago, 167 in Seattle and 265 in Los Angeles. We read 7,632 public records from 14 places.',
      f'It depends on the place. Half of new-home permits took 9 days or less in San Antonio, 34 in Nashville, 55 in Orlando and 265 in Los Angeles. We read {T:,} public records from {N} places.')
    top=max(x['mid'] for x in P)
    rows='\n'.join(f'<tr data-d="{x["mid"]}"><td>{i}</td><td><b>{x["place"]}</b>'+(f'<em>{x["tag"]}</em>' if x['tag'] else '')+f'<small>{x["note"].replace("Older data: permits","Permits")} <a href="{x["url"]}" target="_blank" rel="noopener">See the data</a></small></td><td><div class="m"><div class="bar" style="--w:{max(1.2,round(100*x["mid"]/top,1))}"></div><strong>{days(x["mid"])}</strong></div></td><td>{days(x["fast"])} or less</td><td>More than {days(x["slow"])}</td><td>{x["n"]:,}</td></tr>' for i,x in enumerate(P,1))
    cut('<tbody id="pwr">','</tbody>','<tbody id="pwr">\n'+rows+'\n')
    r('</tbody></table></div>',f'</tbody></table><button type="button" id="pwa" hidden>Show all {N} places</button></div>')
    r('#pw .bar{height:22px;background:#2370cd;border-radius:0 4px 4px 0;margin:2px 0 4px}','#pw .m{display:flex;align-items:center;gap:10px}#pw .m strong{white-space:nowrap;font-size:17px}#pw .bar{width:calc((100% - 92px)*var(--w)/100);min-width:4px;height:22px;background:#2370cd;border-radius:0 4px 4px 0}')
    r('#pw td:nth-child(3){width:34%}','#pw td:nth-child(3){width:32%}#pw td:nth-child(4),#pw td:nth-child(5){white-space:nowrap}')
    # phones: rank, place and bar on top, then three small numbers side by side, and the first 12 rows until you ask for the rest
    cut('@media(max-width:760px){#pw thead','</style>','''#pw #pwa{width:100%;margin-top:18px}#pw #pwa[hidden]{display:none}
@media(max-width:760px){#pw thead{display:none}#pw table,#pw tbody{display:block;width:100%}#pw tr{display:grid;grid-template-columns:30px repeat(3,minmax(0,1fr));gap:3px 10px;border-top:3px solid var(--ink);padding:14px 0 16px}#pw td{display:block;border:0;padding:0;width:auto!important}#pw td:nth-child(1){grid-row:1/4;font-weight:800;font-size:18px}#pw td:nth-child(2),#pw td:nth-child(3){grid-column:2/5}#pw td:nth-child(2) b{font-size:18px}#pw td:nth-child(3){margin:5px 0 7px}#pw .m strong{font-size:18px}#pw td:nth-child(n+4){font-size:15px;line-height:1.35;white-space:normal}#pw td:nth-child(n+4)::before{display:block;font-size:14px;font-weight:700}#pw td:nth-child(4)::before{content:"Fastest 25%"}#pw td:nth-child(5)::before{content:"Slowest 10%"}#pw td:nth-child(6)::before{content:"Permits"}#pw tr.me td{background:none}#pw tr.me{background:var(--can);padding:14px 10px 16px}#pw tr.me td:nth-child(n+4){display:none}#pw.short tr:nth-child(n+13){display:none}}
@media print{#pw.short tr:nth-child(n+13){display:table-row}#pw #pwa,#pw .try{display:none}#pw .bar{-webkit-print-color-adjust:exact;print-color-adjust:exact}}
''')
    r("bar.style.width=Math.min(100,Math.max(1.2,100*v/448))+'%'",f"bar.style.setProperty('--w',Math.min(100,Math.max(1.2,100*v/{top})))")
    r("var b=q('#pwr');","var b=q('#pwr'),A=q('#pwa');function all(){W.classList.remove('short');A.hidden=true}if(window.matchMedia&&matchMedia('(max-width:760px)').matches){W.classList.add('short');A.hidden=false}A.addEventListener('click',function(){all();var z=b.children[12];if(z){z.tabIndex=-1;z.focus({preventScroll:true})}});")
    r("var bar=document.createElement('div');bar.className='bar';","var mm=document.createElement('div');mm.className='m';c[2].appendChild(mm);var bar=document.createElement('div');bar.className='bar';")
    r("c[2].appendChild(bar);","mm.appendChild(bar);");r("c[2].appendChild(g);","mm.appendChild(g);")
    r("b.insertBefore(t,at||null);","b.insertBefore(t,at||null);if(n-slower>11)all();")
    # the words under the table
    i=s.index('<p style="font-size:18px;line-height:1.6">There is no single normal.');j=s.index('</p>',i);s=s[:i]+f'<p style="font-size:18px;line-height:1.6">There is no single normal. In 24 of these {N} places, the middle wait was 69 days or less. In 11 of those it was 23 days or less. In the other six it was 135 days or more: Miami-Dade County, Seattle, Los Angeles, Honolulu, San Francisco and New York City.'+s[j:]
    i=s.index('<p style="font-size:18px;line-height:1.6">The slow ones can be very slow.');j=s.index('</p>',i)+4;e=s.index('<!-- /wp:paragraph -->',j)+len('<!-- /wp:paragraph -->')
    s=s[:i]+'<p style="font-size:18px;line-height:1.6">The slow ones can be very slow. In Los Angeles, one permit in ten took more than 1,378 days. Be careful with San Francisco, New York City and Detroit, because we found only 22, 26 and 64 permits there.</p>\n<!-- /wp:paragraph -->'+'\n\n'+h('Same office, two very different waits')+'\n\n'+p('Two of these places let a builder get one house plan approved and use it again. Those permits came out in less than half the time.')+'\n\n'+H(AB)+'\n\n'+p('The plan is not the only reason. These builders may apply more often, and a one-of-a-kind house may be harder to check. '+L('See how both places do it','/briefs/approve-house-plans-once/')+', with a notice you can copy.')+s[e:]
    r('A house on a steep hill in San Francisco is not a house on a flat lot in Baton Rouge.','A house on a steep hill in San Francisco is not a house on a flat lot in Baton Rouge. A place where builders repeat the same few houses will look faster too.')
    r('If your city or county publishes permit records with an application date and an issue date, tell us in the <a href="/forum/permit-rules-and-deadlines/">forum</a>. We will run the same math.',
      'Post two dates for every permit: the day it came in and the day it went out. Some places we looked at post only the second one. If yours has both, tell us in the <a href="/forum/permit-rules-and-deadlines/">forum</a> or <a href="/contact/">write to us</a>. We will run the same math.')
    new=[x['place'] for x in P if x['counted']=='2026-12-31'];assert len(new)==16
    r('<li>Each row links to the official city or county dataset. We downloaded the records and did the math on December 25, 2026.</li>',
      '<li>Each row links to the official city or county dataset. We downloaded 14 of them on December 25, 2026 and did the math that day. We added the other 16 on December 31: '+', '.join(re.sub(', ..$','',x) for x in sorted(new)[:-1])+' and '+re.sub(', ..$','',sorted(new)[-1])+'.</li>')
    r('<li>Negative or missing dates were left out. There was one missing date in Seattle.</li>',
      '<li>Dates that were missing or out of order were left out: 1 permit in Seattle and 20 in San Antonio.</li>\n<!-- /wp:list-item --><!-- wp:list-item -->\n<li>We looked at three more places and left them out. In one, the "new" label also covered remodels. In another, every new home was a backyard home. The third does not explain the codes it uses for new homes.</li>')
    r('checked the facts against the sources above on December 25, 2026.','checked the facts against the sources above on December 31, 2026.')
    assert '14 places' not in s and '7,632' not in s
    save('permit-wait-times',s)

# ---------- the brief ----------
MARI='https://www.maricopa.gov/6418/Standard-Plans---DD-5008-01'
FLA='https://www.flsenate.gov/Laws/Statutes/2026/553.794'
CC='https://www.capecoral.gov/Documents/Document%20Hub/Permit%20Document%20Center/Guidelines/Building%20Construction/'
CC1,CC2=CC+'Mastering%20of%20Single%20Family%20Residence%20Plans%20Guideline.pdf',CC+'New%20Construction-%20%20Master%20Permit%20Submittal.pdf'
OPEN='Some builders put up the same house again and again. Two offices check that plan once, then mostly check the lot. The middle wait was 24 and 26 days. For other new homes, it was 135 and 57.'
CORE=['<strong>Maricopa County, Arizona</strong> calls it a standard plan. A builder pays for one plan review, then can get many permits from that plan. The middle wait was 24 days for these homes and 135 days for other new homes.',
'<strong>Cape Coral, Florida</strong> calls it a mastered plan. The middle wait was 26 days for these homes and 57 for other new houses.',
'<strong>It was not one lucky month.</strong> These homes were faster in all 12 months in Maricopa County and in 10 of 11 months in Cape Coral.',
'<strong>The plan is not the only reason.</strong> These builders may apply more often. Their lots may be easier. A one-of-a-kind house may be harder to check. And the days spent on that first plan review are not in these numbers.',
'<strong>Florida builders can ask for this.</strong> If a licensed contractor asks in writing, the local government has six months to start a program.']
CLOSE='This week, ask your three busiest home builders which house they build most. How many times did you check that same plan last year? If it was more than five, copy the notice above and fill in the blanks.'
NOTICE="""Build the same house more than once? Get the plan approved one time.

[Office name] now lets home builders get a house plan approved once and use it on many lots.

Who can use it: [licensed home builders].

Step 1. Send us the full plan. Include floor plans, the foundation, wall sections, roof trusses, electrical, plumbing, gas and mechanical plans, and energy calculations. Show the left and right versions. The fee is $[amount]. We will answer within [number] workdays.

Step 2. When we approve it, we give the plan a number.

Step 3. For each new house, send the permit form with the plan number, a survey or site plan, and a letter from your engineer that the plan fits the lot. The fee is $[amount]. We aim to answer within [number] workdays.

The plan number is good until [the building code changes]. You cannot make structural changes to an approved plan. Ask us before you change anything else.

Questions? Call [name] at [phone] or write to [email]."""
def plans():
    strip=lambda t:html.unescape(re.sub('<[^>]+>','',t))
    for n,t,a,b in(('open',OPEN,25,40),('core',' '.join(CORE),120,160),('close',CLOSE,25,50)):
        k=len(strip(t).split());print('  ',n,k,'words');assert a<=k<=b,(n,k)
    rows=[]
    for place,v in PL.items():
        for key,name in(('repeat','plan on file'),('other','other new homes')):
            x=v[key];rows.append([f'<strong>{place[:-4]}, {name}</strong>',f'{x["n"]:,}',f'{x["mid"]} days',f'More than {x["slow"]} days',f'{x["in30"]}%'])
    tb=table(['Homes','Permits','Middle wait','Slowest tenth','Out within 30 days'],rows).replace('<!-- wp:table {','<!-- wp:table {"className":"cards pn",',1).replace('class="wp-block-table"','class="wp-block-table cards pn"',1)
    css='''<style>@media(max-width:700px){#page .cards thead{display:none}#page .cards table,#page .cards tbody,#page .cards tr,#page .cards td{display:block;width:100%}#page .cards tr{border-bottom:2px solid #b9c0e4;padding:16px 0 10px}#page .cards td{border:0;padding:0 0 6px;font-size:16px}#page .cards td:first-child{font-size:18px}#page .cards td:not(:first-child):before{font-weight:800}#page .pn td:nth-child(2):before{content:"Permits: "}#page .pn td:nth-child(3):before{content:"Middle wait: "}#page .pn td:nth-child(4):before{content:"Slowest tenth: "}#page .pn td:nth-child(5):before{content:"Out within 30 days: "}}</style>'''
    ONCE=['Floor plans, the foundation and wall sections','A roof truss layout for each front','Electrical, plumbing, gas and mechanical plans','Energy calculations','Windows, doors and roofing products','The left version and the right version']
    EACH=['The survey or site plan, with setbacks and drainage','The flood zone and the floor height','A letter from the engineer that the plan matches and fits the soil','The heating and cooling design','Zoning, stormwater and utilities','Local forms. Cape Coral has one for burrowing owls and gopher tortoises']
    two='''<style>#oe{color:#1d2170;display:grid;grid-template-columns:repeat(auto-fit,minmax(min(320px,100%),1fr));gap:20px}#oe>div{background:#ffe14d;border-radius:6px;padding:24px 24px 14px}#oe>div+div{background:#bcd4ff}#oe h3{font-size:22px;line-height:1.2;margin:0 0 12px}#oe ul{margin:0;padding:0 0 0 20px}#oe li{font-size:17px;line-height:1.45;margin:0 0 10px}@media print{#oe>div{-webkit-print-color-adjust:exact;print-color-adjust:exact}}</style>
<div id="oe">'''+''.join(f'<div><h3>{t}</h3><ul>'+''.join(f'<li>{x}</li>' for x in l)+'</ul></div>' for t,l in(('Once, for the plan',ONCE),('Every time, for the lot',EACH)))+'</div>'
    nt='''<style>#nt{color:#1d2170}#nt .b{background:#fff;border:3px solid #1d2170;border-radius:6px;padding:26px 26px 12px;font-size:17px;line-height:1.55}#nt .b p{margin:0 0 16px}#nt .b p:first-child{font-weight:800;font-size:21px;line-height:1.3}#nt button{font:800 17px/1.2 var(--ps);background:#1d2170;color:#fff;border:0;border-radius:6px;padding:16px 26px;margin:18px 14px 0 0;cursor:pointer}#nt .o{font:700 16px/1.4 var(--ps);margin:12px 0 0;min-height:22px}@media print{#nt button,#nt .o{display:none}}</style>
<div id="nt"><div class="b" id="ntb">'''+''.join(f'<p>{html.escape(x)}</p>' for x in NOTICE.split('\n\n'))+'''</div><button type="button" id="ntc">Copy the notice</button><p class="o" id="nto" role="status"></p></div>
<script>(function(){var b=document.getElementById('ntc'),o=document.getElementById('nto'),t=document.getElementById('ntb');if(!b)return;b.addEventListener('click',function(){var x=Array.prototype.map.call(t.children,function(p){return p.textContent}).join(String.fromCharCode(10,10));var ok=function(){o.textContent='Copied. Fill in the blanks in brackets before you send it.'},no=function(){var r=document.createRange();r.selectNodeContents(t);var s=getSelection();s.removeAllRanges();s.addRange(r);o.textContent='We picked the text for you. Now press copy.'};if(navigator.clipboard){navigator.clipboard.writeText(x).then(ok,no)}else{no()}})})();</script>'''
    B=page('Approve the house plan once',OPEN,
    grp('\n\n'.join(p(x) for x in CORE))+'\n\n'+
    grp(h('Two offices, one year of permits')+'\n\n'+H(AB)+'\n\n'+H(css)+'\n\n'+tb+'\n\n'+p(f'We counted {sum(v[k]["n"] for v in PL.values() for k in("repeat","other")):,} new-home permits issued from December 2025 through November 2026. Half took longer than the middle wait and half took less. The days include time when the builder was fixing plans.','16px'),size='1000px',bg='secondary')+'\n\n'+
    grp(h('What you check once, and what you check every time')+'\n\n'+p('Checking once does not mean checking less. Florida law and Cape Coral split the work about like this.')+'\n\n'+H(two),size='1000px')+'\n\n'+
    grp(h('Settle six things first')+'\n\n'+ls([
     '<strong>Who can use it?</strong> In Maricopa County, only the contractor on record for that plan. In Cape Coral, a licensed contractor gets the plan approved.',
     '<strong>How long is it good for?</strong> Until the building code changes. Maricopa County and Florida law both say so.',
     '<strong>What can change later?</strong> Florida law says no structural changes. A small change needs a yes from the office.',
     '<strong>How many versions fit in one plan?</strong> Florida law allows up to four fronts and three garage layouts. Cape Coral wants garage-left and garage-right approved as two plans.',
     '<strong>How fast will you answer?</strong> Florida law gives the office 120 days for the plan itself. After that, the fee drops 10% for each workday.',
     '<strong>What does it cost?</strong> Maricopa County charges one plan review fee for the plan.'],True),bg='secondary')+'\n\n'+
    grp(h('A notice you can copy')+'\n\n'+p('Put it on your website or email it to your builders. Fill in the parts in [brackets]. Ask your building official and your lawyer to read it first.')+'\n\n'+H(nt))+'\n\n'+
    grp(h('How sure are we?')+'\n\n'+ls([
     '<strong>Fairly sure:</strong> homes on an approved plan got permits faster in both places. The labels are the offices\' own. We read the first 375 permits that Maricopa County calls "Production." In 371 of them, the description started with a plan number.',
     '<strong>Not sure:</strong> how much of the gap comes from the plan. The builder, the lot and the house could each explain part of it.',
     '<strong>Small number:</strong> only 138 of the Cape Coral permits used a mastered plan.',
     '<strong>What would change our minds:</strong> permits from the same builder, on the same kind of lot, with and without an approved plan.']),bg='secondary')+'\n\n'+
    grp(h('Do this next')+'\n\n'+p(CLOSE)+'\n\n'+btns([('See waits in 30 places','/permit-wait-times/'),('Count the staff you need','/permit-staffing-calculator/'),('More briefs','/briefs/')]))+'\n\n'+
    grp(h('Sources',size='24px')+'\n\n'+ls([
     L('Maricopa County standard plans, directive DD-5008-01',MARI)+' and '+L('the county\'s permit records',M['Maricopa County, AZ']['url']),
     'Cape Coral: '+L('how to get a plan mastered',CC1)+' and '+L('how to use a mastered plan',CC2)+', both revised January 2026, and '+L('the city\'s permit records',M['Cape Coral, FL']['url']),
     L('Florida Statutes, section 553.794',FLA)+' (the master building permit program)'],size='16px')+'\n\n'+
     p(f'G3C wrote this with help from AI and checked the facts against the sources above on {CHK}. This is general information, not legal advice. See something wrong? <a href="/contact/">Tell us</a> and we will fix it.','16px'),bg='secondary',top='48px',bot='48px',gap='16px')+'\n\n')
    save('approve-house-plans-once',B)


if __name__=='__main__':
    import sys
    for f in sys.argv[1:]:globals()[f]()
