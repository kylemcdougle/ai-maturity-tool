import sys; sys.path.insert(0,'/home/claude/build')
from bd import *
import csv,io,datetime as D,glob,collections,os
R='/home/claude/study/raw/'
day=lambda s: D.date.fromisoformat(s[:10]) if s and s[:4].isdigit() else None
ms=lambda v: D.datetime.fromtimestamp(v/1000,D.timezone.utc).date() if v is not None else None
def arc(name,a,i,extra=()):
    out=[]
    for f in sorted(glob.glob(R+name+'*.txt')):
        st,b=body(f); d=json.loads(b)
        assert 'features' in d,(f,b[:200])
        if d.get('exceededTransferLimit'): print('!! cut short',f,len(d['features']))
        for x in d['features']:
            t=x['attributes']; out.append((ms(t[a]),ms(t[i]),1)+tuple(t[e] for e in extra))
    return out
def ck(names):
    out=[]
    for n in names:
        st,b=body(R+n+'.txt'); d=json.loads(b)['result']
        if d.get('records_truncated'): print('!! cut short',n)
        out+=[(day(r['s']),day(r['i']),int(r['n'])) for r in d['records']]
    return out
def med(v):
    v=sorted(v); N=sum(n for _,n in v); c=0
    for d,n in v:
        c+=n
        if c*2>=N: return d
def window(rows,a,b,cap=365):
    """permits applied for from a up to b, issued within cap days"""
    v=[((i-s).days,n) for s,i,n in ((r[0],r[1],r[2]) for r in rows) if s and i and a<=s<b and 0<=(i-s).days<=cap]
    N=sum(n for _,n in v)
    f=lambda k:round(100*sum(n for d,n in v if d<=k)/N) if N else None
    return dict(n=N,mid=med(v) if N else None,in30=f(30),in60=f(60),in90=f(90))
def soc(n):
    st,b=body(R+n+'.txt'); return [(int(float(r['m'])),int(float(r['d'])),int(float(r['n']))) for r in csv.DictReader(io.StringIO(b)) if r['d'] not in (None,'') and r['m']]
def wm(rows,a,b,cap=365):
    v=[(dd,n) for m,dd,n in rows if a<=m<b and 0<=dd<=cap]; N=sum(n for _,n in v); f=lambda k:round(100*sum(n for q,n in v if q<=k)/N) if N else None
    return dict(n=N,mid=med(v) if N else None,in30=f(30),in60=f(60),in90=f(90))
def tomonth(rows):
    """turn (applied, issued, n) into (yyyymm, days, n)"""
    return [(r[0].year*100+r[0].month,(r[1]-r[0]).days,r[2]) for r in rows if r[0] and r[1]]
