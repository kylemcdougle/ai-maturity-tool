# Pictures for the dark history series. python3 art.py
import base64,sys,math,random
from playwright.sync_api import sync_playwright as S
sys.path.insert(0,'/home/claude/pages')
F=lambda p:base64.b64encode(open(p,'rb').read()).decode()
N='/home/claude/redesign/node_modules/'
FONT=f"@font-face{{font-family:D;src:url(data:font/woff2;base64,{F(N+'@fontsource/dela-gothic-one/files/dela-gothic-one-latin-400-normal.woff2')})}}@font-face{{font-family:P;font-weight:100 900;src:url(data:font/woff2;base64,{F(N+'@fontsource-variable/public-sans/files/public-sans-latin-wght-normal.woff2')})}}"
INK,CAN,CR,RED,MINT,SKY,GOLD,BG='#1d2170','#ffe14d','#fff8d1','#d9342a','#c4e6d5','#bcd4ff','#ffb84d','#090b26'
def stamp(t,x,y,r=-8,s=30,c=RED,bg=CR):
    w=len(t)*s*.86+46;h=s*1.75
    return f'<g transform="translate({x} {y}) rotate({r})"><rect x="{-w/2}" y="{-h/2}" width="{w}" height="{h}" rx="8" fill="{bg}"/><rect x="{-w/2+7}" y="{-h/2+7}" width="{w-14}" height="{h-14}" rx="4" fill="none" stroke="{c}" stroke-width="3.5"/><text y="{s*.36}" text-anchor="middle" font-family="D" font-size="{s}" fill="{c}">{t}</text></g>'
# every drawing sits in a box 520 wide and 450 high around 0,0
def molasses():
    o='<ellipse cx="0" cy="196" rx="250" ry="30" fill="#5b2a0c"/><rect x="-190" y="150" width="380" height="44" fill="#8f93b8"/><rect x="-190" y="150" width="380" height="8" fill="#b9bcd8"/>'
    o+=f'<path d="M-165 -150V150H165V-150Z" fill="{SKY}"/><path d="M60 -150V150H165V-150Z" fill="#9db8ea"/><ellipse cx="0" cy="-150" rx="165" ry="34" fill="#dfe9ff"/><ellipse cx="0" cy="-150" rx="165" ry="34" fill="none" stroke="{INK}" stroke-width="5"/>'
    for y in(-75,0,75):o+=f'<path d="M-165 {y}Q0 {y+34} 165 {y}" fill="none" stroke="{INK}" stroke-width="4"/>'
    for y in(-112,-37,38,113):
        for x in range(-150,151,30):o+=f'<circle cx="{x}" cy="{y+17*(1-(x/165)**2):.1f}" r="3.4" fill="{INK}"/>'
    o+=f'<path d="M-165 -150V150H165V-150" fill="none" stroke="{INK}" stroke-width="5"/>'
    for x,y,l in((-96,-58,150),(-60,20,110),(92,-52,210),(120,30,140),(28,98,70)):o+=f'<path d="M{x-7} {y}v{l}a9 9 0 0 0 18 0v{-l}q-9 -10 -18 0Z" fill="#6d3410"/>'
    return o+'<path d="M-230 190Q-150 168 -60 184T110 180T236 194Q150 226 0 224T-230 190Z" fill="#6d3410"/><path d="M-150 190q50 -9 110 0" stroke="#a65a22" stroke-width="6" fill="none" stroke-linecap="round"/>'+stamp('NOT A BUILDING',0,-6,-9,32)
def goat():
    o=f'<path d="M-150 215Q-140 95 0 95T150 215Z" fill="{CR}"/><path d="M-34 100L0 176L34 100Z" fill="{SKY}"/><path d="M-60 104Q-86 150 -56 190M60 104Q86 150 56 176" stroke="{INK}" stroke-width="9" fill="none" stroke-linecap="round"/><circle cx="56" cy="188" r="16" fill="{GOLD}" stroke="{INK}" stroke-width="6"/>'
    for m in(1,-1):o+=f'<g transform="scale({m} 1)"><path d="M34 -118Q52 -214 142 -206Q104 -176 84 -104Z" fill="{GOLD}" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/><path d="M60 -150l26 12M74 -174l24 10" stroke="{INK}" stroke-width="5"/><path d="M74 -62Q150 -96 178 -50Q136 -16 78 -30Z" fill="#e9dfb4" stroke="{INK}" stroke-width="6" stroke-linejoin="round"/></g>'
    o+=f'<path d="M-86 -96Q0 -150 86 -96Q84 20 46 74Q0 104 -46 74Q-84 20 -86 -96Z" fill="{CR}" stroke="{INK}" stroke-width="6"/><path d="M-40 40Q0 20 40 40Q36 78 0 82Q-36 78 -40 40Z" fill="#f3d9cf"/><path d="M-14 48l-7 9M14 48l7 9M0 58v12M-18 74Q0 84 18 74" stroke="{INK}" stroke-width="5" fill="none" stroke-linecap="round"/><path d="M-20 84Q-14 140 0 156Q14 140 20 84Z" fill="#e9dfb4" stroke="{INK}" stroke-width="5"/>'
    for m in(-1,1):o+=f'<ellipse cx="{m*42}" cy="-34" rx="17" ry="13" fill="{CAN}" stroke="{INK}" stroke-width="5"/><rect x="{m*42-9}" y="-38" width="18" height="8" rx="3" fill="{INK}"/>'
    o+=f'<path d="M-90 -92Q0 -140 90 -92" stroke="{INK}" stroke-width="9" fill="none"/><circle cx="0" cy="-118" r="27" fill="{SKY}" stroke="{INK}" stroke-width="6"/><circle cx="0" cy="-118" r="8" fill="{INK}"/>'
    return o+f'<g transform="translate(-176 110)"><rect x="-8" y="30" width="16" height="78" fill="#8f93b8"/><rect x="-46" y="102" width="92" height="16" rx="8" fill="#8f93b8"/><rect x="-36" y="-56" width="72" height="92" rx="34" fill="{GOLD}" stroke="{INK}" stroke-width="6"/><path d="M-36 -20h72M-36 -4h72M-36 12h72" stroke="{INK}" stroke-width="5"/></g>'+stamp('REVOKED',148,150,9,34)
SH='M-10 -8L-4 -11Q0 -7 4 -11L10 -8L14 0L9 3L8 0V11H-8V0L-9 3L-14 0Z'
def laundry():
    o=''
    for r in range(14):
        for c in range(20):o+=f'<path transform="translate({-247+c*26} {-196+r*27.5+(12 if r>9 else 0)}) scale(.86)" d="{SH}" fill="{RED if r<10 else MINT}"/>'
    return o+f'<text x="-260" y="-222" font-family="P" font-weight="800" font-size="25" fill="{CR}">About 200 told no</text><text x="-260" y="226" font-family="P" font-weight="800" font-size="25" fill="{MINT}">About 80 left alone</text>'
def grove():
    o=f'<rect x="-190" y="-215" width="380" height="430" rx="6" fill="#3a2a52"/><rect x="-160" y="-140" width="320" height="355" fill="#0f1238"/>'
    for m in(-1,1):
        x=-156 if m<0 else 4
        o+=f'<rect x="{x}" y="-136" width="152" height="351" fill="{GOLD}"/><rect x="{x+22}" y="-110" width="108" height="150" rx="4" fill="#5b2f12"/><rect x="{x+22}" y="66" width="108" height="122" rx="4" fill="#e09a35"/>'
    o+=f'<rect x="-82" y="-203" width="164" height="54" rx="6" fill="{RED}"/><text y="-163" text-anchor="middle" font-family="D" font-size="38" fill="#fff">EXIT</text>'
    for m in(-1,1):o+=f'<rect x="{m*30-7}" y="-10" width="14" height="82" rx="7" fill="{INK}"/>'
    for i in range(9):o+=f'<ellipse cx="{-72+i*18}" cy="{36+9*math.sin(i*.8)+abs(i-4)*-5:.0f}" rx="13" ry="8" fill="none" stroke="#dfe3f5" stroke-width="6" transform="rotate({35 if i%2 else -35} {-72+i*18} {36+9*math.sin(i*.8)+abs(i-4)*-5:.0f})"/>'
    o+=f'<path d="M-20 62V44a20 20 0 0 1 40 0V62" fill="none" stroke="#dfe3f5" stroke-width="10"/><rect x="-34" y="60" width="68" height="56" rx="8" fill="{SKY}" stroke="{INK}" stroke-width="5"/><circle cy="84" r="8" fill="{INK}"/><rect x="-3.5" y="86" width="7" height="18" fill="{INK}"/>'
    return o+stamp('SATISFACTORY',0,158,-7,32,'#1f7a4d')
def wheeling():
    def half(m):
        z='L10 -150L-12 -104L14 -58L-10 -8L12 40L-12 92L8 150'
        g=f'<path d="M{-236} -150{"L8 -150" + z[8:]}L-236 150Z" fill="{CR}"/>'
        return g
    def body():
        t=f'<rect x="-222" y="-136" width="444" height="272" fill="none" stroke="{GOLD}" stroke-width="7"/><rect x="-208" y="-122" width="416" height="244" fill="none" stroke="{INK}" stroke-width="2.5"/><text y="-68" text-anchor="middle" font-family="D" font-size="34" fill="{INK}">License to practice</text>'
        for y,w in((-34,300),(-10,250),(14,320)):t+=f'<rect x="{-w/2}" y="{y}" width="{w}" height="8" rx="4" fill="#c9bf8f"/>'
        return t+f'<rect x="-170" y="84" width="120" height="4" fill="{INK}"/><rect x="50" y="84" width="120" height="4" fill="{INK}"/><path d="M-160 78q14 -26 26 -4t26 -6t24 4M62 78q12 -20 24 0t28 -8t30 6" fill="none" stroke="{INK}" stroke-width="4" stroke-linecap="round"/><circle cy="72" r="34" fill="{RED}"/><circle cy="72" r="24" fill="none" stroke="#fff" stroke-width="3"/>'
    tear='0 -152 -16 -112 14 -66 -14 -14 16 34 -12 88 6 152'
    pts=[tuple(map(int,q)) for q in zip(tear.split()[::2],tear.split()[1::2])]
    P=' '.join(f'{x},{y}' for x,y in pts)
    return f'<defs><clipPath id="a"><polygon points="-240,-152 {P} -240,152"/></clipPath><clipPath id="b"><polygon points="240,-152 {P} 240,152"/></clipPath></defs><g transform="translate(-26 12) rotate(-7)"><g clip-path="url(#a)"><rect x="-236" y="-150" width="472" height="300" fill="{CR}"/>{body()}</g></g><g transform="translate(28 -6) rotate(8)"><g clip-path="url(#b)"><rect x="-236" y="-150" width="472" height="300" fill="{CR}"/>{body()}</g></g>'
def dam():
    o=f'<path d="M-260 -190L-150 -190L-60 215H-260Z" fill="#5a4a3a"/><path d="M260 -190L150 -190L60 215H260Z" fill="#6b5845"/><rect x="-170" y="-150" width="340" height="80" fill="#3f6fd1"/><path d="M-170 -150q28 -12 56 0t56 0t56 0t56 0t56 0t60 0" fill="none" stroke="{SKY}" stroke-width="6"/>'
    w=[(168,-128),(150,-86),(134,-44),(118,-2),(102,40),(86,82),(70,124),(58,166)]
    for i,(a,y) in enumerate(w):o+=f'<path d="M{-a} {y}Q0 {y+26} {a} {y}V{y+44}Q0 {y+70} {-a} {y+44}Z" fill="{["#e6e3d3","#d4d0bd"][i%2]}" stroke="{INK}" stroke-width="3.5"/>'
    o+=f'<path d="M96 -112l-20 40l18 26l-26 44l14 30l-24 42l10 34" fill="none" stroke="{INK}" stroke-width="8" stroke-linejoin="round"/><path d="M76 -72l-30 14M68 -2l-28 6M58 70l26 14" stroke="{INK}" stroke-width="5"/>'
    for x,y,l in((58,72,120),(82,-2,150)):o+=f'<path d="M{x} {y}q22 {l*.4:.0f} 14 {l}" stroke="{SKY}" stroke-width="9" fill="none" stroke-linecap="round"/>'
    return o+f'<path d="M-90 206Q0 190 100 206L120 222H-110Z" fill="#3f6fd1"/>'+stamp('EXEMPT',-26,-14,-9,42)
def gas():
    o=''
    for i,(x,y) in enumerate(((-40,-70),(30,-84),(96,-66),(-100,-54))):o+=f'<path d="M{x} {y}q-26 -28 0 -56t0 -56" fill="none" stroke="{SKY}" stroke-width="7" stroke-linecap="round" stroke-dasharray="3 17"/>'
    o+=f'<rect x="-260" y="6" width="520" height="66" fill="{GOLD}"/><rect x="-260" y="6" width="520" height="15" fill="#ffd48a"/><rect x="-260" y="56" width="520" height="16" fill="#d18a24"/>'
    for x in(-150,40,120):o+=f'<rect x="{x-17}" y="-8" width="34" height="94" rx="5" fill="#8f93b8" stroke="{INK}" stroke-width="5"/>'
    o+=f'<path d="M80 -42l-9 24l14 12l-10 22" fill="none" stroke="{INK}" stroke-width="7" stroke-linejoin="round"/><rect x="-104" y="-52" width="22" height="62" fill="#8f93b8" stroke="{INK}" stroke-width="5"/><g transform="translate(-93 -66)"><ellipse rx="66" ry="20" fill="none" stroke="{RED}" stroke-width="13"/><path d="M-60 0H60M0 -18V18" stroke="{RED}" stroke-width="9"/></g>'
    return o+f'<path d="M150 72V104" stroke="{CR}" stroke-width="4"/>'+stamp('NO SMELL',20,150,-6,38)
def stairs():
    o=''
    for k,x0 in enumerate((-256,-82,92)):
        d=f'M{x0} 190';n=9;w=17.6;hh=36
        for i in range(n):d+=f'V{190-hh*(i+1)}H{x0+w*(i+1):.1f}'
        d+=f'V190Z'
        if k<2:
            o+=f'<path d="{d}" fill="{CAN}" stroke="{INK}" stroke-width="4"/>'
        else:o+=f'<path d="{d}" fill="none" stroke="{CR}" stroke-width="5" stroke-dasharray="14 11"/>'
    o=f'<g>{o}</g><rect x="-262" y="190" width="524" height="14" fill="#8f93b8"/>'
    return o+stamp('EXCEPTION GRANTED',0,24,-8,31)
def hub():
    o='';cs=[CAN,SKY,MINT,'#ffa9c9',GOLD,'#cfc2ff',CR,CAN];tx=['1886','1891','1911','1919','1928','1930','1937','1942']
    for i in range(8):
        y=-205+i*42;x=-232+(i%2)*8;tb=(i%4)*108+14
        o+=f'<path d="M{x} {y+44}V{y+30}H{x+tb}L{x+tb+10} {y}H{x+tb+94}L{x+tb+104} {y+30}H{x+460}V{y+190}H{x}Z" fill="{cs[i]}" stroke="{BG}" stroke-width="5" stroke-linejoin="round"/><text x="{x+tb+52}" y="{y+26}" text-anchor="middle" font-family="D" font-size="23" fill="{INK}">{tx[i]}</text>'
    return o+stamp('PERMITS',0,166,-6,46)
ART=dict(molasses=molasses,goat=goat,laundry=laundry,grove=grove,wheeling=wheeling,dam=dam,gas=gas,stairs=stairs,hub=hub)
def back(w,h,cx,cy,r):return f'<defs><radialGradient id="s" gradientUnits="userSpaceOnUse" cx="{cx}" cy="{cy}" r="{r}"><stop offset="0" stop-color="#3a41a8"/><stop offset=".45" stop-color="#232873"/><stop offset="1" stop-color="{BG}"/></radialGradient></defs><rect width="{w}" height="{h}" fill="url(#s)"/>'
def svg(w,h,k,cx,cy,s,r):return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" style="position:absolute;inset:0">{back(w,h,cx,cy,r)}<g transform="translate({cx} {cy}) scale({s})">{ART[k]()}</g></svg>'
POST=dict(
 molasses=('Boston had building rules. This tank was not a “building.”','1919. It held 2.3 million gallons of molasses. Twenty-one people died.'),
 goat=('He lost his license. So he ran for governor.','Kansas, 1930. The goat gland doctor got nearly 30 percent of the vote.'),
 laundry=('One permit rule. Two very different answers.','San Francisco, 1885. The Supreme Court ruled on it in 1886.'),
 grove=('It passed inspection eight days before the fire.','Boston, 1942. The fire at the Cocoanut Grove killed 492 people.'),
 wheeling=('The license fight that ended in a shooting.','Wheeling, West Virginia, 1891. Two doctors, once like father and son.'),
 dam=('The state did not have to check this dam.','Southern California, 1928. More than 400 people died.'),
 gas=('The gas line that no one could smell.','New London, Texas, 1937. Close to 300 students and teachers died.'),
 stairs=('The third staircase that was never built.','New York, 1911. The Triangle factory fire killed 146 workers.'))
if __name__=='__main__':
    from content24 import S as ST
    H1={s['art']:s['h1'] for s in ST};H1['hub']='The dark history of permits and licenses'
    ks=sys.argv[1:] or list(ART)
    with S() as p:
        b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox'])
        def shot(w,h,html,out,**k):
            g=b.new_page(viewport={'width':w,'height':h});g.set_content(f'<!DOCTYPE html><meta charset=utf-8><style>{FONT}*{{box-sizing:border-box;margin:0}}body{{width:{w}px;height:{h}px;position:relative;overflow:hidden;background:{BG};color:#fff;font-family:P}}</style>{html}');g.evaluate('document.fonts.ready');g.wait_for_timeout(350);g.screenshot(path=out,**k);g.close()
        from PIL import Image
        for k in ks:
            shot(1440,810,svg(1440,810,k,1052,405,1.06,640),f'/home/claude/dark/{k}.png',type='png')
            Image.open(f'/home/claude/dark/{k}.png').convert('RGB').save(f'/home/claude/redesign/o/g3c-dark-{k}.webp',quality=88,method=6)
            t=H1[k];z=58 if len(t)>34 else 66
            shot(1200,630,svg(1200,630,k,890,322,.98,560)+f'<b style="position:absolute;left:60px;top:56px;background:{CAN};color:{INK};font:400 38px/1 D;padding:13px 18px 15px;border-radius:8px">G3C</b><h1 style="position:absolute;left:60px;bottom:58px;width:520px;font:400 {z-8}px/1.1 D;text-wrap:balance">{t}</h1>',f'/home/claude/redesign/o/g3c-share-dark-{k}.jpg',type='jpeg',quality=88)
            if k in POST:
                a,c=POST[k];n=len(a);z=84 if n<=42 else 76 if n<=50 else 68
                shot(1080,1350,svg(1080,1350,k,540,880,1.32,720)+f'<div style="position:absolute;left:70px;right:70px;top:66px"><div style="font:800 28px/1 P;color:{CAN};letter-spacing:.02em;margin-bottom:26px">The dark history of permits</div><h1 style="font:400 {z}px/1.06 D;text-wrap:balance">{a}</h1><p style="font:600 35px/1.35 P;margin-top:24px;color:#e8ebff">{c}</p></div><div style="position:absolute;left:70px;right:70px;bottom:44px;display:flex;justify-content:space-between;align-items:center;font:800 30px/1 P"><i style="font:400 34px/1 D;background:{CAN};color:{INK};padding:12px 16px 14px;border-radius:6px">G3C</i><span>g3c.io</span></div>',f'/home/claude/redesign/o/p_dark_{k}.jpg',type='jpeg',quality=90)
        b.close()
    O='/home/claude/redesign/o/'
    def sheet(fs,w,h,c,out):
        im=Image.new('RGB',(w*c,h*((len(fs)+c-1)//c)))
        for i,f in enumerate(fs):im.paste(Image.open(f).convert('RGB').resize((w,h)),((i%c)*w,(i//c)*h))
        im.save(out,quality=88)
    sheet([O+f'g3c-share-dark-{k}.jpg' for k in ks],600,315,3,'/home/claude/dark/s1.jpg');sheet([O+f'p_dark_{k}.jpg' for k in ks if k in POST],480,600,4,'/home/claude/dark/s2.jpg')
