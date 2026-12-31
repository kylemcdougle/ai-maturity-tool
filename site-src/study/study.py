"""Did a penalty for missing a permit deadline make new-home permits faster?
Reads raw/, writes results.json and prints the tables."""
import warnings; warnings.filterwarnings('ignore')
from load import *
import random
def table(names):
    """rows of (yyyymm, days, permits)"""
    o=[]
    for n in names: o+=soc(n)
    return o
def csvdates(names,a,b,keep=None):
    o=[]
    for n in names:
        for x in csv.DictReader(io.StringIO(body(R+n+'.txt')[1])):
            if keep and not keep(x): continue
            o.append((day(x[a]),day(x[b]),int(x['n'])))
    return tomonth(o)
def leon():
    b=body(R+'leon.txt')[1]; i=b.find('"features":[')+12; dec=json.JSONDecoder(); o=[]
    while True:
        while i<len(b) and b[i] in ' ,\n': i+=1
        try: r,i=dec.raw_decode(b,i)
        except Exception: break
        t=r['attributes']
        if t['Jurisdiction']=='Leon County' and t['PermitClass']=='Single Family Detached': o.append((ms(t['AppliedDate']),ms(t['IssuedDate']),1))
    return o
def alachua():
    yes=re.compile(r"\bSFR\b|single[- ]family|\bSF[DH]\b|new (home|house|residence)",re.I); no=re.compile(r"town ?ho|unit town|commercial|clubhouse|apartment|barn|\bADU\b|accessory dwelling|mobile home|classroom|duplex",re.I); o=[]
    for f in ("alachua_20","alachua_21","alachua_22"):
        for x in json.loads(body(R+f+'.txt')[1])["features"]:
            t=x["attributes"]; w=t["WorkDescription"] or ""
            if yes.search(w) and not no.search(w): o.append((ms(t["ApplicationDate"]),ms(t["IssueDate"]),1))
    return o
APPS={}  # places whose files also list applications that never became permits
def full(name,rows): APPS[name]=[(r[0],r[1]) for r in rows]; return tomonth(rows)
DATA={
 'San Antonio, TX':tomonth(ck(["sanantonio_old0","sanantonio_old1","sanantonio_old2","sanantonio_new"])),
 'Austin, TX':table(['austin0','austin']),
 'San Marcos, TX':full('San Marcos, TX',arc('sanmarcos',"APPLIED","ISSUED")),
 'Wake County, NC':full('Wake County, NC',arc('wake',"APPLICATION_DATE","ISSUE_DATE")),
 'Raleigh, NC':full('Raleigh, NC',arc('raleigh',"applieddate","issueddate")),
 'Greensboro, NC':full('Greensboro, NC',arc('greensboro',"EntryDate","IssuedDate")),
 'Orlando, FL':table(['orlando_g']),
 'Gainesville, FL':csvdates(['gainesville'],'submit','issue',lambda x:x['classification']=='Residential Single Family'),
 'Alachua County, FL':full('Alachua County, FL',alachua()),
 'Leon County, FL':full('Leon County, FL',leon()),
 'Baton Rouge, LA':table(['batonrouge0','batonrouge']),
 'Chicago, IL':table(['chicago0','chicago']),
 'Cincinnati, OH':csvdates(['cincinnati0','cincinnati'],'applieddate','issueddate'),
 'Mesa, AZ':table(['mesa0','mesa']),
 'Montgomery County, MD':table(['montgomery0','montgomery']),
 'New Orleans, LA':table(['neworleans0','neworleans']),
 'Norfolk, VA':table(['norfolk0','norfolk']),
 'Seattle, WA':table(['seattle0','seattle']),
}
def ym(y,m,k): t=y*12+m-1+k; return t//12*100+t%12+1
LAWS={ # start, places, days that stand in for the legal limit
 'Florida':dict(start=(2021,10),places=['Orlando, FL','Alachua County, FL','Leon County, FL','Gainesville, FL'],lim=45),
 'Texas':dict(start=(2023,9),places=['San Antonio, TX','Austin, TX','San Marcos, TX'],lim=60),
 # the refund covers applications from July 1, 2024, but the veto was overridden on September 11, 2024,
 # so July to September 2024 is left out and the year after starts in October
 'North Carolina':dict(start=(2024,7),after=(2024,10),places=['Wake County, NC','Raleigh, NC','Greensboro, NC'],lim=30),
}
OTHER=['Baton Rouge, LA','Chicago, IL','Cincinnati, OH','Mesa, AZ','Montgomery County, MD','New Orleans, LA','Norfolk, VA','Seattle, WA']
CAP=365
# Washington began its own refunds and Florida changed its rules on January 1, 2025, inside North Carolina's after year
# San Antonio's file starts with permits issued on November 30, 2020, too late for Florida's year before
LEAVE={('Florida','San Antonio, TX'),('North Carolina','Seattle, WA'),('North Carolina','Orlando, FL'),('North Carolina','Alachua County, FL'),('North Carolina','Leon County, FL'),('North Carolina','Gainesville, FL')}
def windows(L):
    y,m=L['start']; Y,M=L.get('after',L['start'])
    return {'two':(ym(y,m,-24),ym(y,m,-12)),'before':(ym(y,m,-12),ym(y,m,0)),'after':(ym(Y,M,0),ym(Y,M,12)),'second':(ym(Y,M,12),ym(Y,M,24))}
def cells(rows,a,b,cap=CAP): return [(m,d,n) for m,d,n in rows if a<=m<b and 0<=d<=cap]
def stat(rows,a,b,lim,cap=CAP):
    v=[(d,n) for _,d,n in cells(rows,a,b,cap)]; N=sum(n for _,n in v)
    if not N: return None
    v.sort(); c=0; p={}
    for d,n in v:
        c+=n
        for q in (25,50,75,90):
            if q not in p and c*100>=q*N: p[q]=d
    return dict(n=N,mid=p[50],q25=p[25],q75=p[75],p90=p[90],lim=round(100*sum(n for d,n in v if d<=lim)/N,1))
def boot(rows,w1,w2,reps=2000,seed=7):
    """range of the change in the middle wait when whole months are drawn again at random"""
    rnd=random.Random(seed); out=[]
    def months(w):
        g=collections.defaultdict(list)
        for m,d,n in cells(rows,*w): g[m].append((d,n))
        return list(g.values())
    A,B=months(w1),months(w2)
    for _ in range(reps):
        a=[x for g in rnd.choices(A,k=len(A)) for x in g]; b=[x for g in rnd.choices(B,k=len(B)) for x in g]
        out.append(med(b)-med(a))
    out.sort(); return out[int(.05*reps)],out[int(.95*reps)-1]
if __name__=='__main__':
    RES={}
    for law,L in LAWS.items():
        y,m=L['start']; W=windows(L)
        print('\n=====',law,L['start'],'share within',L['lim'],'days')
        comp=[p for p in OTHER if (law,p) not in LEAVE]+[p for l2,x in LAWS.items() if l2!=law for p in x['places'] if (law,p) not in LEAVE and not (ym(*x['start'],0)<W['after'][1] and ym(*x['start'],0)>W['two'][0])]
        for kind,pl in (('law',L['places']),('none',comp)):
            for p in pl:
                r={k:stat(DATA[p],*w,L['lim']) for k,w in W.items()}
                if not r['before'] or not r['after'] or r['before']['n']<60 or r['after']['n']<60: print('   skip',p,r['before'] and r['before']['n'],r['after'] and r['after']['n']); continue
                lo,hi=boot(DATA[p],W['before'],W['after'],600 if kind=='none' else 2000)
                RES.setdefault(law,{}).setdefault(kind,{})[p]=dict(r,lo=lo,hi=hi)
                f=lambda s:'--' if not s else f"{s['mid']:>3}d n{s['n']:<5} in{L['lim']}:{s['lim']:.0f}% p90 {s['p90']}"
                print(f"  {kind:4} {p:22}",' | '.join(f(r[k]) for k in ('two','before','after','second')),f"| change {r['after']['mid']-r['before']['mid']:+d} ({lo:+d} to {hi:+d})")
    json.dump(RES,open('results.json','w'),indent=1)
    print('\nnever issued, share of applications by year of application')
    for p,rows in APPS.items():
        g=collections.defaultdict(lambda:[0,0])
        for s,i in rows:
            if s: g[s.year][0]+=1; g[s.year][1]+=i is None
        print('  ',p,{y:f"{100*b/a:.0f}% of {a}" for y,(a,b) in sorted(g.items())})
