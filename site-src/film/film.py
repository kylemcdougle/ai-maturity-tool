import sys,os,json,time;exec(open('/home/claude/film/scene.py').read())
from bpy_extras.object_utils import world_to_camera_view as w2c
mode=sys.argv[1];NK=int(sys.argv[2]);PORTRAIT=mode=='p';RW,RH=(576,1024) if PORTRAIT else (1280,720)
out=f'/home/claude/film/{mode}';os.makedirs(out,exist_ok=True)
S.render.resolution_x=RW;S.render.resolution_y=RH;C.samples=8;bpy.context.view_layer.use_pass_z=True
def info(t):
    setframe(t);bpy.context.view_layer.update();c=cam.data;M_=[list(r) for r in cam.matrix_world]
    pj=[list(w2c(S,cam,p))[:3] for p in PAPER_CORNERS];return dict(t=t,m=M_,lens=c.lens,sx=c.shift_x,sy=c.shift_y,paper=pj)
N2=NK*2-1
if not os.path.exists(out+'/cam.json'):json.dump(dict(w=RW,h=RH,sensor=34 if PORTRAIT else 36,fit='V' if PORTRAIT else 'H',f=[info(i/(N2-1)) for i in range(N2)]),open(out+'/cam.json','w'))
order=[];seen=set()
for st in(16,8,4,2,1):
    for i in list(range(0,NK,st))+([NK-1] if st==16 else []):
        if i not in seen:seen.add(i);order.append(i)
im=S.render.image_settings
if len(sys.argv)>3:order=[]
for i in order:
    p=f'{out}/k{i:03d}'
    if os.path.exists(p+'.png') and os.path.exists(p+'.exr'):continue
    a=time.time();setframe(i/(NK-1));im.media_type='MULTI_LAYER_IMAGE' if hasattr(im,'media_type') else im.media_type if 0 else None if not hasattr(im,'media_type') else 'MULTI_LAYER_IMAGE'
    im.file_format='OPEN_EXR_MULTILAYER';im.color_depth='16';im.exr_codec='ZIP';S.render.filepath=p+'.exr';bpy.ops.render.render(write_still=True)
    if hasattr(im,'media_type'):im.media_type='IMAGE'
    im.file_format='PNG';im.color_depth='8';im.color_mode='RGB';D.images['Render Result'].save_render(p+'.tmp.png',scene=S);os.rename(p+'.tmp.png',p+'.png');print('K',i,round(time.time()-a,1),flush=True)

if len(sys.argv)>3:
    im.media_type='IMAGE';im.file_format='PNG';im.color_mode='RGB'
    for i in range(int(sys.argv[3]),NK-1):
        p=f'{out}/h{i:03d}.png'
        if os.path.exists(p):continue
        a=time.time();setframe((i+.5)/(NK-1));S.render.filepath=p;bpy.ops.render.render(write_still=True);print('H',i,round(time.time()-a,1),flush=True)
    if mode=='p':   # the picture behind "Save my permit"
        S.render.resolution_x,S.render.resolution_y=1080,1350;C.samples=24;setframe(1);bpy.context.view_layer.update()
        G=pc;P=pc+dn*1.62;cam.location=P;cam.rotation_euler=(G-P).to_track_quat('-Z','Y').to_euler();cam.data.lens=44;cam.data.shift_x=0;cam.data.shift_y=0;cam.data.dof.focus_distance=1.62;bpy.context.view_layer.update()
        json.dump([[round(q[0],5),round(1-q[1],5)] for q in (w2c(S,cam,p_) for p_ in PAPER_CORNERS)],open('/home/claude/film/card.json','w'));S.render.filepath='/home/claude/film/card.png';bpy.ops.render.render(write_still=True);print('CARD',flush=True)
