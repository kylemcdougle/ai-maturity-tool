# pictures for the penalty study: python3 share_study.py  -> o/g3c-share-penalties.jpg (1200x630), o/g3c-post-penalties.jpg (1080x1350)
import base64,json
from playwright.sync_api import sync_playwright as S
R=json.load(open('/home/claude/study/results.json'));ch=lambda r:r['after']['mid']-r['before']['mid']
V=sorted([(ch(r),p.rsplit(', ',1)[0]) for s in R for p,r in R[s]['law'].items()])
f=lambda p:base64.b64encode(open(p,'rb').read()).decode();N='/home/claude/redesign/node_modules/'
FONT=f"@font-face{{font-family:D;src:url(data:font/woff2;base64,{f(N+'@fontsource/dela-gothic-one/files/dela-gothic-one-latin-400-normal.woff2')})}}@font-face{{font-family:P;font-weight:100 900;src:url(data:font/woff2;base64,{f(N+'@fontsource-variable/public-sans/files/public-sans-latin-wght-normal.woff2')})}}*{{box-sizing:border-box}}body{{margin:0;font-family:P;color:#1d2170;background:#ffe14d;position:relative;overflow:hidden}}"
def bars(w,h,zero,k,names=False,fs=22):
    n=len(V);st=h/n;o=''
    for i,(v,p) in enumerate(V):
        a=min(v,0)*k;b=max(abs(v)*k,6);y=i*st
        o+=f'<i style="position:absolute;left:{zero+(a if v else -3)}px;top:{y+st*.2}px;width:{b}px;height:{st*.6}px;background:#1d2170;border-radius:4px"></i>'
        if names:
            side=f'right:{w-zero+max(-a,0)+14}px;text-align:right' if v<=0 else f'left:{zero+16+b}px'
            o+=f'<span style="position:absolute;{side};top:{y}px;height:{st}px;display:flex;align-items:center;font:700 {fs}px/1 P;white-space:nowrap">{p}</span>'
    return f'<div style="position:relative;width:{w}px;height:{h}px">{o}<b style="position:absolute;left:{zero-2}px;top:-10px;width:4px;height:{h+20}px;background:#1d2170"></b></div>'
W=f'''<style>{FONT}body{{width:1200px;height:630px}}b.t{{position:absolute;left:56px;top:52px;background:#1d2170;color:#ffe14d;font:400 36px/1 D;padding:14px 20px;border-radius:8px}}h1{{position:absolute;left:56px;bottom:52px;width:560px;margin:0;font:400 66px/1.06 D}}</style><b class="t">G3C</b><h1>Do penalties make permits faster?</h1><div style="position:absolute;left:640px;top:104px">{bars(510,420,150,7.4,False)}</div><p style="position:absolute;left:640px;top:44px;width:510px;margin:0;display:flex;font:800 24px/1 P"><span style="width:150px;text-align:right;padding-right:16px">Faster</span><span style="padding-left:16px">Slower</span></p><p style="position:absolute;left:640px;bottom:44px;margin:0;font:700 24px/1.2 P">Ten places, the year before and the year after</p>'''
T=f'''<style>{FONT}body{{width:1080px;height:1350px;padding:70px 72px}}b.t{{display:inline-block;background:#1d2170;color:#ffe14d;font:400 38px/1 D;padding:14px 20px;border-radius:8px}}h1{{margin:34px 0 18px;font:400 82px/1.04 D}}p{{font:600 34px/1.32 P;margin:0}}</style><b class="t">G3C</b><h1>Three states made late permits cost something.</h1><p>How the middle wait for a new-home permit changed, year before to year after:</p><div style="margin:52px 0 26px"><div style="display:flex;font:800 28px/1 P;margin:0 0 24px"><span style="width:380px;text-align:right;padding-right:18px">Days faster</span><span style="padding-left:18px">Days slower</span></div>{bars(936,480,380,8.6,True,27)}</div><p style="margin-top:40px"><strong style="font-weight:900">Five of ten got faster.</strong> So did about half of the places with no new penalty.</p>'''
with S() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for h,(w,hh),k in((W,(1200,630),'share'),(T,(1080,1350),'post')):
        g=b.new_page(viewport={'width':w,'height':hh});g.set_content(h);g.wait_for_timeout(400);g.screenshot(path=f'o/g3c-{k}-penalties.jpg',type='jpeg',quality=88)
    b.close()
