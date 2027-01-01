# Rhode Island: the state's own page lists every city and town on the shared permit portal, with a start date and a portal link
import sys,re,json
sys.path.insert(0,'/home/claude/outside')
from rd import body,clean
U='https://ribcc.ri.gov/forms-resources-and-e-permitting/statewide-e-permitting-portal'
t=clean(body('toolu_01LtQmg6CwEzY1s3TJZLL93a'));L=re.findall(r'https?://[^\s"\\,\]]+',body('toolu_018PpCbZwEzWxgubJaLE9Mop'))
i=t.find('BARRINGTON');j=t.find('Statewide Permitting - Feedback')
M='January February March April May June July August September October November December'.split()
CITY={'CENTRAL FALLS','CRANSTON','EAST PROVIDENCE','NEWPORT','PAWTUCKET','PROVIDENCE','WARWICK','WOONSOCKET'}
RI=[]
for n,m,d,y in re.findall(r'([A-Z][A-Z ]+?) - available as of (\d+)/(\d+)/(\d+)',t[i:j]):
    y=int(y);y=y+2000 if y<100 else y
    slug=n.lower().replace(' ','')+'ri.portal.opengov.com'
    sw='OpenGov' if any(slug in u for u in L) else {'CHARLESTOWN':'Municity / CitySquared','WEST GREENWICH':'Cloudpermit'}.get(n,'?')
    RI.append(dict(g=n.title(),s='RI',k='City' if n in CITY else 'Town',sw=sw,was='',since=f'On the state’s shared permit site since {M[int(m)-1]} {int(d)}, {y}',cost='',src=[['State page with every town and its start date',U]],note='',chk=[]))
if __name__=='__main__':
    from collections import Counter
    print(len(RI),Counter(r['sw'] for r in RI));print([ (r['g'],r['since'][-18:]) for r in RI][:6]);print([r['g'] for r in RI if r['sw']=='?'])
