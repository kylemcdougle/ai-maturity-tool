from study import *
RES=json.load(open('results.json')); use=collections.defaultdict(set)
for law,L in LAWS.items():
    W=windows(L)
    for kind in ('law','none'):
        for p in RES[law][kind]:
            for k in ('before','after'):
                q,b=W[k]
                while q<b: use[p].add(q); q=ym(q//100,q%100,1)
T=sum(n for p,mm in use.items() for q,d,n in DATA[p] if q in mm and 0<=d<=365); print('PERMITS',T,'places',len(use))
# one row for each place, application month and number of days, so anyone can run the count again
import csv as C
c=collections.Counter()
for p in DATA:
    lo,hi=min(min(use[p]),999999),max(use[p])
    for q,d,n in DATA[p]:
        if q>=201910 and d>=0 and q<=202512: c[(p,q,d)]+=n
print('rows',len(c))
json.dump(dict(permits=T,places=len(use)),open('count.json','w'))
with open('/home/claude/ai-maturity-tool/data/permit-penalty-study-counts.csv','w',newline='') as f:
    w=C.writer(f); w.writerow(['place','application_month','days_to_permit','permits'])
    for (p,q,d),n in sorted(c.items()): w.writerow([p,f'{q//100}-{q%100:02d}',d,n])
