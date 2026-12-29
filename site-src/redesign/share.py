# share pictures (1200x630) for the company pages: the page's photo, its words and the G3C tag
from playwright.sync_api import sync_playwright as S
import base64,os
P={'services':('services','We help agencies plan, buy and oversee new permit systems.','66% 60%'),'about':('stamps','Obsessed with licensing and permitting. Somebody should be.','70% 60%'),'contact':('letter','Let’s connect.','62% 72%'),'calendar':('calendar','Let’s set up a chat.','62% 66%'),'clock':('calendar','Which permits are due this week?','62% 66%'),'demo':('bids','Score the demo. Not the sales pitch.','62% 60%')}
import sys
if sys.argv[1:]:P={k:P[k] for k in sys.argv[1:]}
f=lambda p:base64.b64encode(open(p,'rb').read()).decode()
D='/home/claude/redesign/node_modules/@fontsource/dela-gothic-one/files/dela-gothic-one-latin-400-normal.woff2'
with S() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);g=b.new_page(viewport={'width':1200,'height':630})
    for k,(n,t,q) in P.items():
        g.set_content(f'''<style>@font-face{{font-family:D;src:url(data:font/woff2;base64,{f(D)})}}body{{margin:0;width:1200px;height:630px;position:relative;background:url(data:image/webp;base64,{f(f'o/g3c-photo-{n}.webp')}) {q}/cover;font-family:D}}i{{position:absolute;inset:0;background:linear-gradient(90deg,rgba(6,7,24,.92),rgba(6,7,24,.84) 34%,rgba(6,7,24,.4) 58%,rgba(6,7,24,0) 80%)}}h1{{position:absolute;left:64px;bottom:64px;width:620px;margin:0;color:#fff;font:400 {58 if len(t)>30 else 80}px/1.08 D;text-wrap:balance}}b{{position:absolute;left:64px;top:60px;background:#1d2170;color:#ffe14d;font:400 40px/1 D;padding:14px 20px;border-radius:8px}}</style><i></i><b>G3C</b><h1>{t}</h1>''');g.wait_for_timeout(500);g.screenshot(path=f'o/g3c-share-{k}.jpg',type='jpeg',quality=86)
    b.close()
