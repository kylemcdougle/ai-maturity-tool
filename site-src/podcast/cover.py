import base64,re,types
src=open('art.py').read()
src=re.sub(r"N='/home/claude/redesign/node_modules/'\n","",src); src=re.sub(r"FONT=f.*\n","",src,1)
src=src.split("if __name__=='__main__':")[0]
m={}; exec(compile(src,'art','exec'),m)
F=lambda p:base64.b64encode(open(p,'rb').read()).decode()
FONT=f"@font-face{{font-family:D;src:url(data:font/woff2;base64,{F('dela.woff2')})}}@font-face{{font-family:P;font-weight:100 900;src:url(data:font/woff2;base64,{F('public-sans.woff2')})}}"
from playwright.sync_api import sync_playwright as S
hub=m['hub']().replace('translate(0 166) rotate(-6)','translate(0 192) rotate(-6)'); back=m['back'](1500,1500,750,860,980)
html=f'''<!DOCTYPE html><meta charset=utf-8><style>{FONT}*{{box-sizing:border-box}}body{{margin:0;width:1500px;height:1500px;position:relative;overflow:hidden;color:#fff}}h1{{position:absolute;left:0;right:0;top:92px;margin:0;text-align:center;font:400 172px/1.0 D;letter-spacing:-.015em}}h1 b{{display:block;font-weight:400;color:#ffe14d}}.g{{position:absolute;left:70px;bottom:84px;font:400 62px/1 D;background:#ffe14d;color:#1d2170;padding:18px 26px 22px;border-radius:12px}}</style>
<svg xmlns="http://www.w3.org/2000/svg" width="1500" height="1500" style="position:absolute;inset:0">{back}<g transform="translate(812 1020) scale(1.86)">{hub}</g></svg>
<h1>Dark History<b>of Permits</b></h1><div class=g>G3C</div>'''
with S() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']); g=b.new_page(viewport={'width':1500,'height':1500},device_scale_factor=2); g.set_content(html); g.wait_for_timeout(600); g.screenshot(path='cover.png'); b.close()
from PIL import Image
i=Image.open('cover.png').convert('RGB'); print(i.size); i.save('dark-history-cover.jpg',quality=86,optimize=True,dpi=(72,72)); i.resize((900,900)).save('prev.jpg'); i.resize((110,110)).save('tiny.png')
import os; print(os.path.getsize('dark-history-cover.jpg'))
