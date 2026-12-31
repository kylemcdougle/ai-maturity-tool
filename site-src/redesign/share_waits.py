# pictures for the 30-place ranking and the house plan brief: python3 share_waits.py  -> o/g3c-share-waits.jpg, o/g3c-share-plans.jpg (1200x630)
import base64,json
from playwright.sync_api import sync_playwright as S
P=json.load(open('/home/claude/waits/waits.json'))['places'];M=json.load(open('/home/claude/waits/plans.json'))['Maricopa County, AZ']
f=lambda p:base64.b64encode(open(p,'rb').read()).decode();N='/home/claude/redesign/node_modules/'
FONT=lambda bg:f"@font-face{{font-family:D;src:url(data:font/woff2;base64,{f(N+'@fontsource/dela-gothic-one/files/dela-gothic-one-latin-400-normal.woff2')})}}@font-face{{font-family:P;font-weight:100 900;src:url(data:font/woff2;base64,{f(N+'@fontsource-variable/public-sans/files/public-sans-latin-wght-normal.woff2')})}}*{{box-sizing:border-box}}body{{margin:0;font-family:P;color:#1d2170;background:{bg};position:relative;overflow:hidden;width:1200px;height:630px}}b.t{{position:absolute;left:56px;top:52px;background:#1d2170;color:#ffe14d;font:400 36px/1 D;padding:14px 20px;border-radius:8px}}h1{{position:absolute;left:56px;bottom:52px;margin:0;font:400 66px/1.06 D}}"
top=P[-1]['mid'];H=510;w=17.2
bars=''.join(f'<i style="position:absolute;left:{i*w}px;bottom:0;width:{w-5}px;height:{max(5,H*r["mid"]/top)}px;background:#1d2170;border-radius:3px 3px 0 0"></i>' for i,r in enumerate(P))
A=f'''<style>{FONT('#bcd4ff')}</style><b class="t">G3C</b><h1 style="width:560px;font-size:64px">How long does a new-home permit take?</h1><div style="position:absolute;left:640px;bottom:98px;width:{30*w}px;height:{H}px">{bars}</div><p style="position:absolute;left:640px;bottom:48px;margin:0;font:800 26px/1 P">30 places, from 4 days to {top}</p>'''
k=470/M['other']['mid']
two=lambda t,d,y:f'<div style="position:absolute;left:640px;top:{y}px"><p style="margin:0 0 14px;font:700 30px/1.1 P">{t}</p><div style="width:{max(8,k*d)}px;height:74px;background:#1d2170;border-radius:0 8px 8px 0"></div><p style="margin:14px 0 0;font:400 44px/1 D">{d} days</p></div>'
B=f'''<style>{FONT('#ffe14d')}</style><b class="t">G3C</b><h1 style="width:560px">Approve the house plan once</h1>{two('Plan already on file',M['repeat']['mid'],64)}{two('Other new homes',M['other']['mid'],296)}<p style="position:absolute;left:640px;bottom:46px;margin:0;font:700 24px/1.25 P">Middle wait for a permit, Maricopa County, Arizona</p>'''
with S() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for h,n in((A,'waits'),(B,'plans')):
        g=b.new_page(viewport={'width':1200,'height':630});g.set_content(h);g.wait_for_timeout(400);g.screenshot(path=f'o/g3c-share-{n}.jpg',type='jpeg',quality=88)
    b.close()
