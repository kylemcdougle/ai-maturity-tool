# grants for permit systems. Massachusetts rows come from the state's own list (ma_permit_grants.json, read January 1, 2027). The rest were typed from the award notices below.
import json,csv,sys,re
sys.path.insert(0,'/home/claude/map2')
from census import O
ML='https://www.mass.gov/info-details/community-compact-it-grant-recipients';W24='https://www.commerce.wa.gov/commerce-awards-3-million-to-boost-housing-production-pipeline/';W26='https://www.commerce.wa.gov/commerce-awards-475000-to-help-eight-local-governments-speed-up-housing-permits/';CO='https://cdola.colorado.gov/press-release/governor-polis-department-of-local-affairs-announce-latest-round-of-proposition-123';NY='https://dos.ny.gov/news/8-million-awarded-for-local-governments-efficiency-and-shared-services-2026'
R=[]
def add(g,s,n,a,y,yt,prog,what,src,cmp=1):R.append(dict(g=g,s=s,n=n,a=a,y=y,yt=yt,prog=prog,what=what,src=src,cmp=cmp))
for g,s,n,a,y in json.load(open('/home/claude/map2/ma_permit_grants.json')):
    add(g,s,n,a,y,'fiscal year','Community Compact IT Grant','Online permit system'+(' and parcel maps' if g=='Montgomery' else ' for two towns' if 'Chester' in g else ''),ML)
pl=lambda g,s:next(O['place'][s][g+x] for x in(' city',' town',' village') if g+x in O['place'][s])
for g,a in [('Anacortes',197335),('Arlington',183000),('Buckley',80000),('Carnation',100000),('La Center',194500),('Lakewood',240000),('Lynden',140000),('Port Townsend',60000),('Snoqualmie',117811),('Spokane',375000),('University Place',30000)]:add(g,'WA',pl(g,'WA'),a,2024,'year','Paper to Digital Grant','Move from paper to digital permits',W24)
for g,a in [('Jefferson County',94000),('Lewis County',78635)]:add(g,'WA',O['county']['WA'][g],a,2024,'year','Paper to Digital Grant','Move from paper to digital permits',W24)
for g,a,w,c in [('Lacey',70000,'New online permit system',1),('Tumwater',35000,'New online permit system',1),('Bellevue',70000,'Tools that check an application before it is sent',0)]:add(g,'WA',pl(g,'WA'),a,2026,'year','Permit Review Process Update Grant',w,W26,c)
add('Snohomish County Health Department','WA',O['county']['WA']['Snohomish County'],70000,2026,'year','Permit Review Process Update Grant','Send application data from one office to the other',W26,0)
add('Eagle','CO',pl('Eagle','CO'),212000,2025,'year','Local Planning Capacity Grant','Software for land use files and reviews',CO)
add('Amherst, with Williamsville','NY',None,250000,2026,'year','Local Government Efficiency Grant','Shared technology for development services',NY,0)
add('Schenectady, with Albany and Richfield Springs','NY',None,675000,2026,'year','Local Government Efficiency Grant','Shared code enforcement platform',NY,0)
add('Schuylerville, with Mechanicville and Stillwater','NY',None,35922,2026,'year','Local Government Efficiency Grant','Shared code enforcement update',NY,0)
json.dump(R,open('grants.json','w'))
if __name__=='__main__':
    import statistics as S
    C=[r for r in R if r['cmp']];print(len(R),'awards',len(C),'to compare; total',sum(r['a'] for r in R),'states',sorted({r['s'] for r in R}))
    for lo,hi in((0,5000),(5000,10000),(10000,25000),(25000,1e9)):
        z=sorted(r['a'] for r in C if lo<=r['n']<hi);print(lo,hi,len(z),z[0],S.median(z),z[-1])
    z=sorted(r['a'] for r in C);print('all',z[0],S.median(z),z[-1]);print([(r['g'],r['n'],r['a']) for r in R if r['s']!='MA'])
    for o in('/home/claude/ai-maturity-tool/data/permit-software-grants.csv',):
        with open(o,'w',newline='',encoding='utf-8') as f:
            w=csv.writer(f);w.writerow(['place','state','people_2020_census','amount_usd','year','year_type','program','what_it_paid_for','source'])
            for r in sorted(R,key=lambda r:(r['s'],-r['y'],r['g'])):w.writerow([r['g'],r['s'],r['n'] or '',r['a'],r['y'],r['yt'],r['prog'],r['what'],r['src']])
