from study import *
import io as _io
S_=lambda v:(sorted(v)[len(v)//2] if len(v)%2 else (sorted(v)[len(v)//2-1]+sorted(v)[len(v)//2])/2)
RES=json.load(open('results.json'))
for law,L in LAWS.items():
    y,m=L['start']; print('==',law)
    for nm,cap,skip in (('main',365,0),('issued within 180 days',180,0),('leave out the first 3 months',365,3)):
        o={}
        for kind in ('law','none'):
            ch=[];pc=[];p9=[];sh=[]
            for p in RES[law][kind]:
                W=windows(L); Y,M=L.get('after',L['start']); b=stat(DATA[p],*W['before'],L['lim'],cap); a=stat(DATA[p],ym(Y,M,skip),ym(Y,M,12+skip),L['lim'],cap)
                ch.append(a['mid']-b['mid']); pc.append(100*(a['mid']-b['mid'])/b['mid']); p9.append(a['p90']-b['p90']); sh.append(a['lim']-b['lim'])
            o[kind]=(ch,S_(ch),round(S_(pc)),S_(p9),round(S_(sh),1))
        print('  ',nm); print('      law  ',o['law']); print('      none ',o['none'])
    # against two years before
    for kind in ('law','none'):
        q=[(p,r['two']['mid'],r['before']['mid'],r['after']['mid']) for p,r in RES[law][kind].items() if r['two']]
        print('   ',kind,'faster than both years',[x[0] for x in q if x[3]<min(x[1],x[2])],'slower than both',[x[0] for x in q if x[3]>max(x[1],x[2])])
tot=set(); n=0
use=collections.defaultdict(set)
for law,L in LAWS.items():
    W=windows(L)
    for kind in ('law','none'):
        for p in RES[law][kind]:
            for k in ('two','before','after'):
                a,b=W[k]; q=a
                while q<b: use[p].add(q); q=ym(q//100,q%100,1)
T1=T2=0
for p,mm in use.items():
    c=sum(n for q,d,n in DATA[p] if q in mm and 0<=d<=365); neg=sum(n for q,d,n in DATA[p] if q in mm and d<0); late=sum(n for q,d,n in DATA[p] if q in mm and d>365)
    law=any(p in L['places'] for L in LAWS.values()); T1+=c*law; T2+=c*(not law); print(f"   {p:22} used {c:6} over a year {late:5} negative {neg}")
print('law places',T1,'others',T2,'all',T1+T2)
lawonly=0
for law,L in LAWS.items():
    y,m=L['start']
    for p in L['places']:
        r=RES[law]['law'][p]; lawonly+=r['before']['n']+r['after']['n']+(r['two'] or {'n':0})['n']
print('law places in their own three years',lawonly)
