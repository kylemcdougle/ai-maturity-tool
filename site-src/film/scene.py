from lib import *
import lib
R=random.Random(412)
S=bpy.context.scene
for o in list(D.objects):D.objects.remove(o)
VAL={}   # animated value nodes
def val(n,key,v):
    q=n.n('Value');q.outputs[0].default_value=v;VAL.setdefault(key,[]).append(q);return q.outputs[0]
def setv(k,v):
    for q in VAL.get(k,[]):q.outputs[0].default_value=v
# ================= materials
def brickcol(n,a,b,c,uv,w=.225,h=.075,mort=(.36,.33,.29)):
    t=n.n('TexBrick');n.set(t.inputs['Vector'],uv);t.offset=.5;t.squash=1
    for k,v in(('Scale',1),('Mortar Size',.0055),('Mortar Smooth',.25),('Bias',0),('Brick Width',w),('Row Height',h)):t.inputs[k].default_value=v
    n.set(t.inputs['Color1'],a);n.set(t.inputs['Color2'],b);n.set(t.inputs['Mortar'],mort)
    P=n.pos();big=n.noise(P,.35,4,.6);fine=n.noise(uv,22,3,.6)
    x=n.sep(uv);row=n.m('FLOOR',n.m('DIVIDE',x[1],h));cu=n.m('FLOOR',n.m('DIVIDE',n.m('ADD',x[0],n.m('MULTIPLY',n.m('MODULO',row,2),w/2)),w));r=n.white(n.comb(cu,row,3))
    col=n.mix(n.m('MULTIPLY',n.m('GREATER_THAN',r,.86),n.m('SUBTRACT',1,t.outputs[1])),t.outputs[0],c)
    col=n.mix(1,col,n.ramp(big,[(.3,(.72,.70,.68)),(.7,(1.12,1.1,1.08))]),'MULTIPLY');col=n.mix(.5,col,n.ramp(fine,[(.25,.55),(.75,1.25)]),'MULTIPLY')
    hgt=n.m('ADD',n.m('MULTIPLY',n.m('SUBTRACT',1,t.outputs[1]),1),n.m('MULTIPLY',fine,.35));return col,hgt
@mat('brick')
def f(n):
    uv=n.uv();col,h=brickcol(n,(.40,.105,.055),(.27,.062,.036),(.17,.045,.035),uv)
    sh=n.pbr(col,n.ramp(n.noise(uv,9),[(.3,.72),(.7,.92)]),normal=n.bump(h,.7,.008),spec=.3)
    return sh
@mat('brickgrow')
def f(n):
    uv=n.uv();col,h=brickcol(n,(.40,.105,.055),(.27,.062,.036),(.17,.045,.035),uv)
    sh=n.pbr(col,.82,normal=n.bump(h,.7,.008),spec=.3);x=n.sep(uv)
    row=n.m('MULTIPLY',n.m('FLOOR',n.m('DIVIDE',x[1],.075)),.075);cu=n.m('MULTIPLY',n.m('FLOOR',n.m('DIVIDE',x[0],.225)),.225)
    j=n.m('MULTIPLY',n.noise(n.comb(cu,0,0),.16,3,.6),4.2);k=n.m('LESS_THAN',row,n.m('ADD',val(n,'brickH',0),j))
    return n.mixs(k,n.n('BsdfTransparent').outputs[0],sh)
@mat('concrete')
def f(n):
    P=n.pos();a=n.noise(P,.7,5,.62);b=n.noise(P,14,4,.6);z=n.sep(P)
    c=n.mix(1,n.ramp(a,[(.3,(.33,.32,.30)),(.7,(.52,.50,.47))]),n.ramp(b,[(.3,.8),(.7,1.1)]),'MULTIPLY')
    return n.pbr(c,.85,normal=n.bump(b,.25,.01),spec=.3)
@mat('trim')
def f(n):
    P=n.pos();b=n.noise(P,6,4,.6);return n.pbr(n.mix(1,(.62,.57,.48),n.ramp(b,[(.25,.78),(.75,1.05)]),'MULTIPLY'),.75,normal=n.bump(b,.15,.01),spec=.35)
@mat('metal')
def f(n):return n.pbr((.018,.02,.024),.38,.0,spec=.6)
@mat('steel')
def f(n):
    b=n.noise(n.pos(),5,4);return n.pbr(n.ramp(b,[(.35,(.30,.31,.32)),(.65,(.52,.53,.54))]),.45,.85)
@mat('rust')
def f(n):
    b=n.noise(n.pos(),20,4);return n.pbr(n.ramp(b,[(.35,(.11,.045,.022)),(.65,(.24,.10,.045))]),.8,.3)
@mat('crane')
def f(n):return n.pbr((.80,.50,.02),.42,0,spec=.5)
@mat('glass')
def f(n):
    fr=n.n('Fresnel');fr.inputs[0].default_value=1.5;P=n.pos();nr=n.bump(n.noise(P,.55,2),.04,.05)
    g=n.n('BsdfGlossy') if hasattr(bpy.types,'ShaderNodeBsdfGlossy') else n.n('BsdfAnisotropic');g.inputs['Roughness'].default_value=.015;g.inputs['Color'].default_value=(.92,.96,1,1);n.set(g.inputs['Normal'],nr)
    t=n.n('BsdfTransparent');t.inputs[0].default_value=(.78,.84,.82,1);return n.mixs(n.m('ADD',n.m('MULTIPLY',fr.outputs[0],1.25),.07,clamp=True),t.outputs[0],g.outputs[0])
@mat('plaster')
def f(n):
    return n.pbr((.72,.63,.50),.9,emit=(1,.62,.30),es=val(n,'room',0))
@mat('ceil')
def f(n):return n.pbr((.75,.72,.66),.9)
@mat('wood')
def f(n):
    P=n.pos();s=n.sep(P);w=n.noise(n.comb(n.m('MULTIPLY',s[0],1.5),n.m('MULTIPLY',s[1],1.5),n.m('MULTIPLY',s[2],14)),2,4,.6)
    return n.pbr(n.ramp(w,[(.3,(.17,.085,.035)),(.7,(.34,.19,.085))]),.55,normal=n.bump(w,.15,.005))
@mat('plank')
def f(n):
    P=n.pos();w=n.noise(P,5,4,.65);return n.pbr(n.ramp(w,[(.3,(.26,.17,.09)),(.7,(.50,.36,.21))]),.8,normal=n.bump(w,.3,.01))
@mat('lamp')
def f(n):
    return n.pbr((.85,.83,.78),.4,emit=(1,.66,.34),es=val(n,'lamp',0))
@mat('street_lamp')
def f(n):
    return n.pbr((.85,.84,.80),.35,emit=(1,.70,.40),es=val(n,'street',0))
@mat('cloth')
def f(n):return n.pbr((.60,.55,.47),.95)
@mat('white')
def f(n):
    b=n.noise(n.pos(),3,5,.65);return n.pbr(n.mix(1,(.78,.76,.70),n.ramp(b,[(.3,.72),(.65,1.0)]),'MULTIPLY'),.6)
@mat('ink')
def f(n):return n.pbr((.017,.021,.16),.6)
@mat('blue')
def f(n):return n.pbr((.02,.13,.36),.45)
@mat('tape')
def f(n):return n.pbr((.05,.25,.55),.7)
@mat('pink')
def f(n):return n.pbr((.95,.16,.34),.7)
@mat('orange')
def f(n):return n.pbr((.85,.18,.02),.5)
@mat('rubber')
def f(n):return n.pbr((.012,.012,.013),.8)
@mat('paper')
def f(n):
    t=n.n('TexImage');t.image=D.images.load('/home/claude/film/permit.png');n.set(t.inputs[0],n.uv());P=n.pos()
    d=n.pbr(t.outputs[0],.75,normal=n.bump(n.noise(P,9,3,.5),.12,.02),spec=.25);tr=n.n('BsdfTranslucent');n.set(tr.inputs[0],t.outputs[0]);return n.mixs(.28,d,tr.outputs[0])
@mat('dirt')
def f(n):
    P=n.pos();a=n.noise(P,.16,6,.62);b=n.noise(P,2.4,6,.65);c=n.noise(P,18,4,.7)
    col=n.ramp(a,[(.3,(.115,.072,.043)),(.5,(.215,.145,.088)),(.72,(.32,.235,.15))]);col=n.mix(1,col,n.ramp(b,[(.28,.6),(.7,1.15)]),'MULTIPLY');col=n.mix(.6,col,n.ramp(c,[(.3,.6),(.7,1.2)]),'MULTIPLY')
    return n.pbr(col,.95,normal=n.bump(n.m('ADD',n.m('MULTIPLY',b,1),n.m('MULTIPLY',c,.25)),.9,.12),spec=.2)
@mat('asphalt')
def f(n):
    P=n.pos();a=n.noise(P,.09,5,.6);b=n.noise(P,45,2,.7);cr=n.n('TexVoronoi',feature='DISTANCE_TO_EDGE');cr.inputs['Scale'].default_value=.12;n.set(cr.inputs[0],n.vm('ADD',P,n.vm('SCALE',n.noise(P,.8,4,.6,color=True),scale=1.6)))
    col=n.mix(1,n.ramp(a,[(.3,(.034,.034,.036)),(.7,(.072,.070,.068))]),n.ramp(b,[(.3,.65),(.7,1.4)]),'MULTIPLY');col=n.mix(n.m('LESS_THAN',cr.outputs[0],.0035),col,(.012,.012,.012))
    return n.pbr(col,n.ramp(a,[(.3,.62),(.7,.88)]),normal=n.bump(b,.35,.01),spec=.45)
@mat('walk')
def f(n):
    P=n.pos();s=n.sep(P);a=n.noise(P,.5,5,.62);b=n.noise(P,20,3,.6);j=lambda v:n.m('LESS_THAN',n.m('PINGPONG',v,.75),.012)
    g=n.m('MAXIMUM',j(s[0]),j(s[1]));tile=n.white(n.comb(n.m('FLOOR',n.m('DIVIDE',n.m('ADD',s[0],.75),1.5)),n.m('FLOOR',n.m('DIVIDE',n.m('ADD',s[1],.75),1.5)),0))
    col=n.mix(1,n.ramp(a,[(.3,(.27,.255,.235)),(.7,(.42,.40,.365))]),n.ramp(b,[(.3,.8),(.7,1.12)]),'MULTIPLY');col=n.mix(1,col,n.ramp(tile,[(0,.86),(1,1.06)]),'MULTIPLY');col=n.mix(g,col,(.07,.065,.06))
    return n.pbr(col,.88,normal=n.bump(n.m('SUBTRACT',b,n.m('MULTIPLY',g,3)),.3,.008),spec=.3)
@mat('paint')
def f(n):
    b=n.noise(n.pos(),7,5,.7);t=n.n('BsdfTransparent').outputs[0];return n.mixs(n.ramp(b,[(.36,0),(.46,1)]),t,n.pbr((.62,.61,.57),.7))
@mat('ypaint')
def f(n):
    b=n.noise(n.pos(),7,5,.7);t=n.n('BsdfTransparent').outputs[0];return n.mixs(n.ramp(b,[(.36,0),(.46,1)]),t,n.pbr((.62,.38,.03),.7))
@mat('lawn')
def f(n):
    P=n.pos();a=n.noise(P,.05,6,.6);b=n.noise(P,3,5,.7);return n.pbr(n.mix(1,n.ramp(a,[(.3,(.055,.075,.022)),(.7,(.13,.135,.05))]),n.ramp(b,[(.3,.6),(.7,1.25)]),'MULTIPLY'),.95,normal=n.bump(b,.8,.1),spec=.2)
@mat('hill')
def f(n):
    P=n.pos();a=n.noise(P,.02,6,.7);return n.pbr(n.ramp(a,[(.35,(.02,.035,.012)),(.65,(.065,.08,.03))]),1,spec=0)
def leafmat(nm,c1,c2,c3):
    @mat(nm)
    def f(n):
        r=n.white(n.vm('SNAP',n.uv(),(.01,.01,.01))) ;col=n.ramp(r,[(0,c1),(.6,c2),(1,c3)]);col=n.mix(.35,col,n.ramp(n.rand(),[(0,(.75,.8,.6)),(1,(1.25,1.15,.95))]),'MULTIPLY')
        t=n.n('BsdfTranslucent');n.set(t.inputs[0],n.mix(1,col,(1.5,1.6,.7),'MULTIPLY'));return n.mixs(.45,n.pbr(col,.55,spec=.35),t.outputs[0])
leafmat('leaf',(.030,.070,.012),(.058,.115,.020),(.11,.15,.03))
leafmat('weed',(.10,.11,.03),(.22,.20,.075),(.33,.27,.12))
leafmat('grassm',(.045,.085,.018),(.09,.13,.03),(.17,.17,.06))
@mat('bark')
def f(n):
    b=n.noise(n.pos(),9,4,.7);return n.pbr(n.ramp(b,[(.3,(.045,.032,.022)),(.7,(.13,.10,.075))]),.95,normal=n.bump(b,.6,.03))
# town: walls coloured per object
@mat('twall')
def f(n):
    uv=n.uv();r=n.rand();pal=n.ramp(r,[(0,(.36,.12,.07)),(.18,(.27,.085,.055)),(.36,(.50,.36,.22)),(.52,(.56,.52,.45)),(.68,(.42,.17,.10)),(.82,(.60,.50,.36)),(1,(.30,.30,.30))]);pal.node.color_ramp.interpolation='CONSTANT'
    col,h=brickcol(n,pal,n.mix(1,pal,(.72,.70,.70),'MULTIPLY'),n.mix(1,pal,(.6,.55,.55),'MULTIPLY'),uv);return n.pbr(col,.88,normal=n.bump(h,.5,.008),spec=.25)
@mat('troof')
def f(n):
    b=n.noise(n.pos(),1.2,5,.6);return n.pbr(n.ramp(b,[(.3,(.10,.095,.09)),(.7,(.23,.22,.205))]),.95)
@mat('shingle')
def f(n):
    b=n.noise(n.pos(),5,4,.6);return n.pbr(n.mix(1,n.ramp(n.rand(),[(0,(.09,.07,.06)),(.5,(.13,.125,.12)),(1,(.16,.075,.05))]),n.ramp(b,[(.3,.7),(.7,1.2)]),'MULTIPLY'),.92)
@mat('tglass')
def f(n):
    P=n.pos();c=n.vm('FLOOR',n.vm('DIVIDE',P,(2.2,2.2,3.3)));r=n.white(c);lit=n.m('LESS_THAN',r,val(n,'townlit',0))
    b=n.mix(1,(.012,.016,.02),n.ramp(n.white(n.vm('ADD',c,(7,3,1))),[(0,.5),(.7,1),(1,9)]),'MULTIPLY')
    return n.pbr(b,.06,spec=.9,emit=(1,.58,.26),es=n.m('MULTIPLY',lit,val(n,'townE',0)))
@mat('carp')
def f(n):
    r=n.ramp(n.rand(),[(0,(.45,.45,.46)),(.25,(.03,.035,.045)),(.45,(.30,.02,.02)),(.6,(.62,.62,.60)),(.8,(.04,.09,.20)),(1,(.2,.2,.21))]);r.node.color_ramp.interpolation='CONSTANT';return n.pbr(r,.28,.2,coat=1)
@mat('carg')
def f(n):return n.pbr((.01,.012,.014),.05,spec=.8)
M=lib.MATS
# ================= facades
def straight(ox,oy,ax,ay):
    """u along (ax,ay), outward = right-hand side"""
    return (lambda u,d:(ox+ax*u+ay*d,oy+ay*u-ax*d)),(lambda u:False)
RAD=6.875
XL,YF=-14.0,-9.0;CX,CY=XL+18,YF+RAD;ARC=10.8;UT=18+ARC+10.8
def hero(u,d):
    if u<=18:return (XL+u,YF-d)
    if u<=18+ARC:
        a=-math.pi/2+(u-18)/ARC*math.pi/2;r=RAD+d;return (CX+r*math.cos(a),CY+r*math.sin(a))
    return (CX+RAD+d,CY+(u-18-ARC))
hcurve=lambda u:18<u<18+ARC
class Fac:
    def __init__(s,P,curve):s.P=P;s.c=curve
    def cuts(s,a,b):
        if s.c((a+b)/2) or s.c(a+.01) or s.c(b-.01):
            k=max(1,math.ceil((b-a)/.45));return [a+(b-a)*i/k for i in range(k+1)]
        return [a,b]
    def strip(s,q,a,b,z0,z1,d=0,m=0):
        c=s.cuts(a,b)
        for i in range(len(c)-1):
            p,r=s.P(c[i],d),s.P(c[i+1],d);q.quad((*p,z0),(*r,z0),(*r,z1),(*p,z1),((c[i],z0),(c[i+1],z0),(c[i+1],z1),(c[i],z1)),m)
    def shelf(s,q,a,b,z,d0,d1,m=0,down=False):
        c=s.cuts(a,b)
        for i in range(len(c)-1):
            A,B,C,E=s.P(c[i],d1),s.P(c[i+1],d1),s.P(c[i+1],d0),s.P(c[i],d0);v=[(*A,z),(*B,z),(*C,z),(*E,z)];uv=[(c[i],d1),(c[i+1],d1),(c[i+1],d0),(c[i],d0)]
            if down:v.reverse();uv.reverse()
            q.quad(*v,uv,m)
    def side(s,q,u,z0,z1,d0,d1,m=0):
        A,B=s.P(u,d0),s.P(u,d1);q.quad((*A,z0),(*B,z0),(*B,z1),(*A,z1),((d0,z0),(d1,z0),(d1,z1),(d0,z1)),m)
    def bandb(s,q,a,b,z0,z1,d,m=0,ends=True,d0=0):
        s.strip(q,a,b,z0,z1,d,m);s.shelf(q,a,b,z1,d0,d,m);s.shelf(q,a,b,z0,d0,d,m,True)
        if ends:s.side(q,a,z0,z1,d0,d,m);s.side(q,b,z0,z1,d,d0,m)
    def frameM(s,a,b,z,d):
        A,B=Vector((*s.P(a,d),z)),Vector((*s.P(b,d),z));x=(B-A);w=x.length;x/=w;nrm=x.cross(Vector((0,0,1)));Mx=Matrix(((*x,0),(*(-nrm),0),(0,0,1,0),(0,0,0,1))).transposed();Mx.translation=A;return Mx,w
    def opening(s,qw,qt,qf,qg,a,b,o0,o1,z0,z1,h0,h1,cols=3,rows=2,dep=.26,sill=True,lintel=True,fr=.06,transom=None,mw=0,mt=0,mf=0,mg=0,glass=True):
        s.strip(qw,a,o0,z0,z1,0,mw);s.strip(qw,o1,b,z0,z1,0,mw)
        if h0>z0:s.strip(qw,o0,o1,z0,h0,0,mw)
        if z1>h1:s.strip(qw,o0,o1,h1,z1,0,mw)
        s.side(qw,o0,h0,h1,0,-dep,mw);s.side(qw,o1,h0,h1,-dep,0,mw);s.shelf(qw,o0,o1,h1,-dep,0,mw,True);s.shelf(qt if sill else qw,o0,o1,h0,-dep,0,mt if sill else mw)
        if sill:s.bandb(qt,o0-.08,o1+.08,h0-.11,h0+.005,.07,mt)
        if lintel:s.bandb(qt,o0-.14,o1+.14,h1,h1+.24,.025,mt)
        Mx,w=s.frameM(o0,o1,h0,-dep+.06);H=h1-h0
        bx=lambda x0,z0_,x1,z1_,t=.07:qf.box(x0,-.0,z0_,x1,t,z1_,mf,Mx,skip='b')
        bx(0,0,fr,H);bx(w-fr,0,w,H);bx(fr,0,w-fr,fr);bx(fr,H-fr,w-fr,H)
        for i in range(1,cols):x=w*i/cols;bx(x-fr*.4,fr,x+fr*.4,H-fr)
        for j in range(1,rows):
            y=H*j/rows if transom is None else H-transom;bx(fr,y-fr*.4,w-fr,y+fr*.4,.06)
        if glass:
            g=[tuple(Mx@Vector(p)) for p in((0,.045,0),(w,.045,0),(w,.045,H),(0,.045,H))];qg.quad(*g,m=mg)
        return Mx,w
# ================= hero building
GF,FH,NF=4.6,3.6,5
LV=[0,GF]+[GF+FH*i for i in range(1,NF)]            # floor levels 0..5
TOP=LV[-1]
F=Fac(hero,hcurve);BAY=[(i*3.6,(i+1)*3.6) for i in range(11)]
HB={'brick':Q()};QF=[Q() for _ in range(NF)]        # per floor: 0 trim 1 metal 2 glass
col_b=D.collections.new('hero');S.collection.children.link(col_b)
DOORBAY=6
for f in range(NF):
    z0,z1=LV[f],LV[f+1]
    for i,(a,b) in enumerate(BAY):
        w=HB['brick'];q=QF[f]
        if f==0:
            if i==DOORBAY:continue
            F.opening(w,q,q,q,a,b,a+.45,b-.45,z0,z1,.55,3.7,cols=3,rows=2,transom=.8,dep=.3,mt=0,mf=1,mg=2,fr=.07)
        else:F.opening(w,q,q,q,a,b,a+.62,b-.62,z0,z1,z0+.75,z1-.55,cols=3,rows=3,dep=.26,mt=0,mf=1,mg=2)
# door bay: recessed, one big flat glass front
a,b=BAY[DOORBAY];o0,o1=a+.45,b-.45;q=QF[0]
F.strip(HB['brick'],a,o0,0,GF);F.strip(HB['brick'],o1,b,0,GF);F.strip(HB['brick'],o0,o1,3.7,GF)
F.side(HB['brick'],o0,0,3.7,0,-.45);F.side(HB['brick'],o1,0,3.7,-.45,0);F.shelf(HB['brick'],o0,o1,3.7,-.45,0,0,True)
DM,dw=F.frameM(o0,o1,.16,-.40);DH=3.54
bx=lambda x0,z0,x1,z1,t0=0,t1=.08,m=1:q.box(x0,t0,z0,x1,t1,z1,m,DM)
bx(0,0,.08,DH);bx(dw-.08,0,dw,DH);bx(0,DH-.08,dw,DH);bx(0,2.55,dw,2.67)
c=dw/2;DW=.98
for s0 in(c-DW,c):   # two leaves
    bx(s0,0,s0+.09,2.55);bx(s0+DW-.09,0,s0+DW,2.55);bx(s0+.09,0,s0+DW-.09,.24);bx(s0+.09,2.44,s0+DW-.09,2.55)
bx(.08,0,c-DW,.4);bx(c+DW,0,dw-.08,.4)
g=[tuple(DM@Vector(p)) for p in((0,.05,0),(dw,.05,0),(dw,.05,DH),(0,.05,DH))];q.quad(*g,m=2)
# brass pulls
pul=Tubes()
for sx in(-.13,.13):
    pul.add([tuple(DM@Vector((c+sx,-.07,.85))),tuple(DM@Vector((c+sx,-.07,1.55)))],.014,10)
    for zz in(.92,1.48):pul.add([tuple(DM@Vector((c+sx,-.07,zz))),tuple(DM@Vector((c+sx,.0,zz)))],.010,8)
@mat('brass')
def f(n):return n.pbr((.78,.52,.22),.28,1)
PULL=pul.make('pulls',[M['brass']],col_b)
# pilasters, bands, cornice, parapet
w=HB['brick'];PAR=TOP+1.05
for i in range(12):
    u=min(max(i*3.6,.36),UT-.36);F.bandb(w,u-.36,u+.36,.0,TOP-.35,.11)
for f in range(1,NF):
    for i,(a,b) in enumerate(BAY):F.bandb(w,a+.62,b-.62,LV[f]+.30,LV[f]+.50,.045)
F.strip(w,0,UT,TOP,PAR);F.bandb(w,0,UT,TOP-.35,TOP-.15,.16);F.bandb(w,0,UT,TOP+.35,PAR-.1,.24)
for k in range(int(UT/.36)):F.bandb(w,k*.36+.08,k*.36+.26,TOP+.05,TOP+.35,.2)
F.bandb(QF[0],0,UT,GF-.22,GF+.10,.20);F.bandb(QF[0],0,UT,0,.42,.16);F.bandb(QF[-1],0,UT,PAR-.1,PAR+.08,.34,d0=-.4)
F.strip(QF[-1],0,UT,TOP-.0,PAR,-.38)
# party walls
yb=CY+10.8;xr=CX+RAD
w.box(XL,YF+.0,0,XL+.3,yb,PAR);w.box(XL,yb-.3,0,xr,yb,PAR)
BR=w.make('hero_brick',[M['brick']],col_b)
FL=[QF[f].make(f'hero_f{f}',[M['trim'],M['metal'],M['glass']],col_b) for f in range(NF)]
# canopy over the door
cq=Q();CM,_=F.frameM(o0,o1,2.95,.0);cq.box(-.15,-1.25,0,dw+.35,0,.14,0,CM);CAN=cq.make('canopy',[M['metal']],col_b)
# concrete frame
def slabpoly(inset):
    us=[0,18]+[18+ARC*i/14 for i in range(1,15)]+[UT];P=[hero(u,-inset) for u in us];P[0]=(XL+inset,P[0][1]);P[-1]=(P[-1][0],yb-inset);return P+[(XL+inset,yb-inset)]
SLAB=[]
for f in range(NF+1):
    z=LV[f];P=slabpoly(.36 if f else -.1);n_=len(P);th=.26 if f else .5;V=[(x,y,z+(.14 if f==0 else 0)) for x,y in P]+[(x,y,z-th) for x,y in P]
    Fc=[tuple(range(n_)),tuple(range(2*n_-1,n_-1,-1))]+[(i,i+n_,(i+1)%n_+n_,(i+1)%n_) for i in range(n_)];SLAB.append(mesh(f'slab{f}',V,Fc,None,[M['concrete']],col=col_b))
CP=[hero(i*3.6 if 0<i<11 else (.5 if i==0 else UT-.5),-.85) for i in range(12)]+[(x,y) for x in(-13,-9,-5,-1,3,7) for y in(-3.5,1.5,7.6)]
COLS=[];REB=[];PROP=[]
for f in range(NF):
    t=Tubes();rb=Tubes();pr=Tubes()
    for x,y in CP:
        t.add([(x,y,LV[f]),(x,y,LV[f+1]-.26)],.24,14)
        for k in range(8):
            a_=k*math.pi/4;rb.add([(x+.17*math.cos(a_),y+.17*math.sin(a_),LV[f+1]-.3),(x+.17*math.cos(a_)+R.uniform(-.03,.03),y+.17*math.sin(a_)+R.uniform(-.03,.03),LV[f+1]+R.uniform(.85,1.05))],.013,5)
    for x in np.arange(-13,10,1.7):
        for y in np.arange(-8,8,1.7):pr.add([(x,y,LV[f]),(x,y,LV[f+1]-.3)],.03,6)
    COLS.append(t.make(f'cols{f}',[M['concrete']],col_b));REB.append(rb.make(f'reb{f}',[M['rust']],col_b));PROP.append(pr.make(f'prop{f}',[M['steel']],col_b))
# interiors
IN=[]
for f in range(NF):
    q=Q();z0,z1=LV[f],LV[f+1]-.26
    q.box(-9,-2.6,z0,4.5,3.4,z1,0);q.box(XL+.36,3.4,z0,-9,3.5,z1,0);q.box(4.5,2.8,z0,xr-.4,2.95,z1,0)
    if f:
        for i in (1,3,5,8,10):   # room dividers
            u=i*3.6;A=hero(u,-1.15);B=hero(u,-5.6);q.beam((*A,z0+(z1-z0)/2),(*B,z0+(z1-z0)/2),.12,z1-z0,0)
        for i,(a,b) in enumerate(BAY):
            if R.random()<.62:     # blind or curtain
                hh=R.choice([.5,.8,1.1,1.5]);F.strip(q,a+.66,b-.66,z1-.36-hh,z1-.33,-.42,2)
            elif R.random()<.6:
                for s0,s1 in((a+.64,a+1.05),(b-1.05,b-.64)):F.strip(q,s0,s1,z0+.7,z1-.33,-.45,2)
            A=hero((a+b)/2,-3.0);q.box(A[0]-.7,A[1]-.45,z0+.70,A[0]+.7,A[1]+.45,z0+.76,3)
        for i,(a,b) in enumerate(BAY):
            A=hero((a+b)/2,-2.6)
            if R.random()<.8:q.box(A[0]-.55,A[1]-.55,z1-.07,A[0]+.55,A[1]+.55,z1-.03,1)
    IN.append(q.make(f'in{f}',[M['plaster'],M['lamp'],M['cloth'],M['wood']],col_b))
# ground floor shop: shelves, tables, pendant lamps
sh=Q()
for x in np.arange(-8.6,4.2,1.5):
    for z in(.5,1.0,1.5,2.0,2.5):
        sh.box(x,-2.95,z,x+1.42,-2.62,z+.035,0)
        k=x+.05
        while k<x+1.3:
            ww=R.uniform(.05,.2);hh=R.uniform(.12,.4);sh.box(k,-2.92,z+.036,k+ww,-2.70,z+.036+hh,R.choice([1,2,3,4]));k+=ww+R.uniform(.01,.12)
for u in (2,5.4,9,12.6,16.2,20,27,31,35):
    x,y=hero(u,-2.6);sh.box(x-.5,y-.5,.86,x+.5,y+.5,.90,0);sh.box(x-.05,y-.05,.14,x+.05,y+.05,.86,5)
    for dx,dy in((.8,0),(-.8,0)):sh.box(x+dx-.2,y+dy-.2,.58,x+dx+.2,y+dy+.2,.62,0);sh.box(x+dx-.2,y+dy-.2,.62,x+dx-.16,y+dy+.2,1.0,0)
sh.box(-6,-4.6,.14,3,-4.0,1.15,0)
SHOP=sh.make('shop',[M['wood'],M['trim'],M['blue'],M['brickgrow'] if 0 else M['orange'],M['cloth'],M['metal']],col_b)
PEND=[]
bpy.ops.mesh.primitive_uv_sphere_add(segments=24,ring_count=14,radius=.17);sp=bpy.context.object;sp.data.materials.append(M['lamp']);sp.data.polygons.foreach_set('use_smooth',[True]*len(sp.data.polygons));sp.location=(0,0,-50)
cord=Tubes()
for u in np.arange(1.2,UT-1,1.8):
    for d in(-1.8,-4.2):
        x,y=hero(u,d)
        if d<-4 and not(4<u<16 or u>24):continue
        z=3.0+.25*math.sin(u*3);PEND.append(inst(sp,(x,y,z),col=col_b));cord.add([(x,y,z+.15),(x,y,GF-.26)],.008,5)
CORD=cord.make('cords',[M['metal']],col_b)
# permit on the door glass: right leaf, eye level
pw,ph=.50,.667;px=c-DW/2-pw/2;pz=1.18
Vp=[];uvp=[];nx,nz=16,20
for j in range(nz+1):
    for i in range(nx+1):
        s_,t_=i/nx,j/nz;cur=.010*math.sin(s_*5+1)*math.sin(t_*4)+.022*max(0,s_-.8)*max(0,.3-t_)*18;Vp.append(tuple(DM@Vector((px+pw*s_,.028-cur,pz+ph*t_))))
Fp=np.array([(j*(nx+1)+i,j*(nx+1)+i+1,(j+1)*(nx+1)+i+1,(j+1)*(nx+1)+i) for j in range(nz) for i in range(nx)])
uvp=[(( k%(nx+1))/nx,(k//(nx+1))/nz) for fa in Fp for k in fa]
PAPER=mesh('paper',Vp,Fp,uvp,[M['paper']],smooth=True,col=col_b)
tq=Q()
for sx,sz,ang in((.0,1,.7),(1,1,-.7),(0,0,-.7),(1,0,.7)):
    Mt=DM@Matrix.Translation((px+pw*sx+(.012 if sx else -.012),.010,pz+ph*sz+(.012 if sz else -.012)))@Matrix.Rotation(ang,4,'Y');tq.box(-.05,0,-.014,.05,.002,.014,0,Mt)
TAPE=tq.make('tape',[M['tape']],col_b)
PAPER_CORNERS=[DM@Vector((px+pw*s_,.02,pz+ph*t_)) for s_,t_ in((0,1),(1,1),(1,0),(0,0))]
DOORC=DM@Vector((c,0,1.5));DOORN=(DM.to_3x3()@Vector((0,-1,0))).normalized()
# entry light under the canopy, and two wall lanterns
la=D.lights.new('entry','AREA');la.shape='RECTANGLE';la.size=1.9;la.size_y=.5;la.color=(1,.80,.58);ENTRY=D.objects.new('entry',la);link(ENTRY,col_b);ENTRY.matrix_world=DM@Matrix.Translation((c-.2,-1.15,2.6))@Matrix.Rotation(math.radians(-38),4,'X')
ENTRY.visible_camera=False;ENTRY.visible_glossy=False
LANT=[]
for sx in(-.28,dw+.28):
    lq=Tubes();lq.add([tuple(DM@Vector((sx,-.52,1.72))),tuple(DM@Vector((sx,-.52,2.12)))],.075,14,0);lq.add([tuple(DM@Vector((sx,-.52,z_))) for z_ in(1.66,1.72)],.09,14,1);lq.add([tuple(DM@Vector((sx,-.52,z_))) for z_ in(2.12,2.2)],[.09,.03],14,1);lq.add([tuple(DM@Vector((sx,-.52,2.17))),tuple(DM@Vector((sx,-.40,2.17)))],.015,8,1);LANT.append(lq.make('lantern',[M['lamp'],M['metal']],col_b))
# roof
rq=Q();rq.box(-6,-1,TOP,-1,4,TOP+2.6,0);rq.box(1.5,1,TOP,4,3,TOP+1.3,1);rq.box(-11,3,TOP,-8.5,5,TOP+1.5,1);ROOF=rq.make('roof',[M['trim'],M['steel']],col_b)
# ================= scaffold
SCF=[];us=list(np.arange(.2,UT,1.8))
for lv in range(10):
    t=Tubes();pq=Q();z=lv*2.05
    if z>PAR:break
    for u in us:
        for d in(.55,1.45):
            x,y=hero(u,d);t.add([(x,y,z),(x,y,z+2.05)],.024,6)
        A,B=hero(u,.55),hero(u,1.45);t.add([(*A,z+1.95),(*B,z+1.95)],.024,6)
    for i in range(len(us)-1):
        a,b=us[i],us[i+1]
        for d,zz in((1.45,1.0),(1.45,.5),(1.45,1.95),(.55,1.95)):
            A,B=hero(a,d),hero(b,d);t.add([(*A,z+zz),(*B,z+zz)],.022,6)
        if i%4==0:A,B=hero(a,1.45),hero(b,1.45);t.add([(*A,z),(*B,z+1.95)],.022,6)
        for d in(.65,.89,1.13,1.37):
            A,B=hero(a,d),hero(b,d);pq.beam((*A,z+2.0),(*B,z+2.0),.22,.04)
    SCF.append((t.make(f'scf{lv}',[M['steel']],col_b),pq.make(f'plk{lv}',[M['plank']],col_b)))
# ================= crane
cr=D.collections.new('crane');S.collection.children.link(cr)
def lattice(q,p0,p1,w,step,th=.09):
    p0,p1=Vector(p0),Vector(p1);d=(p1-p0);L=d.length;d/=L;up=Vector((0,0,1)) if abs(d.z)<.9 else Vector((1,0,0));x=d.cross(up).normalized()*w/2;y=x.cross(d).normalized()*w/2;c=[x+y,x-y,-x-y,-x+y]
    for k in c:q.beam(p0+k,p1+k,th)
    n_=int(L/step)
    for i in range(n_):
        for j in range(4):
            A=p0+d*(L*i/n_)+c[j];B=p0+d*(L*(i+1)/n_)+c[(j+1)%4];q.beam(A,B,th*.55);q.beam(A,p0+d*(L*i/n_)+c[(j+1)%4],th*.55)
q=Q();lattice(q,(0,0,0),(0,0,33),1.7,1.7,.16);MAST=q.make('mast',[M['crane']],cr);MAST.location=(-5,12.6,0)
q=Q();lattice(q,(0,0,0),(33,0,0),1.2,1.4,.11);lattice(q,(0,0,0),(-11,0,0),1.2,1.4,.11);lattice(q,(0,0,0),(0,0,6),1.0,1.2,.11);q.beam((0,0,6),(24,0,.6),.05);q.beam((0,0,6),(-10,0,.6),.05);q.box(-11.5,-1,-1.8,-8.5,1,.4,1);q.box(.9,-1.6,-2.2,2.5,-.2,-.2,2);q.beam((21,0,-.6),(21,0,-9),.04,m=3);q.box(20.8,-.15,-9.6,21.2,.15,-9,0)
JIB=q.make('jib',[M['crane'],M['concrete'],M['white'],M['metal']],cr);JIB.location=(-5,12.6,34)
# ================= site things
site=D.collections.new('site');S.collection.children.link(site)
def text(s,size,font,m,loc,mx,extr=.003,align='CENTER',col=None):
    cu=D.curves.new('t','FONT');cu.body=s;cu.size=size;cu.font=D.fonts.load(f'/home/claude/film/{font}.ttf',check_existing=True);cu.align_x=align;cu.extrude=extr;cu.materials.append(M[m]);o=D.objects.new('t',cu);link(o,col);o.matrix_world=mx@Matrix.Translation(loc)@Matrix.Rotation(math.pi/2,4,'X');return o
sign=D.collections.new('sign');S.collection.children.link(sign)
SM=Matrix.Translation((5.4,-5.6,0))@Matrix.Rotation(math.radians(40),4,'Z')@Matrix.Rotation(math.radians(-1.6),4,'Y')
q=Q();q.box(-2.0,-.03,1.15,2.0,.03,3.45,0,SM);q.box(-1.72,.03,0,-1.58,.15,3.55,1,SM);q.box(1.58,.03,0,1.72,.15,3.45,1,SM);q.box(-2.0,-.036,3.02,2.0,-.029,3.45,2,SM);q.make('board',[M['white'],M['plank'],M['ink']],sign)
@mat('canary')
def f(n):return n.pbr((.95,.72,.07),.6)
text('Permit 412',.27,'dela','canary',(0,-.045,3.135),SM,col=sign);text('COMING',.62,'dela','ink',(0,-.04,2.36),SM,col=sign);text('SOON',.62,'dela','ink',(0,-.04,1.78),SM,col=sign);text('Status: in review',.2,'ps','ink',(0,-.04,1.38),SM,col=sign)
q=Q();pk=Q()
for i in range(26):  # survey stakes round the footprint
    u=i*1.65;x,y=hero(min(u,UT),.35);h=R.uniform(.5,.75);Mx=Matrix.Translation((x,y,0))@Matrix.Rotation(R.uniform(-.09,.09),4,'X')@Matrix.Rotation(R.uniform(-.09,.09),4,'Y');q.box(-.02,-.02,0,.02,.02,h,0,Mx);q.box(-.024,-.024,h-.16,.024,.024,h-.03,1,Mx)
STAKE=q.make('stakes',[M['plank'],M['pink']],site)
yard=D.collections.new('yard');S.collection.children.link(yard)
q=Q()
for(x,y,rz) in((13.2,-1,.1),(13.3,2.2,-.05),(13.1,5.2,.04),(-2,-11.3,1.6),(1.2,-11.2,1.5)):
    Mx=Matrix.Translation((x,y,.02))@Matrix.Rotation(rz,4,'Z');q.box(-.55,-.55,0,.55,.55,.12,1,Mx);q.box(-.5,-.5,.12,.5,.5,R.uniform(.7,1.05),0,Mx)
Mx=Matrix.Translation((-12.6,-11.6,0));q.box(-.55,-.55,.1,.55,.55,2.2,2,Mx);q.box(-.6,-.6,2.2,.6,.6,2.32,3,Mx);q.box(-.42,-.57,.2,.42,-.55,2.05,3,Mx)
for i in range(18):q.beam((-9+R.uniform(-.12,.12),-11.7+R.uniform(-.25,.25),.08+i*.012),(-3.4+R.uniform(-.1,.1),-11.6+R.uniform(-.25,.25),.08+i*.012),.02,m=4)
YARD=q.make('pallets',[M['brick'],M['plank'],M['blue'],M['white'],M['rust']],yard)
fq=Q()   # temporary fence along the kerb side
def fence(q,p0,p1):
    p0,p1=Vector(p0),Vector(p1);L=(p1-p0).length;n_=round(L/3);d=(p1-p0)/n_
    for i in range(n_):
        A=p0+d*i+d*.02;B=p0+d*(i+1)-d*.02;z=Vector((0,0,1))
        for P in(A,B):q.beam(P,P+z*2,.045)
        for h in(.12,2.0):q.beam(A+z*h,B+z*h,.04)
        for k in range(1,26):P=A+(B-A)*k/26;q.beam(P+z*.12,P+z*2,.0055)
        for k in range(1,16):q.beam(A+z*(.12+k*.12),B+z*(.12+k*.12),.0055)
        q.box(A.x-.3,A.y-.12,0,A.x+.3,A.y+.12,.12,1)
fence(fq,(-14,-12.5,.15),(8,-12.5,.15));fence(fq,(8,-12.5,.15),(14.3,-6.5,.15));fence(fq,(14.3,-6.5,.15),(14.3,9,.15));FENCE=fq.make('fence',[M['steel'],M['concrete']],yard)
# formwork round the first slab
fw=Q();F.bandb(fw,0,UT,-.1,.22,.16,d0=.11)
for k in range(28):
    x,y=hero(k*1.45,.18);x2,y2=hero(k*1.45,.75);fw.beam((x,y,.16),(x2,y2,-.02),.05)
FORM=fw.make('form',[M['plank']],site)
# rebar mat before the pour
t=Tubes()
for x in np.arange(-13.6,10.6,.4):
    ys=YF+.2 if x<CX else CY-math.sqrt(max(0,(RAD-.2)**2-(x-CX)**2));t.add([(x,ys,.09),(x,yb-.3,.09)],.011,5)
for y in np.arange(-8.7,8.4,.4):
    xs=xr-.2 if y>CY else CX+math.sqrt(max(0,(RAD-.2)**2-(y-CY)**2));t.add([(-13.7,y,.11),(xs,y,.11)],.011,5)
MAT_=t.make('rebar',[M['rust']],site)
@mat('ghost')
def f(n):
    P=n.pos();b=n.noise(P,1.6,6,.72);c=n.noise(P,9,3,.6);t=n.n('BsdfTransparent').outputs[0];k=n.m('MULTIPLY',n.ramp(b,[(.34,.12),(.62,.82)]),n.ramp(c,[(.32,.35),(.5,1)]));return n.mixs(k,t,n.pbr((.80,.76,.66),.9))
exec(open('/home/claude/film/town.py').read())
exec(open('/home/claude/film/anim.py').read())
