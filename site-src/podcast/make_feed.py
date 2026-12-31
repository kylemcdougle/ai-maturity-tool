# Builds podcast/feed.xml, captions and the episode files for G3C. Run: python3 make_feed.py
import re,json,os,shutil
from xml.sax.saxutils import escape as X
OUT='/home/claude/main-wt/podcast/'; BASE='https://kylemcdougle.github.io/ai-maturity-tool/podcast/'; HUB='https://g3c.io/briefs/dark-history-of-permits/'
T1={"N1":[.4,5.97],"N2":[7.47,20.27],"N3":[20.97,29.29],"N4":[32.19,35.18],"C1":[36.88,37.87],"N5":[38.32,46.48],"N6":[47.03,56.26],"C2":[57.01,66.23],"N7":[67.73,77.14],"N8":[79.14,88.11],"C3":[88.56,90.42],"N9":[90.72,94.98],"C4":[95.28,97.47],"N10":[97.77,99.25],"C5":[99.65,101.4],"N11":[101.75,106.18],"N12":[107.08,114.42],"C6":[114.82,115.89],"N13":[116.24,127.02],"C7":[127.42,128.49],"N14":[128.84,129.84],"C8":[131.74,133.17],"N15":[133.52,141.2],"C9":[141.55,142.4],"N16":[142.75,146.11],"N17":[148.41,155.76],"N18":[159.76,170.49],"C10":[170.89,171.63],"N19":[172.08,182.77],"C11":[183.37,188.28],"N20":[188.78,199.23],"C12":[199.83,204.12],"N21":[205.22,213.37],"C13":[214.37,221.66],"N22":[222.21,226.04],"C14":[226.64,230.64],"N23":[232.14,243.61],"C15":[244.41,245.19]}
T2={"N1":[.4,6.4],"N2":[8.0,20.94],"C1":[21.39,22.95],"N3":[23.3,30.66],"C2":[31.06,31.87],"N4":[32.37,33.07],"N5":[35.17,45.94],"N6":[47.94,55.9],"C3":[56.35,58.07],"N7":[58.37,60.13],"C4":[60.48,61.09],"N8":[61.49,70.7],"C5":[71.15,74.89],"N9":[75.29,87.46],"N10":[88.26,96.47],"C6":[98.07,99.6],"N11":[100.1,103.13],"C7":[103.63,106.03],"N12":[106.43,109.39],"C8":[109.79,113.41],"N13":[113.91,126.4],"C9":[126.85,128.48],"N14":[129.08,142.52],"C10":[143.02,145.6],"N15":[146.4,151.49],"C11":[151.84,153.04],"N16":[153.34,162.01],"C12":[162.51,166.4],"N17":[167.3,179.1],"N18":[180.3,191.51],"C13":[192.31,200.26],"N19":[200.76,204.19],"C14":[204.69,207.75],"N20":[209.15,221.61],"C15":[222.41,223.16]}
T3={"N1":[.4,7.91],"N2":[9.71,23.17],"N3":[25.07,35.21],"C1":[35.61,36.11],"N4":[36.51,39.73],"N5":[40.93,44.02],"N6":[48.62,58.29],"N7":[60.29,72.0],"N8":[73.5,78.03],"C2":[79.63,83.42],"N9":[83.92,89.97],"C3":[90.37,92.23],"N10":[92.58,94.81],"C4":[95.21,96.79],"N11":[97.19,104.23],"C5":[104.73,107.73],"N12":[108.43,117.17],"C6":[117.57,121.27],"N13":[121.77,122.5],"C7":[122.9,124.35],"N14":[124.75,127.3],"N15":[128.3,136.26],"C8":[136.71,137.65],"N16":[138.05,145.86],"N17":[146.66,155.26],"N18":[156.26,167.9],"C9":[168.6,174.12],"N19":[175.22,181.97],"C10":[182.77,192.8],"N20":[193.3,197.94],"C11":[198.44,200.57],"N21":[201.97,213.77],"C12":[214.57,215.33]}
def lines(t): return re.findall(r'^(Narrator|Clerk): (.+)$',t,re.M)
s1=lines(open('molasses-script.md').read()); o=open('G3C podcast scripts 2 and 3.md').read(); a,b=o.split('## Episode 3:'); s2=lines(a); s3=lines(b)
fmt=lambda t:f'{int(t//3600):02d}:{int(t//60%60):02d}:{t%60:06.3f}'
def vtt(s,T,f):
    assert len(s)==len(T),(f,len(s),len(T)); out=['WEBVTT','']
    for (w,x),(k,(p,q)) in zip(s,T.items()):
        assert w[0]==k[0],(f,k,x); x=x.replace('G 3 C dot I O','g3c.io').replace('G 3 C','G3C').replace('M I T','MIT')
        parts=re.split(r'(?<=[.?!:]) ',x); chunks=['']
        for z in parts:
            if chunks[-1] and len(chunks[-1])+len(z)>90: chunks.append(z)
            else: chunks[-1]=(chunks[-1]+' '+z).strip()
        n=sum(map(len,chunks)); t=p
        for c in chunks: e=t+(q-p)*len(c)/n; out+=[f'{fmt(t)} --> {fmt(e)}',f'<v {w}>{c}','']; t=e
    open(OUT+f,'w').write('\n'.join(out))
L=lambda t,u:f'<a href="{u}">{t}</a>'
END='<p>The voices in this episode are made by AI, and the script was written with help from AI. The facts were checked against the sources above. This is general information, not legal advice.</p>'
EP=[dict(n=1,f='dark-history-01-molasses-tank',t='The tank that was not a building',sz=3977110,d=249,s=s1,T=T1,u=HUB+'boston-molasses-flood-permit/',date='Thu, 31 Dec 2026 07:30:00 -0800',
 x='In 1919 a steel tank burst in Boston and killed 21 people. The city had a building department. It did not count the tank as a building.',
 src=[('NBC News, 2019','https://www.nbcnews.com/news/us-news/great-boston-molasses-flood-1919-killed-21-after-2-million-n958326'),('Great Disasters','https://greatdisasters.co.uk/the-boston-molasses-flood/')]),
dict(n=2,f='dark-history-02-goat-gland-doctor',t='He lost his license, so he ran for governor',sz=3624782,d=227,s=s2,T=T2,u=HUB+'goat-gland-doctor-license/',date='Thu, 31 Dec 2026 07:32:00 -0800',
 x='In 1930 Kansas took a medical license from John Brinkley, the goat gland doctor. Three days later he ran for governor. A true story about who checks a license from another state.',
 src=[('Kansas Historical Society','https://www.kansashistory.gov/kansapedia/john-r-brinkley/11988'),('Encyclopedia of the Great Plains','https://plainshumanities.unl.edu/encyclopedia/doc/egp.med.006.html'),('KCUR','https://www.kcur.org/politics-elections-and-government/2018-08-09/the-last-time-a-kansas-gubernatorial-election-was-this-close-it-involved-goat-glands')]),
dict(n=3,f='dark-history-03-st-francis-dam',t='The dam the state did not have to check',sz=3499390,d=219,s=s3,T=T3,u=HUB+'st-francis-dam-state-review/',date='Thu, 31 Dec 2026 07:34:00 -0800',
 x='The St. Francis Dam broke in 1928 and killed more than 400 people. California had a dam safety law. This dam was exempt from it.',
 src=[('Association of State Dam Safety Officials','https://damfailures.org/case-study/st-francis-dam-california-1928'),('California Department of Water Resources','https://water.ca.gov/Programs/All-Programs/Division-of-Safety-of-Dams/History')])]
D='True stories behind the rules on your desk. A tank of molasses, a doctor with goats, a dam that nobody outside could question. Each episode is about four minutes long and ends with one thing to check in your own office. It is made for people who run permit, license and inspection offices in cities, counties and states. The voices are made by AI, and the scripts are written with help from AI and checked against the sources in the notes. General information, not legal advice.'
items=''
for e in reversed(EP):
    vtt(e['s'],e['T'],e['f']+'.vtt')
    html=f'<p>{e["x"]}</p><p>{L("Read the story and check the sources",e["u"])}</p><p>Sources: '+', '.join(L(*q) for q in e['src'])+'.</p>'+END
    items+=f'''  <item>
    <title>{X(e["t"])}</title>
    <itunes:title>{X(e["t"])}</itunes:title>
    <description><![CDATA[{html}]]></description>
    <link>{e["u"]}</link>
    <guid isPermaLink="false">g3c-dark-history-{e["n"]:02d}</guid>
    <pubDate>{e["date"]}</pubDate>
    <enclosure url="{BASE}{e["f"]}.mp3" length="{os.path.getsize(OUT+e["f"]+".mp3")}" type="audio/mpeg"/>
    <itunes:duration>{e["d"]}</itunes:duration>
    <itunes:episode>{e["n"]}</itunes:episode>
    <itunes:season>1</itunes:season>
    <itunes:episodeType>full</itunes:episodeType>
    <itunes:explicit>false</itunes:explicit>
    <podcast:transcript url="{BASE}{e["f"]}.vtt" type="text/vtt" language="en"/>
  </item>
'''
open(OUT+'feed.xml','w').write(f'''<?xml version="1.0" encoding="UTF-8"?>
<rss version="2.0" xmlns:itunes="http://www.itunes.com/dtds/podcast-1.0.dtd" xmlns:content="http://purl.org/rss/1.0/modules/content/" xmlns:atom="http://www.w3.org/2005/Atom" xmlns:podcast="https://podcastindex.org/namespace/1.0">
<channel>
  <title>Dark History of Permits</title>
  <link>{HUB}</link>
  <atom:link href="{BASE}feed.xml" rel="self" type="application/rss+xml"/>
  <language>en-us</language>
  <copyright>2026 G3C</copyright>
  <description>{X(D)}</description>
  <itunes:author>G3C</itunes:author>
  <itunes:owner>
    <itunes:name>G3C</itunes:name>
    <itunes:email>g3c@g3c.io</itunes:email>
  </itunes:owner>
  <itunes:image href="{BASE}dark-history-cover.jpg"/>
  <image><url>{BASE}dark-history-cover.jpg</url><title>Dark History of Permits</title><link>{HUB}</link></image>
  <itunes:category text="History"/>
  <itunes:category text="Government"/>
  <itunes:type>episodic</itunes:type>
  <itunes:explicit>false</itunes:explicit>
{items}</channel>
</rss>
''')
shutil.copy('/home/claude/art/dark-history-cover.jpg',OUT)
import xml.dom.minidom as m; m.parse(OUT+'feed.xml'); print('feed ok',os.listdir(OUT))
