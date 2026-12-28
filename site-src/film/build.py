import cv2,json,sys,os,numpy as np
from synth import *
from grade import grade
from pack import *
m=sys.argv[1];q=int(sys.argv[2]);r=f'/home/claude/film/{m}/';j=json.load(open(r+'cam.json'));c=cams(j);NK=100;F=[]
os.makedirs(r+'g',exist_ok=True)
def key(i):return cv2.imread(f'{r}k{i:03d}.png')
for i in range(NK):
    a=key(i);F.append(grade(a,i/(NK-1)))
    if i<NK-1:
        h=f'{r}h{i:03d}.png'
        M_=cv2.imread(h) if os.path.exists(h) else mid(a,depth(f'{r}k{i:03d}.exr'),c[2*i],key(i+1),depth(f'{r}k{i+1:03d}.exr'),c[2*i+2],c[2*i+1],i>86)
        F.append(grade(M_,(i+.5)/(NK-1)))
np.save(r+'n.npy',len(F))
for k in range(0,len(F)):cv2.imwrite(f'{r}g/{k:03d}.jpg',F[k],[1,92])
pack(F,corners(j,None),f'/home/claude/redesign/o/g3c-film-{"wide" if m=="l" else "tall"}.bin','avif',q)
