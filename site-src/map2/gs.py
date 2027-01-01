# show saved .gov search results: python3 gs.py [-n CHARS] TOOLU_ID...
import json,re,glob,sys,html
D='/tmp/claude-tool-results/d4af0133-3479-5050-b079-f96e06377e4b/'
a=sys.argv[1:];n=420
if a and a[0]=='-n':n=int(a[1]);a=a[2:]
def load(i):
    s=open(glob.glob(D+i+'*')[0],encoding='utf-8').read()
    try:return json.loads(s)
    except Exception:
        k=s.find('{');d,_=json.JSONDecoder().raw_decode(s[k:]);return d
def find(o,k):
    if isinstance(o,dict):
        if k in o:return o[k]
        for v in o.values():
            r=find(v,k)
            if r is not None:return r
    if isinstance(o,list):
        for v in o:
            r=find(v,k)
            if r is not None:return r
if __name__=='__main__':
    for i in a:
        d=load(i);R=find(d,'results') or []
        print('=====',i[-8:],find(d,'query') or '',len(R))
        for r in R:
            sn=r.get('snippet') or r.get('description') or ' '.join(r.get('snippets',[]) or [])
            if isinstance(sn,list):sn=' '.join(sn)
            sn=re.sub(r'\s+',' ',html.unescape(sn))
            print('*',(r.get('title') or '')[:110],'|',(r.get('url') or '')[:190]);print('   ',sn[:n])
