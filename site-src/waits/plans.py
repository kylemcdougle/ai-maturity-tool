"""Homes built from a plan the office had already approved, against other new homes. Writes plans.json."""
from waits import *
O={}
for place,n,a,b,k,rep,oth in (('Maricopa County, AZ','maricopa','ApplicationDate','IssuedDate','WorkClass','Production','New Construction'),('Cape Coral, FL','cape','APPLYDATE','ISSUEDATE','Work_Class','BLD - Single Family Mastered','BLD - Single Family')):
    F=[(t[k],ms(t[b]),(ms(t[b])-ms(t[a])).days) for t in feats(n) if t[a] and t[b]]; r={}
    for key,w in (('repeat',rep),('other',oth)):
        v=[d for c,_,d in F if c==w and d>=0]; r[key]=dict(n=len(v),fast=q(v,.25),mid=q(v,.5),slow=q(v,.9),in30=round(100*sum(d<=30 for d in v)/len(v)),label=w)
    M=sorted({i.strftime('%Y-%m') for c,i,_ in F if c==rep}); f=0
    for m in M:
        x=q([d for c,i,d in F if c==rep and i.strftime('%Y-%m')==m],.5); y=q([d for c,i,d in F if c==oth and i.strftime('%Y-%m')==m],.5); f+=x<y
    r['months']=len(M); r['months_faster']=f; O[place]=r; print(place,r)
json.dump(O,open('/home/claude/waits/plans.json','w'),indent=1)
