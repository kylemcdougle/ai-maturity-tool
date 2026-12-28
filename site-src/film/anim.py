import json,sys,time
W=S.world or D.worlds.new('w');S.world=W;W.use_nodes=True;wt=W.node_tree;wt.nodes.clear();n=N(wt)
sk=sky(n,True);g_=n.n('TexCoord').outputs['Generated'];lp=n.n('LightPath')
s_=n.sep(g_);z=n.m('MAXIMUM',s_[2],.02);pl=n.comb(n.m('DIVIDE',s_[0],n.m('ADD',z,.10)),n.m('DIVIDE',s_[1],n.m('ADD',z,.10)),val(n,'cloudT',0))
st=n.n('Mapping');st.inputs['Rotation'].default_value=(0,0,.7);st.inputs['Scale'].default_value=(.34,.9,1);n.set(st.inputs[0],pl)
a=n.noise(st.outputs[0],1.0,9,.60,.9);b=n.noise(pl,.32,3,.5)
cl=n.m('MULTIPLY',n.ramp(n.m('ADD',val(n,'cov',0),n.m('ADD',n.m('MULTIPLY',a,.68),n.m('MULTIPLY',b,.42))),[(.50,0),(.60,.35),(.74,1)]),n.ramp(s_[2],[(.015,0),(.09,1)]))
sund=n.n('CombineXYZ');dt=n.m('MAXIMUM',n.vm('DOT_PRODUCT',n.vm('NORMALIZE',g_),sund.outputs[0]),0);glow=n.m('POWER',dt,5)
sk2=sky(n,False);cc=n.mix(1,sk2.outputs[0],n.mix(glow,val(n,'cw',1.6),(3.2,1.75,1.15)),'MULTIPLY')
# cloud light: warm near the sun, pale elsewhere
base=n.n('RGB');base.outputs[0].default_value=(1,.8,.7,1);cloudc=n.mix(val(n,'cbase',.55),cc,base.outputs[0])
vis=n.mix(n.m('MULTIPLY',cl,.85),sk2.outputs[0],cloudc)
bgA=n.n('Background');n.set(bgA.inputs[0],sk.outputs[0]);bgB=n.n('Background');n.set(bgB.inputs[0],vis)
sel=n.m('MAXIMUM',lp.outputs['Is Camera Ray'],lp.outputs['Is Glossy Ray'],clamp=True)
o=n.n('OutputWorld');wt.links.new(n.mixs(sel,bgA.outputs[0],bgB.outputs[0]),o.inputs[0])
cam=D.objects.new('cam',D.cameras.new('cam'));link(cam);S.camera=cam;cam.data.clip_end=9000;cam.data.dof.use_dof=True
dn=DOORN;dc=DOORC;pc=sum(PAPER_CORNERS,Vector())/4
door=lambda d,zz,s=0:tuple(Vector((dc.x,dc.y,0))+Vector((dn.x,dn.y,0))*d+Vector((-dn.y,dn.x,0))*s+Vector((0,0,zz)))
CAM=[(0,(56,-66,31)),(.10,(33,-38,12)),(.17,(19.5,-22,2.3)),(.27,(8.5,-20.5,1.9)),(.35,(-5,-20.5,3.4)),(.43,(-15,-27,5.5)),(.50,(-6,-35,8)),(.57,(12,-38,9)),(.64,(28,-30,8)),(.70,(33,-20,9)),(.765,(22,-19,12)),(.84,(35,-37,8)),(.90,(24.5,-24,3.6)),(.955,door(5.2,1.75,.1)),(1,tuple(pc+dn*1.5))]
TGT=[(0,(-14,20,13)),(.05,(-6,8,8)),(.10,(-1,0,3.4)),(.17,(3.5,-4,2.0)),(.27,(1,-3,1.6)),(.35,(0,-1,1.6)),(.43,(0,-1,5)),(.50,(0,-2,9)),(.57,(1,-3,10)),(.64,(2,-3,10)),(.70,(3,-3,10)),(.765,(6,-5,11.5)),(.84,(1,-3,8.6)),(.90,(5,-4,5.2)),(.955,tuple(pc)),(1,tuple(pc))]
LENS=[(0,(27,)),(.10,(27,)),(.17,(26,)),(.27,(25,)),(.35,(25,)),(.43,(25,)),(.57,(25,)),(.70,(27,)),(.765,(34,)),(.84,(27,)),(.90,(29,)),(1,(40,))]
# sun: azimuth in degrees from +x ccw, elevation
SUN=[(0,(142,5.5)),(.07,(136,2.6)),(.115,(130,-1.5)),(.145,(110,-7)),(.165,(40,-7)),(.195,(8,-1)),(.23,(2,7)),(.30,(-14,20)),(.40,(-35,33)),(.50,(-62,38)),(.60,(-95,34)),(.70,(-118,25)),(.78,(-135,14)),(.84,(-150,4)),(.875,(-160,-2.5)),(.91,(-165,-4.6)),(1,(-170,-5.6))]
EXPO=[(-8,3.4),(-5.6,2.75),(-4.6,2.1),(-2.5,.35),(-1,-1.0),(1,-1.9),(3,-2.5),(6,-3.2),(12,-4.25),(20,-4.55),(33,-4.8),(60,-5)]
def ex(el):return float(np.interp(el,[a for a,_ in EXPO],[b for _,b in EXPO]))
def show(o,v):
    if o is None:return
    if o.hide_render==v:o.hide_render=not v
FB=.54;FE=.69
def brickH(t):return -3.2+(PAR+4.2)*lin(FB,FE,t)
TB=[FB+(FE-FB)*(LV[f+1]+3.0)/(PAR+4.2) for f in range(NF)]
PORTRAIT=False
def setframe(t):
    p,g,l=keys(CAM,t),keys(TGT,t),keys(LENS,t)[0];p[2]=max(p[2],1.3)
    if PORTRAIT:
        k=float(np.interp(t,[0,.1,.17,.27,.43,.57,.70,.765,.84,.9,.955,1],[1.18,1.2,1.12,1.25,1.3,1.42,1.45,1.1,1.42,1.3,1.1,1.10]));p=g+(p-g)*k;p[2]=max(p[2],1.3)
        if t<.12:p[2]+=0
    P,G=Vector(p),Vector(g);cam.location=P;cam.rotation_euler=(G-P).to_track_quat('-Z','Y').to_euler();cam.data.lens=l;cam.data.sensor_fit='VERTICAL' if PORTRAIT else 'HORIZONTAL';cam.data.sensor_height=34;cam.data.sensor_width=36
    if PORTRAIT:cam.data.shift_x=0;cam.data.shift_y=float(np.interp(t,[0,.9,.955,1],[-.15,-.15,-.18,-.215]))
    else:cam.data.shift_x=float(np.interp(t,[0,.1,.17,.70,.765,.84,.9,.955,1],[-.10,-.12,-.13,-.14,-.10,-.15,-.17,-.20,-.21]));cam.data.shift_y=float(np.interp(t,[0,.1,.9,1],[-.03,-.01,0,0]))
    cam.data.dof.focus_distance=(G-P).length if t>.9 else max(6,(G-P).length*.9);cam.data.dof.aperture_fstop=float(np.interp(t,[0,.12,.17,.3,.9,.955,1],[8,5,2.8,4,4,2.2,2.0]))
    az,el=keys(SUN,t);a=math.radians(az);e=math.radians(el);d=(math.cos(a)*math.cos(e),math.sin(a)*math.cos(e),math.sin(e))
    for q in lib.SKYS:q.sun_elevation=e;q.sun_rotation=ROT(a)
    for i in range(3):sund.inputs[i].default_value=d[i]
    E_=ex(el);S.view_settings.exposure=E_;k=2**-E_
    base.outputs[0].default_value=tuple(np.array(np.interp(el,[-6,-2,2,8,25],[.10,.26,.42,.55,.62]))*np.array([np.interp(el,[-6,-1,3,10,25],[.55,1.0,1.15,1.05,1]),np.interp(el,[-6,-1,3,10,25],[.62,.62,.74,.92,1]),np.interp(el,[-6,-1,3,10,25],[1.0,.72,.66,.86,1.02])])*k)+(1,)
    HZ['side'].inputs[0].default_value=-d[1]*.96;HZ['side'].inputs[1].default_value=d[0]*.96;HZ['side'].inputs[2].default_value=.2
    setv('cov',float(np.interp(t,[0,.12,.25,.8,.86],[.17,.14,.02,.0,.10])))
    setv('cloudT',t*3.2);setv('cw',1.5);setv('cbase',float(np.interp(el,[-2,2,8,20],[.55,.82,.7,.55])))
    HZ['amt'].outputs[0].default_value=float(np.interp(el,[-6,0,6,20,40],[.0010,.0011,.00085,.0007,.0006]))
    dusk=float(np.interp(el,[-5,-2,3],[1,.75,0]));late=1 if t>.5 else 0
    ENTRY.data.energy=85*k*dusk*(t>.8)
    setv('townlit',.42*float(np.interp(el,[-4,2,6],[1,.6,0])));setv('townE',2.2*k*dusk);setv('street',7*k*dusk)
    setv('room',.16*k*dusk*late);setv('lamp',(9*k*dusk if t>.8 else .0));
    # building
    show(LOT,t<.40)
    for o in sign.objects:show(o,t<.283)
    gs=1-smooth(.262,.292,t)
    for o in GR:show(o,gs>.03);o.scale=(1,1,max(gs,.02))
    show(STAKE,.03<t<.345);show(FORM,.30<t<.40);show(MAT_,.31<t<.385);MAT_.scale.x=1
    for f in range(NF+1):
        t0=.355 if f==0 else .40+(f-1)*.030+.012;v=t>t0;show(SLAB[f],v);w=smooth(t0,t0+(.03 if f==0 else .014),t) if v else 0
        SLAB[f].scale.x=max(w,.02);SLAB[f].location.x=(-13.9)*(1-SLAB[f].scale.x)
    for f in range(NF):
        t0=.40+f*.030;show(COLS[f],t>t0);h=max(.02,smooth(t0,t0+.012,t));COLS[f].scale.z=h;COLS[f].location.z=LV[f]*(1-h)
        show(REB[f],t0+.010<t<t0+.040 and f<NF-1);show(PROP[f],t0+.008<t<t0+.066)
        show(FL[f],t>TB[f]);show(IN[f],t>TB[f]+.005)
    show(BR,t>FB);BR.data.materials[0]=M['brick'] if t>FE else M['brickgrow'];setv('brickH',brickH(t))
    late=t>.72
    for o in [ENTRY]+LANT+[SHOP,CORD,CAN,PULL,PAPER,TAPE,ROOF]+PEND:show(o,late)
    for i,(p_,q_) in enumerate(SCF):
        on=FB-.012+(FE-FB)*max(0,i*2.05-1.0)/(PAR+2);off=.735-(i/len(SCF))*.035;v=on<t<off;show(p_,v);show(q_,v)
    v=.325<t<.70
    for o in(MAST,JIB):show(o,v)
    JIB.rotation_euler.z=math.radians(-150+(t-.33)*900)
    for o in(YARD,FENCE):show(o,.292<t<.715)
    gr=smooth(.735,.80,t)
    for T,s0 in NEWT:
        for o in T:show(o,gr>.02);o.scale=(s0*max(.05,gr),)*3
    S.frame_set(1)
ROT=lambda a:math.pi/2-a
S.render.engine='CYCLES';C=S.cycles;C.device='CPU';C.use_denoising=True;C.denoiser='OPENIMAGEDENOISE';C.max_bounces=5;C.diffuse_bounces=2;C.glossy_bounces=2;C.transmission_bounces=2;C.transparent_max_bounces=10;C.caustics_reflective=False;C.caustics_refractive=False;C.sample_clamp_indirect=6*30;C.blur_glossy=.5;C.use_adaptive_sampling=True;C.adaptive_threshold=.03
S.view_settings.view_transform='AgX'
try:S.view_settings.look='AgX - Medium High Contrast'
except Exception as e:print(e)
S.render.use_persistent_data=True;S.render.image_settings.file_format='PNG'

C.max_bounces=4;C.diffuse_bounces=2;C.glossy_bounces=1;C.use_light_tree=False;C.adaptive_min_samples=4
for k_,v_ in(('denoising_prefilter','FAST'),('denoising_quality','BALANCED')):
    try:setattr(C,k_,v_)
    except Exception as e:print('no',k_,e)
W.cycles.sampling_method='MANUAL';W.cycles.sample_map_resolution=512
