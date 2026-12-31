import json,re
from peek import raw
seen=set()
for p in ('toolu_01N1NPpdarysXc5vWcecNx4f','toolu_01LQdhNF9KLUf6GtRQiBGEEd'):
    st,b=raw(p); i=re.search(r'"results"\s*:\s*\[',b).end(); dec=json.JSONDecoder(strict=False); o=[]
    while True:
        while i<len(b) and b[i] in ' ,\n\t': i+=1
        try: r,i=dec.raw_decode(b,i)
        except Exception: break
        o.append(r)
    print('##',st,len(o))
    for x in o:
        c=[k.lower() for k in x['resource'].get('columns_field_name',[])]; dom=x['metadata']['domain']; k=(dom,x['resource']['id'])
        if k in seen: continue
        seen.add(k)
        A=[y for y in c if re.search(r'appl.*(date|dt)|(date|dt).*appl|file.*date|date.*file|submit|receiv|opened|entered|creat|start.?date|dateofapp',y)]; I=[y for y in c if re.search('issu',y)]
        if A and I: print(f"{dom[:34]:34} {x['resource']['id']} {x['resource']['name'][:44]:44} {str(x['resource'].get('data_updated_at'))[:10]} | {A[:3]} | {I[:3]}")
