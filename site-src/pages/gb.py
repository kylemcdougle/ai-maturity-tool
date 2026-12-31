import json,html,re
SITE='https://g3c.io';UP=SITE+'/wp-content/uploads/2026/12/'
e=lambda t:t  # text is written with its own inline HTML
def grp(inner,bg='accent-2',fg='contrast',size='820px',top='72px',bot='72px',gap='24px'):
    a={"style":{"spacing":{"padding":{"top":top,"right":"24px","bottom":bot,"left":"24px"},"blockGap":gap}},"backgroundColor":bg,"textColor":fg,"layout":{"type":"constrained","contentSize":size}}
    return f'<!-- wp:group {json.dumps(a,separators=(",",":"))} -->\n<div class="wp-block-group has-{fg}-color has-{bg}-background-color has-text-color has-background" style="padding-top:{top};padding-right:24px;padding-bottom:{bot};padding-left:24px">{inner}</div>\n<!-- /wp:group -->'
def h(t,l=2,size='clamp(26px, 3.6vw, 38px)',lh='1.2',c=None,anchor=None):
    a={};
    if l!=2:a["level"]=l
    a["style"]={"typography":{"fontSize":size,"lineHeight":lh}}
    if c:a["textColor"]=c
    if anchor:a["anchor"]=anchor
    cl='wp-block-heading'+(f' has-{c}-color has-text-color' if c else '')
    return f'<!-- wp:heading {json.dumps(a,separators=(",",":"))} -->\n<h{l} class="{cl}"{f" id={chr(34)}{anchor}{chr(34)}" if anchor else ""} style="font-size:{size};line-height:{lh}">{t}</h{l}>\n<!-- /wp:heading -->'
def p(t,size='18px'):
    return f'<!-- wp:paragraph {{"style":{{"typography":{{"fontSize":"{size}","lineHeight":"1.6"}}}}}} -->\n<p style="font-size:{size};line-height:1.6">{t}</p>\n<!-- /wp:paragraph -->'
def ls(items,ordered=False,size='18px'):
    a={"style":{"typography":{"fontSize":size,"lineHeight":"1.6"}}}
    if ordered:a={"ordered":True,**a}
    tg='ol' if ordered else 'ul'
    li=''.join(f'<!-- wp:list-item -->\n<li>{i}</li>\n<!-- /wp:list-item -->' for i in items)
    return f'<!-- wp:list {json.dumps(a,separators=(",",":"))} -->\n<{tg} style="font-size:{size};line-height:1.6" class="wp-block-list">{li}</{tg}>\n<!-- /wp:list -->'
def table(head,rows,size='16px'):
    th='<thead><tr>'+''.join(f'<th>{x}</th>' for x in head)+'</tr></thead>'
    tb='<tbody>'+''.join('<tr>'+''.join(f'<td>{x}</td>' for x in r)+'</tr>' for r in rows)+'</tbody>'
    return f'<!-- wp:table {{"hasFixedLayout":false,"style":{{"typography":{{"fontSize":"{size}","lineHeight":"1.5"}}}}}} -->\n<figure class="wp-block-table" style="font-size:{size};line-height:1.5"><table>{th}{tb}</table></figure>\n<!-- /wp:table -->'
def btns(bs):
    o=''
    for i,(t,u,*k) in enumerate(bs):
        bg,fg=(k[0] if k else ('contrast','secondary'))
        a={"backgroundColor":bg,"textColor":fg,"style":{"border":{"radius":"300px"},"spacing":{"padding":{"top":"16px","right":"32px","bottom":"16px","left":"32px"}},"typography":{"fontSize":"17px"}}}
        o+=f'<!-- wp:button {json.dumps(a,separators=(",",":"))} -->\n<div class="wp-block-button"><a class="wp-block-button__link has-{fg}-color has-{bg}-background-color has-text-color has-background has-custom-font-size wp-element-button" href="{u}" style="border-radius:300px;padding-top:16px;padding-right:32px;padding-bottom:16px;padding-left:32px;font-size:17px">{t}</a></div>\n<!-- /wp:button -->'
    return f'<!-- wp:buttons {{"style":{{"spacing":{{"blockGap":"14px"}}}},"layout":{{"type":"flex"}}}} -->\n<div class="wp-block-buttons">{o}</div>\n<!-- /wp:buttons -->'
def img(id_,src,alt,link=None,ratio='40/21',r='24px'):
    a={"id":id_,"aspectRatio":ratio,"scale":"cover","sizeSlug":"full","linkDestination":"custom" if link else "none","style":{"border":{"radius":r}}}
    im=f'<img src="{src}" alt="{html.escape(alt)}" class="wp-image-{id_}" style="border-radius:{r};aspect-ratio:{ratio};object-fit:cover"/>'
    if link:im=f'<a href="{link}">{im}</a>'
    return f'<!-- wp:image {json.dumps(a,separators=(",",":"))} -->\n<figure class="wp-block-image size-full has-custom-border">{im}</figure>\n<!-- /wp:image -->'
def cols(cs):
    inner=''.join(f'<!-- wp:column -->\n<div class="wp-block-column">{c}</div>\n<!-- /wp:column -->' for c in cs)
    return '<!-- wp:columns {"style":{"spacing":{"blockGap":{"top":"40px","left":"40px"}}}} -->\n<div class="wp-block-columns">'+inner+'</div>\n<!-- /wp:columns -->'
def det(q,a):
    return h(q,3,'21px','1.3')+'\n\n'+p(a)
SUBF='<!-- wp:jetpack/subscriptions {"subscribePlaceholder":"Your work email","showSubscribersTotal":false,"buttonOnNewLine":true,"submitButtonText":"Sign me up","buttonBackgroundColor":"contrast","textColor":"secondary","borderRadius":30,"padding":16} /-->'
def subband(line='Get the next free tool, guide or game first.'):
    return grp(h(line,size='clamp(28px, 4.2vw, 46px)',lh='1.15',anchor='mail')+'\n\n'+p('One short email when there is something new. It is free, and you can leave any time.')+'\n\n'+SUBF,bg='base',top='64px',bot='80px')
def page(h1,lead,body,image=None,after='',hero='primary',sub=True,herobtn=''):
    head='<!-- wp:template-part {"slug":"header-53de97adeb14","area":"header","tagName":"div","className":"www-g3c-io-template-part","theme":"www-g3c-io"} /-->'
    foot='<!-- wp:template-part {"slug":"footer","area":"footer","tagName":"div","className":"www-g3c-io-template-part","theme":"www-g3c-io"} /-->'
    hi=h(h1,1,'clamp(34px, 5.2vw, 60px)','1.12','secondary')+'\n\n'+p(lead,'clamp(18px, 2.1vw, 22px)')+('\n\n'+herobtn if herobtn else '')+('\n\n'+image if image else '')
    m=grp(hi,bg=hero,fg='secondary',size='1100px',top='150px',bot='64px',gap='28px')+'\n\n'+body+(('\n\n'+after) if after else '')+(('\n\n'+subband()) if sub else '')
    return f'<!-- wp:group {{"anchor":"siteWrapper","className":"site-wrapper","style":{{"spacing":{{"blockGap":"0"}}}},"fontFamily":"body","layout":{{"type":"default"}}}} -->\n<div id="siteWrapper" class="wp-block-group site-wrapper has-body-font-family">{head}\n\n<!-- wp:group {{"tagName":"main","anchor":"page","style":{{"spacing":{{"blockGap":"0"}}}},"layout":{{"type":"default"}}}} -->\n<main id="page" class="wp-block-group">{m}</main>\n<!-- /wp:group -->\n\n{foot}</div>\n<!-- /wp:group -->'
def app(idn,title,full,height='min(860px,calc(100svh - 24px))',minh='560px',maxw='1200px',bg='#f3c13f'):
    enc=lambda t:t.replace('</script','<\\/script').replace('<script','<\\script').replace('<!DOCTYPE','<\\!DOCTYPE')
    lines='\n'.join(l.lstrip() for l in full.split('\n') if l.strip());assert '<!--' not in lines
    return f'''<!-- wp:html -->
<iframe id="{idn}" title="{title}" allow="clipboard-write; autoplay; fullscreen" style="display:block;width:100%;max-width:{maxw};margin:0 auto;height:{height};min-height:{minh};border:0;background:{bg}"></iframe>
<script type="text/plain" id="{idn}-src">{enc(lines)}</script>
<script>
(function(){{
// Shows the stored page in the frame above.
var t=document.getElementById('{idn}-src').textContent.split('<\\\\/script').join('</'+'script').split('<\\\\script').join('<'+'script').split('<\\\\!DOCTYPE').join('<!DOCTYPE');
document.getElementById('{idn}').srcdoc=t;
}})();
</script>
<!-- /wp:html -->'''
