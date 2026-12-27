from tk import *
import json,glob,os,re
T=json.load(open('/home/claude/redesign/tests/truth.json'))
with tab('permit-report-card') as g:
    for k,v in T.items():
        p='/home/claude/redesign/tests/'+k
        if not os.path.exists(p):print(k,'missing');continue
        g.go();g.wait_for_timeout(150);g.set_input_files('#fI',p);g.wait_for_timeout(700)
        sel=lambda i:g.eval_on_selector(i,'e=>e.selectedOptions[0]?e.selectedOptions[0].textContent:""')
        if g.is_visible('#gR'):
            t=[x.strip() for x in g.locator('#rc .tl strong').all_inner_texts()];h=g.inner_text('#rc .hd p >> nth=0').split(' ')[0];lt=re.search(r'([\d,]+) past',g.inner_text('#rc .tl'));got=dict(issued=int(h.replace(',','')),mid=float(t[0].replace(',','')),p90=int(t[1].replace(',','')),pct=int(t[2][:-1]),open=int(t[3].replace(',','')),late=int(lt.group(1).replace(',','')) if lt else 0)
            bad={a:(got[a],v.get(a)) for a in got if v.get(a)!=got[a]}
            print(k,'OK' if not bad else bad,'|',sel('#cA'),'>',sel('#cI'),'|',sel('#cN'),'|',sel('#cS'))
        else:print(k,'NO REPORT:',g.inner_text('#tkM'),'| truth',v)
