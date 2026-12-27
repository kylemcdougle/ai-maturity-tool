from gb import *
from content9 import SCENE
import hashlib
sc=lambda n:SCENE.replace('{{SCENE}}',n)
A=lambda t,u:'<a href="'+u.replace('&','&amp;')+f'">{t}</a>'
CSS='''#tk{background:#fff;color:#1d2170;padding:72px 24px 84px}#tk *{box-sizing:border-box}#tk .w{max-width:1232px;margin:0 auto;display:grid;grid-template-columns:minmax(0,1fr) minmax(0,1fr);gap:48px 56px;align-items:start}
#tk h2{font-size:clamp(28px,3.2vw,42px);line-height:1.08;margin:0 0 10px}#tk .n{font-size:17px;line-height:1.5;margin:0 0 24px}
#tk fieldset{border:0;border-top:3px solid #1d2170;margin:0;padding:18px 0 24px;min-width:0}#tk legend{float:left;width:100%;font:800 21px/1.25 var(--ps);padding:0;margin:0 0 12px}#tk legend+*{clear:both}
#tk label{display:block;font:700 16px/1.35 var(--ps);margin:0 0 14px}#tk label.k{display:flex;gap:12px;align-items:flex-start;font-weight:500;font-size:17px;margin:0;padding:8px 0;cursor:pointer}#tk input[type=checkbox],#tk input[type=radio]{width:24px;height:24px;flex:none;margin:0;accent-color:#1d2170}
#tk input[type=text],#tk select,#tk textarea{display:block;width:100%;margin-top:6px;font:500 17px/1.35 var(--ps);color:#1d2170;background:#ffe14d;border:3px solid #1d2170;border-radius:6px;padding:10px 12px;min-height:50px}#tk textarea{resize:vertical}
#tk .g{display:grid;grid-template-columns:repeat(auto-fit,minmax(200px,1fr));gap:0 18px;align-items:end}#tk .ou{position:sticky;top:88px}
#tk pre{font:500 16px/1.5 var(--ps);white-space:pre-wrap;overflow-wrap:anywhere;background:#fff8d1;color:#1d2170;border:3px solid #1d2170;border-radius:6px;padding:20px;margin:0 0 16px;max-height:58vh;overflow:auto}
#tk button{font:800 17px/1.2 var(--ps);background:#1d2170;color:#fff;border:3px solid #1d2170;border-radius:6px;padding:14px 20px;min-height:54px;cursor:pointer;margin:0 10px 10px 0}#tk button.o{background:#fff;color:#1d2170}#tk button:hover{background:#e23b2e;border-color:#e23b2e;color:#fff}#tk .m{font-size:16px;min-height:24px;margin:0 0 8px;font-weight:700}
#tk .t{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:12px;margin:0 0 20px}#tk .t div{background:#c4e6d5;border-radius:6px;padding:12px;font-size:15px;line-height:1.3}#tk .t strong{display:block;font:400 clamp(19px,2vw,27px)/1.1 var(--dela);margin-bottom:5px}
@media(max-width:899px){#tk{padding:56px 20px 64px}#tk .w{grid-template-columns:minmax(0,1fr)}#tk .ou{position:static}#tk pre{max-height:none}}'''
JS=r'''var $=function(i){return document.getElementById(i)},r=$('tk'),NL=String.fromCharCode(10),BS=String.fromCharCode(92);
var num=function(i){var e=typeof i==='string'?$(i):i;var v=parseFloat(String(e.value).replace(/[^0-9.]/g,''));return v>0?v:0};
var all=function(q){return Array.prototype.slice.call(r.querySelectorAll(q))};
var txt=function(i,d){return $(i).value.trim()||d};
var fix=function(n,d){return Number(n.toFixed(d)).toLocaleString('en-US')};
var say=function(t){$('tkM').textContent=t};
var el=function(t,c,x){var e=document.createElement(t);if(c)e.className=c;if(x)e.textContent=x;return e};
var copy=function(t,node){var hand=function(){var g=document.createRange();g.selectNodeContents(node);var s=getSelection();s.removeAllRanges();s.addRange(g);say('It is selected. Press copy on your device.')};if(navigator.clipboard)navigator.clipboard.writeText(t).then(function(){say('Copied. Paste it anywhere.')},hand);else hand()};
var word=function(t,name){var b=t.split(NL).map(function(l){var s=l.split('').map(function(c){var n=c.charCodeAt(0);if(c===BS||c==='{'||c==='}')return BS+c;return n>127?BS+'u'+(n>32767?n-65536:n)+'?':c}).join('');return (l.length>2?/^[A-Z0-9 ,'?:]+$/.test(l):false)?BS+'b '+s+BS+'b0'+BS+'par':s+BS+'par'}).join(NL);
var f='{'+BS+'rtf1'+BS+'ansi'+BS+'deff0{'+BS+'fonttbl{'+BS+'f0 Calibri;}}'+BS+'f0'+BS+'fs24 '+b+'}',u=URL.createObjectURL(new Blob([f],{type:'application/rtf'})),a=el('a');a.href=u;a.download=name+'.rtf';document.body.appendChild(a);a.click();a.remove();setTimeout(function(){URL.revokeObjectURL(u)},4000);say('Saved as '+name+'.rtf. It opens in Word and Google Docs.')};
var level=function(t){var s=t.split(/[.!?:]+|\n+/).filter(function(x){return /[a-z]{2}/i.test(x)}).length||1,w=t.match(/[a-z']+/gi)||[],y=0;w.forEach(function(q){var c=q.toLowerCase().replace(/e$/,'').match(/[aeiouy]+/g);y+=c?c.length:1});return w.length?Math.max(1,Math.round(.39*w.length/s+11.8*y/w.length-15.59)):0};
var paper=function(node,css,title){var f=el('iframe');f.style.cssText='position:fixed;right:0;bottom:0;width:0;height:0;border:0';f.title='Print copy';document.body.appendChild(f);var d=f.contentDocument;d.title=title;var s=d.createElement('style');s.textContent=css;d.head.appendChild(s);d.body.appendChild(d.importNode(node,true));setTimeout(function(){f.contentWindow.focus();f.contentWindow.print();setTimeout(function(){f.remove()},60000)},250)};'''
def ck(name,items,on=()):return ''.join(f'<label class="k"><input type="checkbox" name="{name}" value="{html.escape(v)}"{" checked" if i in on else ""}><span>{v}</span></label>' for i,v in enumerate(items))
tx=lambda i,l,v='',x='':f'<label>{l}<input type="text" id="{i}" value="{html.escape(v)}"{x} autocomplete="off"></label>'
sel=lambda i,l,o:f'<label>{l}<select id="{i}">'+''.join(f'<option value="{html.escape(v)}">{t}</option>' for v,t in o)+'</select></label>'
fs=lambda t,b:f'<fieldset><legend>{t}</legend>{b}</fieldset>'
N=' inputmode="decimal"'
def tool(inner,js,css=''):
    s=JS+'\n'+js
    for bad in('&','<'):assert bad not in s,(bad,s[max(0,s.index(bad)-60):s.index(bad)+30])
    return '<!-- wp:html -->\n<style>'+CSS+css+'</style>\n<div id="tk">'+inner+'</div>\n<script>(function(){'+s+'})();</script>\n<!-- /wp:html -->'
def foot(srcs,note='This is general information, not legal advice.',date='December 26, 2026'):
    return grp(h('Sources',size='26px')+'\n\n'+ls(srcs,size='16px')+'\n\n'+p(f'G3C wrote this page with help from AI and checked the facts against the sources above on {date}. {note} See something wrong? <a href="/contact/">Tell us</a> and we will fix it.','16px'),bg='secondary',top='56px',bot='56px')
def save(k,t):
    b=t.encode();assert len(b)<65000,(k,len(b));open(f'/home/claude/pages/p_{k}.html','w').write(t);print(k,len(b),hashlib.sha256(b).hexdigest())
