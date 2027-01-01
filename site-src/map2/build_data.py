# Merge every batch into one list, add map positions, write final.json and the CSV. python3 build_data.py
import csv,json,re,subprocess,os,sys
sys.path.insert(0,'/home/claude/map2')
import geonamescache
from bs4 import BeautifulSoup as BS
import rec,rec2,rec3,rec4,rec5,ri
S={'Alabama':'AL','Alaska':'AK','Arizona':'AZ','Arkansas':'AR','California':'CA','Colorado':'CO','Connecticut':'CT','Delaware':'DE','District of Columbia':'DC','Florida':'FL','Georgia':'GA','Hawaii':'HI','Idaho':'ID','Illinois':'IL','Indiana':'IN','Iowa':'IA','Kansas':'KS','Kentucky':'KY','Louisiana':'LA','Maine':'ME','Maryland':'MD','Massachusetts':'MA','Michigan':'MI','Minnesota':'MN','Mississippi':'MS','Missouri':'MO','Montana':'MT','Nebraska':'NE','Nevada':'NV','New Hampshire':'NH','New Jersey':'NJ','New Mexico':'NM','New York':'NY','North Carolina':'NC','North Dakota':'ND','Ohio':'OH','Oklahoma':'OK','Oregon':'OR','Pennsylvania':'PA','Rhode Island':'RI','South Carolina':'SC','South Dakota':'SD','Tennessee':'TN','Texas':'TX','Utah':'UT','Vermont':'VT','Virginia':'VA','Washington':'WA','West Virginia':'WV','Wisconsin':'WI','Wyoming':'WY'}
SN={v:k for k,v in S.items()}
OLD='/home/claude/map2/old124.csv'
if not os.path.exists(OLD):open(OLD,'w',encoding='utf-8').write(open('/home/claude/ai-maturity-tool/data/permit-software-by-government.csv',encoding='utf-8-sig').read())
D={};order=[]
def put(g,s):
    k=(g,s)
    if k not in D:D[k]=dict(g=g,s=s,k='',sw='',was='',since='',cost='',src=[],note='');order.append(k)
    return D[k]
def srcadd(d,L):
    for l,u in L:
        if u and u not in [x[1] for x in d['src']]:d['src'].append([l,u])
# 1. the first list, checked December 25
for r in csv.DictReader(open(OLD,encoding='utf-8')):
    d=put(r['government'],S[r['state']]);d.update(k=r['kind'],sw=r['software'],note=r['note'])
    y=r['source_year_if_known'];d['oldsrc']=['Official page'+(f', {y}' if y else ''),r['source']]
def merge(L):
    for r in L:
        d=put(r['g'],r['s'])
        for f in('k','sw','was','since','cost'):
            if r[f]:d[f]=r[f]
        if r['since'] or r['was']:d['note']=r['note'] if not re.search('CHECK|NEED|404|seen in',r['note']) else ''
        elif r['note'] and not re.search('CHECK|NEED|404|seen in',r['note']):d['note']=r['note']
        new=[x for x in r['src'] if 'NEEDURL' not in x[1]]
        d['src']=new+[x for x in d['src'] if x[1] not in [n[1] for n in new]]
merge(rec.R);merge([r for r in rec2.R2 if (r['g'],r['s']) not in rec3.DROP]);merge(ri.RI);merge(rec3.R3);merge(rec4.R4);merge(rec5.R5)
for r in rec4.R4+rec5.R5:D[(r["g"],r["s"])]["st"]=r["st"]
for k,f in list(rec3.FIX.items())+list(rec3.FIX2.items())+list(rec4.FIX4.items())+list(rec5.FIX5.items()):
    assert k in D,k
    f=dict(f);add=f.pop('add',None);D[k].update(f)
    if add:srcadd(D[k],add)
for d in D.values():
    o=d.pop('oldsrc',None)
    if o and len(d['src'])<3:srcadd(d,[o])
# names and groups
LAB={'eTRAKiT':'TRAKiT (CentralSquare)','TRAKiT':'TRAKiT (CentralSquare)','Oracle Permitting and Licensing':'Oracle OPAL','MyGov (Tyler)':'MyGov','CentralSquare':'CentralSquare (product not named)','NIC Licensing Solutions':'NIC Licensing Solutions'}
GR={'CentralSquare (product not named)':'TRAKiT (CentralSquare)','Infor Public Sector':'Infor (Hansen)','Infor':'Infor (Hansen)','Infor (Hansen)':'Infor (Hansen)','Cityworks':'Cityworks PLL','Tyler Munis':'Other Tyler product','Tyler Technologies (product not named)':'Other Tyler product','Tyler State Regulatory Platform':'Other Tyler product','Tyler Technologies (LARS)':'Other Tyler product','Built by the city (JaxEPICS)':'Built by the office itself'}
MAIN='Accela|OpenGov|Tyler EPL (EnerGov)|MyGovernmentOnline|Clariti|Cloudpermit|Citizenserve|TRAKiT (CentralSquare)|SmartGov|GovWell|CityView|Cityworks PLL|Oracle OPAL|iWorQ|BS&A Online|Infor (Hansen)|SDL|MyGov|POSSE|Municity / CitySquared|PermitEyes|CivicPlus (CivicGov)|Salesforce|Evoke|AMANDA|GovPilot|Other Tyler product|Built by the office itself'.split('|')
for d in D.values():
    d['sw']=LAB.get(d['sw'],d['sw']);assert d['sw'],d
    g=GR.get(d['sw'],d['sw']);d['grp']=g if g in MAIN else 'Another product'
    t=d['since']
    d['st']=d.get('st') or ('survey' if 'state survey' in t or '2014 report' in t else 'planned' if re.match(r'(Planned|Starts|Required from|Being built|On the council agenda|Agreement on|Contract papers|The select board|The council approved it|Approved|Commissioners|Announced August 2025)',t) else 'live')
# positions
gc=geonamescache.GeonamesCache(min_city_population=500);C={}
for x in gc.get_cities().values():
    if x['countrycode']=='US':C.setdefault((x['name'].lower(),x['admin1code']),[]).append(x)
FIXPT={('Washington','DC'):(38.9072,-77.0369),('Saint Paul','MN'):(44.9537,-93.09),('St. John','IN'):(41.45,-87.47)}
CAP={'AL':(32.377,-86.3),'AZ':(33.448,-112.097),'CA':(38.5767,-121.4936),'IL':(39.798,-89.654),'MA':(42.358,-71.064),'MI':(42.7336,-84.5553),'NH':(43.2067,-71.538),'NM':(35.6822,-105.9397),'NY':(42.6526,-73.7573),'OH':(39.9614,-82.9988),'OK':(35.4922,-97.5033),'RI':(41.8309,-71.4149),'TN':(36.1659,-86.7844),'TX':(30.2747,-97.7404),'VA':(37.5388,-77.4336)}
miss=[];P=[]
def find(g,s):
    if (g,s) in FIXPT:return FIXPT[(g,s)]
    for n in(g,g.replace('St. ','Saint '),g.replace('Saint ','St. '),g.replace(' Township',''),'Town of '+g,g+' Township',g.replace('Mt. ','Mount '),'Village of '+g):
        h=C.get((n.lower(),s))
        if h:
            h=max(h,key=lambda x:x['population']);return(h['latitude'],h['longitude'])
json.dump([[d['g'],d['s'],d['k']] for d in D.values() if d['k']=='County'],open('/home/claude/map2/geo/counties.json','w'))
MAN=json.load(open('/home/claude/map2/geo/manual.json')) if os.path.exists('/home/claude/map2/geo/manual.json') else {}
pts=[]
for d in D.values():
    k=d['g']+'|'+d['s']
    if k in MAN:ll=MAN[k]
    elif d['k']=='State':ll=CAP[d['s']]
    elif d['k'] in('County','Regional'):ll=None
    else:
        ll=find(d['g'],d['s'])
        if not ll:miss.append(k)
    pts.append([d['g'],d['s'],d['k'],ll])
json.dump(pts,open('/home/claude/map2/geo/pts.json','w'))
r=subprocess.run(['node','/home/claude/map2/geo/proj.js'],capture_output=True,text=True);print(r.stdout[-1500:],r.stderr[-800:])
XY=json.load(open('/home/claude/map2/geo/xy.json'))
bad=[]
for d in D.values():
    q=XY.get(d['g']+'|'+d['s'])
    if not q:bad.append(d['g']+'|'+d['s'])
    d['xy']=q
print('places',len(D),'no position',bad,'city not found',miss)
CP=json.load(open('/home/claude/map2/census.json'))
for d in D.values():
    d['pop']=CP.get(d['g']+'|'+d['s'],0);w=d['was']
    d['sw1']=bool(w) and not re.search('2002 federal survey|2007 state guide',w) and not re.match(r'(Paper|PDF forms|Older systems|An older)',w)
L=sorted(D.values(),key=lambda d:(SN[d['s']],d['g']))
json.dump(L,open('/home/claude/map2/final.json','w'),ensure_ascii=False,indent=0)
from collections import Counter
print(Counter(d['grp'] for d in L).most_common());print(Counter(d['k'] for d in L));print('before',sum(1 for d in L if d['was']),'start',sum(1 for d in L if d['since']),'cost',sum(1 for d in L if d['cost']),'news',sum(1 for d in L if any(x[0].startswith('News') for x in d['src'])),Counter(d['st'] for d in L))
print('no source',[d['g'] for d in L if not d['src']],'states',len({d['s'] for d in L}),'none:',[s for s in SN if s not in {d['s'] for d in L}])
