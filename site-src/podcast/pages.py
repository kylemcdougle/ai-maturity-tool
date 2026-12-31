import json,glob,re,hashlib,html
R='/tmp/claude-tool-results/a49ca9ef-fc86-5189-90da-d4b820c016bf/'
BASE='https://kylemcdougle.github.io/ai-maturity-tool/podcast/'; H='/briefs/dark-history-of-permits/'
def raw(i):
    for f in glob.glob(R+'*.txt'):
        try: d=json.load(open(f)).get('data')
        except Exception: continue
        if isinstance(d,dict) and d.get('id')==i: return d
G=lambda inner,bg='secondary':f'<!-- wp:group {{"style":{{"spacing":{{"padding":{{"top":"56px","right":"24px","bottom":"56px","left":"24px"}},"blockGap":"18px"}}}},"backgroundColor":"{bg}","textColor":"contrast","layout":{{"type":"constrained","contentSize":"820px"}}}} -->\n<div class="wp-block-group has-contrast-color has-{bg}-background-color has-text-color has-background" style="padding-top:56px;padding-right:24px;padding-bottom:56px;padding-left:24px">{inner}</div>\n<!-- /wp:group -->'
P=lambda t,s='18px':f'<!-- wp:paragraph {{"style":{{"typography":{{"fontSize":"{s}","lineHeight":"1.6"}}}}}} -->\n<p style="font-size:{s};line-height:1.6">{t}</p>\n<!-- /wp:paragraph -->'
HD=lambda t:f'<!-- wp:heading {{"style":{{"typography":{{"fontSize":"clamp(26px, 3.6vw, 38px)","lineHeight":"1.2"}}}}}} -->\n<h2 class="wp-block-heading" style="font-size:clamp(26px, 3.6vw, 38px);line-height:1.2">{t}</h2>\n<!-- /wp:heading -->'
def player(f,label): return f'<!-- wp:html -->\n<audio controls preload="none" style="width:100%;display:block" aria-label="{label}"><source src="{BASE}{f}.mp3" type="audio/mpeg"><a href="{BASE}{f}.mp3">Download the episode</a></audio>\n<!-- /wp:html -->'
lines=lambda t: re.findall(r'^(Narrator|Clerk): (.+)$',t,re.M)
fx=lambda x:html.escape(x.replace('G 3 C dot I O','g3c.io').replace('G 3 C','G3C').replace('M I T','MIT'),quote=False)
s1=lines(open('molasses-script.md').read()); a,b=open('G3C podcast scripts 2 and 3.md').read().split('## Episode 3:')
def tr(s): return '<!-- wp:html -->\n<details style="font-size:17px;line-height:1.6"><summary style="font-weight:800;cursor:pointer;padding:10px 0">Read the transcript</summary>'+''.join(f'<p><strong>{w}:</strong> {fx(x)}</p>' for w,x in s)+'</details>\n<!-- /wp:html -->'
AI='The voices are made by AI, and the script was written with help from AI. <a href="'+H+'#listen">All episodes and how to follow</a>.'
EP={618:('dark-history-01-molasses-tank','The tank that was not a building',s1,'4 minutes',''),
619:('dark-history-02-goat-gland-doctor','He lost his license, so he ran for governor',lines(a),'4 minutes',' The episode also uses <a href="https://www.kcur.org/politics-elections-and-government/2018-08-09/the-last-time-a-kansas-gubernatorial-election-was-this-close-it-involved-goat-glands">KCUR</a> for the campaign and the vote, and <a href="https://www.historynet.com/john-r-brinkley-the-goat-gland-miracle-man.htm">HistoryNet</a> for the dates.'),
623:('dark-history-03-st-francis-dam','The dam the state did not have to check',lines(b),'4 minutes','')}
for i,(f,t,s,m,x) in EP.items():
    d=raw(i); c=d['content']; assert 'podcast/' not in c
    blk=G(HD('Listen to this story')+'\n\n'+player(f,f'Podcast episode: {t}')+'\n\n'+P(f'Dark History of Permits, about {m}. {AI}{x}','16px')+'\n\n'+tr(s))
    k=c.index('<!-- /wp:html -->')+len('<!-- /wp:html -->'); n=c[:k]+'\n\n'+blk+c[k:]
    open(f'page{i}.html','w').write(n); print(i,d['modified'],len(c),len(n),hashlib.sha256(n.encode()).hexdigest())
d=raw(616); c=d['content']; assert 'podcast/' not in c
rows=''
for i,u in ((618,'boston-molasses-flood-permit/'),(619,'goat-gland-doctor-license/'),(623,'st-francis-dam-state-review/')):
    f,t=EP[i][:2]; rows+='\n\n'+P(f'<strong><a href="{H}{u}">{t}</a></strong>')+'\n\n'+player(f,f'Podcast episode: {t}')
anchor='<!-- wp:html -->\n<span id="listen"></span>\n<!-- /wp:html -->'
blk=G(anchor+'\n\n'+HD('Listen: the podcast')+'\n\n'+P('Three of these stories are now short podcast episodes, about four minutes each. The voices are made by AI.')+rows+'\n\n'+P(f'To follow the show in a podcast app, add this address: <a href="{BASE}feed.xml">{BASE}feed.xml</a>','16px'),'accent-2')
k=c.index('<!-- /wp:html -->')+len('<!-- /wp:html -->'); 
# after the "Pick a story" group: find the end of the first top group following the style block
m=c.index('The hole in each rule'); g=c.rfind('<!-- wp:group',0,m); n=c[:g]+blk+'\n\n'+c[g:]
open('page616.html','w').write(n); print(616,d['modified'],len(c),len(n),hashlib.sha256(n.encode()).hexdigest())
print(n[g-200:g+80])
