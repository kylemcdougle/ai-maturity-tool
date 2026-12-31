# a second count with different code (pandas, medians by linear rule), to catch slips in study.py
import json,glob,re,io,sys
import pandas as pd
R='raw/'
def load(n):
    d,_=json.JSONDecoder().raw_decode(open(R+n+'.txt').read()); return d['body']
def arc(pat,a,i):
    f=[]
    for x in sorted(glob.glob(R+pat+'*.txt')):
        b=load(x[len(R):-4])
        try: j=json.loads(b)['features']
        except Exception: j=[json.loads(m) for m in re.findall(r'\{"attributes":\{[^{}]*\}\}',b)]
        f+= [q['attributes'] for q in j]
    t=pd.DataFrame(f); t=t.assign(s=pd.to_datetime(t[a],unit='ms').dt.normalize(),e=pd.to_datetime(t[i],unit='ms').dt.normalize(),n=1); return t
def csvd(names,a,b): 
    t=pd.concat([pd.read_csv(io.StringIO(load(n))) for n in names]); return t.assign(s=pd.to_datetime(t[a]),e=pd.to_datetime(t[b]))
def ck(names):
    t=pd.concat([pd.DataFrame(json.loads(load(n))['result']['records']) for n in names]); return t.assign(s=pd.to_datetime(t.s.str[:10]),e=pd.to_datetime(t.i.str[:10]),n=t.n.astype(int))
def soc(names):
    t=pd.concat([pd.read_csv(io.StringIO(load(n))) for n in names]).dropna(subset=['d','m']); return t
def span(t,a,b):
    a,b=pd.Timestamp(a),pd.Timestamp(b); q=t[(t.s>=a)&(t.s<b)&t.e.notna()]; d=(q.e-q.s).dt.days; q=q.assign(d=d); q=q[(q.d>=0)&(q.d<=365)]; v=q.d.repeat(q.n); return len(v),v.median()
def spanm(t,a,b):
    q=t[(t.m>=a)&(t.m<b)&(t.d>=0)&(t.d<=365)]; v=q.d.repeat(q.n.astype(int)); return len(v),v.median()
E=json.load(open('results.json')); bad=0
def cmp(law,p,k,got):
    global bad
    w=E[law]['law' if p in E[law]['law'] else 'none'][p][k]; ok=got[0]==w['n'] and abs(got[1]-w['mid'])<=.5; bad+=not ok; print('ok ' if ok else 'BAD',law,p,k,got,(w['n'],w['mid']))
al=arc('alachua_2','ApplicationDate','IssueDate'); w=al.WorkDescription.fillna('')
al=al[w.str.contains(r"\bSFR\b|single[- ]family|\bSF[DH]\b|new (?:home|house|residence)",case=False,regex=True)&~w.str.contains(r"town ?ho|unit town|commercial|clubhouse|apartment|barn|\bADU\b|accessory dwelling|mobile home|classroom|duplex",case=False,regex=True)]
le=arc('leon','AppliedDate','IssuedDate'); le=le[(le.Jurisdiction=='Leon County')&(le.PermitClass=='Single Family Detached')]
ga=csvd(['gainesville'],'submit','issue'); ga=ga[ga.classification=='Residential Single Family']
FL=(('before','2020-10-01','2021-10-01'),('after','2021-10-01','2022-10-01'));TX=(('before','2022-09-01','2023-09-01'),('after','2023-09-01','2024-09-01'));NC=(('before','2023-07-01','2024-07-01'),('after','2024-10-01','2025-10-01'))
for p,t in (('Alachua County, FL',al),('Leon County, FL',le),('Gainesville, FL',ga)):
    for k,a,b in FL: cmp('Florida',p,k,span(t,a,b))
o=soc(['orlando_g'])
for k,a,b in (('before',202010,202110),('after',202110,202210)): cmp('Florida','Orlando, FL',k,spanm(o,a,b))
sa=ck(['sanantonio_old0','sanantonio_old1','sanantonio_old2','sanantonio_new']); sm=arc('sanmarcos','APPLIED','ISSUED'); au=soc(['austin0','austin'])
for p,t in (('San Antonio, TX',sa),('San Marcos, TX',sm)):
    for k,a,b in TX: cmp('Texas',p,k,span(t,a,b))
for k,a,b in (('before',202209,202309),('after',202309,202409)): cmp('Texas','Austin, TX',k,spanm(au,a,b))
for p,pat,a1,i1 in (('Wake County, NC','wake','APPLICATION_DATE','ISSUE_DATE'),('Raleigh, NC','raleigh','applieddate','issueddate'),('Greensboro, NC','greensboro','EntryDate','IssuedDate')):
    t=arc(pat,a1,i1)
    for k,a,b in NC: cmp('North Carolina',p,k,span(t,a,b))
S={'Baton Rouge, LA':'batonrouge','Chicago, IL':'chicago','Mesa, AZ':'mesa','Montgomery County, MD':'montgomery','New Orleans, LA':'neworleans','Norfolk, VA':'norfolk','Seattle, WA':'seattle'}
Wm={'Florida':((202010,202110),(202110,202210)),'Texas':((202209,202309),(202309,202409)),'North Carolina':((202307,202407),(202410,202510))}
for law,(A,B) in Wm.items():
    for p,n in S.items():
        if p in E[law]['none']:
            t=soc([n+'0',n]); cmp(law,p,'before',spanm(t,*A)); cmp(law,p,'after',spanm(t,*B))
print('problems',bad)
