# picture for the software map, drawn from the real list: python3 share_map.py -> o/g3c-share-map.jpg (1200x630)
import base64,json,math
from playwright.sync_api import sync_playwright as S
f=lambda p:base64.b64encode(open(p,'rb').read()).decode();N='/home/claude/redesign/node_modules/'
FONT=lambda bg:f"@font-face{{font-family:D;src:url(data:font/woff2;base64,{f(N+'@fontsource/dela-gothic-one/files/dela-gothic-one-latin-400-normal.woff2')})}}@font-face{{font-family:P;font-weight:100 900;src:url(data:font/woff2;base64,{f(N+'@fontsource-variable/public-sans/files/public-sans-latin-wght-normal.woff2')})}}*{{box-sizing:border-box}}body{{margin:0;font-family:P;color:#1d2170;background:{bg};position:relative;overflow:hidden;width:1200px;height:630px}}b.t{{position:absolute;left:56px;top:52px;background:#1d2170;color:#ffe14d;font:400 36px/1 D;padding:14px 20px;border-radius:8px}}h1{{position:absolute;left:56px;bottom:52px;margin:0;font:400 66px/1.06 D}}"
ALL=json.load(open('/home/claude/map2/final.json'));TOT=len(ALL);L=[d for d in ALL if d['s']!='RI'];ST=json.load(open('/home/claude/map/states.json'))
A=[list(d['xy']) for d in L];H=[list(a) for a in A];D=10.5
for _ in range(90):
    for i in range(len(A)):
        for j in range(i+1,len(A)):
            x=A[j][0]-A[i][0];y=A[j][1]-A[i][1]
            if abs(x)>D or abs(y)>D:continue
            h=math.hypot(x,y)
            if h>=D:continue
            if h<1e-6:x,y,h=math.cos(i+j*7),math.sin(i+j*7),1
            m=(D-min(h,D*.999))*.32/h
            A[i][0]-=x*m;A[i][1]-=y*m;A[j][0]+=x*m;A[j][1]+=y*m
    for i,a in enumerate(A):a[0]+=(H[i][0]-a[0])*.03;a[1]+=(H[i][1]-a[1])*.03
A.append([905,187])
svg='<svg viewBox="0 0 975 610" style="position:absolute;left:404px;top:34px;width:770px">'+''.join(f'<path d="{v["d"]}" fill="#fff" stroke="#8fc4ad" stroke-width="1.6"/>' for v in ST.values())+''.join(f'<circle cx="{x:.1f}" cy="{y:.1f}" r="5.4" fill="#d9342a" stroke="#fff" stroke-width="1.2"/>' for x,y in A)+'</svg>'
B=f'''<style>{FONT('#c4e6d5')}</style><b class="t">G3C</b>{svg}<h1 style="width:420px;font-size:58px">Who uses which permit software?</h1><p style="position:absolute;right:56px;bottom:40px;margin:0;font:800 25px/1.25 P;text-align:right">{TOT} offices: what they run, what they<br>used before and what they paid</p>'''
with S() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);g=b.new_page(viewport={'width':1200,'height':630});g.set_content(B);g.wait_for_timeout(400);g.screenshot(path='o/g3c-share-map.jpg',type='jpeg',quality=90);b.close()
