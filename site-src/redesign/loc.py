import re,glob,os,sys
sys.path.insert(0,'.');import shell
ID={'do-penalties-make-permits-faster':9999,'portfolio':636,'california-permit-laws-2027':673,'tennessee-plan-review-clock':323,'permit-deadline-tracker':558,'permit-office-hard-questions':451,'permit-data':450,'permit-technician-training-plan':449,'permit-bills-to-watch-2027':426,'permit-system-lessons-learned':427,'permit-report-card':376,'permit-system-outage-plan':390,'permit-software-rfp-builder':391,'say-it-like-a-person':364,'permit-application-checklist-maker':346,'permit-staffing-calculator':347,'permit-email-templates':348,'software-reference-check-questions':349,'licensing-board-system-plan':351,'council-memo-permit-software':337,'start-here':338,'privacy':463,'failed-building-inspection-records':462,'ai-maturity-assessment-tool':23,'permit-software-map':277,'permit-software-companies':278,'desk-town':92,'free-tools':90,'games':113,'learn':111,'videos':112,'readiness-check':110,'subscribe':91,'government-rfp-finder':118,'permit-wait-times':132,'business-friendly-states-map':133,'permit-shot-clock-laws':83,'score-permitting-software-demo':86,'software-contract-checklist-government':87,'permitting-software-total-cost':88,'permit-fee-cost-recovery':89,'stamp-or-send-back':93,'permit-office-quiz':94,'cloud-computing-terms-government':103,'ai-terms-government':104,'using-ai-at-work-government':105,'ai-governance-checklist-government':106,'software-project-terms-government':107,'certificate-permit-modernization':108,'certificate-responsible-ai':109,'forum':119,'forum_buying-software':120,'forum_running-a-project':121,'forum_permit-rules-and-deadlines':122,'forum_office-stories':123,'forum_using-ai-at-work':125,'dark-hub':616,'dark-molasses':618,'dark-goat':619,'dark-laundry':620,'dark-grove':621,'dark-wheeling':622,'dark-dam':623,'dark-gas':624,'dark-stairs':625,'services':28,'about':22,'contact':26,'calendar':25}
PARENT={'california-permit-laws-2027':' parent-pageid-319','tennessee-plan-review-clock':' parent-pageid-319','say-it-like-a-person':' parent-pageid-113','failed-building-inspection-records':' parent-pageid-319','dark-hub':' parent-pageid-319'}
CORE='''body{margin:0}'''+''.join(f'.has-{c}-background-color{{background-color:var(--wp--preset--color--{c})!important}}.has-{c}-color{{color:var(--wp--preset--color--{c})!important}}' for c in('base','contrast','primary','secondary','accent-2'))+'''img{max-width:100%;height:auto}.wp-block-columns{display:flex;gap:40px}.wp-block-column{flex:1 1 0;min-width:0}@media(max-width:781px){.wp-block-columns{flex-wrap:wrap}.wp-block-column{flex-basis:100%}}.wp-block-buttons{display:flex;flex-wrap:wrap;gap:14px}.wp-block-button__link{display:inline-block;text-decoration:none}figure{margin:0}.wp-block-table{overflow-x:auto}.wp-block-table table{width:100%}'''
FIX=lambda t:t.replace('@import url("https://fonts.googleapis.com/css2?family=Dela+Gothic+One&family=Public+Sans:wght@400;500;700;800&display=swap");','@font-face{font-family:"Dela Gothic One";src:url(/node_modules/@fontsource/dela-gothic-one/files/dela-gothic-one-latin-400-normal.woff2)}@font-face{font-family:"Public Sans";font-weight:100 900;src:url(/node_modules/@fontsource-variable/public-sans/files/public-sans-latin-wght-normal.woff2)}').replace('/wp-content/uploads/2026/12/g3c-walk-','/o/g3c-walk-').replace('/wp-content/uploads/2026/12/g3c-scene-','/o/g3c-scene-').replace('https://kylemcdougle.github.io/ai-maturity-tool/media/g3c-film-','/o/g3c-film-').replace('/wp-content/uploads/2026/12/g3c-film-','/o/g3c-film-').replace('/wp-content/uploads/2026/12/g3c-photo-','/o/g3c-photo-').replace('/wp-content/uploads/2026/12/g3c-dark-','/o/g3c-dark-')
def conv(t):
    st=[];css=[];n=[0]
    # group blocks: apply contentSize and gap like WordPress does
    def g(m):
        try:a=__import__('json').loads(m.group(1))
        except Exception:return ''
        lay=a.get('layout',{});gap=a.get('style',{}).get('spacing',{}).get('blockGap','24px');n[0]+=1;c=f'lg{n[0]}'
        cs=lay.get('contentSize');css.append(f'.{c}>*{{margin-block:0 0}}.{c}>*+*{{margin-top:{gap}}}'+(f'.{c}>*{{max-width:{cs};margin-left:auto!important;margin-right:auto!important}}' if cs else ''));st.append(c);return f'@@{c}@@'
    t=re.sub(r'<!-- wp:group (\{.*?\}) -->\n?',g,t)
    t=re.sub(r'@@(lg\d+)@@<(\w+)([^>]*?)class="',r'<\2\3class="\1 ',t);t=re.sub(r'@@lg\d+@@','',t)
    return re.sub(r'<!-- /?wp:[^>]*?-->','',t),'\n'.join(css)
for f in glob.glob('/home/claude/pages/p_*.html'):
    k=os.path.basename(f)[2:-5]
    if k not in ID:continue
    t=open(f).read()
    t=re.sub(r'<!-- wp:template-part \{"slug":"header[^>]*-->',lambda m:shell.HEADER,t);t=re.sub(r'<!-- wp:template-part \{"slug":"footer[^>]*-->',lambda m:shell.FOOTER,t)
    t=re.sub(r'<!-- wp:jetpack/subscriptions[^>]*/-->','<div class="wp-block-jetpack-subscriptions"><form><p><input type="email" placeholder="Your work email" style="width:100%"></p><p><button>Sign me up</button></p></form></div>',t)
    t=t.replace(']]>',']]&gt;')  # WordPress does this when it shows a page, so the tests must see it too
    b,css=conv(t)
    open(f'loc/{k}.html','w').write(f'<!DOCTYPE html><html lang=en><meta charset=utf-8><meta name=viewport content="width=device-width,initial-scale=1"><style>{CORE}{css}</style><body class="page page-id-{ID[k]}{PARENT.get(k,"")}">{FIX(b)}')
print(len(os.listdir('loc')))
