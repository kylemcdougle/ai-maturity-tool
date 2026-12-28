import bpy,math,random
import numpy as np
from mathutils import Vector,Matrix
D=bpy.data
def link(o,col=None):(col or bpy.context.scene.collection).objects.link(o);return o
def mesh(name,V,F,uv=None,mats=(),mi=None,smooth=False,col=None):
    """V nx3, F list of quads (nx4 array) or list of lists. uv: per loop"""
    me=D.meshes.new(name);V=np.asarray(V,dtype=np.float32)
    if isinstance(F,np.ndarray):
        n,k=F.shape;me.vertices.add(len(V));me.vertices.foreach_set('co',V.ravel())
        me.loops.add(n*k);me.loops.foreach_set('vertex_index',F.astype(np.int32).ravel())
        me.polygons.add(n);me.polygons.foreach_set('loop_start',np.arange(0,n*k,k,dtype=np.int32))
    else:me.from_pydata(V.tolist(),[],F)
    if uv is not None:
        l=me.uv_layers.new(name='UVMap');l.data.foreach_set('uv',np.asarray(uv,dtype=np.float32).ravel())
    for m in mats:me.materials.append(m)
    if mi is not None:me.polygons.foreach_set('material_index',np.asarray(mi,dtype=np.int32))
    me.update(calc_edges=True);me.validate()
    if smooth:me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    o=D.objects.new(name,me);link(o,col);return o
def inst(o,loc,rz=0,s=1,col=None,name=None):
    k=D.objects.new(name or o.name+'_i',o.data);k.location=loc;k.rotation_euler=(0,0,rz);k.scale=(s,s,s) if not hasattr(s,'__len__') else s;return link(k,col)
class Q:
    """quad soup builder with metric uvs"""
    def __init__(s):s.v=[];s.u=[];s.m=[]
    def quad(s,a,b,c,d,uv=None,m=0):
        s.v+=[a,b,c,d];s.m.append(m)
        if uv is None:
            w=(Vector(b)-Vector(a)).length;h=(Vector(d)-Vector(a)).length;uv=((0,0),(w,0),(w,h),(0,h))
        s.u+=list(uv)
    def box(s,x0,y0,z0,x1,y1,z1,m=0,M=None,skip=''):
        c=[(x0,y0,z0),(x1,y0,z0),(x1,y1,z0),(x0,y1,z0),(x0,y0,z1),(x1,y0,z1),(x1,y1,z1),(x0,y1,z1)]
        if M is not None:c=[tuple(M@Vector(p)) for p in c]
        lx,ly,lz=x1-x0,y1-y0,z1-z0
        for k,f,(w,h,ou,ov) in(('f',(0,1,5,4),(lx,lz,x0,z0)),('r',(1,2,6,5),(ly,lz,y0,z0)),('b',(2,3,7,6),(lx,lz,-x1,z0)),('l',(3,0,4,7),(ly,lz,-y1,z0)),('t',(4,5,6,7),(lx,ly,x0,y0)),('d',(3,2,1,0),(lx,ly,x0,y0))):
            if k in skip:continue
            s.v+=[c[i] for i in f];s.u+=[(ou,ov),(ou+w,ov),(ou+w,ov+h),(ou,ov+h)];s.m.append(m)
    def beam(s,a,b,w,h=None,m=0,up=(0,0,1)):
        a,b=Vector(a),Vector(b);d=b-a;L=d.length
        if L<1e-6:return
        d/=L;u=Vector(up)
        if abs(d.dot(u))>.99:u=Vector((1,0,0))
        x=d.cross(u).normalized();z=x.cross(d);h=h or w
        M=Matrix((( *x,0),( *d,0),( *z,0),(0,0,0,1))).transposed();M.translation=a
        s.box(-w/2,0,-h/2,w/2,L,h/2,m,M)
    def make(s,name,mats,col=None):
        n=len(s.m)
        if not n:return None
        return mesh(name,s.v,np.arange(n*4).reshape(n,4),s.u,mats,s.m,col=col)
def tube(pts,rad,sides=8):
    """smooth tube along pts, returns V,F"""
    pts=[Vector(p) for p in pts];V=[];F=[]
    for i,p in enumerate(pts):
        d=(pts[min(i+1,len(pts)-1)]-pts[max(i-1,0)]).normalized();u=Vector((0,0,1)) if abs(d.z)<.95 else Vector((1,0,0));x=d.cross(u).normalized();y=x.cross(d);r=rad[i] if hasattr(rad,'__len__') else rad
        for k in range(sides):
            a=2*math.pi*k/sides;V.append(tuple(p+x*math.cos(a)*r+y*math.sin(a)*r))
    for i in range(len(pts)-1):
        for k in range(sides):
            a=i*sides+k;b=i*sides+(k+1)%sides;F.append((a,b,b+sides,a+sides))
    return V,F
class Tubes:
    def __init__(s):s.V=[];s.F=[];s.m=[]
    def add(s,pts,rad,sides=8,m=0):
        V,F=tube(pts,rad,sides);o=len(s.V);s.V+=V;s.F+=[tuple(i+o for i in f) for f in F];s.m+=[m]*len(F)
    def make(s,name,mats,col=None):return mesh(name,s.V,np.array(s.F),None,mats,s.m,True,col)
# ---------- shader helper
class N:
    def __init__(s,nt):s.t=nt
    def n(s,ty,**k):
        q=s.t.nodes.new('ShaderNode'+ty)
        for a,b in k.items():setattr(q,a,b)
        return q
    def set(s,sock,v):
        if isinstance(v,bpy.types.NodeSocket):s.t.links.new(v,sock)
        elif v is not None:
            if hasattr(v,'__len__') and len(v)==3 and sock.type=='RGBA':v=(*v,1)
            sock.default_value=v
    def m(s,op,a,b=None,c=None,clamp=False):
        q=s.n('Math',operation=op,use_clamp=clamp)
        for i,v in enumerate((a,b,c)):
            if v is not None:s.set(q.inputs[i],v)
        return q.outputs[0]
    def vm(s,op,a,b=None,scale=None):
        q=s.n('VectorMath',operation=op);s.set(q.inputs[0],a)
        if b is not None:s.set(q.inputs[1],b)
        if scale is not None:s.set(q.inputs['Scale'],scale)
        return q.outputs['Value'] if op in('DOT_PRODUCT','LENGTH','DISTANCE') else q.outputs['Vector']
    def mix(s,f,a,b,blend='MIX'):
        q=s.n('MixRGB',blend_type=blend);s.set(q.inputs[0],f);s.set(q.inputs[1],a);s.set(q.inputs[2],b);return q.outputs[0]
    def ramp(s,f,st):
        q=s.n('ValToRGB');s.set(q.inputs[0],f);e=q.color_ramp.elements
        while len(e)<len(st):e.new(.5)
        for i,(p,c) in enumerate(st):e[i].position=p;e[i].color=(c,c,c,1) if not hasattr(c,'__len__') else (*c,1)
        return q.outputs[0]
    def noise(s,v,scale=1,detail=3,rough=.55,dist=0,color=False):
        q=s.n('TexNoise');s.set(q.inputs['Vector'],v);q.inputs['Scale'].default_value=scale;q.inputs['Detail'].default_value=detail;q.inputs['Roughness'].default_value=rough;q.inputs['Distortion'].default_value=dist;return q.outputs[1 if color else 0]
    def sep(s,v):
        q=s.n('SeparateXYZ');s.set(q.inputs[0],v);return q.outputs
    def comb(s,x=0,y=0,z=0):
        q=s.n('CombineXYZ');s.set(q.inputs[0],x);s.set(q.inputs[1],y);s.set(q.inputs[2],z);return q.outputs[0]
    def pos(s):return s.n('NewGeometry').outputs['Position']
    def uv(s):return s.n('UVMap',uv_map='UVMap').outputs[0]
    def rand(s):return s.n('ObjectInfo').outputs['Random']
    def bump(s,h,st=.3,d=.02,nrm=None):
        q=s.n('Bump');q.inputs['Strength'].default_value=st;q.inputs['Distance'].default_value=d;s.set(q.inputs['Height'],h)
        if nrm is not None:s.set(q.inputs['Normal'],nrm)
        return q.outputs[0]
    def pbr(s,color,rough=.6,metal=0,normal=None,spec=.5,emit=None,es=0,coat=0,trans=0):
        q=s.n('BsdfPrincipled');s.set(q.inputs['Base Color'],color);s.set(q.inputs['Roughness'],rough);s.set(q.inputs['Metallic'],metal);s.set(q.inputs['Specular IOR Level'],spec)
        if normal is not None:s.set(q.inputs['Normal'],normal)
        if emit is not None:s.set(q.inputs['Emission Color'],emit);s.set(q.inputs['Emission Strength'],es)
        if coat:q.inputs['Coat Weight'].default_value=coat
        return q.outputs[0]
    def mixs(s,f,a,b):
        q=s.n('MixShader');s.set(q.inputs[0],f);s.t.links.new(a,q.inputs[1]);s.t.links.new(b,q.inputs[2]);return q.outputs[0]
    def white(s,v):
        q=s.n('TexWhiteNoise',noise_dimensions='3D');s.set(q.inputs[0],v);return q.outputs['Value']
SKYS=[]
def sky(n,disc):
    q=n.n('TexSky');q.sky_type='MULTIPLE_SCATTERING';q.sun_disc=disc;q.sun_intensity=1;q.altitude=60;q.air_density=1.0;q.aerosol_density=1.6;q.ozone_density=1.4
    if disc:q.sun_size=math.radians(.7)
    SKYS.append(q);return q
HZ={}
def hazegroup():
    g=D.node_groups.new('Haze','ShaderNodeTree');g.interface.new_socket('S',in_out='INPUT',socket_type='NodeSocketShader');g.interface.new_socket('S',in_out='OUTPUT',socket_type='NodeSocketShader')
    n=N(g);i=n.n('OutputWorldAovDummy') if 0 else g.nodes.new('NodeGroupInput');o=g.nodes.new('NodeGroupOutput')
    lp=n.n('LightPath');inc=n.n('NewGeometry').outputs['Incoming'];view=n.vm('SCALE',inc,scale=-1)
    x=n.sep(view);flat=n.vm('NORMALIZE',n.comb(x[0],x[1],.05))
    sk=sky(n,False);n.set(sk.inputs[0],flat)
    sd=n.n('CombineXYZ');HZ['side']=sd;side=sd.outputs[0];sk_=sky(n,False);n.set(sk_.inputs[0],side)
    tint=n.n('RGB');tint.outputs[0].default_value=(1,1,1,1);HZ['tint']=tint
    amt=n.n('Value');amt.outputs[0].default_value=.0011;HZ['amt']=amt
    st=n.n('Value');st.outputs[0].default_value=1;HZ['st']=st
    em=n.n('Emission');dn=n.m('MULTIPLY',lp.outputs['Ray Length'],1/420.,clamp=True);n.set(em.inputs[0],n.mix(n.m('MULTIPLY',dn,.62),sk_.outputs[0],sk.outputs[0]));n.set(em.inputs[1],st.outputs[0])
    z=n.sep(n.pos())[2];thin=n.m('EXPONENT',n.m('MULTIPLY',n.m('MAXIMUM',z,0),-.012))
    dist=lp.outputs['Ray Length'];f=n.m('SUBTRACT',1,n.m('EXPONENT',n.m('MULTIPLY',n.m('MULTIPLY',dist,n.m('MULTIPLY',amt.outputs[0],-1)),thin)))
    f=n.m('MULTIPLY',f,lp.outputs['Is Camera Ray'])
    g.links.new(n.mixs(f,i.outputs[0],em.outputs[0]),o.inputs[0]);return g
HAZE=None
MATS={}
def mat(name,haze=True):
    """decorator: fn(n)->shader socket"""
    def deco(fn):
        global HAZE
        if HAZE is None:HAZE=hazegroup()
        m=D.materials.new(name);m.use_nodes=True;t=m.node_tree;t.nodes.clear();n=N(t);o=n.n('OutputMaterial');r=fn(n)
        if haze:
            g=t.nodes.new('ShaderNodeGroup');g.node_tree=HAZE;t.links.new(r,g.inputs[0]);r=g.outputs[0]
        t.links.new(r,o.inputs[0]);MATS[name]=m;return m
    return deco
def smooth(a,b,x):
    x=min(1,max(0,(x-a)/(b-a)));return x*x*(3-2*x)
def lin(a,b,x):return min(1,max(0,(x-a)/(b-a)))
def keys(K,t):
    """catmull-rom through [(t,(...))]"""
    if t<=K[0][0]:return np.array(K[0][1],float)
    if t>=K[-1][0]:return np.array(K[-1][1],float)
    for i in range(len(K)-1):
        if K[i][0]<=t<=K[i+1][0]:
            t0,t1=K[i][0],K[i+1][0];p1,p2=np.array(K[i][1],float),np.array(K[i+1][1],float)
            m1=(p2-np.array(K[i-1][1],float))/(t1-K[i-1][0]) if i else (p2-p1)/(t1-t0)*.6
            m2=(np.array(K[i+2][1],float)-p1)/(K[i+2][0]-t0) if i+2<len(K) else p2*0
            h=t1-t0;s=(t-t0)/h
            return (2*s**3-3*s*s+1)*p1+(s**3-2*s*s+s)*h*m1+(-2*s**3+3*s*s)*p2+(s**3-s*s)*h*m2
