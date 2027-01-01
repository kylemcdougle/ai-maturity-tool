# key facts from a saved page: python3 kf.py [-m MAXLINES] [-w EXTRA_REGEX] ID...
import sys,re
sys.path.insert(0,'/home/claude/outside')
from rd import body,clean
a=sys.argv[1:];M=14;X=None;L=330
while a and a[0].startswith('-'):
    if a[0]=='-m':M=int(a[1])
    if a[0]=='-w':X=a[1]
    if a[0]=='-l':L=int(a[1])
    a=a[2:]
SW=r'(accela|opengov|clariti|energov|tyler|etrakit|trakit|centralsquare|cloudpermit|citizenserve|govwell|cityview|cityworks|mygov|smartgov|amanda|posse|infor|hansen|iworq|bs&a|permit(?:ting)? (?:system|software)|land management|licens\w+ (?:system|software)|software|platform|system)'
K=r'(\$\s?\d[\d,.]*|replac\w+|legacy|previous\w*|current(?:ly)? (?:us|system|software|permit)|went live|go[- ]live|gone live|go live|implement\w+|launch\w+|not[- ]to[- ]exceed|existing (?:system|software|permit)|since (?:19|20)\d\d|in (?:19|20)\d\d|outdated|end of life)'
for i in a:
    try:t=clean(body(i))
    except Exception as e:print('ERR',i,e);continue
    S=re.split(r'(?<=[.!?;:])\s+(?=[A-Z0-9"“(•])',t);out=[];seen=set()
    for s in S:
        if len(s)<25:continue
        q=s.lower()
        sc=0
        if re.search(r'\$\s?\d',s):sc+=2
        if re.search(K,q):sc+=1
        if re.search(SW,q):sc+=1
        if re.search(r'(replac|legacy|went live|go-live|gone live|previous|outdated|existing (system|software))',q):sc+=2
        if X and re.search(X,q):sc+=3
        if sc>=3 and re.search(SW,q):
            k=q[:80]
            if k in seen:continue
            seen.add(k);out.append((sc,s))
    print('=====',i[-8:],len(t))
    keep=sorted(range(len(out)),key=lambda j:-out[j][0])[:M]
    for j in sorted(keep):
        s=out[j][1]
        if len(s)>L:
            m=re.search(r'\$\s?\d|replac|legacy|went live|go-live|previous|outdated',s);p=max(0,(m.start() if m else 0)-L//2);s=('…' if p else '')+s[p:p+L]+'…'
        print('-',s)
