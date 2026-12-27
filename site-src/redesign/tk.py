from playwright.sync_api import sync_playwright as S
import contextlib
@contextlib.contextmanager
def tab(slug,w=1280,h=900,mobile=False):
    with S() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        c=b.new_context(viewport={'width':w,'height':h},accept_downloads=True,permissions=['clipboard-read','clipboard-write'],timezone_id='America/Los_Angeles',has_touch=mobile)
        g=c.new_page();g.er=[];g.on('pageerror',lambda e:g.er.append(str(e)))
        for q in('**/g3c.io/**','**/fonts.g*/**'):g.route(q,lambda r:r.abort())
        g.go=lambda s=slug:g.goto(f'http://localhost:8131/loc/{s}.html');g.go();g.wait_for_timeout(200);g.clip=lambda:g.evaluate('navigator.clipboard.readText()')
        yield g
        print('script errors:',g.er);b.close()
