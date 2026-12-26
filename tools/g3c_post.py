#!/usr/bin/env python3
"""Make a G3C picture in the Permit 412 look.

python3 g3c_post.py --shape post  --color sky --scene brief --head "Short headline" --sub "One plain sentence." --out post.jpg
python3 g3c_post.py --shape share --color sky --scene brief --out share.jpg

shape post = 1080 x 1350 for X and Instagram. shape share = 1200 x 630, no words, for the page picture.
Add --small to keep the file under 47 KB, so that it can be uploaded to WordPress as text (base64).
"""
import argparse,base64,html,os,sys,urllib.request,hashlib
RAW='https://raw.githubusercontent.com/kylemcdougle/ai-maturity-tool/site-files/'
COLOR=dict(canary='#ffe14d',sky='#bcd4ff',mint='#c4e6d5',pink='#ffa9c9',gold='#ffb84d',lilac='#cfc2ff')
SCENES='brief rfp ready mail deadline cost demo contract fees cloud ai aiwork aigov projects videos cert quiz stampgame forum services about contact calendar market software-map desk'.split()
def get(path):
    here=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..',path)
    if os.path.exists(here):return open(here,'rb').read()
    return urllib.request.urlopen(RAW+path,timeout=60).read()
def uri(path,mime):return f'data:{mime};base64,'+base64.b64encode(get(path)).decode()
def main():
    a=argparse.ArgumentParser();a.add_argument('--shape',choices=['post','share'],default='post');a.add_argument('--color',choices=list(COLOR),default='sky');a.add_argument('--scene',choices=SCENES,default='brief');a.add_argument('--head',default='');a.add_argument('--sub',default='');a.add_argument('--small',action='store_true',help='under 47 KB, for uploading as text');a.add_argument('--out',required=True);o=a.parse_args()
    if o.shape=='post' and not o.head:sys.exit('A post needs --head')
    w,h=(1080,1350) if o.shape=='post' else (1200,630)
    n=len(o.head);size=128 if n<=22 else 108 if n<=36 else 92 if n<=52 else 78
    if n>70 or len(o.sub)>150:sys.exit('Too long: keep the headline under 70 characters and the sentence under 150.')
    css='@font-face{font-family:D;src:url(%s)}@font-face{font-family:P;font-weight:100 900;src:url(%s)}*{box-sizing:border-box;margin:0}'%(uri('tools/fonts/dela.woff2','font/woff2'),uri('tools/fonts/public-sans.woff2','font/woff2'))
    pic=uri(f'files/g3c-scene-{o.scene}.webp','image/webp')
    if o.shape=='post':
        css+=f'body{{width:{w}px;height:{h}px;background:{COLOR[o.color]};color:#1d2170;font-family:P;padding:76px 72px 44px;display:flex;flex-direction:column;overflow:hidden}}h1{{font:400 {size}px/1.03 D;letter-spacing:-.012em;text-wrap:balance}}p{{font-size:38px;line-height:1.35;font-weight:600;margin-top:28px}}.a{{flex:1;min-height:0;margin:34px 0 30px;background:url({pic}) center bottom/contain no-repeat}}.b{{display:flex;justify-content:space-between;align-items:center;font-weight:800;font-size:30px}}i{{font:400 34px/1 D;background:#1d2170;color:#ffe14d;padding:12px 16px 14px;border-radius:6px}}'
        body=f'<h1>{html.escape(o.head)}</h1>'+(f'<p>{html.escape(o.sub)}</p>' if o.sub else '')+'<div class=a></div><div class=b><i>G3C</i><span>g3c.io</span></div>'
    else:
        css+=f'body{{width:{w}px;height:{h}px;background:{COLOR[o.color]}}}.a{{position:absolute;inset:36px 90px 28px;background:url({pic}) center bottom/contain no-repeat}}';body='<div class=a></div>'
    from playwright.sync_api import sync_playwright
    exe=next((p for p in ('/usr/bin/google-chrome','/usr/bin/chromium','/usr/bin/chromium-browser') if os.path.exists(p)),None)
    with sync_playwright() as p:
        b=p.chromium.launch(args=['--no-sandbox'],**({'executable_path':exe} if exe else {}));g=b.new_page(viewport={'width':w,'height':h});g.set_content(f'<!DOCTYPE html><meta charset=utf-8><style>{css}</style>{body}');g.evaluate('document.fonts.ready');g.wait_for_timeout(300)
        room=g.evaluate("document.querySelector('.a').getBoundingClientRect().height")
        if o.shape=='post' and room<380:sys.exit(f'Not enough room for the picture ({room:.0f} px). Shorten the words.')
        png=g.screenshot(type='png')
        b.close()
    import io
    from PIL import Image
    im=Image.open(io.BytesIO(png)).convert('RGB');d=None
    if not o.small:
        f=io.BytesIO();im.save(f,'JPEG',quality=88,optimize=True,progressive=True);open(o.out,'wb').write(f.getvalue());print(o.out,f'{w}x{h}',len(f.getvalue()),'bytes, sha256',hashlib.sha256(f.getvalue()).hexdigest());return
    for scale in (1,.9,.8,.7,.6):
        t=im if scale==1 else im.resize((round(w*scale),round(h*scale)),Image.LANCZOS)
        for q in (86,80,74,68):
            f=io.BytesIO();t.save(f,'JPEG',quality=q,optimize=True,progressive=True);d=f.getvalue()
            if len(d)<=47000:break
        if len(d)<=47000:break
    w,h=t.size
    open(o.out,'wb').write(d);print(o.out,f'{w}x{h}',len(d),'bytes, quality',q,'sha256',hashlib.sha256(d).hexdigest())
main()
