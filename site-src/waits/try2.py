from waits import *
from collections import Counter
def F(n):
    try: return feats(n)
    except Exception as e: print('!!',n,str(e)[:120]); return []
v,m,s=arc('cleveland','FILE_DATE','ISSUE_DATE'); show('Cleveland',v,m,s)
f=F('cleveland'); print('   ',Counter(t['JOB_DESCRIPTION'] for t in f).most_common(9)); print('    has project date',sum(1 for t in f if t['PROJECT_FILE_DATE']))
v,m,s=arc('miamidade','ApplicationDate','PermitIssuedDate'); show('Miami-Dade County',v,m,s)
f=F('miamidade'); print('   ',len(f),Counter(t['DetailDescriptionComments'] for t in f).most_common(10),Counter(t['StructureUnits'] for t in f).most_common(5))
v,m,s=arc('nashville','Date_Entered','Date_Issued'); show('Nashville',v,m,s); print('   ',len(F('nashville')))
f=F('denver'); print('Denver rows',len(f),Counter((t['CLASS']) for t in f).most_common(10),Counter(t['UNITS'] for t in f).most_common(6),f[:1])
v,m,s=arc('denver','DATE_RECEIVED','DATE_ISSUED'); show('Denver, all new',v,m,s)
v,m,s=arc('anaheim','applicationreceived','permitissued'); show('Anaheim',v,m,s)
f=F('anaheim'); print('   ',[ (t['description'] or '')[:90] for t in f][:8])
f=F('vabeach'); print('Va Beach',len(f)); d=lambda x:D.date(*map(int,x.split('/'))) if x else None
v=[(d(t['IssueDate'])-d(t['ApplicationDate'])).days for t in f if t['ApplicationDate'] and t['IssueDate']]; show('Virginia Beach',v,len(f)-len(v),(min(t['IssueDate'] for t in f),max(t['IssueDate'] for t in f)) if f else None)
print('   ',Counter((t['WorkDesc'] or '')[:60] for t in f).most_common(8)); print('   ',[(t['WorkDesc'] or '')[:80] for t in f][:10])
b=body(R+'maricopa_1.txt')[1]; i=b.find('"features":[')+12; dec=json.JSONDecoder(); rows=[]
while True:
    while i<len(b) and b[i] in ' ,\n': i+=1
    try: r,i=dec.raw_decode(b,i)
    except Exception: break
    rows.append(r['attributes'])
print('Maricopa rows read',len(rows),Counter(t['WorkClass'] for t in rows)); 
for w in ('New Construction','Production'): print('   ',w,[(t['PermitDescription'] or '')[:80] for t in rows if t['WorkClass']==w][:12])
