exec(open('/home/claude/film/scene.py').read())
import bmesh,time,sys,os,json
FZ=LV[1]+.012;TZ=FZ+.75          # floor and table-top heights on the second floor
SETS={}
class Set:
    """a group of objects shown for some pictures only"""
    def __init__(s,name):s.c=D.collections.new('set_'+name);S.collection.children.link(s.c);SETS[name]=s;s.n=name
def texmat(name,file,rough=.7,trans=.0,emit=0,coat=0,bump=.10):
    @mat(name,haze=False)
    def f(n):
        t=n.n('TexImage');t.image=D.images.load(f'/home/claude/film/tex/{file}.png',check_existing=True);n.set(t.inputs[0],n.uv());P=n.pos()
        d=n.pbr(t.outputs[0],rough,normal=n.bump(n.noise(P,28,3,.5),bump,.004) if bump else None,spec=.3,coat=coat,**({'emit':t.outputs[0],'es':val(n,'E_'+name,0)} if emit else {}))
        if trans:
            tr=n.n('BsdfTranslucent');n.set(tr.inputs[0],t.outputs[0]);d=n.mixs(trans,d,tr.outputs[0])
        return d
    return M[name]
for k in('plan','rfp','score','letter','note','week','cert','check','form','contract','ticket'):texmat('t_'+k,k,trans=.12)
texmat('t_screen','screen',.35,emit=1,bump=0);texmat('t_serving','serving',.35,emit=1,bump=0)
def simple(name,col,rough=.5,metal=0,spec=.5,coat=0,nb=0,ns=30):
    @mat(name,haze=False)
    def f(n):
        P=n.pos();b=n.noise(P,ns,4,.6)
        c=n.mix(1,col,n.ramp(b,[(.3,.86),(.7,1.08)]),'MULTIPLY') if nb else col
        return n.pbr(c,rough,metal,normal=n.bump(b,nb,.004) if nb else None,spec=spec,coat=coat)
    return M[name]
@mat('oak',haze=False)
def f(n):
    P=n.pos();s=n.sep(P);pl=n.m('FLOOR',n.m('DIVIDE',s[1],.14));r=n.white(n.comb(pl,3,1))
    w=n.noise(n.comb(n.m('ADD',n.m('MULTIPLY',s[0],1.1),n.m('MULTIPLY',r,40)),n.m('MULTIPLY',s[1],19),n.m('MULTIPLY',r,9)),1.6,6,.62,1.1);w2=n.noise(n.comb(n.m('MULTIPLY',s[0],6),n.m('MULTIPLY',s[1],160),r),1,3,.6)
    c=n.ramp(w,[(.28,(.20,.095,.038)),(.5,(.36,.195,.085)),(.74,(.50,.30,.145))]);c=n.mix(1,c,n.ramp(r,[(0,.80),(1,1.12)]),'MULTIPLY');c=n.mix(.45,c,n.ramp(w2,[(.3,.6),(.7,1.15)]),'MULTIPLY')
    gap=n.m('LESS_THAN',n.m('PINGPONG',s[1],.07),.0011);c=n.mix(gap,c,(.03,.015,.008))
    return n.pbr(c,n.ramp(w2,[(.3,.42),(.7,.30)]),normal=n.bump(n.m('SUBTRACT',w2,n.m('MULTIPLY',gap,3)),.12,.002),spec=.45,coat=.12)
@mat('floorw',haze=False)
def f(n):
    P=n.pos();s=n.sep(P);pl=n.m('FLOOR',n.m('DIVIDE',s[1],.18));r=n.white(n.comb(pl,7,1));w=n.noise(n.comb(n.m('ADD',n.m('MULTIPLY',s[0],1.0),n.m('MULTIPLY',r,30)),n.m('MULTIPLY',s[1],14),r),1.4,5,.6,.8)
    c=n.mix(1,n.ramp(w,[(.3,(.105,.055,.026)),(.7,(.25,.145,.075))]),n.ramp(r,[(0,.75),(1,1.15)]),'MULTIPLY');gap=n.m('LESS_THAN',n.m('PINGPONG',s[1],.09),.002);return n.pbr(n.mix(gap,c,(.01,.006,.004)),.42,normal=n.bump(w,.1,.004),spec=.4)
@mat('wall',haze=False)
def f(n):
    b=n.noise(n.pos(),40,4,.6);return n.pbr((.66,.62,.55),.9,normal=n.bump(b,.12,.003))
@mat('inkwall',haze=False)
def f(n):
    b=n.noise(n.pos(),40,4,.6);return n.pbr((.026,.032,.20),.72,normal=n.bump(b,.12,.003))
simple('ceramic',(.80,.78,.72),.22,coat=.5);simple('ceramic_i',(.022,.028,.19),.22,coat=.5);simple('ceramic_y',(.90,.62,.05),.25,coat=.4)
simple('hat',(.93,.60,.02),.33,coat=.35);simple('pencil',(.86,.48,.02),.4);simple('graphite',(.04,.04,.045),.45);simple('eraser',(.85,.30,.32),.8);simple('rawwood',(.62,.42,.24),.7)
simple('brassy',(.80,.55,.24),.24,1);simple('chrome',(.75,.76,.78),.16,1);simple('blackp',(.018,.019,.022),.42);simple('redp',(.62,.04,.022),.34,coat=.4);simple('coffee',(.028,.012,.006),.08)
simple('alu',(.62,.63,.65),.34,.9);simple('kraft',(.44,.29,.16),.85,nb=.2);simple('pwhite',(.86,.85,.81),.75);simple('pcream',(.80,.76,.66),.8);simple('leafy',(.05,.13,.035),.45);simple('terra',(.45,.17,.09),.8,nb=.3)
for i,c in enumerate(((.022,.028,.19),(.55,.045,.025),(.85,.60,.05),(.10,.22,.15),(.70,.66,.56),(.30,.17,.10),(.16,.20,.42),(.45,.45,.44))):simple(f'book{i}',c,.6,nb=.1,ns=80)
@mat('bulb',haze=False)
def f(n):return n.pbr((.9,.88,.82),.4,emit=(1,.74,.46),es=val(n,'bulb',0))
# ---------------- modelling helpers
def put_mat(o,m,col,mx=None):
    for k in(m if isinstance(m,(list,tuple)) else [m]):o.data.materials.append(M[k])
    for c in list(o.users_collection):c.objects.unlink(o)
    col.objects.link(o)
    if mx is not None:o.matrix_world=mx
    return o
def T(x,y,z=0,rz=0,rx=0,ry=0):return Matrix.Translation((x,y,z))@Matrix.Rotation(math.radians(rz),4,'Z')@Matrix.Rotation(math.radians(rx),4,'X')@Matrix.Rotation(math.radians(ry),4,'Y')
def rbox(st,w,d,h,m,mx,r=.004,seg=3,z0=0):
    bm=bmesh.new();bmesh.ops.create_cube(bm,size=1)
    for v in bm.verts:v.co=Vector((v.co.x*w,v.co.y*d,(v.co.z+.5)*h+z0))
    if r:bmesh.ops.bevel(bm,geom=bm.edges[:],offset=min(r,w*.45,d*.45,h*.45),segments=seg,profile=.5,affect='EDGES')
    me=D.meshes.new('rbox');bm.to_mesh(me);bm.free();me.polygons.foreach_set('use_smooth',[True]*len(me.polygons));o=D.objects.new('rbox',me);bpy.context.scene.collection.objects.link(o);me.set_sharp_from_angle(angle=math.radians(38));return put_mat(o,m,st.c,mx)
def lathe(st,prof,m,mx,seg=48,mi=None):
    V=[];Fq=[];k=len(prof)
    for i in range(seg):
        a=2*math.pi*i/seg;V+=[(r*math.cos(a),r*math.sin(a),z) for r,z in prof]
    for i in range(seg):
        for j in range(k-1):a=i*k+j;b=((i+1)%seg)*k+j;Fq.append((a,b,b+1,a+1))
    me=D.meshes.new('lathe');me.from_pydata(V,[],Fq);me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    if mi:me.polygons.foreach_set('material_index',[mi[j] for i in range(seg) for j in range(k-1)])
    o=D.objects.new('lathe',me);bpy.context.scene.collection.objects.link(o);me.validate();me.set_sharp_from_angle(angle=math.radians(42));return put_mat(o,m,st.c,mx)
def tubeo(st,pts,r,m,mx,sides=14):
    t=Tubes();t.add(pts,r,sides);o=mesh('tube',t.V,np.array(t.F),None,[M[m]],smooth=True,col=st.c);o.matrix_world=mx;return o
def sheet(st,w,h,m,mx,curl=.0,cz=.0,z=.0006,nx=14,ny=14,seed=1,back='pwhite'):
    """a sheet of paper lying flat, local x across, y up the page, slightly curled corners"""
    r=random.Random(seed);a1,a2=r.uniform(0,6),r.uniform(0,6);V=[];uv=[]
    for j in range(ny+1):
        for i in range(nx+1):
            u,v=i/nx,j/ny;q=curl*(max(0,abs(u-.5)*2-.55)**2*(1+.6*math.sin(a1+v*3))+max(0,abs(v-.5)*2-.6)**2*(1+.5*math.sin(a2+u*4)))+.0005*(math.sin(u*5+a1)*math.sin(v*4+a2)+1);V.append(((u-.5)*w,(v-.5)*h,z+q+cz))
    Fq=np.array([(j*(nx+1)+i,j*(nx+1)+i+1,(j+1)*(nx+1)+i+1,(j+1)*(nx+1)+i) for j in range(ny) for i in range(nx)]);uv=[((k%(nx+1))/nx,(k//(nx+1))/ny) for f_ in Fq for k in f_]
    o=mesh('sheet',V,Fq,uv,[M[m]],smooth=True,col=st.c);o.matrix_world=mx;return o
def stack(st,w,h,n,mx,m='pwhite',seed=3,top=None,jig=.004,th=.00045):
    r=random.Random(seed);q=Q();z=0;k=0
    while k<n:
        g=r.randint(3,9);t_=th*g;dx,dy,a=r.gauss(0,jig),r.gauss(0,jig),r.gauss(0,.8);q.box(-w/2,-h/2,z,w/2,h/2,z+t_*.9,0,Matrix.Translation((dx,dy,0))@Matrix.Rotation(math.radians(a),4,'Z'));z+=t_;k+=g
    o=q.make('stack',[M[m]],st.c);o.matrix_world=mx
    if top:sheet(st,w,h,top,mx@Matrix.Translation((0,0,z)),curl=.004,seed=seed)
    return z
def mug(st,mx,m='ceramic',fill=.8):
    R0=.041;H=.095;lathe(st,[(0,0),(R0-.006,0),(R0-.001,.003),(R0,.010),(R0,H-.003),(R0-.0015,H),(R0-.003,H-.001),(R0-.0045,H-.005),(R0-.0045,.008),(0,.006)],m,mx,56)
    pts=[(R0-.003+ .031*math.sin(a)*1.0,0,.050+.029*math.cos(a)) for a in np.linspace(.05,math.pi-.05,18)];tubeo(st,pts,.0055,m,mx,12)
    lathe(st,[(0,H*fill),(R0-.0045,H*fill)],'coffee',mx,40)
def pencil(st,mx,L=.17):
    V=[];
    t=Tubes();t.add([(0,0,0),(L,0,0)],.0036,6);o=mesh('pencil',t.V,np.array(t.F),None,[M['pencil']],col=st.c);o.matrix_world=mx
    t=Tubes();t.add([(L,0,0),(L+.014,0,0)],[.0036,.0012],12);o=mesh('ptip',t.V,np.array(t.F),None,[M['rawwood']],smooth=True,col=st.c);o.matrix_world=mx
    t=Tubes();t.add([(L+.014,0,0),(L+.0195,0,0)],[.0012,.0002],10);o=mesh('plead',t.V,np.array(t.F),None,[M['graphite']],smooth=True,col=st.c);o.matrix_world=mx
    t=Tubes();t.add([(-.011,0,0),(0,0,0)],.0039,14);o=mesh('pfer',t.V,np.array(t.F),None,[M['chrome']],smooth=True,col=st.c);o.matrix_world=mx
    t=Tubes();t.add([(-.019,0,0),(-.0188,0,0),(-.011,0,0)],[.0,.0034,.0036],12);o=mesh('perase',t.V,np.array(t.F),None,[M['eraser']],smooth=True,col=st.c);o.matrix_world=mx
def pen(st,mx,m='ceramic_i'):
    t=Tubes();t.add([(0,0,0),(.001,0,0),(.098,0,0),(.120,0,0)],[.0,.0046,.0052,.0044],16);o=mesh('pen',t.V,np.array(t.F),None,[M[m]],smooth=True,col=st.c);o.matrix_world=mx
    t=Tubes();t.add([(.120,0,0),(.121,0,0),(.136,0,0),(.139,0,0)],[.0044,.0046,.0016,.0004],16);o=mesh('nib',t.V,np.array(t.F),None,[M['brassy']],smooth=True,col=st.c);o.matrix_world=mx
    rbox(st,.036,.0024,.0012,'brassy',mx@Matrix.Translation((.022,0,.0058)),.0005)
def hardhat(st,mx,m='hat'):
    V=[];F_=[];n1,n2=56,16;a,b,h=.108,.132,.118
    for j in range(n2+1):
        p=j/n2*math.pi/2;cr=math.cos(p)**.82;z=h*math.sin(p)
        for i in range(n1):
            q=2*math.pi*i/n1;x,y=math.cos(q)*a*cr,math.sin(q)*b*cr;rib=.0045*(max(0,1-abs(x)/.016)**.5 if abs(x)<.016 else 0)+.003*sum(max(0,1-abs(abs(x)-.043)/.009)**.5 for _ in(0,) if abs(abs(x)-.043)<.009);V.append((x*(1+rib*3),y*(1+rib*3),z+rib*math.sin(p)**.6*1.2+.012))
    for j in range(n2):
        for i in range(n1):F_.append((j*n1+i,j*n1+(i+1)%n1,(j+1)*n1+(i+1)%n1,(j+1)*n1+i))
    o=len(V)
    for k,(w,dz) in enumerate(((1.0,.0),(1.0,.0055),(1.17,.0025),(1.175,-.0005),(1.0,-.0035))):
        for i in range(n1):
            q=2*math.pi*i/n1;br=1+(w-1)*(.42+1.45*max(0,-math.sin(q))**2);V.append((math.cos(q)*a*br,math.sin(q)*b*br,.012+dz-(.010*max(0,-math.sin(q))**2 if w>1.1 else 0)))
    for k in range(4):
        for i in range(n1):F_.append((o+k*n1+i,o+k*n1+(i+1)%n1,o+(k+1)*n1+(i+1)%n1,o+(k+1)*n1+i))
    me=D.meshes.new('hat');me.from_pydata(V,[],F_);me.polygons.foreach_set('use_smooth',[True]*len(me.polygons));ob=D.objects.new('hat',me);bpy.context.scene.collection.objects.link(ob);put_mat(ob,m,st.c,mx);md=ob.modifiers.new('s','SUBSURF');md.levels=1;md.render_levels=2
    dc_=texmat('t_dec','photo') if 't_dec' not in M else M['t_dec']
def rolled(st,mx,L=.62,r0=.021,m='pcream'):
    t=[];V=[];n=70
    for i in range(n+1):
        a=i/n*math.pi*2*2.6;r=r0*(.62+.38*i/n);V+=[(0,r*math.cos(a),r*math.sin(a)+r0),(L,r*math.cos(a),r*math.sin(a)+r0)]
    Fq=np.array([(2*i,2*i+1,2*i+3,2*i+2) for i in range(n)]);o=mesh('roll',V,Fq,None,[M[m]],smooth=True,col=st.c);o.matrix_world=mx
    for x in(.17,.45):
        t=Tubes();t.add([(x,r0*1.03*math.cos(a),r0*1.03*math.sin(a)+r0) for a in np.linspace(0,2*math.pi,30)],.0016,6);o=mesh('band',t.V,np.array(t.F),None,[M['redp']],smooth=True,col=st.c);o.matrix_world=mx
def stampo(st,mx,m='rawwood',h=1,base='blackp'):
    lathe(st,[(0,.020),(.013,.020),(.0125,.026),(.0085,.034),(.0075,.046),(.011,.060),(.0165,.072),(.0175,.082),(.0135,.092),(.006,.096),(0,.0965)],m,mx@Matrix.Scale(h,4),32);rbox(st,.058*h,.026*h,.014*h,m,mx@Matrix.Translation((0,0,.006)),.002);rbox(st,.054*h,.022*h,.0062*h,'redp',mx,.0008)
def bell(st,mx):
    lathe(st,[(0,0),(.043,0),(.044,.002),(.043,.006),(.0,.0062)],'blackp',mx);lathe(st,[(.0385,.0095),(.0392,.0105),(.037,.020),(.030,.031),(.018,.0385),(.006,.041),(0,.0412)],'brassy',mx,64);lathe(st,[(.003,.040),(.003,.047),(.0062,.048),(.0066,.051),(.004,.053),(0,.0533)],'brassy',mx,24)
def lampo(st,mx,on=True):
    lathe(st,[(0,0),(.075,0),(.078,.004),(.076,.013),(.012,.018),(0,.018)],'blackp',mx,56);tubeo(st,[(0,0,.015),(0,0,.05),(-.10,0,.27)],.006,'brassy',mx);tubeo(st,[(-.10,0,.27),(.10,0,.43)],.006,'brassy',mx);lathe(st,[(0,-.012),(.011,-.012),(.011,.012),(0,.012)],'brassy',mx@Matrix.Translation((-.10,0,.27))@Matrix.Rotation(math.pi/2,4,'X'),20)
    hd=mx@Matrix.Translation((.115,0,.435))@Matrix.Rotation(math.radians(24),4,'Y');lathe(st,[(.074,-.085),(.070,-.079),(.052,-.030),(.026,.004),(.018,.022),(.012,.030),(0,.031)],'blackp',hd,56);lathe(st,[(.072,-.0845),(.050,-.032),(.024,.001),(0,.002)],'ceramic',hd,56)
    lathe(st,[(0,-.062),(.012,-.060),(.022,-.046),(.022,-.036),(.013,-.018),(0,-.012)],'bulb',hd,28)
def book(st,w,d,h,mx,i):
    m=f'book{i%8}';q=Q();q.box(-w/2+.003,-d/2+.004,.002,w/2-.004,d/2-.004,h-.002,0);o=q.make('pages',[M['pcream']],st.c);o.matrix_world=mx
    rbox(st,w,d,.0024,m,mx,.0008,1);rbox(st,w,d,.0024,m,mx@Matrix.Translation((0,0,h-.0024)),.0008,1);rbox(st,.0035,d,h,m,mx@Matrix.Translation((-w/2,0,0)),.0014,2)
def plant(st,mx,s=1,n=46,seed=2):
    r=random.Random(seed);mx=mx@Matrix.Scale(s,4);lathe(st,[(0,0),(.045,0),(.048,.004),(.060,.098),(.066,.099),(.067,.118),(.060,.119),(.058,.105),(0,.103)],'terra',mx);V=[];F_=[]
    for i in range(n):
        a=r.uniform(0,6.28);L=r.uniform(.11,.23);el=r.uniform(.5,1.45);w=r.uniform(.013,.022);p=Vector((math.cos(a)*.02,math.sin(a)*.02,.10));d=Vector((math.cos(a)*math.cos(el),math.sin(a)*math.cos(el),math.sin(el)));sd=Vector((-math.sin(a),math.cos(a),0));o=len(V)
        for k in range(8):
            t=k/7;d=(d+Vector((0,0,-.085))).normalized();p=p+d*L/7;ww=w*math.sin(math.pi*min(1,t*.92+.08))**.7;up=sd.cross(d)*ww*.35;V+=[tuple(p-sd*ww+up),tuple(p),tuple(p+sd*ww+up)]
            if k:b=o+k*3;F_+=[(b-3,b-2,b+1,b),(b-2,b-1,b+2,b+1)]
    o=mesh('leaves',V,F_,None,[M['leafy']],smooth=True,col=st.c);o.matrix_world=mx
def laptop(st,mx,ang=108):
    rbox(st,.32,.22,.012,'alu',mx,.005,4);rbox(st,.27,.10,.0006,'blackp',mx@Matrix.Translation((0,.035,.012)),.0002,1);rbox(st,.10,.062,.0004,'alu',mx@Matrix.Translation((0,-.068,.012)),.0001,1)
    lid=mx@Matrix.Translation((0,.108,.012))@Matrix.Rotation(math.radians(180-ang),4,'X')@Matrix.Rotation(math.pi,4,'Z') if 0 else mx@Matrix.Translation((0,.108,.012))@Matrix.Rotation(math.radians(ang-90),4,'X')
    q=lid;rbox(st,.32,.006,.205,'alu',q,.0028,3);sc=sheet(st,.306,.191,'t_screen',q@Matrix.Translation((0,-.0034,.104))@Matrix.Rotation(math.pi/2,4,'X'),z=0,nx=1,ny=1)
def clipboard(st,mx,m='t_check'):
    rbox(st,.235,.325,.004,'kraft',mx,.0018,2);sheet(st,.2159,.2794,m,mx@Matrix.Translation((0,-.012,.0042)),curl=.006,seed=8);rbox(st,.105,.030,.0085,'chrome',mx@Matrix.Translation((0,.139,.004)),.003,3);tubeo(st,[(-.03,.15,.012),(-.03,.158,.016),(.03,.158,.016),(.03,.15,.012)],.0022,'chrome',mx,8)
def envelope(st,mx):
    rbox(st,.241,.161,.0016,'pcream',mx,.0007,2);sheet(st,.240,.160,'t_letter',mx@Matrix.Translation((0,0,.0016)),curl=.0012,seed=4)
def chair(st,mx):
    rbox(st,.44,.43,.035,'oak',mx@Matrix.Translation((0,0,.44)),.012,3);t=Tubes()
    for x,y,h in((-.19,-.18,.44),(.19,-.18,.44),(-.19,.19,.86),(.19,.19,.86)):t.add([(x*1.06,y*1.06,0),(x,y,.44)]+([(x,y+.05,h)] if h>.5 else []),.014,10)
    o=mesh('legs',t.V,np.array(t.F),None,[M['metal']],smooth=True,col=st.c);o.matrix_world=mx;rbox(st,.42,.02,.15,'oak',mx@Matrix.Translation((0,.236,.70))@Matrix.Rotation(math.radians(-7),4,'X'),.007,3)
# ---------------- the room
ROOM=Set('room');TX,TY=-5.0,-7.62
q=Q();q.box(XL+.32,YF+.32,FZ-.012,3.98,-2.6,FZ,0);q.make('floorw',[M['floorw']],ROOM.c)
q=Q();q.box(XL+.3,YF+.27,FZ,XL+.42,-2.6,LV[2]-.26,0);q.box(3.9,YF+.27,FZ,4.02,-2.6,LV[2]-.26,0);q.make('sidewalls',[M['wall']],ROOM.c)
q=Q();q.box(-7.6,-2.66,FZ,4,-2.52,LV[2]-.26,0);q.make('backwall',[M['wall']],ROOM.c);q=Q();q.box(XL+.32,-2.66,FZ,-7.6,-2.52,LV[2]-.26,0);q.make('backwall2',[M['brick']],ROOM.c)
q=Q()     # inside face of the window wall
for i in range(5):
    a_,b_=i*3.6,(i+1)*3.6;y_=YF+.285;x_=lambda u:XL+u
    q.box(x_(a_),y_,FZ,x_(b_),y_+.02,LV[1]+.74,0);q.box(x_(a_),y_,LV[1]+.74,x_(a_+.61),y_+.02,LV[2]-.54,0);q.box(x_(b_-.61),y_,LV[1]+.74,x_(b_),y_+.02,LV[2]-.54,0);q.box(x_(a_),y_,LV[2]-.54,x_(b_),y_+.02,LV[2]-.26,0)
    rbox(ROOM,2.42,.20,.035,'oak',T(XL+a_+1.8,YF+.375,LV[1]+.735),.006,3)
q.make('lining',[M['wall']],ROOM.c)
q=Q();q.box(XL+.3,YF+.27,LV[2]-.275,4,-2.6,LV[2]-.262,0);q.make('ceil',[M['wall']],ROOM.c)
rbox(ROOM,2.6,1.05,.045,'oak',T(TX,TY,TZ-.045),.006,3)
t=Tubes()
for x in(-1.18,1.18):
    for y in(-.42,.42):t.add([(TX+x,TY+y,FZ),(TX+x,TY+y,TZ-.045)],.028,12)
    t.add([(TX+x,TY-.42,FZ+.12),(TX+x,TY+.42,FZ+.12)],.016,10)
mesh('tlegs',t.V,np.array(t.F),None,[M['metal']],smooth=True,col=ROOM.c)
# far shelving and hanging lamps so the back of the room is not empty
rs=random.Random(5)
for x in(-12.6,-10.9,-1.4,.3,2.0):
    for z in(.35,.78,1.21,1.64,2.07):
        rbox(ROOM,1.55,.30,.03,'oak',T(x,-2.86,FZ+z),.004,2);u=-.72
        while u<.70:
            if rs.random()<.12:u+=.16;continue
            w=rs.uniform(.022,.062);h=rs.uniform(.20,.31);o=rbox(ROOM,w,.215,h,f'book{rs.randint(0,7)}',T(x+u+w/2,-2.87,FZ+z+.03),.003,2);u+=w+.0015
    q=Q()
    for sx in(-.79,.77):q.box(x+sx,-3.0,FZ,x+sx+.02,-2.72,FZ+2.4,0)
    q.make('upr',[M['metal']],ROOM.c)
HL=Set('hang')
for x in(-11.2,-8.2,-5.2,-2.2,.8):lathe(HL,[(.19,0),(.186,.004),(.13,.075),(.05,.125),(.022,.16),(0,.162)],'blackp',T(x,-5.4,FZ+2.05),48);lathe(HL,[(.186,.001),(.128,.072),(.048,.122),(0,.124)],'ceramic',T(x,-5.4,FZ+2.05),40);lathe(HL,[(0,.0),(.03,.012),(.045,.045),(.03,.085),(0,.10)],'bulb',T(x,-5.4,FZ+2.05),24);tubeo(HL,[(0,0,0),(0,0,.95)],.004,'metal',T(x,-5.4,FZ+2.2),6)
exec(open('/home/claude/film/shots.py').read())
