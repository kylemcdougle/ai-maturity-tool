"""New-home permits issued from December 2025 through November 2026: the middle wait, fastest quarter and slowest tenth."""
import sys,glob,collections; sys.path.insert(0,'/home/claude/study'); sys.path.insert(0,'/home/claude/build')
import warnings; warnings.filterwarnings('ignore')
import csv,io,json,re,datetime as D
from bd import body
R='/home/claude/waits/raw/'
A,B=D.date(2025,12,1),D.date(2026,12,1)
ms=lambda v: None if v in (None,'') else D.date.fromisoformat(v[:10].replace('/','-')) if isinstance(v,str) else D.datetime.fromtimestamp(v/1000,D.timezone.utc).date()
day=lambda s: D.date.fromisoformat(s[:10]) if s and s[:4].isdigit() else None
def q(v,f):
    """smallest number of days that at least a share f of the permits took, or less"""
    v=sorted(v); k=max(1,-(-len(v)*f//1)); return v[int(k)-1]
def soc(n):
    o=[]
    for r in csv.DictReader(io.StringIO(body(R+n+'.txt')[1])):
        if r['d'] not in ('',None): o+=[int(float(r['d']))]*int(float(r['n']))
    return o
def feats(n):
    o=[]
    for f in sorted(glob.glob(R+n+'*.txt')):
        d=json.loads(body(f)[1]); assert 'features' in d,(f,str(d)[:200])
        if d.get('exceededTransferLimit') and not re.search(r'_\d\.txt$',f): print('!! cut short',f,len(d['features']))
        o+=[x['attributes'] for x in d['features']]
    return o
def arc(n,a,i,keep=lambda t:True):
    o=[];miss=0;seen=[]
    for t in feats(n):
        if not keep(t): continue
        s,e=ms(t[a]),ms(t[i])
        if not s or not e: miss+=1; continue
        seen.append(e); o.append((e-s).days)
    return o,miss,(min(seen),max(seen)) if seen else None
def show(name,v,miss=0,span=None):
    neg=sum(1 for d in v if d<0); v=[d for d in v if d>=0]
    m=collections.Counter()
    print(f"{name:22} n={len(v):5} fast={q(v,.25):4} mid={q(v,.5):4} slow={q(v,.9):5} neg={neg} missing={miss} {span or ''}")
    return dict(n=len(v),fast=q(v,.25),mid=q(v,.5),slow=q(v,.9))
if __name__=='__main__':
    show('Austin (check)',soc('austin'))
    show('Orlando',soc('orlando'))
