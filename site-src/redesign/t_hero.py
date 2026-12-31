import sys
from playwright.sync_api import sync_playwright as S
from t_walk import block
with S() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--use-angle=swiftshader','--enable-unsafe-swiftshader','--ignore-gpu-blocklist'])
    for i,(w,h) in enumerate(((390,664),(390,780),(430,850),(360,640),(768,1024),(1440,810))):
        c=b.new_context(viewport={'width':w,'height':h},device_scale_factor=1,is_mobile=w<900,has_touch=w<900);g=c.new_page();block(g)
        g.goto('http://localhost:8131/loc/home.html');g.wait_for_timeout(3500);g.screenshot(path=f'o/hr_{i}.jpg',type='jpeg',quality=82);c.close()
    b.close()
