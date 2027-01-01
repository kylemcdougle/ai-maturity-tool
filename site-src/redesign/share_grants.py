# pictures for the grants page and the page of offices that switched: python3 share_grants.py -> o/g3c-share-grants.jpg, o/g3c-share-switches.jpg (1200x630)
import json,re
from playwright.sync_api import sync_playwright as PW
src=open('share_map.py').read();exec(src[:src.index('ALL=')])   # FONT() and f()
import statistics as ST
G=[g for g in json.load(open('/home/claude/grants/grants.json'))];C=[g for g in G if g['cmp']]
R=[(t,ST.median([g['a'] for g in C if lo<=g['n']<hi])) for lo,hi,t in((0,5000,'Under 5,000 people'),(5000,10000,'5,000 to 9,999'),(10000,25000,'10,000 to 24,999'),(25000,1e9,'25,000 or more'))]
top=max(v for _,v in R)
bars=''.join(f'<p style="margin:0 0 7px;font:700 25px/1.1 P">{t}</p><div style="display:flex;align-items:center;gap:14px;margin:0 0 21px"><i style="display:block;width:{330*v/top:.0f}px;height:50px;background:#1d2170;border-radius:0 7px 7px 0"></i><b style="font:400 30px/1 D">${v:,.0f}</b></div>' for t,v in R)
A=f'''<style>{FONT('#ffe14d')}</style><b class="t">G3C</b><h1 style="width:560px;font-size:64px">Who got a grant for permit software?</h1><div style="position:absolute;left:660px;top:58px;width:520px">{bars}</div><p style="position:absolute;left:660px;bottom:44px;margin:0;font:800 24px/1.25 P;width:490px">Middle state grant, by size of place. {len(C)} places in three states.</p>'''
n=sum(1 for d in json.load(open('/home/claude/map2/final.json')) if d['was'])
box=lambda y,bg,a,b,c:f'<div style="position:absolute;left:{y}px;top:{b}px;width:250px;height:210px;background:{bg};color:{c};border:5px solid #1d2170;border-radius:12px;padding:24px"><p style="margin:0;font:400 34px/1 D">{a}</p>'
A2=f'''<style>{FONT('#ffa9c9')}</style><b class="t">G3C</b><h1 style="width:560px;font-size:64px">Who changed permit software?</h1>{box(640,'#fff','Before',96,'#1d2170')}<i style="display:block;height:12px;width:150px;background:#b9c0e4;border-radius:6px;margin:26px 0 14px"></i><i style="display:block;height:12px;width:190px;background:#b9c0e4;border-radius:6px;margin:0 0 14px"></i><i style="display:block;height:12px;width:110px;background:#b9c0e4;border-radius:6px"></i></div>{box(900,'#1d2170','Now',270,'#ffe14d')}<i style="display:block;height:12px;width:190px;background:#ffe14d;border-radius:6px;margin:26px 0 14px"></i><i style="display:block;height:12px;width:190px;background:#ffe14d;border-radius:6px;margin:0 0 14px"></i><i style="display:block;height:12px;width:150px;background:#ffe14d;border-radius:6px"></i></div><svg style="position:absolute;left:905px;top:150px" width="150" height="110" viewBox="0 0 150 110"><path d="M6 20 H92 Q112 20 112 40 V84" fill="none" stroke="#d9342a" stroke-width="14"/><path d="M86 72 L112 104 L138 72Z" fill="#d9342a"/></svg><p style="position:absolute;left:640px;bottom:44px;margin:0;font:800 24px/1.25 P;width:520px">{n} offices: the old one, the new one, the year and the record</p>'''
with PW() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
    for h,k in((A,'grants'),(A2,'switches')):
        g=b.new_page(viewport={'width':1200,'height':630});g.set_content(h);g.wait_for_timeout(400);g.screenshot(path=f'o/g3c-share-{k}.jpg',type='jpeg',quality=88)
    b.close()
