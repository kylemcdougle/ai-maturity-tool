import sys,re,glob,json,html
sys.path.insert(0,'/home/claude/map2');sys.path.insert(0,'/home/claude/outside')
import rec2
from pdfmap import PDF
from rd import body,clean
D='/tmp/claude-tool-results/d4af0133-3479-5050-b079-f96e06377e4b/'
T={}
def addset(i):
    s=open(glob.glob(D+i+'*')[0],encoding='utf-8').read();k=s.find('{');d,_=json.JSONDecoder().raw_decode(s[k:])
    for it in d.get('items',[]):
        if it.get('url'):T[it['url'].rstrip('/').lower()]=re.sub(r'\s+',' ',html.unescape(it.get('text') or ''))
for i in sys.argv[1:]:addset(i)
for u,i in PDF.items():T[u.rstrip('/').lower()]=clean(body(i))
SINGLE=json.load(open('/home/claude/map2/single.json')) if glob.glob('/home/claude/map2/single.json') else {}
for u,i in SINGLE.items():T[u.rstrip('/').lower()]=clean(body(i))
def has(t,w):return any(x.lower() in t.lower() for x in w.split('|'))
miss=[];bad=[];ok=0
for r in rec2.R2:
    txt='';none=[]
    for l,u in r['src']:
        k=u.rstrip('/').lower()
        if k in T:txt+=' '+T[k]
        else:none.append(u)
    if none:miss+= [(r['g'],u) for u in none]
    b=[w for w in r['chk'] if not has(txt,w)]
    if txt and b:bad.append((r['g'],b,len(txt)))
    if txt and not b and not none:ok+=1
if __name__=='__main__':
    print('ok',ok,'pages',len(T));print('NOT ON PAGE',bad);print('NOT OPENED',len(miss))
    for m in miss:print('  ',m)
