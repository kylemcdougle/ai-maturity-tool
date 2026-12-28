"""make the frame halfway between two rendered frames from their depth and cameras"""
import cv2,numpy as np,json,OpenEXR,sys
def depth(p):
    for q in OpenEXR.File(p,separate_channels=True).parts:
        if q.name().endswith('Depth'):return np.minimum(list(q.channels.values())[0].pixels.astype(np.float32),4000)
def cams(j):
    w,h=j['w'],j['h'];o=[]
    for f in j['f']:
        s=(h if j['fit']=='V' else w)*f['lens']/j['sensor'];big=max(w,h) if 0 else (h if j['fit']=='V' else w)
        o.append((np.array(f['m'],np.float64),s,w/2-f['sx']*big,h/2+f['sy']*big))
    return o
def grid(w,h):return np.meshgrid(np.arange(w)+.5,np.arange(h)+.5)
def unproj(c,X,Y,Z):
    M,s,cx,cy=c;x=(X-cx)/s*Z;y=-(Y-cy)/s*Z;P=np.stack([x,y,-Z],-1);return P@M[:3,:3].T+M[:3,3]
def proj(c,P):
    M,s,cx,cy=c;Q=(P-M[:3,3])@M[:3,:3];z=np.maximum(-Q[...,2],1e-3);return Q[...,0]/z*s+cx,-Q[...,1]/z*s+cy,z
def splat(c0,d,c1):
    h,w=d.shape;X,Y=grid(w,h);x,y,z=proj(c1,unproj(c0,X,Y,d));o=np.full(h*w,1e9,np.float32)
    for dx in(0,1):
        for dy in(0,1):
            xi=np.floor(x-.5+dx).astype(int);yi=np.floor(y-.5+dy).astype(int);k=(xi>=0)&(xi<w)&(yi>=0)&(yi<h);i=(yi[k]*w+xi[k]);zz=z[k].astype(np.float32);s=np.argsort(-zz,kind='stable');t=np.full(h*w,1e9,np.float32);t[i[s]]=zz[s];o=np.minimum(o,t)
    return o.reshape(h,w)
def mid(A,dA,cA,B,dB,cB,cM,soft=False):
    h,w=dA.shape
    if soft:
        for _ in range(3):dA,dB=cv2.medianBlur(dA,5),cv2.medianBlur(dB,5)
    D=np.minimum(splat(cA,dA,cM),splat(cB,dB,cM))
    for _ in range(4):
        e=cv2.erode(D,np.ones((3,3)));D=np.where(D>1e8,e,D)
    D=np.where(D>1e8,4000,D).astype(np.float32)
    if soft:D=cv2.medianBlur(cv2.medianBlur(D,5),5)
    X,Y=grid(w,h);P=unproj(cM,X,Y,D);out=0;W=0
    for I,d,c in((A,dA,cA),(B,dB,cB)):
        x,y,z=proj(c,P);mx,my=(x-.5).astype(np.float32),(y-.5).astype(np.float32);col=cv2.remap(I,mx,my,cv2.INTER_CUBIC,borderMode=cv2.BORDER_REPLICATE).astype(np.float32)
        ds=cv2.remap(d,mx,my,cv2.INTER_NEAREST,borderMode=cv2.BORDER_CONSTANT,borderValue=-1);dn_=cv2.remap(cv2.erode(d,np.ones((3,3))),mx,my,cv2.INTER_NEAREST,borderMode=cv2.BORDER_CONSTANT,borderValue=-1);far=dn_<z*.9-.05;tol=.20 if soft else .03;ok=((np.abs(ds-z)<tol*z+.05)&(mx>0)&(mx<w-1)&(my>0)&(my<h-1)).astype(np.float32);ok=cv2.GaussianBlur(ok,(0,0),2.0 if soft else .7)*np.where(far,.04,1).astype(np.float32)+.002;out=out+col*ok[...,None];W=W+ok[...,None]
    return np.clip(out/W+.5,0,255).astype(np.uint8)
if __name__=='__main__':
    m,a,b=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);r=f'/home/claude/film/{m}/';j=json.load(open(r+'cam.json'));c=cams(j)
    A,B=[cv2.imread(f'{r}k{i:03d}.png') for i in(a,b)];dA,dB=[depth(f'{r}k{i:03d}.exr') for i in(a,b)]
    import time;t=time.time();M=mid(A,dA,c[2*a],B,dB,c[2*b],c[a+b],a>86);print(time.time()-t);cv2.imwrite('/home/claude/film/mid.jpg',np.vstack([np.hstack([A,B]),np.hstack([M,cv2.addWeighted(A,.5,B,.5,0)])]),[1,85])
