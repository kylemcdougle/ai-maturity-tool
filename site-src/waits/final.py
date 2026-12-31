"""Builds waits.json: 30 places, new-home permits. The first 14 come from the December 25, 2026 count (kept as they were);
the other 16 are counted here from raw/."""
from waits import *
import numpy as np
AG='https://www.arcgis.com/home/item.html?id='
hm=re.compile(r"\bSFR\b|single[- ]family|\bSF[DH]\b|new (home|house|residence)",re.I); nh=re.compile(r"town ?ho|unit town|commercial|clubhouse|apartment|barn|\bADU\b|accessory dwelling|mobile home|classroom|duplex",re.I)
def sa():
    o=[]
    for r in json.loads(body(R+'sanantonio.txt')[1])['result']['records']:
        s,i=day(r['s']),day(r['i'])
        if s and i and A<=i<B: o+=[(i-s).days]*int(r['n'])
    return o
def leon():
    b=body(R+'leon.txt')[1]; i=b.find('"features":[')+12; dec=json.JSONDecoder(); o=[]
    while True:
        while i<len(b) and b[i] in ' ,\n': i+=1
        try: r,i=dec.raw_decode(b,i)
        except Exception: break
        t=r['attributes']
        if t['Jurisdiction']=='Leon County' and t['PermitClass']=='Single Family Detached' and t['AppliedDate'] and t['IssuedDate']: o.append((ms(t['IssuedDate'])-ms(t['AppliedDate'])).days)
    return o
alach=lambda t:bool(hm.search(t['WorkDescription'] or '')) and not nh.search(t['WorkDescription'] or '')
one_va=lambda t:bool(re.search(r'single family|\bSF\b|SFR|SFD',t['WorkDesc'] or '',re.I)) and not re.search('town|duplex',t['WorkDesc'] or '',re.I)
garage=lambda t:bool(re.search(r'garage|shed|porch|deck',t['work_description'] or '',re.I)) and not re.search(r'house|home|dwelling|sfr|single|residen',t['work_description'] or '',re.I)
one_de=lambda t:bool(re.search(r'one.?family|single.?family',t['proposed_use_type'] or '',re.I)) and not re.search(r'two|multi',t['proposed_use_type'] or '',re.I) and not garage(t)
NEW=[ # place, days, note, link
 ('Sioux Falls, SD',arc('siouxfalls','APPLYDATE','ISSUEDATE')[0],'Permits marked "New, Single Family."',AG+'73b11d64ccc44fdd84d4ac7446676813'),
 ('San Antonio, TX',sa(),'Permits marked "Res New Building Permit."','https://data.sanantonio.gov/dataset/building-permits'),
 ('Alachua County, FL',arc('alachua','ApplicationDate','IssueDate',alach)[0],'Homes outside the cities. We picked them by the work description.',AG+'897058ec94ff4f9cb548ca666174cf49'),
 ('Olathe, KS',arc('olathe','APPLYDATE','ISSUEDATE',lambda t:not re.match('TEST',t['DESCRIPTION'] or ''))[0],'Permits marked "Single Family."',AG+'3365b09f6c844d48a8a4e75b998e8fb9'),
 ('Wake County, NC',arc('wake','APPLICATION_DATE','ISSUE_DATE')[0],'Places where the county gives the permit. Includes two-family homes.',AG+'5d02034e91384142b7c431901d6919a2'),
 ('Greensboro, NC',arc('greensboro','EntryDate','IssuedDate')[0],'New construction, one-family homes.',AG+'7ab0dba8aaa2495c8c6b0e3a85831ca7'),
 ('Leon County, FL',leon(),'Houses outside Tallahassee.',AG+'2df272b3de2f4f8bbd2267c1c8d947a0'),
 ('San Marcos, TX',arc('sanmarcos','APPLIED','ISSUED')[0],'New single-family permits.',AG+'7ed311dfe4874258a8610b3b10f41ad4'),
 ('Nashville, TN',arc('nashville','Date_Entered','Date_Issued')[0],'Permits marked "Single Family Residence."',AG+'2576bfb2d74f418b8ba8c4538e4f729f'),
 ('Virginia Beach, VA',arc('vabeach','ApplicationDate','IssueDate',one_va)[0],'Single-family homes, picked by the work description.',AG+'15292e05ab3a42d5984e6033b2f6a6d4'),
 ('Detroit, MI',arc('detroit','submitted_date','issued_date',one_de)[0],'Only NN permits, for new one-family homes.','https://data.detroitmi.gov/datasets/building-permits'),
 ('Raleigh, NC',arc('raleigh','applieddate','issueddate')[0],'Permits marked "New Residential Dwelling."',AG+'bdfad82b15344d37beb28d7f90b6c4be'),
 ('Cape Coral, FL',arc('cape','APPLYDATE','ISSUEDATE')[0],'Permits marked "Single Family."',AG+'9d9934d4e3a24bc786eb44d4f1dd9c68'),
 ('Orlando, FL',soc('orlando'),'New building permits marked "Residential 1/2." Includes two-family homes.','https://data.cityoforlando.net/d/ryhf-m453'),
 ('Maricopa County, AZ',arc('maricopa','ApplicationDate','IssuedDate')[0],'Homes outside the cities.',AG+'86909eb1ea9149308abaadba377f388f'),
 ('Miami-Dade County, FL',arc('miamidade','ApplicationDate','PermitIssuedDate')[0],'Main permits only. Includes duplexes and townhouses.',AG+'6db5f56e886446df88313ca279e59120'),
]
def old():
    s=open('/home/claude/waits/first14.html').read(); o=[]
    for m in re.finditer(r'<tr data-d="(\d+)"><td>\d+</td><td><b>(.*?)</b>(?:<em>(.*?)</em>)?<small>(.*?) <a href="(.*?)".*?<strong>(.*?)</strong></td><td>(\d+) days? or less</td><td>More than ([\d,]+) days</td><td>([\d,]+)</td></tr>',s):
        o.append(dict(place=m[2],mid=int(m[1]),fast=int(m[7]),slow=int(m[8].replace(',','')),n=int(m[9].replace(',','')),tag=m[3] or '',note=m[4],url=m[5],counted='2026-12-25'))
    assert len(o)==14,len(o); return o
if __name__=='__main__':
    P=old()
    for name,v,note,url in NEW:
        neg=sum(1 for d in v if d<0); v=[d for d in v if d>=0]; a=np.array(v)
        r=dict(place=name,mid=q(v,.5),fast=q(v,.25),slow=q(v,.9),n=len(v),tag='Few permits' if len(v)<100 else '',note=note.replace('NN',str(len(v))),url=url,counted='2026-12-31')
        for k,f in (('fast',25),('mid',50),('slow',90)): assert r[k]==int(np.percentile(a,f,method='inverted_cdf')),(name,k)
        if neg: r['left_out']=neg
        P.append(r)
    P.sort(key=lambda r:(r['mid'],r['fast'],r['slow'])); 
    json.dump(dict(places=P,permits=sum(r['n'] for r in P)),open('/home/claude/waits/waits.json','w'),indent=1)
    for i,r in enumerate(P,1): print(f"{i:2} {r['place']:24}{r['mid']:5}{r['fast']:5}{r['slow']:6}{r['n']:6} {r['tag']:12} {r['counted'][5:]} {r.get('left_out','')}")
    print(len(P),'places',sum(r['n'] for r in P),'permits',len({r['place'][-2:] for r in P}),'states','| 69 or less:',sum(1 for r in P if r['mid']<=69),'| 30 or less:',sum(1 for r in P if r['mid']<=30))
    for n,a,b,k in (('maricopa','ApplicationDate','IssuedDate','WorkClass'),('cape','APPLYDATE','ISSUEDATE','Work_Class')):
        for w in sorted({t[k] for t in feats(n)}):
            v=[d for d in arc(n,a,b,lambda t:t[k]==w)[0] if d>=0]; print(f"{n:9} {w:30} n={len(v)} fast={q(v,.25)} mid={q(v,.5)} slow={q(v,.9)} within 30 days {100*sum(1 for d in v if d<=30)/len(v):.0f}%")
