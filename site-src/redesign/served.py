# turn a raw Apify fetch into the served HTML. usage: served.py FILE OUT
import json,sys,base64
t=open(sys.argv[1]).read().split('\n')[0];d=json.loads(t);b=d['body']
if isinstance(b,str):
    try:b=json.loads(b)
    except Exception:pass
r=b
if isinstance(b,dict):
    r=b.get('raw') or b
    if isinstance(r,dict):r=r.get('content') or r.get('data') or r.get('body') or r
if isinstance(r,str) and not r.lstrip().startswith('<'):
    try:r=base64.b64decode(r).decode('utf-8')
    except Exception as e:print('not base64',e)
print(type(r),{k:str(v)[:90] for k,v in b.items()} if isinstance(b,dict) else '');open(sys.argv[2],'w').write(r if isinstance(r,str) else json.dumps(r));print(len(r))
