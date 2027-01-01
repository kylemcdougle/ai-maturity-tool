"""Accessibility check with axe-core (Deque, MPL-2.0, installed from npm). Run after loc.py, with the test server on port 8131.
  python3 axe.py            every page, about 2 minutes
  python3 axe.py SLUG ...   only these pages
Details go to a11y/report.json. Exits with 1 when it finds a problem.
It finds what a script can find. It does not replace a person with a screen reader, and a clean run is not proof of WCAG conformance.
document-title is off because loc.py leaves the title out of the local copies. WordPress adds it on the live site."""
import sys,glob,os,json
os.makedirs('a11y',exist_ok=True)
from playwright.sync_api import sync_playwright as S
AXE=open('node_modules/axe-core/axe.min.js').read()
TAGS=['wcag2a','wcag2aa','wcag21a','wcag21aa','wcag22aa']
ks=sys.argv[1:] or sorted(os.path.basename(f)[:-5] for f in glob.glob('loc/*.html'))
allv={}
def gh(r):
    # the software map reads its data file from GitHub, so hand the page the local copy
    f='/home/claude/ai-maturity-tool/data/'+r.request.url.split('/data/')[-1].split('?')[0]
    if '/data/' in r.request.url and os.path.isfile(f):r.fulfill(status=200,content_type='application/json',headers={'access-control-allow-origin':'*'},body=open(f,encoding='utf-8').read())
    else:r.abort()
with S() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for k in ks:
        for w,h in((390,844),(1280,800)):
            c=b.new_context(viewport={'width':w,'height':h},reduced_motion='reduce');g=c.new_page()
            for q in('**/g3c.io/**','**/fonts.g*/**','**/*.jsdelivr.net/**'):g.route(q,lambda r:r.abort())
            g.route('**/kylemcdougle.github.io/**',gh)
            g.goto(f'http://localhost:8131/loc/{k}.html',wait_until='domcontentloaded');g.wait_for_timeout(500)
            g.evaluate(AXE)
            r=g.evaluate('t=>axe.run(document,{runOnly:{type:"tag",values:t},rules:{"document-title":{enabled:false}},resultTypes:["violations"]})',TAGS)
            for v in r['violations']:
                e=allv.setdefault(v['id'],{'impact':v['impact'],'help':v['help'],'pages':{}})
                e['pages'].setdefault(k,{})[w]=[(n['target'][0] if isinstance(n['target'][0],str) else str(n['target'][0]),n['html'][:160],(n.get('failureSummary') or '')[:260]) for n in v['nodes']]
            c.close()
    b.close()
json.dump(allv,open('a11y/report.json','w'),indent=1)
for i,e in sorted(allv.items(),key=lambda x:-len(x[1]['pages'])):
    n=sum(max(len(a) for a in d.values()) for d in e['pages'].values())
    print(f"{e['impact']:9} {i:28} {len(e['pages']):3} pages {n:4} spots  {e['help']}")
    print('          ',', '.join(list(e['pages'])[:6])+(' ...' if len(e['pages'])>6 else ''))
print(f'{len(ks)} pages checked, {len(allv)} kinds of problem')
sys.exit(1 if allv else 0)
