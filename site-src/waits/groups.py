import sys,re,json
from peek import raw
from collections import Counter
def g(n,p,keys,pat=None,top=14):
    st,b=raw(p)
    try: d=json.loads(b)
    except Exception as e: print('##',n,st,'NOT JSON',b[:160]); return
    if 'features' not in d: print('##',n,d); return
    F=[x['attributes'] for x in d['features']]; print('##',n,st,'groups',len(F),'permits',sum(x.get('n',1) or 0 for x in F),'cut' if d.get('exceededTransferLimit') else '')
    F=[x for x in F if not pat or re.search(pat,' '.join(str(x[k]) for k in keys),re.I)]
    for x in sorted(F,key=lambda x:-(x.get('n') or 1))[:top]: print('   ',x.get('n'),' | '.join(str(x[k])[:60] for k in keys))
g('Cleveland','toolu_01WN9WsBWP2a47NaHdmwj8Vg',['PERMIT_TYPE','PERMIT_SUBTYPE','PERMIT_CATEGORY','USE_GROUP_1'],r'new|single|dwell')
g('Detroit','toolu_01G1qGMHEnssjtxwVohRrcGk',['permit_type','construction_type','proposed_use_type'],r'new.*(single|one|family)|(single|one).*new',18)
g('Miami-Dade','toolu_01Qf3MmDm3iak5iPVikEd4Ug',['ResidentialCommercial','ApplicationTypeDescription','ProposedUseDescription'],r'new.*(single|resid|famil)|(single|resid|famil).*new',14)
g('Miami','toolu_01PLeGoZDjX3nvCEQhgTQTkt',['ScopeofWork','PropertyType'])
g('Maricopa','toolu_01KYNa5YP3qN6WWGSWvFBeK9',['PermitType','WorkClass'],r'resid|dwell|new|single',14)
g('Anaheim','toolu_01VS1n6yc8RqS58EJ8iFpfWH',['typeofwork','censuscode','comres'],r'new|dwell|single',12)
st,b=raw('toolu_016eC5B6Y6dJ8iLAYmTxBNu2'); d=json.loads(b); F=[x['attributes'] for x in d['features']]; print('## Virginia Beach',len(F),Counter((x['PermitType'],x['ConstructionType'],x['WorkType']) for x in F).most_common(8),F[:2])
st,b=raw('toolu_01EQ294A97JffJSneFGwyFn3'); d=json.loads(b); F=[x['attributes'] for x in d['features']]; print('## Nashville',st,len(F),d.get('exceededTransferLimit'),Counter((x['Permit_Type_Description'],x['Permit_Subtype_Description']) for x in F).most_common(12))
