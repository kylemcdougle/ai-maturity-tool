# /permit-software-map/ : who uses which permit software. Facts in map2/final.json (built by map2/build_data.py), map code in build/swmap.js
# python3 content29.py data  -> writes the CSV and the JSON file the page loads (GitHub main/data). python3 content29.py -> writes the page
import sys,csv,io,json,re,html
from gb import *
from kit2 import plain
DD='/home/claude/ai-maturity-tool/data/';GH='https://kylemcdougle.github.io/ai-maturity-tool/data/';D='January 1, 2027'
L=json.load(open('/home/claude/map2/final.json'));BX=json.load(open('/home/claude/map2/geo/bbox.json'));N=len(L)
SN={'AL':'Alabama','AK':'Alaska','AZ':'Arizona','AR':'Arkansas','CA':'California','CO':'Colorado','CT':'Connecticut','DE':'Delaware','DC':'District of Columbia','FL':'Florida','GA':'Georgia','HI':'Hawaii','ID':'Idaho','IL':'Illinois','IN':'Indiana','IA':'Iowa','KS':'Kansas','KY':'Kentucky','LA':'Louisiana','ME':'Maine','MD':'Maryland','MA':'Massachusetts','MI':'Michigan','MN':'Minnesota','MS':'Mississippi','MO':'Missouri','MT':'Montana','NE':'Nebraska','NV':'Nevada','NH':'New Hampshire','NJ':'New Jersey','NM':'New Mexico','NY':'New York','NC':'North Carolina','ND':'North Dakota','OH':'Ohio','OK':'Oklahoma','OR':'Oregon','PA':'Pennsylvania','RI':'Rhode Island','SC':'South Carolina','SD':'South Dakota','TN':'Tennessee','TX':'Texas','UT':'Utah','VT':'Vermont','VA':'Virginia','WA':'Washington','WV':'West Virginia','WI':'Wisconsin','WY':'Wyoming'}
P=sorted({d['grp'] for d in L},key=str.lower)
esc=lambda t:html.escape(t,quote=True)
def stat():
    return dict(n=N,states=len({d['s'] for d in L if d['s']!='DC'}),was=sum(1 for d in L if d['sw1']),since=sum(1 for d in L if d['since'] and d['st']!='survey'),cost=sum(1 for d in L if d['cost']),news=sum(1 for d in L if any(re.match('News|Meeting',x[0]) for x in d['src'])),prod=len({d['sw'] for d in L}))
def data():
    for d in L:
        assert d['xy'] and d['src'] and all(u.startswith('http') for _,u in d['src']),d
        assert not re.search(r'Gartner|Speridian|Long Beach|CHECK|NEED',json.dumps(d)),d
        assert not (d['s']=='OR' or (d['s']=='NV' and d['k']=='State')),d
    T={'live':'','planned':'p','survey':'o'}
    J={'v':'2027-01-01','p':P,'b':BX,'r':[[d['g'],d['s'],d['k'],d['sw'],P.index(d['grp']),T[d['st']],d['was'],d['since'],d['cost'],d['note'],d['src'],d['xy'][0],d['xy'][1],d['pop'],1 if d['sw1'] else 0] for d in L]}
    t=json.dumps(J,ensure_ascii=False,separators=(',',':'));open(DD+'permit-software-map.json','w',encoding='utf-8').write(t)
    f=io.StringIO();w=csv.writer(f);w.writerow(['government','state','kind','people_2020_census','software','status','used_before','started','price','note','source','more_sources'])
    for d in L:w.writerow([d['g'],SN[d['s']],d['k'],d['pop'] or '',d['sw'],{'live':'in use','planned':'bought or planned','survey':'older record'}[d['st']],d['was'],d['since'],d['cost'],d['note'],d['src'][0][1],' ; '.join(u for _,u in d['src'][1:])])
    open(DD+'permit-software-by-government.csv','w',encoding='utf-8-sig',newline='').write(f.getvalue());print('data',N,'rows, json',len(t.encode()),stat())
# national outlines, written as steps from point to point
def rel(dp):
    out='';px=py=0
    for cmd,body in re.findall(r'([MLZ])([^MLZ]*)',dp):
        if cmd=='Z':out+='z';continue
        v=[int(x) for x in re.findall(r'-?\d+',body)]
        for k in range(0,len(v),2):
            x,y=v[k],v[k+1]
            if cmd=='M' and k==0:out+=f'M{x},{y}'
            elif x!=px or y!=py:out+=f'l{x-px},{y-py}'
            px,py=x,y
    return re.sub(r'M-?\d+,-?\d+z','',out)
def svg():
    S=json.load(open('/home/claude/map/states.json'))
    return '<svg viewBox="0 0 975 610" role="img" aria-label="Map of the United States with one dot for each place in the list below"><g id="sg">'+''.join(f'<path class="s" data-s="{k}" d="{rel(v["d"])}"/>' for k,v in S.items())+'</g><g id="sz"></g><g id="ri"><path d="M911 193l33 35"/><g transform="translate(944,228)"><circle r="14"/><text y="4.5"></text></g></g><g id="sd"></g><g id="sl"></g></svg>'
CSS='''#sw{--i:#1d2170;--r:#d9342a;--y:#ffe14d;--m:#c4e6d5;color:var(--i);font-size:16px;line-height:1.45}#sw *{box-sizing:border-box}#sw p{margin:0 0 12px}#sw [hidden]{display:none!important}
#sw .f{display:grid;grid-template-columns:1.5fr 1.1fr 1fr 1.2fr 1.6fr;gap:12px;background:var(--m);padding:18px;border-radius:6px}#sw label{font-weight:700;display:block}#sw input,#sw select{font-family:inherit;font-size:16px;font-weight:500;width:100%;margin-top:5px;padding:10px 11px;border:2px solid var(--i);border-radius:4px;background:#fff;color:var(--i);min-height:48px}
#sw .c{display:flex;flex-wrap:wrap;gap:8px;margin:14px 0 10px}#sw button{font-family:inherit;font-size:16px;font-weight:700;line-height:1.2;border:2px solid var(--i);background:#fff;color:var(--i);padding:10px 14px;border-radius:4px;cursor:pointer;min-height:44px}#sw button:hover{background:var(--y)}#sw button[aria-pressed=true]{background:var(--r);border-color:var(--r);color:#fff}#sw :focus-visible{outline:4px solid var(--r);outline-offset:2px}
#sw #sn{font-weight:700;margin:0 0 10px}#sw .top{display:grid;grid-template-columns:minmax(0,1fr) 360px;gap:26px;align-items:start;scroll-margin-top:96px}#sw .mp{position:relative}#sw svg{display:block;width:100%;aspect-ratio:975/610;touch-action:manipulation;-webkit-tap-highlight-color:transparent}
#sw .s{fill:#fff;stroke:#9db3ee;stroke-width:1.2;vector-effect:non-scaling-stroke;cursor:pointer}#sw .s:hover{fill:#fff7c9}#sw .s.dim{fill:#eef2ff;opacity:.75}#sw .s.on{fill:#fff;stroke:var(--i);stroke-width:2;cursor:default}#sw .cy{fill:none;stroke:#c3d0f5;stroke-width:1;vector-effect:non-scaling-stroke;pointer-events:none}
#sw .d{fill:var(--i);stroke:#fff;stroke-width:1.3;vector-effect:non-scaling-stroke;pointer-events:none}#sw .d.pl{fill:#fff;stroke:var(--i);stroke-width:2.2}#sw .d.hit{fill:var(--r)}#sw .d.hit.pl{fill:#fff;stroke:var(--r)}#sw .d.off{opacity:.13}#sw .d.nb{opacity:.3}#sw .d.pk{fill:var(--y);stroke:var(--i);stroke-width:3;opacity:1}
#sw #sl text{font:700 13px/1 var(--ps,sans-serif);fill:var(--i);stroke:#fff;stroke-width:3.5;paint-order:stroke;pointer-events:none}#sw #ri{display:none;cursor:pointer}#sw.go #ri{display:block}#sw.z #ri{display:none}#sw #ri path{stroke:var(--i);stroke-width:1.5;vector-effect:non-scaling-stroke}#sw #ri circle{fill:var(--i)}#sw #ri text{fill:#fff;font:700 13px/1 var(--ps,sans-serif);text-anchor:middle}#sw #ri.hit circle{fill:var(--r)}#sw #ri.off{opacity:.25}
#sw #st{position:absolute;background:var(--i);color:#fff;font-weight:700;font-size:15px;padding:7px 11px;border-radius:4px;pointer-events:none;white-space:nowrap;z-index:3}#sw #sb{position:absolute;left:0;top:0;z-index:2}#sw .lg{display:flex;flex-wrap:wrap;gap:4px 18px;margin:8px 0 0;font-size:15px}#sw .lg i{display:inline-block;width:13px;height:13px;border-radius:50%;background:var(--i);margin-right:6px;vertical-align:-1px}#sw .lg i.o{background:#fff;border:2.5px solid var(--i)}
#sw #sc{background:var(--y);padding:20px 22px;border-radius:6px;min-height:300px}#sw #sc h3{margin:0 0 4px;font-size:27px;line-height:1.12;overflow-wrap:anywhere}#sw #sc .big{font:400 24px/1.15 var(--dela,"Arial Black",sans-serif);margin:12px 0 8px}#sw #sc .kd{font-size:15px;margin:0 0 6px}#sw dl{margin:12px 0}#sw dt{font-weight:800}#sw dd{margin:0 0 9px}#sw #sc .no{color:#5a5226}#sw .gr{margin:0 0 8px}#sw .gr b{display:block}#sw .sl{columns:2;column-gap:18px;line-height:1.7}#sw .sl span{display:block}
#sw button.lk{display:inline;border:0;background:none;padding:0;min-height:0;font-size:inherit;line-height:inherit;font-weight:600;text-align:left;text-decoration:underline;text-decoration-color:var(--r);text-decoration-thickness:2px;text-underline-offset:3px;border-radius:0}#sw td button.lk{font-weight:800;font-size:17px;padding:2px 0}#sw .ln a{display:block;color:inherit;font-weight:600;text-decoration:underline;text-decoration-color:var(--r);text-decoration-thickness:2px;text-underline-offset:3px;margin:0 0 6px}#sw .ln b{display:block;margin:0 0 4px}#sw .bt{display:flex;flex-wrap:wrap;gap:8px;margin:14px 0 0}#sw .bt button{text-align:left}
#sw .tb{margin:30px 0 0}.swt{width:100%;border-collapse:collapse;font-size:16px;line-height:1.45;color:#1d2170}.swt th,.swt td{text-align:left;vertical-align:top;padding:11px 14px 11px 0;border-bottom:1px solid #b9c6ec}.swt th{border-bottom:3px solid #1d2170}.swt small{display:block;font-size:14.5px}.swt a{color:inherit}.swt .no{color:#565b8f}.swt td:first-child{font-weight:800}.swt small{font-weight:400}#page .wp-block-group>:is(p,ul,ol){font-size:18px;line-height:1.6}#page .wp-block-group>h2{font-size:clamp(26px,3.6vw,38px);line-height:1.2}#sw .tb table{table-layout:fixed;overflow-wrap:break-word}#sw .tb th{width:16%}#sw .tb th:nth-child(4),#sw .tb th:nth-child(5){width:19%}#sw .tb th:nth-child(2),#sw .tb th:nth-child(3){width:14%}#sw .tb th:first-child{width:18%}
.fg{margin:0}.swd .g3dl{margin:18px 0 20px!important}.swd{border-top:2px solid #1d2170;border-bottom:2px solid #1d2170}.swd+.fg{margin:0}.swd .g3dl{margin:18px 0 20px!important}.swd{border-top:0}.swd summary{cursor:pointer;font-weight:800;font-size:19px;padding:15px 0}.swd summary:focus-visible{outline:4px solid #d9342a}.swd p{font-size:16px;line-height:1.55;margin:0 0 12px}
@media(max-width:1020px){#sw .f{grid-template-columns:repeat(6,1fr)}#sw .f label{grid-column:span 2}#sw .f label:nth-child(n+4){grid-column:span 3}#sw .top{grid-template-columns:1fr}#sw #sc{min-height:0}}
@media(max-width:700px){#sw .f{grid-template-columns:1fr 1fr;padding:14px}#sw .f label,#sw .f label:nth-child(n+4){grid-column:auto}#sw .f label:last-child{grid-column:1/-1}#sw #sb{position:static;margin:10px 0 0}#sw svg{aspect-ratio:6/5}#sw .c{flex-wrap:nowrap;overflow-x:auto;margin-right:-24px;padding:5px 24px 9px 5px;margin-left:-5px}#sw .c button{flex:none}.swt thead{display:none}.pa td:nth-child(2):before{content:"People: "}.pa td:nth-child(4):before{content:"Each year: "}.pa td:nth-child(5):before{content:"To start: "}.sh td:nth-child(2):before{content:"Before: "}.sh td:nth-child(3):before{content:"Now: "}.swt td:first-child{font-size:18px}.swt tr{display:block;padding:14px 0;border-bottom:2px solid #1d2170}.swt td{display:block;border:0;padding:0 0 7px}.swt td[data-l]:before{content:attr(data-l)": ";font-weight:800}#sw .swt .no{display:none}#sw .swt .ln a{display:block;margin:0;padding:4px 0}#sw td button.lk{padding:7px 0}}'''
def tool_():
    opt=lambda a:''.join(f'<option value="{v}">{t}</option>' for v,t in a)
    F='<div class="f"><label>Software<select id="sp"><option value="">Any software</option></select></label><label>State<select id="ss">'+opt([('','All states')]+sorted(SN.items(),key=lambda x:x[1]))+'</select></label><label>Kind<select id="sk">'+opt([('','Any kind'),('c','City or town'),('o','County'),('s','State office')])+'</select></label><label>Size<select id="sv">'+opt([('','Any size'),('1','Under 10,000 people'),('2','10,000 to 50,000'),('3','50,000 to 250,000'),('4','Over 250,000')])+'</select></label><label>Search<input id="sq" type="search" placeholder="A town, county or product" autocomplete="off"></label></div>'
    C='<div class="c" role="group" aria-label="Show only">'+''.join(f'<button type="button" data-f="{k}" aria-pressed="{"true" if not k else "false"}">{t}</button>' for k,t in(('','Everything'),('z','Switched software'),('c','With a price'),('n','In the news')))+'</div>'
    M='<div class="top"><div class="mp">'+svg()+'<div id="st" hidden></div><button type="button" id="sb" hidden>Back to all states</button><p class="lg"><span><i></i>In use</span><span><i class="o"></i>Bought or planned</span><span>Tap a state to zoom in.</span></p></div><div id="sc" aria-live="polite"></div></div>'
    T='<div class="tb"><table class="swt"><thead><tr>'+''.join(f'<th scope="col">{x}</th>' for x in('Place','Software now','Before','Started','Price','Read it yourself'))+'</tr></thead><tbody id="sr"></tbody></table></div><p style="margin:18px 0 0"><button type="button" id="sm" hidden>Show more</button></p>'
    js=plain(open('/home/claude/build/swmap.js').read(),'permit-software-map',True)
    return '<!-- wp:html -->\n<style>'+CSS+'</style>\n<div id="sw">'+F+C+f'<p id="sn" role="status">Loading {N} places.</p>'+M+T+'</div>\n<script>(function(){'+js+'})();</script>\n<!-- /wp:html -->'
A=lambda t,u:f'<a href="{esc(u)}">{t}</a>'
by={(d['g'],d['s']):d for d in L}
PAY=[('Jamestown','IN','$4,350','$2,900'),('Clinton','NY','$5,000','Included in a 2023 offer'),('Ouray County','CO','$8,500','$14,500 the first year'),('Hollis','NH','$8,500','$8,000'),('Alden','NY','$6,000','$1,500'),('Maynard','MA','$36,000','$49,000 the first year'),('Vineyard','UT','About $15,000','$37,186 the first year'),('Lake Forest Park','WA','$18,500','$19,000 the first year'),('Piqua','OH','$19,660','$28,910 the first year'),('Sugar Hill','GA','$51,183','$151,127'),('Tredyffrin Township','PA','$18,000','$30,000'),('Okeechobee County','FL','$80,078','$225,000'),('Antioch','CA','$222,150','Already in use'),('College Station','TX','$277,006','$451,300'),('Richland County','OH','About $25,000','$34,526 in 2026'),('Skagit County','WA','About $130,000','About $600,000 the first year'),('Fresno','CA','About $1 million','$219,100 to move to the cloud'),('Fort Bend County','TX','$75,000','$97,000 the first year')]
def paytable():
    R=sorted(PAY,key=lambda x:by[(x[0],x[1])]['pop']);o=''
    for g,s,y,b in R:
        d=by[(g,s)];u=next((x for x in d['src'] if re.search(r'memo|agenda|contract|agreement|minutes|packet|resolution|proposal|file|fact sheet|^News:|tracker',x[0])),d['src'][0])
        o+=f'<tr><td>{esc(g)}, {s}<td>{d["pop"]:,}<td>{esc(d["sw"])}<td>{y}<td>{b}<td>{A(esc(u[0]),u[1])}'
    return '<!-- wp:html -->\n<div><figure class="fg"><table class="swt pa"><thead><tr>'+''.join(f'<th scope="col">{x}</th>' for x in('Place','People','Software','Each year','To start','Record'))+f'</tr></thead><tbody>{o}</tbody></table></figure></div>\n<!-- /wp:html -->'
MO='January|February|March|April|May|June|July|August|September|October|November|December'
def when(d):
    t=d['since'];m=re.search(rf'({MO})( \d+,)? (\d{{4}})',t)
    if m:return m[1][:3]+' '+m[3] if len(m[1])>4 else m[1]+' '+m[3]
    m=re.search(r'\b(19|20)\d\d\b',t);return m[0] if m else 'No date found'
def switches():
    R=[d for d in L if d['sw1'] and not re.match('Three older|Software run|A system (with|that)|Nine separate|In 2021 the',d['was'])];o=''
    for d in R:o+=f'<tr><td>{esc(d["g"])}, {d["s"]}<td>{esc(d["was"])}<td>{esc(d["sw"])}<td>{A(when(d),(d["src"][-1] if d["g"]=="Seattle" else d["src"][0])[1])}'
    return len(R),'<div><figure class="fg"><table class="swt sh"><thead><tr>'+''.join(f'<th scope="col">{x}</th>' for x in('Place','Before','Now','Record'))+f'</tr></thead><tbody>{o}</tbody></table></figure></div>'
def byprod():
    B={}
    for d in L:B.setdefault(d['grp'],[]).append(d)
    o=''
    for k in P:
        S={}
        for d in B[k]:S.setdefault(d['s'],[]).append(d)
        t=', '.join(', '.join(esc(x['g'])+(f' ({esc(x["sw"])})' if k in('Another product','Other Tyler product') else '') for x in v)+' '+s if s!='RI' or len(v)<5 else f'{len(v)} places in Rhode Island' for s,v in S.items())
        o+=f'<p><b>{esc(k)}:</b> {t}.</p>'
    return o
def lean(B):
    """Runs of plain headings, paragraphs and lists after the tool become one HTML block each. Their shared size sits in the page style. Saves about 4 KB."""
    K=r'<!-- wp:(?:paragraph|heading|list)(?: [^\n]*?)? -->\n(?:<p[ >]|<h[23][ >]|<[uo]l[ >])(?:(?!<!-- /?wp:(?!list-item)).)*?<!-- /wp:(?:paragraph|heading|list) -->'
    i=B.index('</script>');j=B.index('<!-- wp:group',B.rindex('wp:group',0,B.index('id="mail"'))-5);T=B[i:j]
    def one(m):
        t=re.sub(r'<!-- /?wp:[^\n]*?-->\n?','',m.group(0));t=re.sub(r'\n\s*\n+','\n',t).replace(' style="font-size:18px;line-height:1.6"','').replace(' style="font-size:clamp(26px, 3.6vw, 38px);line-height:1.2"','').strip();return '<!-- wp:html -->\n'+t+'\n<!-- /wp:html -->'
    return B[:i]+re.sub(K+r'(?:\s*'+K+')*',one,T,flags=re.S)+B[j:]
def swmap():
    s=stat();ns,sw=switches()
    B=page('Who uses which permit software?',f'See the permit and license software that {N} cities, counties, towns and state offices use. For many of them, you also get what they used before, when they switched, what it cost and the record or news story behind it.',
     grp(tool_(),size='1232px',bot='80px')+'\n\n'+
     grp(h('What other places pay')+'\n\n'+p('These prices come from public records, from the smallest place to the largest. Each place buys different parts, so use them to check a quote, not to compare products.')+'\n\n'+paytable()+'\n\n'+btns([(f"See all {s['cost']} prices",'/permit-software-map/#prices'),('Work out your five-year cost','/permitting-software-total-cost/'),('Check the contract','/software-contract-checklist-government/')]),bg='secondary',size='1100px')+'\n\n'+
     grp(h('What to ask a neighbor')+'\n\n'+ls(['What did you spend that was not in the first price?','How long did old permits take to move over?','What do your counter staff say about it when nobody from the vendor is in the room?','What would you put in the contract if you could start again?'],True)+'\n\n'+btns([('Print 19 more questions','/software-reference-check-questions/'),('Ask in the forum','/forum/buying-software/')])+'\n\n'+
      h('The same facts as plain lists')+'\n\n<!-- wp:html -->\n<details class="swd"><summary>'+f'{ns} places that switched</summary>{sw}</details><details class="swd"><summary>Every place, by product</summary>{byprod()}</details>\n<!-- /wp:html -->')+'\n\n'+
     grp(h('How to read this map')+'\n\n'+ls([
      f'<strong>Where it comes from.</strong> Almost every place is here because its own page, portal or public record names the product. A few come from a news story. We checked on {D}.',
      '<strong>It is not market share.</strong> It shows what we could prove. Rhode Island looks full because one state page lists its towns.',
      '<strong>A blank is not a no.</strong> "We did not find this" means the pages we read did not say.',
      '<strong>Prices differ in kind.</strong> Some cover one year and some cover five. Some include the work to set it up. Read the record before you quote one.',
      '<strong>Some facts are old.</strong> Most Maryland places come from a 2021 state survey. Some earlier systems come from a 2002 federal survey, so there may have been another one in between.',
      '<strong>More than one product.</strong> Some offices run several. We list the one that the page names.',
      '<strong>Not all links are official.</strong> Citizen Portal writes up public meetings and Civic IQ tracks contracts. Check the office\'s own record before you quote them.',
      'The number of people is from the 2020 Census. Dots that would overlap are moved apart a little.'])+'\n\n'+
      p(f'Take it with you: <a href="{GH}permit-software-by-government.csv">get the whole list as a spreadsheet</a>, or see <a href="/permit-data/">all our free data files</a>.')+'\n\n'+
      h('Is your office missing?')+'\n\n'+p('Send us the name of your government and a link to your permit page. Tell us what you used before, when you switched and what it cost, if you can. We will check it and add it.')+'\n\n'+btns([('Add my office','/contact/'),('Meet the companies','/permit-software-companies/')]),bg='secondary'))
    B=lean(B)
    for m in re.findall(r'href="(/[^"#]*)["#]',B):assert m.endswith('/'),m
    open('/home/claude/pages/p_permit-software-map.html','w',encoding='utf-8').write(B);print('page',len(B.encode()),'bytes, switches',ns)
if __name__=='__main__':
    if 'data' in sys.argv:data()
    swmap()
