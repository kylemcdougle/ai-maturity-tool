from playwright.sync_api import sync_playwright
import shutil
with sync_playwright() as p:
    b=p.chromium.launch();c=b.new_context(viewport={'width':1280,'height':1000},accept_downloads=True);g=c.new_page();g.goto('http://localhost:8131/loc/third-party-plan-review.html',wait_until='load');g.wait_for_timeout(400)
    g.select_option('#tkS','CA');g.fill('#tkO1','Pinecrest Building Office');g.fill('#tkW','Ana Ruiz, Building Official');g.fill('#tkC','ana@example.gov');g.fill('#tkAp','the Town Board')
    g.click('#tkAll')
    with g.expect_download() as d:g.click('#tkGt button.o')
    shutil.copy(d.value.path(),'/tmp/kit.rtf');b.close()
