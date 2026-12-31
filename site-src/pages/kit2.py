from kit import *
import subprocess,json,re
CSS2='''#tk .st8{display:flex;flex-wrap:wrap;gap:10px 16px;align-items:center;justify-content:space-between;background:#ffa9c9;border-radius:6px;padding:12px 14px 12px 18px;font:700 17px/1.35 var(--ps);margin:0 0 26px}#tk .st8.k{background:#c4e6d5}#tk .st8 button{margin:0;min-height:46px;padding:10px 16px;font-size:16px}
#tk .er{display:block;color:#b92a1f;font:700 15px/1.35 var(--ps);margin:6px 0 0}#tk [aria-invalid=true]{background:#fff!important;border-color:#d9342a!important}
#tk input[type=date]{display:block;width:100%;margin-top:6px;font:500 17px/1.35 var(--ps);color:#1d2170;background:#ffe14d;border:3px solid #1d2170;border-radius:6px;padding:9px 12px;min-height:50px;-webkit-appearance:none;appearance:none}
#tk .gt{background:#ffa9c9;border-radius:6px;padding:18px 20px 10px;margin:4px 0 18px;font-size:17px;line-height:1.45}#tk .gt b{font:800 19px/1.3 var(--ps)}#tk .gt p{margin:6px 0 10px}#tk .gt:focus{outline:4px solid #1d2170;outline-offset:2px}
#tk .vh{position:absolute;width:1px;height:1px;overflow:hidden;clip-path:inset(50%)}#tk .big{font:400 clamp(24px,2.7vw,37px)/1.1 var(--dela);margin:0 0 14px}#tk .hint{font-size:16px;line-height:1.45;margin:-4px 0 14px;font-weight:500}#tk .pg{font:700 16px/1.4 var(--ps);margin:0 0 14px}
#tk .pin{display:none}@media(max-width:899px){#tk .pin:not([hidden]){display:flex;position:fixed;z-index:60;left:10px;right:10px;bottom:calc(10px + env(safe-area-inset-bottom));align-items:center;justify-content:space-between;gap:12px;background:#1d2170;color:#fff;border-radius:8px;padding:9px 9px 9px 16px;font:700 16px/1.3 var(--ps);box-shadow:0 0 0 3px #fff}#tk .pin button{margin:0;flex:none;background:#ffe14d;color:#1d2170;border-color:#ffe14d;padding:11px 14px;min-height:48px;font-size:16px}#tk .pin span{display:-webkit-box;-webkit-line-clamp:2;-webkit-box-orient:vertical;overflow:hidden}}
#tk [hidden]{display:none!important}'''
ST='<div id="tkSt" class="st8"></div>'
O=lambda k:f' data-o="{k}"'
OK=' data-ok'
dt=lambda i,l,v='',x='':f'<label>{l}<input type="date" id="{i}" value="{v}"{x}></label>'
def smp(t,b):return f'<fieldset data-smp><legend>{t}</legend>{b}</fieldset>'
def btn(i,t,o=True):return f'<button type="button" id="{i}"{" class=" + chr(34) + "o" + chr(34) if o else ""}>{t}</button>'
def plain(js,name,mini=False):
    a=f'/home/claude/build/{name}.full.js';b=f'/home/claude/build/{name}.out.js';open(a,'w').write(js)
    if mini:
        m=f'/home/claude/build/{name}.min.js';q=subprocess.run(['node','/home/claude/build/mini.mjs',a,m],capture_output=True,text=True);assert q.returncode==0,q.stderr[-900:];a=m
    r_=subprocess.run(['node','/home/claude/build/plain.mjs',a,b],capture_output=True,text=True);assert r_.returncode==0,r_.stderr[-900:]
    return open(b).read()
def app(slug,inner,js,css='',data={},mini=False):
    base=open('/home/claude/build/base.js').read()
    full='var PAGE='+json.dumps(slug)+';'+base+''.join(f'var {k}={json.dumps(v)};' for k,v in data.items())+js
    return '<!-- wp:html -->\n<style>'+CSS+CSS2+css+'</style>\n<div id="tk">'+inner+'</div>\n<script>(function(){'+plain(full,slug,mini)+'})();</script>\n<!-- /wp:html -->'

def purge(css,used):
    """Drops style rules whose class or id is nowhere on the page or in its code."""
    out='';i=0
    while i<len(css):
        j=css.find('{',i)
        if j<0:break
        n=1;k=j+1
        while n:n+=(css[k]=='{')-(css[k]=='}');k+=1
        sel,body=css[i:j].strip(),css[j+1:k-1];i=k
        if sel.startswith('@media'):
            b=purge(body,used);out+=sel+'{'+b+'}' if b else '';continue
        if sel.startswith('@'):out+=sel+'{'+body+'}';continue
        keep=[x for x in re.split(r',(?![^(]*\))',sel) if all(re.search(r'(?<![\w-])'+re.escape(w)+r'(?![\w-])',used) for w in re.findall(r'[.#]([a-zA-Z][\w-]*)',re.sub(r':(?:is|not|where)\([^)]*\)','',x)))]
        if keep:out+=','.join(keep)+'{'+body+'}'
    return out
def slim(B):
    """Saves 4 to 5 KB on a page that is close to the 65,000 byte limit. Runs of plain headings, paragraphs and lists become one HTML block, their shared size moves to the tool's own style, and style rules the page never uses are dropped. The page looks the same."""
    P=r'<!-- wp:(?:paragraph|heading|list)(?: [^\n]*?)? -->\n(?:<p[ >]|<h[23][ >]|<[uo]l[ >])(?:(?!<!-- /?wp:(?!list-item)).)*?<!-- /wp:(?:paragraph|heading|list) -->'
    H=' style="font-size:clamp(26px, 3.6vw, 38px);line-height:1.2"';i=B.index('</script>');T=B[i:]
    def one(m):
        t=re.sub(r'<!-- /?wp:[^\n]*?-->\n?','',m.group(0));t=re.sub(r'\n\s*\n+','\n',t).replace(' style="font-size:18px;line-height:1.6"','').replace(H,'').strip()
        return '<!-- wp:html -->\n'+t+'\n<!-- /wp:html -->'
    T=re.sub(P+r'(?:\s*'+P+')*',one,T,flags=re.S);B=B[:i]+T
    a=B.index('<style>')+7;b=B.index('</style>',a);css='#tk~.wp-block-group :is(p,ul,ol){font-size:18px;line-height:1.6}#tk~.wp-block-group h2{font-size:clamp(26px,3.6vw,38px);line-height:1.2}'+purge(B[a:b],'tk '+B[b:])
    # the date box repeats the look of the text box, so let them share it
    d='display:block;width:100%;margin-top:6px;font:500 17px/1.35 var(--ps);color:#1d2170;background:#ffe14d;border:3px solid #1d2170;border-radius:6px;'
    if '#tk input[type=date]{'+d in css and '#tk input[type=text],' in css:css=css.replace('#tk input[type=date]{'+d+'padding:9px 12px;min-height:50px;','#tk input[type=date]{padding:9px 12px;').replace('#tk input[type=text],','#tk input[type=text],#tk input[type=date],',1)
    return B[:a]+css+B[b:]
