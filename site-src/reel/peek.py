# a few full-size frames, side by side, before the one full render
import base64,io,sys
from playwright.sync_api import sync_playwright as S
from PIL import Image
P=[('a',0.0),('a',2.6),('b',3.9),('b',6.4),('b',9.9),('c',4.2),('d',3.2)]
with S() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);g=b.new_page(viewport={'width':1080,'height':1920});g.goto('http://localhost:8132/reel.html');print(g.evaluate('ready'))
    F=[Image.open(io.BytesIO(base64.b64decode(g.evaluate('([k,t])=>grab(k,t)',[k,t])))) for k,t in P];b.close()
w=Image.new('RGB',(len(F)*330,580),'white')
for i,f in enumerate(F): w.paste(f.resize((320,569)),(i*330,5)); f.save(f'f{i}.jpg')
w.save('/tmp/reel_peek.png')
