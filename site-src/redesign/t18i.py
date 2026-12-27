from tk import *
import sys
with tab('permit-system-outage-plan') as g:
    T=lambda i:g.inner_text(i)
    print(T('#tkB'),T('#tb').replace('\n',' / '));print(T('#tkO'));g.click('#bA');print(T('#tkGt'))
    for i,v in{'fP':'Elm Falls Permit Desk','fC':'555-0142','fW':'12 Main Street','fR':'Kay Lin','fK':'water heaters, roofs and emergency repairs'}.items():g.fill('#'+i,v)
    print(T('#tkB'));g.click('#tb button >> nth=1');print(T('#tkO'))
    g.evaluate("window.__p=null;var a=Node.prototype.appendChild;");
    # build the print copy and make a PDF of it
    g.evaluate("""()=>{const o=HTMLIFrameElement.prototype;window.__h='';const d=Object.getOwnPropertyDescriptor(o,'contentWindow');const f=document.body.appendChild;setInterval(()=>{const i=[...document.querySelectorAll('iframe[title="Print copy"]')].pop();if(i)window.__h=i.contentDocument.documentElement.outerHTML},20)}""")
    g.click('#bA');g.wait_for_timeout(200);H=g.evaluate('window.__h');n=g.context.new_page();n.set_content(H);n.pdf(path='/tmp/down.pdf',prefer_css_page_size=True,print_background=True);n.close()
    g.set_viewport_size({'width':1280,'height':1000});g.evaluate("document.querySelector('.ou').scrollIntoView()");g.wait_for_timeout(300);g.screenshot(path='o/dn.png')
