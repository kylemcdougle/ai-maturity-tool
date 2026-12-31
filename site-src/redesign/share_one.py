# one share picture, 1200x630, in the look of the company pages: python3 share_one.py PHOTO "Words" NAME [x% y%]
# PHOTO is a name such as stamps (o/g3c-photo-stamps.webp) or a film still such as film-work (o/g3c-film-work.webp)
import base64,sys
from playwright.sync_api import sync_playwright as S
n,t,k=sys.argv[1:4];q=sys.argv[4] if len(sys.argv)>4 else '62% 60%'
f=lambda p:base64.b64encode(open(p,'rb').read()).decode()
D='/home/claude/redesign/node_modules/@fontsource/dela-gothic-one/files/dela-gothic-one-latin-400-normal.woff2'
with S() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);g=b.new_page(viewport={'width':1200,'height':630})
    g.set_content(f'''<style>@font-face{{font-family:D;src:url(data:font/woff2;base64,{f(D)})}}body{{margin:0;width:1200px;height:630px;position:relative;background:url(data:image/webp;base64,{f('/home/claude/redesign/o/g3c-'+(n if n.startswith('film-') else 'photo-'+n)+'.webp')}) {q}/cover;font-family:D}}i{{position:absolute;inset:0;background:linear-gradient(90deg,rgba(6,7,24,.92),rgba(6,7,24,.84) 34%,rgba(6,7,24,.4) 58%,rgba(6,7,24,0) 80%)}}h1{{position:absolute;left:64px;bottom:64px;width:640px;margin:0;color:#fff;font:400 {58 if len(t)>30 else 80}px/1.08 D;text-wrap:balance}}b{{position:absolute;left:64px;top:60px;background:#1d2170;color:#ffe14d;font:400 40px/1 D;padding:14px 20px;border-radius:8px}}</style><i></i><b>G3C</b><h1>{t}</h1>''');g.wait_for_timeout(500);g.screenshot(path=f'/home/claude/redesign/o/g3c-share-{k}.jpg',type='jpeg',quality=86);b.close()
