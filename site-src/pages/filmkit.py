# The building film as the top of a page: styles, the stops with words, the player. Used by services.py (What I do).
# It opened the home page on December 28, 2026 and the portfolio for an hour on December 31. Kyle then asked for it on What I do.
R='/home/claude/redesign/';U='/wp-content/uploads/2026/12/g3c-film-';PACK='https://kylemcdougle.github.io/ai-maturity-tool/media/g3c-film-'
js=open(R+'film.min.js').read();assert '<' not in js and '&' not in js and ']]>' not in js
G1='linear-gradient(90deg,rgba(6,7,24,.90) 0,rgba(6,7,24,.86) 18%,rgba(6,7,24,.78) 30%,rgba(6,7,24,.60) 41%,rgba(6,7,24,.34) 51%,rgba(6,7,24,.13) 60%,rgba(6,7,24,.03) 68%,rgba(6,7,24,0) 74%)';G2='linear-gradient(0deg,rgba(6,7,24,.95) 0,rgba(6,7,24,.86) 36%,rgba(6,7,24,.42) 54%,rgba(6,7,24,0) 70%)'
# h1: size on a computer; h1p: size on a phone
def css(h1='clamp(42px,min(4.4vw,9vh),74px)',h1p='clamp(34px,10vw,56px)',after='#page>.wp-block-group'):
    return f'''#page{{position:relative}}{after}{{position:relative;z-index:2}}
#tour{{position:relative;z-index:0;isolation:isolate;background:#090b26;color:#fff}}
#tour *{{box-sizing:border-box}}#tourbg{{position:sticky;top:71px;width:100%;height:calc(100vh - 71px);height:calc(100lvh - 71px);margin-bottom:calc(71px - 100vh);margin-bottom:calc(71px - 100lvh);z-index:0;pointer-events:none;overflow:hidden}}
#tourcv{{position:absolute;inset:0;width:100%;height:100%;display:block;background:url({U}hero.webp) 62% 45%/cover}}#tourbg::after{{content:"";position:absolute;inset:0;background:{G1}}}
#tour .stop{{position:relative;z-index:1;padding:0 24px}}
#tour .slip{{position:sticky;top:71px;min-height:calc(100vh - 71px);min-height:calc(100svh - 71px);display:flex;flex-direction:column;justify-content:center;align-items:flex-start;width:min(46vw,650px);margin-left:max(0px,calc(50vw - 640px));padding:20px 0 28px}}
#page #tour h1,#page #tour h2{{color:#fff}}#page #tour h1{{font-size:{h1};line-height:1.04;margin:0 0 22px}}#page #tour h2{{font-size:clamp(36px,4.5vw,68px);line-height:1.03;margin:0 0 18px}}
#tour p{{font-size:clamp(19px,1.55vw,23px);line-height:1.5;margin:0 0 22px;max-width:38ch;font-weight:500;color:#fff}}#tour p.hint{{font-size:17px;font-weight:700;margin:22px 0 0;color:#ffe14d}}
#tour .go{{display:flex;flex-wrap:wrap;gap:12px;margin:0}}#tour .b{{font:800 18px/1.2 var(--ps);background:#ffe14d;color:#1d2170;border:3px solid #ffe14d;border-radius:6px;padding:15px 22px;text-decoration:none;min-height:56px}}#tour .b.o{{background:rgba(9,11,38,.45);color:#fff;border-color:#fff}}#tour .b:hover{{background:#d9342a;border-color:#d9342a;color:#fff}}#tour .b:active{{transform:translateY(3px)}}#page #tour :focus-visible{{outline-color:#ffe14d}}
#tour.flat #tourbg,#tour.flat .hint{{display:none}}#tour.flat .stop{{min-height:0!important;background:{G1},var(--p) 62% 45%/cover}}#tour.flat .slip{{position:relative;top:0;min-height:max(70vh,460px)}}
@media(max-width:1200px){{#tourbg::after{{background:linear-gradient(90deg,rgba(6,7,24,.90) 0,rgba(6,7,24,.82) 44%,rgba(6,7,24,.58) 56%,rgba(6,7,24,0) 80%)}}}}
@media(max-width:899px){{#tourbg::after{{background:{G2}}}#tour .stop{{display:flex;flex-direction:column;justify-content:flex-end;padding:0 20px}}#tour .slip{{position:sticky;top:auto;bottom:0;min-height:0;width:100%;max-width:560px;margin:0 auto;padding:22px 0 30px}}
#page #tour h1{{font-size:{h1p};margin-bottom:12px}}#page #tour h2{{font-size:clamp(30px,8.6vw,48px);margin-bottom:10px}}#tour p{{font-size:18px;line-height:1.42;margin-bottom:16px}}#tour p.hint{{margin:12px 0 0;font-size:16px}}#tour .b{{min-height:52px;padding:13px 18px;font-size:17px}}
#tour.flat .stop{{background:{G2},var(--q) 50% 30%/cover}}#tour.flat .slip{{min-height:max(76vh,480px);justify-content:flex-end;bottom:auto}}}}
@media(max-width:1000px) and (max-height:560px){{#tourbg::after{{background:linear-gradient(0deg,rgba(6,7,24,.92) 0,rgba(6,7,24,.72) 60%,rgba(6,7,24,.62) 100%)}}}}
@media(max-aspect-ratio:86/100){{#tourcv{{background:url({U}hero-tall.webp) 50% 30%/cover}}}}
@media print{{#tour{{background:#fff}}#tourbg,#tour .go,#tour .hint{{display:none}}#tour .stop{{min-height:0!important;background:none!important}}#tour .slip{{position:static;min-height:0;width:auto;margin:0;padding:6px 0;opacity:1!important}}#page #tour :is(h1,h2,p){{color:#1d2170}}#page #tour h1{{font-size:34px}}#page #tour h2{{font-size:20px;margin:0 0 4px}}#tour p{{font-size:16px;margin:0;max-width:none}}#page>.wp-block-group:last-child{{display:none}}}}'''
a=lambda t,u,o='':f'<a class="b{o}" href="{u}">{t}</a>'
# still: the picture people see when the film cannot play. h: how much scrolling the stop takes, in screen heights
def stop(still,h,title,body,tag='h2',i=''):
    return f'<section class="stop"{i} style="--p:url({U}{still}.webp);--q:url({U}{still}-tall.webp);min-height:{h}vh"><div class="slip"><{tag}>{title}</{tag}>{body}</div></section>'
# name: written on the permit in the last picture. t: where each stop starts in the film (0 to 1), and the end
def tour(name,t,stops):
    assert len(t)==len(stops)+1 and t[0]==0 and t[-1]==1
    return f'<div id="tour" data-name="{name}" data-t="{",".join(str(x) for x in t)}" data-wide="{PACK}wide.bin" data-tall="{PACK}tall.bin" data-stamp="{U}stamp.png"><div id="tourbg" aria-hidden="true"><canvas id="tourcv"></canvas></div>'+''.join(stops)+'</div>\n<noscript><style>#tour .stop{min-height:70vh!important;background:linear-gradient(rgba(9,11,38,.7),rgba(9,11,38,.7)),var(--p) center/cover}#tourbg,#tour .hint{display:none!important}</style></noscript>\n<script>'+js+'</script>'
