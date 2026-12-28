P0=lambda dx,dy,rz=0,z=0,rx=0,ry=0:T(TX+dx,TY+dy,TZ+z,rz,rx,ry)
# ---- 1 plans: opener for Services
s=Set('plans');sheet(s,.96,.72,'t_plan',P0(.02,.02,180-4),curl=.010,seed=3,nx=30,ny=24)
rolled(s,P0(-.92,.10,12));rolled(s,P0(-.86,.02,17),L=.58,r0=.018);rolled(s,P0(-.90,.06,14,z=.036),L=.60,r0=.019)
hardhat(s,P0(.62,-.16,150));mug(s,P0(.50,.24,200),'ceramic_i');pencil(s,P0(.10,.20,-38,z=.0055));pencil(s,P0(-.24,-.14,64,z=.0055))
rbox(s,.31,.028,.009,'rawwood',P0(-.12,.24,190,z=.001),.002);plant(s,P0(-1.12,-.36),1.15)
# ---- 2 rfp page
s=Set('rfp');stack(s,.2159,.2794,42,P0(.0,.0,180+9),top='t_rfp',seed=5);stack(s,.2159,.2794,90,P0(-.42,-.10,180-12),seed=9,top='t_form');pencil(s,P0(.005,.03,205,z=.0235));mug(s,P0(.30,-.16,35),'ceramic_y');plant(s,P0(.62,-.34),1.1,seed=7)
for i in range(3):book(s,.17,.24,.028+.006*i,P0(-.42,-.42+.01*i,96+4*i,z=.0+[0,.028,.062][i]),[0,2,4][i])
# ---- 3 three proposals and a score sheet
s=Set('bids')
for i,(x,m_) in enumerate(((.32,'book0'),(-.02,'book2'),(-.36,'book1'))):
    rbox(s,.255,.31,.038,m_,P0(x,-.18,180+[5,-1,-6][i]),.006,3);rbox(s,.17,.10,.0008,'pwhite',P0(x,-.20,180+[5,-1,-6][i],z=.038),.0003,1);text('ABC'[i],.085,'dela','ink',(0,0,0),P0(x,-.172,180+[5,-1,-6][i],z=.0395)@Matrix.Rotation(-math.pi/2,4,'X'),extr=.0002,col=s.c)
sheet(s,.2159,.2794,'t_score',P0(-.10,.24,180+6),curl=.006,seed=6);pen(s,P0(.09,.27,240,z=.0056));mug(s,P0(.62,.02,300),'ceramic');plant(s,P0(-.86,-.32),1.2,seed=4)
# ---- 4 stamps: opener for About
s=Set('stamps')
for i in range(8):stampo(s,P0(-.44+i*.108,-.07+.004*math.sin(i*2),180+[0,2,-2,1,-1,3,0,-2][i]),['rawwood','oak','rawwood','book0','rawwood','oak','book2','rawwood'][i],1.25)
rbox(s,.13,.085,.014,'blackp',P0(.30,.12,186),.004);rbox(s,.112,.067,.003,'redp',P0(.30,.12,186,z=.0135),.001);sheet(s,.2159,.2794,'t_form',P0(-.16,.22,180-7),curl=.006,seed=12);stack(s,.2159,.2794,60,P0(-.70,.08,196),seed=2,top='t_form');bell(s,P0(.56,-.02))
for i in range(4):book(s,.17,.24,.03+.004*i,P0(.78,-.30,94-3*i,z=.034*i),[6,0,1,2][i])
# ---- 5 letter: opener for Contact
s=Set('letter');envelope(s,P0(.02,.04,180+11));pen(s,P0(.17,.17,230,z=.0056));sheet(s,.2159,.2794,'t_note',P0(-.30,.02,180-9),curl=.008,seed=15);lampo(s,P0(-.46,-.30,-20));mug(s,P0(.34,-.14,60),'ceramic_i');plant(s,P0(.80,-.34),1.25,seed=9);stack(s,.241,.161,20,P0(.52,.18,172),m='pcream',seed=4)
# ---- 6 two mugs and a week planner: opener for Schedule a chat
s=Set('chat');sheet(s,.44,.293,'t_week',P0(-.02,.06,180+3),curl=.004,seed=17,nx=24);mug(s,P0(.36,-.08,215),'ceramic_y');mug(s,P0(-.42,-.14,330),'ceramic_i');pencil(s,P0(.17,.20,215,z=.0055));plant(s,P0(.74,-.34),1.15,seed=3)
# ---- 7 clipboard for oversight, outside on a pallet of bricks
s=Set('clip');CB=Matrix.Translation((13.2,-11.6,0));qb=Q();qb.box(-.5,-.5,.12,.5,.5,1.02,0,T(24.0,-24.2,.15,38));qb.box(-.55,-.55,0,.55,.55,.12,1,T(24.0,-24.2,.15,38));qb.make('clipbricks',[M['brick'],M['plank']],s.c)
KB=T(24.0,-24.2,1.17,38);clipboard(s,KB@T(-.08,-.12,.148,8)@Matrix.Rotation(math.radians(66),4,'X'));qb=Q();[qb.box(-.1125,-.05,0,.1125,.05,.068,0,KB@T(-.10+.01*i,.02+.004*i,.0745*i,8+3*i)) for i in range(3)];qb.make('three',[M['brick']],s.c);hardhat(s,KB@T(.24,-.02,0,172));pencil(s,KB@T(.10,-.30,.0055,24))
# ---- 8 certificate: Learn
s=Set('cert');stack(s,.17,.24,1,P0(-1.2,.4,0));sheet(s,.2794,.205,'t_cert',P0(.0,.06,180-6),curl=.006,seed=19);laptop(s,P0(-.40,-.20,180+16));mug(s,P0(.30,-.14,30),'ceramic');pen(s,P0(.17,.14,235,z=.0056))
for i in range(3):book(s,.17,.24,.03,P0(.52,.10,80+5*i,z=.03*i),[3,2,0][i])
plant(s,P0(.80,-.32),1.15,seed=5)
# ---- 9 laptop: AI and reports
s=Set('laptop');laptop(s,P0(.02,-.04,180+8),112);mug(s,P0(.31,.02,20),'ceramic_y');sheet(s,.2159,.2794,'t_form',P0(-.36,.06,180-13),curl=.007,seed=22);pencil(s,P0(-.30,.10,230,z=.0055));plant(s,P0(-.72,-.30),1.2,seed=6);stack(s,.2159,.2794,70,P0(.60,-.16,190),seed=23)
# ---- 10 contract
s=Set('contract');stack(s,.2159,.2794,56,P0(.0,.03,180+7),top='t_contract',seed=25);pen(s,P0(.02,.13,214,z=.032));lampo(s,P0(-.44,-.26,-14));mug(s,P0(.30,-.12,320),'ceramic');stack(s,.2159,.2794,120,P0(-.44,.12,170),seed=27)
for i in range(3):book(s,.17,.24,.034,P0(.62,-.14,86+6*i,z=.034*i),[0,4,1][i])
# ---- 11 books: rules
s=Set('books');r_=random.Random(8);z=0
for i in range(7):
    h=r_.uniform(.036,.062);book(s,.19+r_.uniform(-.01,.02),.27+r_.uniform(-.02,.02),h,P0(.10+r_.uniform(-.015,.015),-.06,270+r_.uniform(-9,9),z=z),[0,4,1,6,2,5,3][i]);z+=h
z=0
for i in range(4):
    h=r_.uniform(.036,.06);book(s,.19,.27,h,P0(-.28,.02,264+r_.uniform(-8,8),z=z),[2,0,7,1][i]);z+=h
pencil(s,P0(-.31,.02,250,z=z+.0055));sheet(s,.2159,.2794,'t_form',P0(-.02,.27,180-5),curl=.006,seed=31);mug(s,P0(.42,.10,20),'ceramic_i')
# ---- 12 the permit counter
CT=Set('counter');CX0,CY0=-11.1,-4.75;CZ=FZ+1.06
rbox(CT,3.6,.72,.05,'oak',T(CX0,CY0,CZ-.05),.007,3);rbox(CT,3.5,.60,1.0,'inkwall',T(CX0,CY0+.02,FZ),.004,2)
for i in range(6):rbox(CT,.52,.012,.80,'inkwall',T(CX0-1.45+i*.58,CY0-.283,FZ+.10),.004,2)
bell(CT,T(CX0+.18,CY0-.16,CZ));C0=lambda dx,dy,rz=0,z=0:T(CX0+dx,CY0+dy,CZ+z,rz)
stack(CT,.2159,.2794,50,C0(-.12,-.13,-6),top='t_form',seed=33);pen(CT,C0(-.02,-.24,28,z=.0056))
for i in range(4):stampo(CT,C0(.62+i*.085,.10,[3,-4,2,0][i]),['rawwood','book0','oak','rawwood'][i],1.15)
plant(CT,C0(-.92,.08),1.35,seed=12);stack(CT,.2159,.2794,150,C0(-.52,.10,8),seed=35)
# ticket machine: a red snail on a stand
V=[];pr=[(.055*math.cos(a)*(1.0+.10*math.sin(a)),.075+.058*math.sin(a)) for a in np.linspace(-.9,math.pi+.62,26)];pr=[(.072,.018),(.074,.030)]+pr+[(-.052,.0),(.066,.0)];n_=len(pr)
me=D.meshes.new('snail');me.from_pydata([(x,-.021,z_) for x,z_ in pr]+[(x,.021,z_) for x,z_ in pr],[],[tuple(range(n_)),tuple(range(2*n_-1,n_-1,-1))]+[(i,i+n_,(i+1)%n_+n_,(i+1)%n_) for i in range(n_)]);o=D.objects.new('snail',me);bpy.context.scene.collection.objects.link(o);SN=C0(.44,-.10,-58)@Matrix.Scale(1.25,4);put_mat(o,'redp',CT.c,SN@Matrix.Translation((0,0,.05)));b=o.modifiers.new('b','BEVEL');b.width=.004;b.segments=3
rbox(CT,.10,.085,.05,'blackp',SN,.006,3);sheet(CT,.030,.045,'t_ticket',SN@Matrix.Translation((.088,0,.069))@Matrix.Rotation(math.pi/2,4,'Z')@Matrix.Rotation(math.radians(62),4,'X'),z=0,nx=2,ny=2)
sg=T(CX0+.42,-3.05,FZ+1.60);rbox(CT,1.10,.07,.62,'blackp',sg,.012,3);sheet(CT,1.03,.555,'t_serving',sg@Matrix.Translation((0,-.0365,.31))@Matrix.Rotation(math.pi/2,4,'X'),z=0,nx=1,ny=1)
CT2=Set('dark');lathe(CT2,[(0,0),(.017,0),(.017,.10),(.024,.125),(.026,.15),(.0245,.152),(.0,.149)],'blackp',C0(.46,-.24,12,z=.150)@Matrix.Rotation(math.radians(-101),4,'Y'),32)
[book(CT2,.17,.24,.040,C0(.50,-.20,100+5*i,z=.041*i),[0,2,1][i]) for i in range(3)]
fl=D.lights.new('torch','SPOT');fl.spot_size=math.radians(46);fl.spot_blend=.55;fl.shadow_soft_size=.02;fl.color=(1,.93,.80);TORCH=D.objects.new('torch',fl);CT2.c.objects.link(TORCH);TORCH.location=(CX0+.46-.165,CY0-.24-.03,CZ+.122);TORCH.rotation_euler=(Vector((CX0-.10,CY0-.14,CZ+.02))-TORCH.location).to_track_quat('-Z','Y').to_euler()
# ================= pictures
W0=lambda x,y,z:Vector((TX+x,TY+y,TZ+z));C1=lambda x,y,z:Vector((CX0+x,CY0+y,CZ+z))
DAY=(-117,24);LATE=(-113,14);LOW=(-116,6);DUSK=(-160,-3.2)
FILL=D.lights.new('fill','AREA');FILL.shape='RECTANGLE';FILL.size=2.6;FILL.size_y=1.5;FILL.color=(1,.94,.86);FO=D.objects.new('fill',FILL);link(FO);FO.visible_camera=False
# name: sets, camera, target, lens, focus point, f-stop, sun(az,el), exposure change, lamps, shift, fill
SHOT={
'services':(['room','hang','plans'],W0(.16,1.22,.66),W0(.0,-.30,.12),29,W0(.10,.05,.02),3.2,LATE,.9,0,(-.17,.0),.55),
'rfp':(['room','rfp'],W0(.12,.62,.36),W0(.0,-.06,.03),40,W0(.02,.08,.02),2.6,DAY,.6,0,(-.18,.0),.5),
'bids':(['room','bids'],W0(.10,1.0,.56),W0(.0,-.06,.03),35,W0(.0,.02,.03),3.2,DAY,.6,0,(-.16,.0),.5),
'about':(['room','hang','stamps'],W0(-.46,.66,.22),W0(.08,-.08,.075),38,W0(-.08,-.07,.06),2.2,LATE,.8,0,(-.15,.0),.55),
'contact':(['room','letter'],W0(.22,.72,.38),W0(-.02,-.06,.07),37,W0(.03,.04,.0),2.6,LOW,1.7,1,(-.17,.0),.10),
'calendar':(['room','chat'],W0(.06,.84,.44),W0(.0,-.10,.05),37,W0(.0,.04,.0),2.8,DAY,.6,0,(-.17,.0),.5),
'learn':(['room','hang','cert'],W0(.10,.84,.44),W0(-.03,-.10,.08),35,W0(.0,.06,.0),2.8,DAY,.7,0,(-.16,.0),.55),
'laptop':(['room','laptop'],W0(-.22,.78,.36),W0(.0,-.08,.10),37,W0(.0,-.02,.10),2.6,LATE,.9,2,(-.16,.0),.5),
'contract':(['room','contract'],W0(.18,.66,.36),W0(-.01,-.02,.05),39,W0(.0,.09,.03),2.6,LOW,1.7,1,(-.17,.0),.15),
'books':(['room','hang','books'],W0(-.10,.92,.32),W0(.02,-.05,.15),38,W0(.05,.05,.14),2.8,DAY,.7,0,(-.16,.0),.55),
'counter':(['room','hang','counter'],C1(-.62,-2.25,.58),C1(.10,.0,.26),32,C1(.16,-.14,.05),3.2,LATE,1.1,2,(-.13,.02),1.0),
'outage':(['room','counter','dark'],C1(-.42,-1.05,.46),C1(.06,-.05,.07),35,C1(-.05,-.14,.0),2.6,(-150,-4.4),.1,-1,(-.15,.0),.012),
'clip':(['clip'],Vector((24.92,-25.42,1.50)),Vector((23.80,-23.80,1.40)),39,Vector((23.98,-24.33,1.3)),3.2,(-78,30),0,0,(-.17,.0),0),
'lot':([],Vector((17.5,-17.5,1.25)),Vector((2,-3,2.1)),26,Vector((6,-6,1.8)),5,(-46,13),0,0,(-.10,.0),0),
'stakes':([],Vector((13.4,-12.6,.62)),Vector((3.4,-4.2,1.55)),31,Vector((9.1,-7.4,.5)),2.6,(-64,18),0,0,(-.14,.0),0),
'town':([],Vector((46,-58,26)),Vector((-26,30,9)),32,Vector((0,0,5)),8,(148,6),.5,0,(-.08,.0),0),
'night':([],Vector((19,-20,1.9)),Vector((3,-4,3.0)),28,Vector((9,-7,2)),4,(-168,-5),0,0,(-.12,.0),0),
}
OUT={'clip':.665,'lot':.2,'stakes':.24,'town':.03,'night':.93}
def look(az,el,de,lamps,t):
    a=math.radians(az);e=math.radians(el);d=(math.cos(a)*math.cos(e),math.sin(a)*math.cos(e),math.sin(e))
    for q_ in lib.SKYS:q_.sun_elevation=e;q_.sun_rotation=ROT(a)
    for i in range(3):sund.inputs[i].default_value=d[i]
    E_=ex(el);S.view_settings.exposure=E_+de;k=2**-E_
    base.outputs[0].default_value=tuple(np.array(np.interp(el,[-6,-2,2,8,25],[.10,.26,.42,.55,.62]))*np.array([np.interp(el,[-6,-1,3,10,25],[.55,1.0,1.15,1.05,1]),np.interp(el,[-6,-1,3,10,25],[.62,.62,.74,.92,1]),np.interp(el,[-6,-1,3,10,25],[1.0,.72,.66,.86,1.02])])*k)+(1,)
    HZ['side'].inputs[0].default_value=-d[1]*.96;HZ['side'].inputs[1].default_value=d[0]*.96;HZ['side'].inputs[2].default_value=.2
    HZ['amt'].outputs[0].default_value=float(np.interp(el,[-6,0,6,20,40],[.0010,.0011,.00085,.0007,.0006]))
    dusk=float(np.interp(el,[-5,-2,3],[1,.75,0]));setv('townlit',.42*float(np.interp(el,[-4,2,6],[1,.6,0])));setv('townE',2.2*k*dusk);setv('street',7*k*dusk)
    kk=2**-(E_+de);setv('bulb',{0:0,1:8,2:7,-1:0}[lamps]*kk);setv('E_t_screen',{-1:0}.get(lamps,.62)*kk);setv('E_t_serving',{-1:0}.get(lamps,.8)*kk);fl.energy=30*kk
    if t<.5 or t>.9:pass
    setv('room',(.16*k*dusk if t>.5 else 0));setv('lamp',9*k*dusk if t>.8 else 0);ENTRY.data.energy=85*k*dusk*(t>.8)
def setshot(nm,push=0):
    sets,P_,G_,lens,foc,fs,(az,el),de,lamps,(sx,sy),fill=SHOT[nm];t=OUT.get(nm,.80);inside='room' in sets
    global PORTRAIT;PORTRAIT=False;setframe(t);look(az,el,de,lamps,t)
    if nm=='night':ENTRY.data.energy*=1
    for k_,s_ in SETS.items():
        for o in s_.c.objects:show(o,k_ in sets)
    show(IN[1],not inside and t>TB[1]);show(COLS[1],t>.45 and not inside)
    if inside:show(SCF[0][0],False)
    FILL.energy=34*fill*2**-S.view_settings.exposure;show(FO,fill>0);FO.location=(P_.x+.5,P_.y+.35,FZ+2.75);FO.rotation_euler=(Vector((G_.x,G_.y,TZ))-FO.location).to_track_quat('-Z','Y').to_euler()
    P=P_.lerp(G_,push);cam.location=P;cam.rotation_euler=(G_-P).to_track_quat('-Z','Y').to_euler();cam.data.sensor_fit='HORIZONTAL';cam.data.sensor_width=36;cam.data.lens=lens;cam.data.shift_x=sx;cam.data.shift_y=sy;cam.data.dof.focus_distance=(foc-P).dot((G_-P).normalized());cam.data.dof.aperture_fstop=fs;cam.data.clip_start=.02
if __name__=='__main__' and len(sys.argv)>1:
    names=[k for k in(SHOT if sys.argv[1]=='all' else sys.argv[1].split(','))];rw,rh,sp=int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]);tag=sys.argv[5] if len(sys.argv)>5 else 'q'
    S.render.resolution_x=rw;S.render.resolution_y=rh;C.samples=sp;C.max_bounces=7;C.diffuse_bounces=4;C.glossy_bounces=3;C.transparent_max_bounces=12;bpy.context.view_layer.use_pass_z=True;im=S.render.image_settings;os.makedirs('/home/claude/film/pg',exist_ok=True)
    for nm in names:
        a_=time.time();setshot(nm);C.sample_clamp_indirect=float(12*2**-S.view_settings.exposure);p='/home/claude/film/pg/'+tag+'_'+nm
        im.media_type='MULTI_LAYER_IMAGE';im.file_format='OPEN_EXR_MULTILAYER';im.color_depth='16';im.exr_codec='ZIP';S.render.filepath=p+'.exr';bpy.ops.render.render(write_still=True);im.media_type='IMAGE';im.file_format='PNG';im.color_depth='8';im.color_mode='RGB';D.images['Render Result'].save_render(p+'.png',scene=S);print('S',nm,round(time.time()-a_,1),flush=True)
