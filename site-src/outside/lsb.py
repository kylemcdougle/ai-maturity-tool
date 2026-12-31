import re,glob,sys
D='/tmp/claude-tool-results/d4af0133-3479-5050-b079-f96e06377e4b/'
seen=set()
for f in sys.argv[1:]:
    t=open(glob.glob(D+f+'*')[0]).read()
    for b in re.split(r'\n## ',t)[1:]:
        ti=b.split('\n')[0];j=re.search(r'Jurisdiction:\*\* ([^\n|(]+)',b);s=re.search(r'Session:\*\* ([^\n|]+)',b);la=re.search(r'Latest action:\*\* ([^\n]*)',b)
        k=(j and j.group(1),ti)
        if k in seen:continue
        seen.add(k)
        sg=bool(re.search(r'[Ss]igned by (?:the )?[Gg]ov|Governor [Ss]igned|Chapter(?:ed)? (?:No\.? )?\d|Public (?:Act|Law|Chapter)|[Bb]ecame law|Approved by (?:the )?[Gg]overnor|Session Law|Effective|became-law|executive-signature|Act \d+|Pub\. Ch',b))
        print('LAW ' if sg else '    ',(j.group(1).strip() if j else '?'),'|',(s.group(1).strip() if s else ''),'|',ti[:120],'|',(la.group(1)[:100] if la else ''))
