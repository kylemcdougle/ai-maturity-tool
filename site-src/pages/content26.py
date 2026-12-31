# Study: did a penalty for late permits make new-home permits faster? Numbers come from ../study/results.json
# python3 content26.py        builds the page and prints its size
# python3 content26.py data   also writes the two CSV files for the data page
import json,sys,csv,io,re,os
from kit import *
CHK='December 31, 2026'
R=json.load(open('/home/claude/study/results.json'))
L=lambda t,u:'<a href="'+u.replace('&','&amp;')+f'">{t}</a>'
U='https://kylemcdougle.github.io/ai-maturity-tool/data/'
AG=lambda i:'https://www.arcgis.com/home/item.html?id='+i
SRC={'Orlando, FL':'https://data.cityoforlando.net/d/ryhf-m453','Alachua County, FL':AG('897058ec94ff4f9cb548ca666174cf49'),'Leon County, FL':AG('2df272b3de2f4f8bbd2267c1c8d947a0'),'Gainesville, FL':'https://data.cityofgainesville.org/d/p798-x3nx',
'San Antonio, TX':'https://data.sanantonio.gov/dataset/building-permits','Austin, TX':'https://data.austintexas.gov/d/3syk-w9eu','San Marcos, TX':AG('7ed311dfe4874258a8610b3b10f41ad4'),
'Wake County, NC':AG('5d02034e91384142b7c431901d6919a2'),'Raleigh, NC':AG('bdfad82b15344d37beb28d7f90b6c4be'),'Greensboro, NC':AG('7ab0dba8aaa2495c8c6b0e3a85831ca7'),
'Baton Rouge, LA':'https://data.brla.gov/d/7fq7-8j7r','Chicago, IL':'https://data.cityofchicago.org/d/ydr8-5enu','Cincinnati, OH':'https://data.cincinnati-oh.gov/d/uhjb-xac9','Mesa, AZ':'https://data.mesaaz.gov/d/dzpk-hxfb',
'Montgomery County, MD':'https://data.montgomerycountymd.gov/d/m88u-pqki','New Orleans, LA':'https://data.nola.gov/d/rcm3-fn58','Norfolk, VA':'https://data.norfolk.gov/d/fahm-yuh4','Seattle, WA':'https://data.seattle.gov/d/76t5-zqzr'}
LAWS=dict(fl='https://laws.flrules.org/2021/224',tx='https://tcss.legis.texas.gov/resources/LG/htm/LG.247.htm',tx2='https://tcss.legis.texas.gov/resources/LG/htm/LG.214.htm',nc='https://www.ncleg.gov/EnactedLegislation/SessionLaws/PDF/2023-2024/SL2024-49.pdf',nch='https://www.ncleg.gov/BillLookUp/2023/S166',nc2='https://www.ncleg.gov/EnactedLegislation/SessionLaws/PDF/2019-2020/SL2020-25.pdf',wa='https://app.leg.wa.gov/RCW/default.aspx?cite=36.70B.080')
mid=lambda v:(sorted(v)[len(v)//2] if len(v)%2 else (sorted(v)[len(v)//2-1]+sorted(v)[len(v)//2])/2)
ch=lambda r:r['after']['mid']-r['before']['mid']
city=lambda p:p.rsplit(', ',1)[0]
day=lambda n:f'{n} day' if n==1 else f'{n:g} days'
say=lambda n:'no change' if n==0 else (day(abs(n))+(' slower' if n>0 else ' faster'))
ST=['Florida','Texas','North Carolina']
fast={s:{k:(sum(ch(r)<0 for r in R[s][k].values()),len(R[s][k])) for k in('law','none')} for s in ST}
typ={s:{k:mid([ch(r) for r in R[s][k].values()]) for k in('law','none')} for s in ST}
allc=[ch(r) for s in ST for r in R[s]['law'].values()]
# the words below lean on these numbers, so stop if the numbers ever change
assert [sum(c<0 for c in allc),sum(c==0 for c in allc),sum(c>0 for c in allc),len(allc)]==[5,1,4,10],allc
assert sum(abs(c)<=7 for c in allc)==9
assert (sum(fast[s]['none'][0] for s in ST),sum(fast[s]['none'][1] for s in ST))==(13,28)
assert sum(r['lo']<=0<=r['hi'] for s in ST for r in R[s]['law'].values())==8
assert fast=={'Florida':{'law':(0,4),'none':(4,13)},'Texas':{'law':(3,3),'none':(6,8)},'North Carolina':{'law':(2,3),'none':(3,7)}},fast
assert typ=={'Florida':{'law':3,'none':4},'Texas':{'law':-5,'none':-6},'North Carolina':{'law':-1,'none':3}},typ
sa=R['Texas']['law']['San Antonio, TX'];ga=R['Florida']['law']['Gainesville, FL'];au=R['Texas']['law']['Austin, TX']
assert (sa['before']['mid'],sa['after']['mid'],sa['second']['mid'],ga['before']['mid'],ga['after']['mid'])==(15,10,7,49,91) and au['before']['n']<au['two']['n']/2
TOT=json.load(open('/home/claude/study/count.json'))['permits']
# ---------- the picture: bars that grow left (faster) or right (slower) from zero ----------
X=lambda v:round((v+60)/1.2,2)
BAND={'Florida':('#c4e6d5','Florida takes part of the fee','Starting in October 2021, the fee for a house permit dropped 10% for each workday past the 30-workday deadline.'),
'Texas':('#ffe14d','Texas lets someone else do the review','Starting in September 2023, if an office was 15 days past its deadline, an outside engineer could review the plans instead.'),
'North Carolina':('#bcd4ff','North Carolina gives money back','For home plans sent in from July 2024 on, the office gives back 10% of the fee for each workday past 20 without a first review. It stops at 10 workdays.')}
CSS='''#ps{background:#fff;color:#1d2170}#ps *{box-sizing:border-box}#ps .w{max-width:1232px;margin:0 auto}#ps .top{padding:72px 24px 34px}#ps h2{font-size:clamp(30px,4vw,54px);line-height:1.05;margin:0 0 16px;max-width:16ch}#ps .top p{font-size:clamp(18px,1.6vw,21px);line-height:1.5;margin:0;max-width:62ch}
#ps .key{display:flex;flex-wrap:wrap;gap:10px 28px;margin:22px 0 0;font:700 16px/1.35 var(--ps);list-style:none;padding:0}#ps .key li{display:flex;align-items:center;gap:10px;margin:0}#ps .key i{flex:none;width:34px;height:14px;background:#1d2170;border-radius:3px}#ps .key i.o{width:15px;height:15px;border-radius:50%;background:#fff;border:3px solid #1d2170}
#ps .bd{background:var(--k);padding:52px 24px 48px}#ps .g{display:grid;grid-template-columns:minmax(0,4fr) minmax(0,8fr);gap:28px 64px;align-items:start}#ps h3{font:400 clamp(24px,2.4vw,34px)/1.12 var(--dela);margin:0 0 12px}#ps .bd p{font-size:18px;line-height:1.5;margin:0 0 20px}
#ps dl{display:grid;grid-template-columns:1fr 1fr;gap:12px;margin:0}#ps dl div{background:#fff;border-radius:6px;padding:14px 16px 13px;display:flex;flex-direction:column}#ps dt{order:2;font:500 15px/1.35 var(--ps)}#ps dt span{display:block;margin-top:6px}#ps dd{margin:0 0 4px;font:400 clamp(24px,2.2vw,32px)/1.1 var(--dela)}
#ps .ax{display:flex;justify-content:space-between;font:700 15px/1.3 var(--ps);margin:0 0 8px}#ps .ax span:nth-child(2){text-align:center}#ps .ax span:last-child{text-align:right}#ps .rows{list-style:none;margin:0;padding:0}#ps .rows li{margin:0;padding:12px 0 14px;border-top:2px solid #1d2170;position:relative}#ps .rows .l{display:flex;flex-wrap:wrap;justify-content:space-between;gap:2px 16px;font:500 16px/1.35 var(--ps);margin:0 0 9px}#ps .rows .l strong{font-weight:800;font-size:18px}
#ps .tr{display:block;height:26px;position:relative;background:linear-gradient(90deg,transparent calc(50% - 1.5px),#1d2170 calc(50% - 1.5px),#1d2170 calc(50% + 1.5px),transparent calc(50% + 1.5px))}#ps .tr b{position:absolute;top:3px;height:20px;background:#1d2170;border-radius:3px;min-width:9px}#ps .tr i{position:absolute;width:16px;height:16px;margin-left:-8px;border-radius:50%;background:#fff;border:3px solid #1d2170}
#ps.go .tr b{transform:scaleX(0);transition:transform .9s cubic-bezier(.2,.8,.2,1)}#ps.go .tr i{left:50%!important;transition:left .9s cubic-bezier(.2,.8,.2,1)}#ps.go .on .tr b{transform:none}#ps.go .on .tr i{left:var(--x)!important}
@media(max-width:620px){#ps .rows .l{flex-direction:column}}@media(max-width:899px){#ps .top{padding:56px 20px 28px}#ps .bd{padding:42px 20px 38px}#ps .g{grid-template-columns:minmax(0,1fr)}}@media(prefers-reduced-motion:reduce){#ps .tr b,#ps .tr i{transition:none!important}}@media print{#ps .bd{break-inside:avoid;-webkit-print-color-adjust:exact;print-color-adjust:exact}#ps .tr b,#ps .key i{-webkit-print-color-adjust:exact;print-color-adjust:exact}}'''
def bar(v):
    a,b=(X(v),X(0)) if v<0 else (X(0),X(v))
    return f'<b style="left:{a}%;width:{round(b-a,2)}%;transform-origin:{"100%" if v<0 else "0"} 50%"></b>' if v else f'<b style="left:calc({X(0)}% - 5px);width:10px"></b>'
def band(s):
    k,t,d=BAND[s];lw=sorted(R[s]['law'].items(),key=lambda q:ch(q[1]));no=sorted(R[s]['none'].items(),key=lambda q:ch(q[1]))
    rows=''.join(f'<li><span class="l"><strong>{city(p)}</strong> <span>{r["before"]["mid"]} days, then {r["after"]["mid"]}. <strong>{say(ch(r)).capitalize()}</strong></span></span><span class="tr" aria-hidden="true">{bar(ch(r))}</span></li>' for p,r in lw)
    last=[-9]*7;dots=''
    for p,r in no:
        x=X(ch(r));q=next(i for i in range(7) if x-last[i]>=5);last[q]=x
        dots+=f'<i style="left:{x}%;--x:{x}%;top:{5+q*19}px" title="{city(p)}: {say(ch(r))}"></i>'
    ht=26+19*max(i for i in range(7) if last[i]>-9)
    n=len(no);f=fast[s]
    return f'<section class="bd" style="--k:{k}"><div class="w g"><div><h3>{t}</h3><p>{d}</p><dl><div><dt>got faster with the new penalty <span>Typical change: <strong>{say(typ[s]["law"]).replace(" ","&nbsp;")}</strong></span></dt><dd>{f["law"][0]} of {f["law"][1]}</dd></div><div><dt>got faster without one <span>Typical change: <strong>{say(typ[s]["none"]).replace(" ","&nbsp;")}</strong></span></dt><dd>{f["none"][0]} of {n}</dd></div></dl></div><div><div class="ax" aria-hidden="true"><span>60 days faster</span><span>No change</span><span>60 days slower</span></div><ul class="rows">{rows}<li><span class="l"><strong>{n} places with no new penalty</strong> <span>Same months. Each dot is one place</span></span><span class="tr" style="height:{ht}px" aria-hidden="true">{dots}</span></li></ul></div></div></section>'
JS="(function(){var r=document.getElementById('ps');if(!('IntersectionObserver' in window))return;if(matchMedia('(prefers-reduced-motion:reduce)').matches)return;r.classList.add('go');var o=new IntersectionObserver(function(e){e.forEach(function(x){if(x.isIntersecting){x.target.classList.add('on');o.unobserve(x.target)}})},{threshold:.2});Array.prototype.forEach.call(r.querySelectorAll('.bd'),function(b){o.observe(b)});addEventListener('beforeprint',function(){r.classList.remove('go')})})();"
for bad in('&','<'):assert bad not in JS,bad
FIG='<!-- wp:html -->\n<style>'+CSS+'</style>\n<div id="ps"><div class="top"><div class="w"><h2>About half got faster, either way</h2><p>Each bar is one place. It shows how much the middle wait for a new-home permit changed, from the year before the penalty to the year after. Nine of the ten moved by a week or less.</p><ul class="key"><li><i></i>A place with a new penalty</li><li><i class="o"></i>A place with no new penalty, in the same months</li></ul></div></div>'+''.join(band(s) for s in ST)+'</div>\n<script>'+JS+'</script>\n<!-- /wp:html -->'
# ---------- words ----------
sw=lambda r:f'{r["lo"]:+d} to {r["hi"]:+d}'.replace('-','\u2212').replace('+0','0')
sg=lambda v:('+' if v>0 else '\u2212' if v<0 else '')+str(abs(v))
row=lambda p,r:[f'<strong>{L(p,SRC[p])}</strong>',str(r['before']['mid']),str(r['after']['mid']),sg(ch(r)),sw(r),f'{r["before"]["n"]:,} and {r["after"]["n"]:,}']
HEAD=['Place','Year before, in days','Year after, in days','Change','Usual swing','Permits counted'];SHORT=['','Before','After','Change','Usual swing','Permits']
def html_table(rows,cap,more=False):
    return '<table><caption>'+cap+'</caption><thead><tr>'+''.join(f'<th scope="col">{x}</th>' for x in HEAD)+'</tr></thead><tbody>'+''.join(('<tr class="me">' if more else '<tr>')+''.join((f'<th scope="row">{x}</th>' if i==0 else f'<td data-l="{SHORT[i]}">{x}</td>') for i,x in enumerate(r))+'</tr>' for r in rows)+'</tbody></table>'
WHEN={'Florida':'Florida: applications from October 2020 to September 2021, then October 2021 to September 2022','Texas':'Texas: applications from September 2022 to August 2023, then September 2023 to August 2024','North Carolina':'North Carolina: applications from July 2023 to June 2024, then October 2024 to September 2025'}
TB='<!-- wp:html -->\n<style>#page .nt table{width:100%;border-collapse:collapse;margin:0 0 34px;font:500 16px/1.4 var(--ps)}#page .nt caption{text-align:left;font-weight:800;font-size:18px;line-height:1.35;padding:0 0 8px}#page .nt th,#page .nt td{text-align:right;padding:10px 0 10px 12px;border:0;border-bottom:1px solid #b9c0e4;vertical-align:top;font-weight:500}#page .nt th:first-child{text-align:left;padding-left:0}#page .nt thead th{font-weight:800;font-size:15px;border-bottom:3px solid #1d2170;vertical-align:bottom}#page .nt summary{cursor:pointer;font:800 18px/1.4 var(--ps);padding:14px 0;border-top:3px solid #1d2170}#page .nt details[open] summary{margin:0 0 16px}@media(max-width:700px){#page .nt thead{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%)}#page .nt tr{display:grid;grid-template-columns:1fr 1fr;gap:3px 14px;padding:13px 0;border-bottom:1px solid #b9c0e4}#page .nt th,#page .nt td{border:0;padding:0;text-align:left}#page .nt th:first-child{grid-column:1/-1;font-size:18px}#page .nt td:before{content:attr(data-l) ": ";font-weight:700}}</style>\n<div class="nt">'+''.join(html_table([row(p,r) for p,r in sorted(R[s]['law'].items(),key=lambda q:ch(q[1]))],WHEN[s]) for s in ST)+'<details><summary>See the places with no new penalty</summary>'+''.join(html_table([row(p,r) for p,r in sorted(R[s]['none'].items(),key=lambda q:ch(q[1]))],'Same months as '+s,True) for s in ST)+'</details></div>\n<!-- /wp:html -->'
B=page('Do penalties make permits faster?','Three states made it cost something to be late with a new-home permit. We checked ten places, the year before and the year after. Five got faster. So did about half of the places with no new penalty.',sc('deadline')+'\n\n'+FIG+'\n\n'+
grp(h('How sure are we?')+'\n\n'+ls([
 '<strong>Fairly sure:</strong> most of these places saw no big, quick drop. In eight of the ten, the change was no bigger than the usual swing from month to month.',
 '<strong>Fairly sure:</strong> two places did move. In San Antonio, the middle wait went from 15 days to 10, then to 7 a year later. In Gainesville, it went from 49 days to 91. The records do not say why.',
 '<strong>Not sure:</strong> that the penalties did nothing. They may have sped up the first answer, and most of these records do not show that date. They may also need more than a year.',
 '<strong>What would change our minds:</strong> the date of the first review on every permit, or records from more places in these three states.']))+'\n\n'+
grp(h('Three reasons a penalty may not show up')+'\n\n'+p('All three states already had a deadline for these permits. The new laws added a cost for missing it, or a bigger one. We read the laws, and these are our best guesses. We did not test them.')+'\n\n'+ls([
 '<strong>The law counts fewer days than the applicant does.</strong> We count from the day an application comes in to the day the permit goes out. That includes days when the applicant is fixing plans. North Carolina\u2019s penalty covers only the first review.',
 '<strong>A letter can stop it.</strong> In Florida, the fee does not drop if the office sends its reasons in writing before the deadline.',
 '<strong>It does not happen by itself.</strong> In Texas, somebody has to find the outside engineer first.'],True),bg='secondary')+'\n\n'+
grp(h('What to do with this')+'\n\n'+cols([
 h('If you run a permit office',3,'24px')+'\n\n'+p('Save three dates on every permit: the day it came in, the day you first answered and the day it went out. Then you can show how many of the days were yours.')+'\n\n'+btns([('Make a one-page report','/permit-report-card/')]),
 h('If you are writing a deadline law',3,'24px')+'\n\n'+p('Ask offices to post those same three dates. Start a year before the penalty does. Then everyone can see what changed.')+'\n\n'+btns([('Compare 25 deadline laws','/permit-shot-clock-laws/')])])+'\n\n'+
 p('<strong>Is your clock new?</strong> Tennessee\u2019s deadlines for plats and site plans start January 1, 2027. '+L('Read what changes there','/briefs/tennessee-plan-review-clock/')+'. The first day is the best day to start saving dates.'),size='1100px')+'\n\n'+
grp(h('The numbers')+'\n\n'+p('The middle wait means half the permits took longer and half took less. The usual swing shows how far the change could move just from one month to the next. If it runs from below zero to above zero, the change may be nothing special.')+'\n\n'+TB+'\n\n'+btns([('Download every row','https://kylemcdougle.github.io/ai-maturity-tool/data/permit-penalty-study.csv'),('More free data','/permit-data/')]),size='1000px',bg='secondary')+'\n\n'+
grp(h('How we counted')+'\n\n'+ls([
 f'<strong>New homes only.</strong> We used {TOT:,} permits from 18 places, picked by each place\u2019s own label for a new home. In the three states, we took each open file we found that had both dates, enough permits and steady labels. We left out Cape Coral, Florida, because its labels changed in 2022.',
 '<strong>Calendar days</strong> from the application date to the issue date. A permit belongs to the month its application came in.',
 '<strong>A full year before and a full year after.</strong> North Carolina\u2019s rule was written to start July 1, 2024, but a veto held it up until September 11. We skip those three months, so its year after starts in October.',
 '<strong>Only permits that went out within 365 days,</strong> so each year gets the same chance to finish. Gainesville\u2019s file stops in February 2023. That could only make its year after look faster than it was.',
 '<strong>The usual swing</strong> comes from drawing whole months again at random, 2,000 times, and keeping the middle 90% of the results.',
 '<strong>The places with no new penalty</strong> are Baton Rouge, Chicago, Cincinnati, Mesa, Montgomery County in Maryland, New Orleans, Norfolk and Seattle. Some are used for more than one state. They come from the first 14 places on '+L('our wait-time list','/permit-wait-times/')+'. The others in that group had too few permits or years, waits close to a year, or new state rules of their own. For Florida\u2019s months we added places in Texas and North Carolina, because their penalties had not started. For North Carolina\u2019s months we left out Seattle, because Washington began its own refunds in January 2025. We did not check every law in those other states.',
 '<strong>We tried it two more ways:</strong> only permits that went out within 180 days, and skipping the first three months. The typical place with a penalty came out between 1 day slower and 7 days faster than the rest. With this few places, that can be luck.',
 '<strong>Other things changed too.</strong> In Austin, new-home permits fell by more than half the year before the penalty. Fewer applications can make any office look faster.']))+'\n\n'+
grp(h('Be fair to these offices')+'\n\n'+p('They post their records for anyone to check. Many places do not. A slower year is not proof of a bad office, and we have not talked with any of them. If you work in one, tell us what we missed.')+'\n\n'+btns([('Tell us what we missed','/contact/'),('Ask in the forum','/forum/permit-rules-and-deadlines/')]),bg='secondary')+'\n\n'+
grp(h('Sources',size='26px')+'\n\n'+ls([
 L('Florida, Chapter 2021-224, section 4',LAWS['fl'])+' (the fee drop, from October 1, 2021)',
 L('Texas Local Government Code, chapter 247',LAWS['tx'])+' (outside reviewers, from September 1, 2023) and '+L('section 214.904',LAWS['tx2'])+' (the 45-day deadline, from 2005)',
 L('North Carolina, Session Law 2024-49, section 1.4',LAWS['nc'])+' (the refund), '+L('the bill\u2019s history',LAWS['nch'])+' (the veto) and '+L('Session Law 2020-25',LAWS['nc2'])+' (the 15-workday rule was already there)',
 L('Washington, RCW 36.70B.080',LAWS['wa'])+' (its own refunds, from January 1, 2025)',
 'Permit records: each place in the tables links to its own public records. We downloaded them on '+CHK+'.'],size='16px')+'\n\n'+
 p(f'G3C did this study with help from AI and checked the facts against the sources above on {CHK}. It shows what happened, not what caused it. This is general information, not legal advice. See something wrong? <a href="/contact/">Tell us</a> and we will fix it.','16px')))
def data():
    out='/home/claude/ai-maturity-tool/data/';f=io.StringIO();w=csv.writer(f)
    w.writerow(['state_with_the_penalty','penalty_started','place','group','permits_year_before','middle_wait_before_days','slowest_tenth_before_more_than_days','permits_year_after','middle_wait_after_days','slowest_tenth_after_more_than_days','change_in_middle_wait_days','usual_swing_low','usual_swing_high','middle_wait_two_years_before_days','source'])
    n=0
    for s in ST:
        for k in('law','none'):
            for q,r in sorted(R[s][k].items(),key=lambda z:ch(z[1])):
                t=r['two'];w.writerow([s,{'Florida':'2021-10-01','Texas':'2023-09-01','North Carolina':'2024-07-01 (law on 2024-09-11)'}[s],q,'new penalty' if k=='law' else 'no new penalty',r['before']['n'],r['before']['mid'],r['before']['p90'],r['after']['n'],r['after']['mid'],r['after']['p90'],ch(r),r['lo'],r['hi'],t['mid'] if t else '',SRC[q]]);n+=1
    open(out+'permit-penalty-study.csv','w',encoding='utf-8-sig',newline='').write(f.getvalue());print('permit-penalty-study.csv',n,'rows')
if __name__=='__main__':
    save('do-penalties-make-permits-faster',B)
    if 'data' in sys.argv:data()
