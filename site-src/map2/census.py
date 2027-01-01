# 2020 Census counts for every place on the map. Saved results from the Census API (PL 94-171, P1_001N). python3 census.py writes census.json
import json,glob
B='/tmp/claude-tool-results/d4af0133-3479-5050-b079-f96e06377e4b/'
FP={'01':'AL','02':'AK','04':'AZ','05':'AR','06':'CA','08':'CO','09':'CT','10':'DE','11':'DC','12':'FL','13':'GA','15':'HI','16':'ID','17':'IL','18':'IN','19':'IA','20':'KS','21':'KY','22':'LA','23':'ME','24':'MD','25':'MA','26':'MI','27':'MN','28':'MS','29':'MO','30':'MT','31':'NE','32':'NV','33':'NH','34':'NJ','35':'NM','36':'NY','37':'NC','38':'ND','39':'OH','40':'OK','41':'OR','42':'PA','44':'RI','45':'SC','46':'SD','47':'TN','48':'TX','49':'UT','50':'VT','51':'VA','53':'WA','54':'WV','55':'WI','56':'WY'}
def rows(i):return json.loads(open(glob.glob(B+i+'*')[0],encoding='utf-8').read())['results'][1:]
O={'county':{},'place':{},'sub':{}}
for r in rows('toolu_011oC5vULxajiXF3ShmBEBYR'):
    if r[2] in FP:O['county'].setdefault(FP[r[2]],{})[r[0].rsplit(', ',1)[0]]=int(r[1])
for r in rows('toolu_01AEo31hQwWUyuRgcJv8ALDn'):
    if r[2] in FP and ' CDP' not in r[0]:O['place'].setdefault(FP[r[2]],{})[r[0].rsplit(', ',1)[0]]=int(r[1])
for i in('toolu_01T3L2eaxnAcGUcvT84CRCyn','toolu_01GPyzyy1XAvSQpW1M2hfomV','toolu_01HHSwmGJDa4Xt1MsLrWeLQk','toolu_012mfyMxFHL14agXQuV5QAuS','toolu_01Knbx82MvWtgTwGHfMjtuJL','toolu_019cW2CYH7HFjgpDzxqTYMFQ','toolu_01WevsXaYeCqBVnyd9Xi6zfj','toolu_013KLGmpXHRDcEW2FEPWzSd9','toolu_011PoSjVocRbymphMHwgVRJS'):
    for r in rows(i):
        if int(r[1]):O['sub'].setdefault(FP[r[2]],{}).setdefault(r[0].rsplit(', ',2)[0],[]).append([r[0].rsplit(', ',2)[1],int(r[1])])
# keep only what the map needs, so the file stays small and lives with the source
L=json.load(open('/home/claude/map2/final.json'));R={};bad=[]
SPEC={('Washington','DC'):('place','Washington city'),('Honolulu','HI'):('county','Honolulu County'),('Nashville','TN'):('place','Nashville-Davidson metropolitan government (balance)'),('Louisville','KY'):('sum','Louisville/Jefferson County metro government (balance)','Louisville city'),('Indianapolis','IN'):('place','Indianapolis city (balance)'),('Augusta','GA'):('place','Augusta-Richmond County consolidated government (balance)'),('Memphis and Shelby County','TN'):('county','Shelby County'),('St. John','IN'):('place','St. John town'),('Saint Paul','MN'):('place','St. Paul city'),('Hamilton Township','NJ'):('sub','Hamilton township','Mercer County'),('Baltimore','MD'):('place','Baltimore city'),('Baltimore County','MD'):('county','Baltimore County'),('Millstone','NJ'):('sub','Millstone township','Monmouth County'),('Hillsborough','NJ'):('sub','Hillsborough township','Somerset County'),('Salisbury Township','PA'):('sub','Salisbury township','Lehigh County'),('Franklin','PA'):('place','Franklin city'),('Clinton','NY'):('sub','Clinton town','Dutchess County'),('Ventura','CA'):('place','San Buenaventura (Ventura) city'),('Alden','NY'):('sub','Alden town','Erie County'),('Babylon','NY'):('sub','Babylon town','Suffolk County'),('Mt. Crested Butte','CO'):('place','Mount Crested Butte town'),('Southampton','NY'):('sub','Southampton town','Suffolk County'),('Pelham','NY'):('place','Pelham village'),('Wyoming','OH'):('place','Wyoming city')}
def pick(d):
    g,s,k=d['g'],d['s'],d['k']
    if (g,s) in SPEC:
        z=SPEC[(g,s)]
        if z is None:return None
        if z[0]=='sub':return next(v for c,v in O['sub'][s][z[1]] if c==z[2])
        if z[0]=='sum':return sum(O['place'][s][x] for x in z[1:])
        return O[z[0]][s][z[1]]
    if k in('State','Regional'):return None
    if k=='County':return O['county'][s].get(g)
    p=O['place'].get(s,{});u=O['sub'].get(s,{})
    b=g.replace(' Township','')
    if k=='Township':
        h=u.get(b+' township') or u.get(b+' charter township')
        return h[0][1] if h and len(h)==1 else None
    for suf in(' city',' town',' village',' borough',' municipality',' City and Borough',' metro government (balance)'):
        if g+suf in p:return p[g+suf]
    for suf in(' town',' city',' Town city',' village'):
        h=u.get(g+suf)
        if h and len(h)==1:return h[0][1]
if __name__=='__main__':
    for d in L:
        v=pick(d)
        if v:R[d['g']+'|'+d['s']]=v
        elif d['k'] not in('State','Regional'):bad.append(d['g']+'|'+d['s']+'|'+d['k'])
    json.dump(R,open('/home/claude/map2/census.json','w'));print(len(R),'found; not found:',bad)
    for s,w in(('NY','Clinton'),('NJ','Hamilton'),('TN','Nashville'),('KY','Louisville'),('IN','Indianapolis'),('GA','Augusta'),('UT','Vineyard')):
        print(s,w,[x for x in O['place'].get(s,{}).items() if w in x[0]][:4],[(k,v) for k,v in O['sub'].get(s,{}).items() if k.startswith(w)][:3])
