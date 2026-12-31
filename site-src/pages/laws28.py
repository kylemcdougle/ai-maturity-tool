# December 31, 2026, evening: Arkansas joins the deadline laws (26 states now), Arizona and Indiana rows say more, one new question
import re,io,contextlib
with contextlib.redirect_stdout(io.StringIO()):
    from kit2 import *
    from gb import *
P='/home/claude/pages/p_permit-shot-clock-laws.html'
AR='<tr data-s="AR" data-r="[[&quot;Say if it is complete&quot;,5,&quot;w&quot;],[&quot;Decide&quot;,60,&quot;c&quot;]]"><th scope="row">Arkansas</th><td>City and county permits to build or develop homes, apartments, stores and industry. Not hospitals, nursing homes, jails, airports, high-rises and a few others.</td><td>60 days to approve, deny or ask for changes. Within 5 workdays, say if it is complete and if you can make the 60 days.</td><td>The day you get the request. A fixed or new application starts the 60 days over. Days lost because of the applicant do not count.</td><td>The permit is approved, and you give back all the fees. If you say up front that you cannot make it, the applicant can ask you to hire an outside checker at your cost.</td><td><a href="https://www.arkleg.state.ar.us/Acts/FTPDocument?path=%2FACTS%2F2025R%2FPublic%2F&amp;file=591.pdf&amp;ddBienniumSession=2025%2F2025R">Fast-Track Permits Act, Arkansas Code 14-1-501 to 14-1-512, as changed by Act 591 of 2025</a></td></tr>'
def laws():
    t=open(P).read()
    if 'data-s="AR"' in t:print('already done');return
    def R(a,b,n=1):
        nonlocal t
        assert t.count(a)==n,(a[:80],t.count(a));t=t.replace(a,b)
    # dots of no size in the map outlines: nothing to see, 5 KB to save
    k=len(t);t=re.sub(r'M(-?\d+),(-?\d+)(?:L\1,\2)+Z','',t);t=t.replace('<path d=""/>','');print('map dots removed',k-len(t))
    a='<path d="M523,355L550,355L604,352L605,357L600,364L612,363L613,367L605,378';i=t.index(a);j=t.index('/>',i);t=t[:j]+' data-s="AR" style="fill:#e0402f"'+t[j:]
    R('<text x="208" y="388">AZ</text>','<text x="208" y="388">AZ</text><text x="561" y="399">AR</text>')
    b='<button type="button" class="st" data-s="IN" aria-pressed="false">Indiana</button>';R(b,b.replace('IN','AR').replace('Indiana','Arkansas')+b)
    m=re.search(r'<tr data-s="AZ".*?</tr>',t,re.S);z=m.group(0)
    y=z.replace('data-r="[]"','data-r="[[&quot;Home permit, city of 30,000 or more&quot;,15,&quot;w&quot;]]"').replace('Each city, town and county sets its own limit and posts it.','Each city, town and county sets its own limit and posts it. Cities of 30,000 or more have 15 workdays to answer a permit for a single-family home.').replace('can trigger this too.</td>','can trigger this too. After the 15 workdays, a reviewer from a list the city keeps can do the review.</td>').replace('>A.R.S. 9-835</a></td>','>A.R.S. 9-835</a> and <a href="https://www.azleg.gov/ars/9/00470-01.htm">9-470.01</a></td>')
    assert y.count('9-470.01')==1 and '15 workdays, a reviewer' in y and '30,000 or more&quot;' in y
    t=t.replace(z,y+AR)
    R('If you say up front that you cannot make the 7 days, the applicant can hire a private reviewer and get your review fee back.','An applicant can hire a private reviewer at any time. If you say up front that you cannot make the 7 days, you also give back the review fee, less up to $100.')
    R('We read 25 state laws. In seven, a late permit can go through. In nine, the office can lose some or all of the fee.','We read 26 state laws. In eight, a late permit can go through. In ten, the office can lose some or all of the fee.')
    R('We read 25 state laws. The color','We read 26 state laws. The color');R('All 25 laws in one table','All 26 laws in one table')
    R('In nine of the 25 laws','In ten of the 26 laws');R('In seven states a late permit goes through: Indiana,','In eight states a late permit goes through: Arkansas, Indiana,')
    R('We found it in Kansas, Minnesota,','We found it in Arkansas, Kansas, Minnesota,')
    # one new question, next to the one about more rules
    q='Are more rules coming?';i=t.index(q);i=t.rindex('<!-- wp:heading',0,i)
    t=t[:i]+det('Can the applicant hire someone else to check the plans?','In at least 13 states, yes. Some laws allow it at any time, and some only when the office is late. <a href="/third-party-plan-review/">See each law, with a policy to copy</a>.')+'\n\n'+t[i:]
    b=t.encode();assert len(b)<65000,len(b);open(P,'w').write(t);print('laws',len(b),hashlib.sha256(b).hexdigest())
def counts():
    for f,L in {'free-tools':[('25 state laws and a date','26 state laws and a date')],'permit-bills-to-watch-2027':[('25 state deadline laws','26 state deadline laws')],'permit-deadline-tracker':[('25 state laws','26 state laws')]}.items():
        p='/home/claude/pages/p_'+f+'.html';t=open(p).read()
        for a,b in L:
            n=t.count(a);assert n>0 or b in t,(f,a);t=t.replace(a,b);print(f,n,end=' ')
        b=t.encode();assert len(b)<65000;open(p,'w').write(t);print(len(b),hashlib.sha256(b).hexdigest())
def links():
    U='<a href="/third-party-plan-review/">'
    E={'free-tools':[('<span>26 state laws and a date for your calendar</span></a></li>','<span>26 state laws and a date for your calendar</span></a></li><li><a href="/third-party-plan-review/"><b>Outside plan checkers</b><span>What 13 state laws ask of you, and a policy to copy</span></a></li>')],
     'start-here':[('<b>See what may change</b><span>Seven state bills for 2027</span></a></li>','<b>See what may change</b><span>Seven state bills for 2027</span></a></li><li><a href="/third-party-plan-review/"><b>Handle outside checkers</b><span>What 13 state laws ask, and a policy</span></a></li>')],
     'permit-bills-to-watch-2027':[('Write down how you check a license, the insurance and conflicts before you accept an outside report.</p>','Write down how you check a license, the insurance and conflicts before you accept an outside report. '+U+'Copy our policy and checklist</a>.</p>'),('Those are the ones owners would hire out first.</p>','Those are the ones owners would hire out first. Then '+U+'see how 13 other states do it</a>.</p>')],
     'california-permit-laws-2027':[('before somebody asks for one.</strong>','before somebody asks for one.</strong> '+U+'Copy a policy, a notice and the April count sheet</a>.')],
     'tennessee-plan-review-clock':[('Those fall under other laws.','Those fall under other laws. One of them lets people hire '+U+'their own plan examiner</a>.')]}
    for f,L in E.items():
        p='/home/claude/pages/p_'+f+'.html';t=open(p).read()
        for a,b in L:
            if b in t:continue
            assert t.count(a)==1,(f,a[:60],t.count(a));t=t.replace(a,b)
        b=t.encode();assert len(b)<65000;open(p,'w').write(t);print(f,len(b),hashlib.sha256(b).hexdigest())
if __name__=='__main__':laws();counts();links()
