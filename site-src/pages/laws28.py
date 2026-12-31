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

def indiana():
    """Same evening: Indiana read again in the state's own signed acts (2025 and 2026)."""
    t=open(P).read()
    if '12 workdays' in t:print('Indiana already done');return
    def R(a,b):
        nonlocal t
        assert t.count(a)==1,(a[:80],t.count(a));t=t.replace(a,b)
    R('<tr data-s="IN" data-r="[[&quot;Is it complete?&quot;,3,&quot;w&quot;],[&quot;Plan review&quot;,7,&quot;w&quot;]]">','<tr data-s="IN" data-r="[[&quot;Home: is it complete?&quot;,3,&quot;w&quot;],[&quot;Home: plan review&quot;,7,&quot;w&quot;],[&quot;Other permit staff can approve&quot;,12,&quot;w&quot;],[&quot;Other permit: what is missing?&quot;,30,&quot;c&quot;],[&quot;Other permit: decide&quot;,90,&quot;c&quot;]]">')
    R('sheds and pools, since January 1, 2026</td>','sheds and pools, since January 1, 2026. Other local permits have their own clocks.</td>')
    R('3 workdays to say if it is complete. Then 7 workdays to review the plans.</td>','For those homes, 3 workdays to say if it is complete, then 7 workdays to review the plans. For other permits, 12 workdays if staff can approve it by the rules. If not, 30 days to say what is missing, then 90 days to decide.</td>')
    R('The review clock starts the day you send the notice that it is complete.</td>','For homes, the day you send the notice that it is complete. For the 12 workdays, the day a complete application is filed.</td>')
    R('unless the delay was not your fault (House Enrolled Act 1001, 2026).</td>','unless the delay was not your fault. For other permits, we found no penalty for a late decision, but a file counts as complete if you miss the 30 days.</td>')
    R('">House Enrolled Act 1005, 2025</a></td>','">House Enrolled Act 1005, 2025</a> and <a href="https://iga.in.gov/legislative/2026/bills/house/1001/details">1001, 2026</a></td>')
    m=re.search(r"Indiana(?:</strong>)?: the state's own site would not open for us\..*?January 2026 copy of the code\.",t,re.S)
    if not m:m=re.search(r"Indiana.{0,20}the state.s own site would not open for us\..*?January 2026 copy of the code\.",t,re.S)
    assert m,'source line';print(repr(m.group(0)[:120]))
    t=t.replace(m.group(0),m.group(0)[:m.group(0).index('the state')]+'we read the signed 2025 and 2026 acts in the state\'s own PDFs.')
    b=t.encode();assert len(b)<65000,len(b);open(P,'w').write(t);print('laws',len(b),hashlib.sha256(b).hexdigest())

def three():
    """Same evening: Maine, New York (town plats) and South Carolina (development plans). 29 states."""
    from kit2 import slim
    t=open(P).read()
    if 'data-s="ME"' in t:print('three already done');return
    def R(a,b,n=1):
        nonlocal t
        assert t.count(a)==n,(a[:90],t.count(a));t=t.replace(a,b)
    # map
    for k,start,col in(('ME','M910,150L905,145L891,102','#4059cc'),('NY','M768,200L776,192L780,186','#e0402f'),('SC','M735,374L749,367L772,365','#e0402f')):
        assert t.count(start)==1,(k,t.count(start));i=t.index(start);j=t.index('/>',i);assert 'data-s' not in t[t.rindex('<path',0,i):j];t=t[:j]+f' data-s="{k}" style="fill:{col}"'+t[j:]
    R('<text x="801" y="357">NC</text>','<text x="801" y="357">NC</text><text x="921" y="99">ME</text><text x="825" y="173">NY</text><text x="781" y="402">SC</text>')
    B=lambda k,n:f'<button type="button" class="st" data-s="{k}" aria-pressed="false">{n}</button>'
    for before,k,n in((B('PA','Pennsylvania'),'NY','New York'),(B('TN','Tennessee'),'SC','South Carolina'),(B('MI','Michigan'),'ME','Maine')):R(before,B(k,n)+before)
    row=lambda k,r,n,*c:f'<tr data-s="{k}" data-r="{html.escape(r)}"><th scope="row">{n}</th>'+''.join(f'<td>{x}</td>' for x in c)+'</tr>'
    ME=row('ME','[["Building permit",30,"c"]]','Maine','Building permits, where a town or city has its own permit rule. Not zoning or shoreland zoning.','30 days to give a written decision','The day the application is filed','It counts as a no, so the applicant can appeal.','<a href="https://legislature.maine.gov/statutes/30-A/title30-Asec4103.html">Title 30-A, section 4103</a>')
    NY=row('NY','[["Preliminary plat, after the hearing",62,"c"],["Final plat that matches",62,"c"]]','New York','Town subdivision plats, not building permits. We read the town law. Cities and villages have their own.','62 days to hold the hearing on a preliminary plat, then 62 days to decide. 62 days for a final plat that matches it.','The day a complete plat arrives, then the day the hearing closes. The state environmental review must be done first.','The plat is approved. The town clerk must give the applicant a certificate that says so.','<a href="https://www.nysenate.gov/legislation/laws/TWN/276">Town Law, section 276</a>')
    SC=row('SC','[["Development plan or plat",60,"c"]]','South Carolina','Development plans and subdivision plats, such as apartments, shopping centers and business parks. Not building permits.','60 days, or fewer if the local rules say so','The day you have every paper your rules ask for','The plan is approved. You must send a letter that says the work can go ahead.','<a href="https://www.scstatehouse.gov/code/t06c029.php">Code section 6-29-1150</a>')
    for k,new in(('MA',ME),('NC',NY),('TN',SC)):
        a=f'<tr data-s="{k}"';assert t.count(a)==1;t=t.replace(a,new+a)
    R('We read 26 state laws. In eight, a late permit can go through. In ten, the office can lose some or all of the fee.','We read the laws of 29 states. In ten, a late permit or plan can go through. In ten, the office can lose some or all of the fee.')
    R('We read 26 state laws. The color','We read the laws of 29 states. The color');R('All 26 laws in one table','All 29 states in one table')
    R('In ten of the 26 laws, a slow office','In ten of the 29 states, a slow office')
    R('In eight states a late permit goes through: Arkansas, Indiana, Kansas, Minnesota, Pennsylvania, Tennessee, Vermont and Wyoming.','In ten states a late permit or plan goes through: Arkansas, Indiana, Kansas, Minnesota, New York, Pennsylvania, South Carolina, Tennessee, Vermont and Wyoming.')
    R('In three states, silence counts as a denial','In four states, silence counts as a denial')
    R('We found it in Arkansas, Kansas, Minnesota, Pennsylvania, Tennessee, Vermont and Wyoming.','We found it in Arkansas, Kansas, Minnesota, New York, Pennsylvania, South Carolina, Tennessee, Vermont and Wyoming.')
    n=len(t.encode());t=slim(t);b=t.encode();print('before and after slim',n,len(b));assert len(b)<65000,len(b);open(P,'w').write(t);print('laws',len(b),hashlib.sha256(b).hexdigest())

def simple_map(t,tol=1.15):
    """Drops points that sit almost on a straight line. The states look the same and the page gets lighter."""
    import math
    def dp(p):
        if len(p)<3:return p
        (x1,y1),(x2,y2)=p[0],p[-1];d=math.hypot(x2-x1,y2-y1);best,k=0,0
        for i in range(1,len(p)-1):
            x,y=p[i];e=math.hypot(x-x1,y-y1) if d==0 else abs((y2-y1)*x-(x2-x1)*y+x2*y1-y2*x1)/d
            if e>best:best,k=e,i
        return dp(p[:k+1])[:-1]+dp(p[k:]) if best>tol else [p[0],p[-1]]
    def one(m):
        out=''
        for s in re.findall(r'M[^M]+?Z',m.group(1)):
            p=[tuple(map(int,q.split(','))) for q in s[1:-1].split('L')]
            if len(p)>12:
                far=max(range(len(p)),key=lambda i:(p[i][0]-p[0][0])**2+(p[i][1]-p[0][1])**2);q=dp(p[:far+1])[:-1]+dp(p[far:]+[p[0]])[:-1]
                if len(q)>=4:p=q
            out+='M'+'L'.join(f'{x},{y}' for x,y in p)+'Z'
        return '<path d="'+out+'"'
    a=t.index('<svg id="tkMap"');b=t.index('</svg>',a);s=t[a:b];n=re.sub(r'<path d="([^"]+)"',one,s);print('map',len(s),'to',len(n));return t[:a]+n+t[b:]
def six():
    """Same evening: Iowa, Missouri, Montana, North Dakota, West Virginia and Wisconsin. Plats and development plans. 35 states."""
    t=open(P).read()
    if 'data-s="WI"' in t:print('six already done');return
    def R(a,b,n=1):
        nonlocal t
        assert t.count(a)==n,(a[:90],t.count(a));t=t.replace(a,b)
    red,gold,teal='#e0402f','#e6a400','#15a39a'
    for k,start,col in(('MT','M198,39L233,46L265,52',gold),('ND','M377,66L404,68L445,70',red),('IA','M491,195L549,194L576,193',teal),('MO','M502,262L521,262L545,261',red),('WV','M733,295L738,293L739,285',teal),('WI','M560,121L568,120L576,115',red)):
        assert t.count(start)==1,(k,t.count(start));i=t.index(start);j=t.index('/>',i);assert 'data-s' not in t[t.rindex('<path',0,i):j],k;t=t[:j]+f' data-s="{k}" style="fill:{col}"'+t[j:]
    R('<text x="921" y="99">ME</text>','<text x="921" y="99">ME</text><text x="300" y="100">MT</text><text x="430" y="105">ND</text><text x="543" y="232">IA</text><text x="565" y="312">MO</text><text x="749" y="294">WV</text><text x="599" y="170">WI</text>')
    t=simple_map(t)
    B=lambda k,n,x='':f'<button type="button" class="st" data-s="{k}" aria-pressed="false">{n}{x}</button>'
    for before,k,n in((B('NY','New York'),'MO','Missouri'),(B('PA','Pennsylvania'),'ND','North Dakota'),(B('WY','Wyoming'),'WI','Wisconsin'),(B('NC','North Carolina'),'MT','Montana'),(B('MA','Massachusetts'),'IA','Iowa')):R(before,B(k,n)+before)
    R(B('VA','Virginia'),B('VA','Virginia')+B('WV','West Virginia'))
    for k,n in(('IA','Iowa'),('MO','Missouri'),('MT','Montana'),('NY','New York'),('ND','North Dakota'),('SC','South Carolina'),('TN','Tennessee'),('VA','Virginia'),('WV','West Virginia'),('WI','Wisconsin')):R(B(k,n),B(k,n,'*'))
    R('</i>The permit is approved</p>','</i>The permit or plan is approved</p>')
    row=lambda k,r,n,*c:f'<tr data-s="{k}" data-r="{html.escape(r)}"><th scope="row">{n}</th>'+''.join(f'<td>{x}</td>' for x in c)+'</tr>'
    A=lambda x,u:f'<a href="{html.escape(u)}">{x}</a>'
    IA=row('IA','[["Final plat",60,"c"]]','Iowa','Final subdivision plats. Not building permits.','60 days to decide if the plat fits the plan of the city or county','The day they apply for final approval','That section names no penalty.',A('Iowa Code 354.8','https://www.legis.iowa.gov/docs/code/354.8.pdf'))
    MO=row('MO','[["Plat",60,"c"]]','Missouri','Subdivision plats that go to a city planning commission. Not building permits.','60 days to approve or disapprove','The day the plat goes to the commission','The plat is approved by the commission.',A('RSMo 89.420','https://revisor.mo.gov/main/OneSection.aspx?section=89.420'))
    MT=row('MT','[["Parts missing?",5,"w"],["Enough facts?",15,"w"],["Decide, under 50 lots",60,"w"],["Decide, 50 lots or more",80,"w"]]','Montana','Local subdivision applications. Not building permits.','5 workdays to look for missing parts. 15 more to say if there are enough facts. Then 60 workdays to decide, or 80 for 50 lots or more.','The day you get it. Each later step starts when you tell the applicant that the last one passed.','Pay the applicant $50 per lot per month, up to the review fee.',A('MCA 76-3-604','https://archive.legmt.gov/bills/mca/title_0760/chapter_0030/part_0060/section_0040/0760-0030-0060-0040.html'))
    ND=row('ND','[["Plat",30,"c"]]','North Dakota','City subdivision plats. Not building permits.','30 days to approve or disapprove, and a hearing first','The day the plat is submitted','The plat is approved. If the applicant asks, the commission must give a certificate that says so.',A('Century Code 40-48-21','https://ndlegis.gov/cencode/t40c48.pdf'))
    WV=row('WV','[["Hearing",45,"c"],["Vote after the hearing",14,"c"]]','West Virginia','Major subdivision and land development plans. Not building permits.','A hearing within 45 days, or at the next regular meeting if that is within 60. A vote within 14 days after the hearing. You can hold a file up to 45 days for more facts.','The meeting where you find the file complete','That section names no penalty.',A('West Virginia Code 8A-5-8','https://code.wvlegislature.gov/8A-5-8/'))
    WI=row('WI','[["Preliminary plat",90,"c"],["Final plat",60,"c"]]','Wisconsin','Subdivision plats. Not building permits.','90 days for a preliminary plat and 60 for a final plat','The day the plat is submitted','The plat is approved. For a final plat, that is true only if no objection is open, and the clerk must write it on the plat if asked.',A('Wis. Stat. 236.11','https://docs.legis.wisconsin.gov/document/statutes/236.11'))
    for k,new in(('KS',IA),('NH',MO+MT),('OH',ND),('WY',WV+WI)):
        a=f'<tr data-s="{k}"';assert t.count(a)==1;t=t.replace(a,new+a)
    R('We read the laws of 29 states. In ten, a late permit or plan can go through. In ten, the office can lose some or all of the fee.','We read the laws of 35 states. In 13, a late permit or plan can go through. In 11, the office can lose some or all of the fee.')
    R('We read the laws of 29 states. The color shows what happens when the office is late.','We read the laws of 35 states. The color shows what happens when the office is late. A star means the law covers only plats, site plans or development plans.')
    R('All 29 states in one table','All 35 states in one table');R('In ten of the 29 states, a slow office','In 11 of the 35 states, a slow office')
    R('In ten states a late permit or plan goes through: Arkansas, Indiana, Kansas, Minnesota, New York, Pennsylvania, South Carolina, Tennessee, Vermont and Wyoming.','In 13 states a late permit or plan goes through: Arkansas, Indiana, Kansas, Minnesota, Missouri, New York, North Dakota, Pennsylvania, South Carolina, Tennessee, Vermont, Wisconsin and Wyoming.')
    R('We found it in Arkansas, Kansas, Minnesota, New York, Pennsylvania, South Carolina, Tennessee, Vermont and Wyoming.','We found it for building or land use permits in Arkansas, Kansas, Minnesota, Pennsylvania, Vermont and Wyoming, and for plats or plans in Missouri, New York, North Dakota, South Carolina, Tennessee and Wisconsin.')
    b=t.encode();print('size',len(b));assert len(b)<65000,len(b);open(P,'w').write(t);print('laws',len(b),hashlib.sha256(b).hexdigest())
if __name__=='__main__':laws();counts();links();indiana();three();six()
