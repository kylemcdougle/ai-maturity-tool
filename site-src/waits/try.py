from waits import *
def ck(n):
    d=json.loads(body(R+n+'.txt')[1])['result']['records']; o=[]; seen=[]; miss=0; early=0
    for r in d:
        s,i=day(r['s']),day(r['i'])
        if not i or not(A<=i<B): continue
        if not s: miss+=int(r['n']); continue
        seen.append(i); o+=[(i-s).days]*int(r['n'])
    return o,miss,(min(seen),max(seen))
v,m,s=ck('sanantonio'); show('San Antonio',v,m,s)
yes=re.compile(r"\bSFR\b|single[- ]family|\bSF[DH]\b|new (home|house|residence)",re.I); no=re.compile(r"town ?ho|unit town|commercial|clubhouse|apartment|barn|\bADU\b|accessory dwelling|mobile home|classroom|duplex",re.I)
v,m,s=arc('alachua','ApplicationDate','IssueDate',lambda t:bool(yes.search(t['WorkDescription'] or '')) and not no.search(t['WorkDescription'] or '')); show('Alachua County',v,m,s)
v,m,s=arc('sanmarcos','APPLIED','ISSUED'); show('San Marcos',v,m,s)
v,m,s=arc('greensboro','EntryDate','IssuedDate'); show('Greensboro',v,m,s)
v,m,s=arc('raleigh','applieddate','issueddate'); show('Raleigh',v,m,s)
v,m,s=arc('wake','APPLICATION_DATE','ISSUE_DATE'); show('Wake County',v,m,s)
v,m,s=arc('cape','APPLYDATE','ISSUEDATE'); show('Cape Coral',v,m,s)
b=body(R+'leon.txt')[1]; i=b.find('"features":[')+12; dec=json.JSONDecoder(); rows=[]
while True:
    while i<len(b) and b[i] in ' ,\n': i+=1
    try: r,i=dec.raw_decode(b,i)
    except Exception: break
    rows.append(r['attributes'])
print(len(rows), collections.Counter((t['Jurisdiction'],t['PermitClass']) for t in rows).most_common(12)); print(b[-120:])
for J in ('Leon County','City of Tallahassee','Tallahassee'):
    v=[(ms(t['IssuedDate'])-ms(t['AppliedDate'])).days for t in rows if t['Jurisdiction']==J and t['PermitClass']=='Single Family Detached' and t['AppliedDate'] and t['IssuedDate']]
    if v: show(J,v,0,(min(ms(t['IssuedDate']) for t in rows if t['Jurisdiction']==J),max(ms(t['IssuedDate']) for t in rows if t['Jurisdiction']==J)))
f=feats('cape'); print(len(f),collections.Counter(t['Work_Class'] for t in f),collections.Counter(t['STATUS'] for t in f).most_common(6))
f=feats('raleigh'); print(collections.Counter((t['workclass'],t['permitclass']) for t in f).most_common(8))
f=feats('alachua'); print(len(f)); print([t['WorkDescription'] for t in f if not (yes.search(t['WorkDescription'] or '') and not no.search(t['WorkDescription'] or ''))][:14])
