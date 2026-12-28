PATHXY=[(56-23*k/12,-66+28*k/12) for k in range(13)]+[(33-13.5*k/8,-38+16*k/8) for k in range(9)]+[(x_,-20-15*math.sin((x_+18)/52*3.14)) for x_ in range(-18,35,3)]+[(35,-37),(28,-30)]
town=D.collections.new('town');S.collection.children.link(town)
BX,BY,ST=80.0,66.0,10.0
def rrect(x0,y0,x1,y1,r,n=6):
    P=[]
    for cx,cy,a in((x1-r,y0+r,-90),(x1-r,y1-r,0),(x0+r,y1-r,90),(x0+r,y0+r,180)):
        for i in range(n+1):
            t=math.radians(a+90*i/n);P.append((cx+r*math.cos(t),cy+r*math.sin(t)))
    return P
mesh('road',[(-420,-420,0),(420,-420,0),(420,520,0),(-420,520,0)],[(0,1,2,3)],None,[M['asphalt']],col=town)
mesh('land',[(-5000,-5000,-.08),(5000,-5000,-.08),(5000,5000,-.08),(-5000,5000,-.08)],[(0,1,2,3)],None,[M['lawn']],col=town)
def plate(P,z0,z1,m,name):
    n=len(P);return mesh(name,[(x,y,z1) for x,y in P]+[(x,y,z0) for x,y in P],[tuple(range(n))]+[(i,i+n,(i+1)%n+n,(i+1)%n) for i in range(n)],None,[M[m]],col=town)
OX,OY=-65.1,-13.0
# prototypes
def proto(name,w,dp,n,h0=4.2,fh=3.4,bay=3.0,win=1.35,wh=1.9,par=.9,side=False,shop=True,blank=False):
    q=Q();H=h0+fh*(n-1)
    def wall(P,L,front):
        f=Fac(P,lambda u:False);k=max(1,round(L/bay));bw=L/k
        for fl in range(n):
            z0=0 if fl==0 else h0+fh*(fl-1);z1=h0 if fl==0 else z0+fh
            for i in range(k):
                a,b=i*bw,(i+1)*bw;c=(a+b)/2
                if fl==0 and front and shop:f.opening(q,q,q,q,a,b,a+.25,b-.25,z0,z1,.5,3.2,cols=2,rows=2,transom=.6,dep=.3,mt=1,mf=2,mg=3)
                elif fl==0:f.opening(q,q,q,q,a,b,c-win/2,c+win/2,z0,z1,1.1,1.1+wh,cols=1,rows=2,dep=.15,mt=1,mf=2,mg=3)
                else:f.opening(q,q,q,q,a,b,c-win/2,c+win/2,z0,z1,z0+.8,z0+.8+wh,cols=2 if win>1.4 else 1,rows=2,dep=.18,mt=1,mf=2,mg=3)
        f.strip(q,0,L,H,H+par,0)
        if front:f.bandb(q,0,L,H-.15,H+.1,.18,1);f.bandb(q,0,L,H+par-.35,H+par,.3,1);f.bandb(q,0,L,h0-.3,h0,.12,1)
        else:f.bandb(q,0,L,H+par-.12,H+par,.05,1)
    wall(straight(0,0,1,0)[0],w,True);wall(straight(w,dp,-1,0)[0],w,False)
    for kk,P in enumerate((straight(w,0,0,1)[0],straight(0,dp,0,-1)[0])):
        if side and not(blank and kk==1):wall(P,dp,False)
        else:
            f=Fac(P,lambda u:False);f.strip(q,0,dp,0,H+par)
    q.quad((0,0,H),(w,0,H),(w,dp,H),(0,dp,H),m=4)
    r=random.Random(name)
    for _ in range(r.randint(1,3)):
        x,y,s_=r.uniform(1,w-3),r.uniform(4,dp-3),r.uniform(.9,1.8);q.box(x,y,H,x+s_*1.3,y+s_,H+r.uniform(.8,1.6),1)
    o=q.make(name,[M['twall'],M['trim'],M['metal'],M['tglass'],M['troof']],town);o.location=(0,0,-400);return o,w,dp
PR=[proto('p0',11,18,3),proto('p1',8,16,2,bay=2.6,win=1.1),proto('p2',14,20,4,h0=4.6,bay=3.4,win=1.8,side=True),proto('p3',9,18,3,bay=2.2,win=1.0,wh=2.1),proto('p4',16,18,2,h0=4.8,bay=4,win=2.4,wh=1.7),proto('p5',12,20,3,bay=2.9,win=1.5,side=True),proto('p6',10,16,2,h0=4.4,bay=3.2,win=1.6),proto('p7',18,20,5,h0=4.6,bay=3.0,win=1.6,side=True)]
P2B=proto('p2b',14,20,4,h0=4.6,bay=3.4,win=1.8,side=True,blank=True)
def house(name,w,dp,h,rh,ell=False):
    q=Q();f=lambda P,L:None
    for P,L in((straight(0,0,1,0)[0],w),(straight(w,dp,-1,0)[0],w),(straight(w,0,0,1)[0],dp),(straight(0,dp,0,-1)[0],dp)):
        fc=Fac(P,lambda u:False);k=max(2,round(L/3));bw=L/k
        for z in np.arange(0,h-.1,2.9):
            for i in range(k):
                a,b=i*bw,(i+1)*bw;cc=(a+b)/2;fc.opening(q,q,q,q,a,b,cc-.5,cc+.5,z,z+2.9,z+.85,z+2.25,cols=1,rows=2,dep=.08,mt=1,mf=1,mg=3,lintel=False)
    e=.5;q.quad((-e,-e,h-.1),(w+e,-e,h-.1),(w+e,dp/2,h+rh),(-e,dp/2,h+rh),m=2);q.quad((w+e,dp+e,h-.1),(-e,dp+e,h-.1),(-e,dp/2,h+rh),(w+e,dp/2,h+rh),m=2)
    for x in(0,w):q.quad((x,0,h),(x,dp,h),(x,dp/2,h+rh-.3),(x,dp/2,h+rh-.3),m=0)
    q.box(w*.7,dp*.5,h,w*.7+.8,dp*.5+.6,h+rh+1,0);o=q.make(name,[M['twall'],M['white'],M['shingle'],M['tglass']],town);o.location=(0,0,-400);return o,w,dp
HS=[house('h0',10,9,5.8,3.2),house('h1',12,8,2.9,2.8),house('h2',9,11,5.8,3.8)]
# trees
def tree(name,seed,h,spread,nleaf,ls,m='leaf'):
    r=random.Random(seed);nr=np.random.default_rng(seed);t=Tubes();tips=[]
    def br(p,d,L,rad,lv):
        pts=[Vector(p)];d=Vector(d).normalized();k=5
        for i in range(k):
            d=(d+Vector((r.gauss(0,.10),r.gauss(0,.10),r.gauss(.06,.06)))).normalized();pts.append(pts[-1]+d*L/k)
        t.add(pts,[rad*(1-.55*i/k) for i in range(k+1)],7 if lv<2 else 4)
        if lv>=2:tips.extend(pts[2:])
        if lv==3:return
        n=(5,4,4)[lv]
        for i in range(n):
            j=r.randint(2,5) if lv else r.randint(3,5);a=2*math.pi*(i+r.random()*.5)/n;ti=r.uniform(.5,1.05)*spread;q_=Vector((math.cos(a)*ti,math.sin(a)*ti,r.uniform(.45,.95)));nd=(d*.55+q_).normalized();br(pts[j],nd,L*r.uniform(.55,.78),rad*.52,lv+1)
        if lv==0:br(pts[-1],d,L*.6,rad*.45,1)
    br((0,0,0),(0,0,1),h*.36,h*.018,0);o1=t.make(name+'_w',[M['bark']],town)
    T=np.array([tuple(x) for x in tips]);c=T[nr.integers(0,len(T),nleaf)]+nr.normal(0,.030*h,(nleaf,3))
    a=nr.normal(size=(nleaf,3));a/=np.linalg.norm(a,axis=1)[:,None];b=np.cross(a,nr.normal(size=(nleaf,3))+[0,0,.8]);b/=np.linalg.norm(b,axis=1)[:,None];s_=ls*nr.uniform(.6,1.25,(nleaf,1))
    V=np.stack([c-a*s_,c+b*s_*.5,c+a*s_,c-b*s_*.5],1).reshape(-1,3);uv=np.repeat(nr.random((nleaf,2)),4,0)
    o2=mesh(name+'_l',V,np.arange(nleaf*4).reshape(nleaf,4),uv,[M[m]],col=town)
    for o in(o1,o2):o.location=(0,0,-400)
    return o1,o2
TR=[tree('t0',3,8.5,.9,16000,.13),tree('t1',8,9.5,.75,16000,.14),tree('t2',21,7,1.0,13000,.13)]
TF=[tree('tf0',5,10,.95,3200,.34),tree('tf1',6,12,.8,3600,.36)]
def plant(T,x,y,s_,rz,col=town):return [inst(o,(x,y,0),rz,s_,col) for o in T]
PLANTED=[]
r=random.Random(77)
# blocks
def in_lot(x0,y0,x1,y1):return x1>-14.05 and x0<11 and y1>-9.2 and y0<9.0
def put(o,w,dp,x,y,rz):
    ca,sa=math.cos(rz),math.sin(rz);xs=[x+ca*a-sa*b for a,b in((0,0),(w,0),(w,dp),(0,dp))];ys=[y+sa*a+ca*b for a,b in((0,0),(w,0),(w,dp),(0,dp))];return min(xs),min(ys),max(xs),max(ys)
for i in range(-4,4):
    for j in range(-4,6):
        x0,y0=OX+i*(BX+ST),OY+j*(BY+ST);x1,y1=x0+BX,y0+BY;core=max(abs(i),abs(j-.5))<2.2
        ours=(i==0 and j==0)
        if ours:
            arc=[(11.4+3.5*math.cos(math.radians(a_)),-9.5+3.5*math.sin(math.radians(a_))) for a_ in range(-90,1,10)]
            plate([(x0,y0)]+arc+[(x1,y1),(10.875,y1),(10.875,8.675)]+[hero(UT-k*UT/60,0) for k in range(61)]+[(x0,-9)],0,.15,'walk','sw')
            plate([(x0,-9),(x0+4,-9),(x0+4,y1-4),(10.875,y1-4),(10.875,y1),(x0,y1)],0,.15,'walk','sw')
            plate([(x0+4,-9),(-14.05,-9),(-14.05,8.7),(10.875,8.7),(10.875,y1-4),(x0+4,y1-4)],.05,.14,'asphalt','yd')
        else:
            plate(rrect(x0,y0,x1,y1,3.5),0,.15,'walk','sw')
            plate([(x0+4,y0+4),(x1-4,y0+4),(x1-4,y1-4),(x0+4,y1-4)],.1,.17,'asphalt' if core else 'lawn','yd')
        park=(i in(0,1) and j==-1)
        if park:
            plate([(x0+4,y0+4),(x1-4,y0+4),(x1-4,y1-4),(x0+4,y1-4)],.1,.19,'lawn','green')
            for a_,b_ in(((x0+4,y0+8),(x1-6,y1-6)),((x0+4,y1-10),(x1-6,y0+6))):
                pq_=Q();pq_.beam((*a_,.17),(*b_,.17),2.2,.06);pq_.make('path',[M['walk']],town)
            for _ in range(46):
                X,Y=r.uniform(x0+6,x1-6),r.uniform(y0+6,y1-6)
                if min(math.hypot(X-px__,Y-py__) for px__,py__ in PATHXY)<11 or Y>-39-abs(X-10)*.12:continue
                plant(r.choice(TR),X,Y,r.uniform(.75,1.1),r.random()*6.3)
            continue
        rows=[(x0+4,y0+4,1,0,BX-8),(x1-4,y0+4,0,1,BY-8),(x1-4,y1-4,-1,0,BX-8),(x0+4,y1-4,0,-1,BY-8)]
        for k,(px_,py_,ax,ay,L) in enumerate(rows):
            u=0 if k%2==0 else 21
            end=L if k%2==0 else L-21
            while u<end-7:
                if core:
                    corner=k%2==0 and (u<1 or u>end-20);o,w_,dp_=r.choice([PR[2],PR[5],PR[7]] if corner and not ours else PR[:7] if not ours else [PR[2],PR[5]] if (k==1 and u<30) or (k==0 and u>30) else PR[:4]+PR[5:7])
                    if u+w_>end:
                        o,w_,dp_=PR[1]
                        if u+w_>end:break
                    gap=0 if r.random()<.86 else r.uniform(3,7)
                    if ours and k==0:   # row left of the lot must end at the party wall
                        if u+w_>51.0:
                            w2=51.05-u
                            if w2>5:k_=inst(o,(px_+u,py_,.15),0,(w2/w_,1,1),town)
                            break
                        gap=0
                    if ours and k==1 and py_+u<13.5:u=26.8
                else:
                    o,w_,dp_=r.choice(HS);gap=r.uniform(4,8)
                sb=0 if core else 5
                X,Y=px_+ax*u-ay*sb,py_+ay*u+ax*sb;rz=math.atan2(ay,ax)
                if not(ours and in_lot(*put(o,w_,dp_,X,Y,rz))):inst(o,(X,Y,.15),rz,1,town)
                u+=w_+gap
            # street trees and lamps
            for u in np.arange(6,L,11.5 if core else 14):
                X,Y=px_+ax*u+ay*2.9,py_+ay*u-ax*2.9;near=math.hypot(X-10,Y+7)<75
                if ours and -15<X<16 and Y<12:
                    if k in(0,1):PLANTED.append((X,Y,r.random()))
                    continue
                if math.hypot(X-24,Y+24)<9:continue
                if r.random()<.8:plant(r.choice(TR) if near else r.choice(TF),X,Y,r.uniform(.6,.95) if core else r.uniform(.8,1.2),r.random()*6.3)
        if not core:
            for _ in range(16):plant(r.choice(TF),r.uniform(x0+16,x1-16),r.uniform(y0+16,y1-16),r.uniform(.8,1.3),r.random()*6.3)
for _ in range(900):
    a=r.random()*6.283;d_=r.uniform(430,1500);x,y=math.cos(a)*d_,math.sin(a)*d_;s_=r.uniform(1.2,2.2)*(1+d_/1500);plant(r.choice(TF),x,y,s_,r.random()*6.3)
# lot
LOT=mesh('lot',*(lambda n:([( -14+25.2*i/n,-9+18*j/n,.05+.10*(math.sin(i*.37)*math.cos(j*.29)+math.sin(i*.13+j*.21))*.35+random.Random(i*999+j).uniform(-.02,.02)) for j in range(n+1) for i in range(n+1)],np.array([(j*(n+1)+i,j*(n+1)+i+1,(j+1)*(n+1)+i+1,(j+1)*(n+1)+i) for j in range(n) for i in range(n)])))(90),None,[M['dirt']],smooth=True,col=site)
LOT.location.z=0
# weeds and grass, one quad per blade
def blades(name,n,hmin,hmax,wid,m,seed,cl):
    g=np.random.default_rng(seed);cx=g.uniform(-13.8,11,(cl,1));cy=g.uniform(-8.9,8.8,(cl,1));k=g.integers(0,cl,n);sp_=g.uniform(.12,.7,(cl,1))[k]
    p=np.concatenate([cx[k]+g.normal(0,1,(n,1))*sp_,cy[k]+g.normal(0,1,(n,1))*sp_],1);h=(g.uniform(hmin,hmax,(cl,1))[k]*g.uniform(.45,1.1,(n,1)))[:,0];a=g.uniform(0,6.283,n);l=g.normal(0,.28,(n,2))*h[:,None]
    ok=(p[:,0]>-13.9)&(p[:,0]<10.9)&(p[:,1]>-8.9)&(p[:,1]<8.9);p,h,a,l=p[ok],h[ok],a[ok],l[ok];n=len(p);w=wid*g.uniform(.6,1.3,n);dx,dy=np.cos(a)*w,np.sin(a)*w;z=np.full(n,.03)
    V=np.stack([np.stack([p[:,0]-dx,p[:,1]-dy,z],1),np.stack([p[:,0]+dx,p[:,1]+dy,z],1),np.stack([p[:,0]+l[:,0]+dx*.15,p[:,1]+l[:,1]+dy*.15,z+h],1),np.stack([p[:,0]+l[:,0]-dx*.15,p[:,1]+l[:,1]-dy*.15,z+h],1)],1).reshape(-1,3)
    return mesh(name,V,np.arange(n*4).reshape(n,4),np.repeat(g.random((n,2)),4,0),[M[m]],col=site)
GR=[blades('gr1',90000,.10,.34,.006,'grassm',1,900),blades('gr2',42000,.35,.95,.007,'weed',2,170)]
# street furniture
q=Q()
def stripe(x0,y0,x1,y1,m):q.quad((x0,y0,.008),(x1,y0,.008),(x1,y1,.008),(x0,y1,.008),m=m)
for y in np.arange(-22.4,-13.6,1.15):stripe(9.0,y,12.2,y+.6,0);stripe(27.4,y,30.6,y+.6,0)
for x in np.arange(15.5,24.6,1.15):stripe(x,-11.9,x+.6,-8.7,0);stripe(x,-27.2,x+.6,-24,0)
for x in np.arange(-150,6,.01+7):stripe(x,-18.1,x+3,-17.95,1)
for x in np.arange(34,150,7):stripe(x,-18.1,x+3,-17.95,1)
for y in np.arange(-6,150,7):stripe(19.83,y,19.98,y+3,1)
for y in np.arange(-150,-32,7):stripe(19.83,y,19.98,y+3,1)
q.make('marks',[M['paint'],M['ypaint']],town)
t=Tubes();t.add([(0,0,.1),(0,0,.5),(0,0,3.6)],[.11,.075,.045],10);t.add([(0,0,3.55),(0,0,3.68)],[.09,.13],10);LP=t.make('lamppost',[M['metal']],town);LP.location=(0,0,-400)
bpy.ops.mesh.primitive_uv_sphere_add(segments=16,ring_count=10,radius=.19);GL=bpy.context.object;GL.data.materials.append(M['street_lamp']);GL.location=(0,0,-400)
LAMPS=[(-22,-12.2),(-8.5,-12.2),(7.6,-12.3),(14.2,-5.2),(14.1,5.5),(14.1,20),(-36,-12.2),(-50,-12.2),(14.1,36),(-22,-23.8),(-4,-23.8),(12.4,-24.5),(25.8,-10),(25.8,8),(25.8,26),(-42,-23.8)]
for x,y in LAMPS:inst(LP,(x,y,.12),col=town);inst(GL,(x,y,3.9),col=town)
# cars
def car():
    prof=[(-2.2,.35,.62),(-2.15,.30,.92),(-1.5,.28,1.0),(-.95,.26,1.02),(.75,.26,.98),(1.75,.28,.86),(2.15,.30,.72),(2.22,.36,.55)]
    import bmesh
    V=[];F_=[]
    for x,z0,z1 in prof:
        w=.88 if abs(x)<1.8 else .80;V+=[(x,-w,z0),(x,-w*1.02,(z0+z1)/2),(x,-w*.93,z1),(x,w*.93,z1),(x,w*1.02,(z0+z1)/2),(x,w,z0)]
    for i in range(len(prof)-1):
        for k in range(6):F_.append((i*6+k,i*6+(k+1)%6,(i+1)*6+(k+1)%6,(i+1)*6+k))
    F_+= [tuple(range(5,-1,-1)),tuple(range(len(V)-6,len(V)))]
    o=mesh('carbody',V,F_,None,[M['carp']],smooth=True,col=town)
    gp=[(-1.75,.98,.72),(-1.05,1.42,.60),(.15,1.45,.60),(.95,.97,.74)];V=[];F_=[]
    for x,z,w in gp:V+=[(x,-w,z),(x,w,z)]
    V+=[(x,-w*1.13,.93) for x,z,w in gp]+[(x,w*1.13,.93) for x,z,w in gp];F_=[(0,1,3,2),(2,3,5,4),(4,5,7,6),(8,0,2,9),(9,2,4,10),(10,4,6,11),(1,12,13,3),(3,13,14,5),(5,14,15,7)]
    g=mesh('carglass',V,F_,None,[M['carg']],col=town)
    q=Q();q.box(-1.0,-.60,1.415,.12,.60,1.465,0);top=q.make('cartop',[M['carp']],town)
    t=Tubes()
    for x in(-1.35,1.38):
        for y in(-.86,.70):t.add([(x,y,.33),(x,y+.18,.33)],.33,20);t.add([(x,y-.005,.33),(x,y+.185,.33)],.2,16,1);t.add([(x,y+.0,.33),(x,y+.001,.33)],[.0,.33],20);t.add([(x,y+.18,.33),(x,y+.181,.33)],[.33,0],20)
    w=t.make('wheels',[M['rubber'],M['steel']],town)
    for k in(o,):
        b=k.modifiers.new('b','BEVEL');b.width=.09;b.segments=3;b.limit_method='ANGLE'
    b=g.modifiers.new('b','BEVEL');b.width=.03;b.segments=2
    for k in(o,g,top,w):k.location=(0,0,-400)
    return(o,g,top,w)
CAR=car()
def parked(x,y,rz):
    m=[inst(o,(x,y,0),rz,1,town) for o in CAR];s_=r.random();return m
for o in CAR[:1]:
    for md in o.modifiers:pass
def cars():
    dg=bpy.context.evaluated_depsgraph_get()
    for o in CAR:
        me=D.meshes.new_from_object(o.evaluated_get(dg));o.modifiers.clear();o.data=me
bpy.context.view_layer.update();cars()
for x in list(np.arange(-60,-18,6.2))+list(np.arange(34,90,6.4)):
    if r.random()<.7:parked(x+r.uniform(-.3,.3),-14.2,0)
for x in list(np.arange(-70,8,6.2)):
    if r.random()<.6:parked(x+r.uniform(-.3,.3),-21.8,math.pi)
for y in list(np.arange(14,60,6.2)):
    if r.random()<.7:parked(16.1,y,math.pi/2)
    if r.random()<.6:parked(23.7,y-14,-math.pi/2)
# landmarks: water tower and steeple
t=Tubes();
for a in range(6):x,y=math.cos(a*math.pi/3),math.sin(a*math.pi/3);t.add([(x*6,y*6,0),(x*4.2,y*4.2,27)],.28,8)
t.add([(0,0,0),(0,0,27)],.6,10)
for z in(9,18):t.add([(math.cos(a*math.pi/3)*(6-z*.067),math.sin(a*math.pi/3)*(6-z*.067),z) for a in range(7)],.14,6)
t.add([(0,0,24.5),(0,0,26),(0,0,28),(0,0,34),(0,0,36.5),(0,0,38.5),(0,0,39)],[.8,3.6,5.6,5.6,4.6,2,.1],28,1);WT=t.make('watertower',[M['steel'],M['white']],town);WT.location=(-150,118,0)
q=Q();q.box(0,0,0,7,7,20,0);
for a_,b_ in(((-.5,-.5),(7.5,-.5)),((7.5,-.5),(7.5,7.5)),((7.5,7.5),(-.5,7.5)),((-.5,7.5),(-.5,-.5))):q.quad((*a_,20),(*b_,20),(3.5,3.5,38),(3.5,3.5,38),m=1)
SP=q.make('steeple',[M['twall'],M['shingle']],town);SP.location=(-92,150,0)
# hills
n=220;Vh=[];rings=[(1700,-20),(2100,60),(2700,150),(3300,120),(3900,-40)]
nz_=lambda a,k:sum(math.sin(a*f+p)*w_ for f,p,w_ in((3,1.1+k,.35),(7,2.3*k+.4,.22),(13,.7+k,.12),(29,k*1.7,.06)))
for k,(rd,h) in enumerate(rings):
    for i in range(n):a=2*math.pi*i/n;Vh.append((math.cos(a)*rd,math.sin(a)*rd,h*(1+nz_(a,k*.35)) if h>0 else h))
Fh=np.array([(k*n+i,k*n+(i+1)%n,(k+1)*n+(i+1)%n,(k+1)*n+i) for k in range(len(rings)-1) for i in range(n)]);mesh('hills',Vh,Fh,None,[M['hill']],smooth=True,col=town)
# trees planted at the end in front of the new building
NEWT=[]
for k,(x,y,s_) in enumerate(PLANTED):
    if math.hypot(x-10,y+8)<4.4 :continue
    NEWT.append((plant(TR[k%3],x,y,1,s_*6.3,site),.62+.2*s_))
PLQ=Q()
for x,y,_ in PLANTED:PLQ.box(x-.7,y-.7,.14,x+.7,y+.7,.17,0)
PLQ.make('pits',[M['dirt']],site)

GH=Matrix.Translation((0,0,0))
def ghost():
    # find the wall that faces the lot from the north
    best=None
    for o in town.objects:
        if o.data in [p[0].data for p in PR] and o.location.z>-1 and 5<o.location.x<12 and 9<o.location.y<20 and abs(o.rotation_euler.z-math.pi/2)<.01:best=o
    if best:
        best.data=P2B[0].data
        y=best.location.y;x1=best.location.x
        text('Next,',3.1,'dela','ghost',(x1-9.6,0,10.4),Matrix.Translation((0,y-.06,0)),extr=.002,col=site);text('please.',3.1,'dela','ghost',(x1-9.6,0,7.2),Matrix.Translation((0,y-.06,0)),extr=.002,col=site);print('ghost',best.location,best.data.name)
ghost()
