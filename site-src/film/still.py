import sys;exec(open('/home/claude/film/scene.py').read())
import time
ts=[float(x) for x in sys.argv[1].split(',')];rw,rh,sp=int(sys.argv[2]),int(sys.argv[3]),int(sys.argv[4]);PORTRAIT=rh>rw
S.render.resolution_x=rw;S.render.resolution_y=rh;C.samples=sp
print('polys',sum(len(o.data.polygons) for o in D.objects if o.type=='MESH' and o.data.users),len(D.objects),flush=True)
for t in ts:
    a=time.time();setframe(t);b=time.time();S.render.filepath=f'/home/claude/film/s_{int(round(t*1000)):04d}{"p" if PORTRAIT else ""}.png';bpy.ops.render.render(write_still=True);print('T',t,round(b-a,1),round(time.time()-a,1),flush=True)
if len(sys.argv)>5:
    setframe(.3);S.render.resolution_x=64;S.render.resolution_y=36;C.samples=1
    for t in(.3,.302,.304):a=time.time();setframe(t);bpy.ops.render.render();print('overhead',time.time()-a)
