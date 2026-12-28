import cv2,numpy as np
def grade(im,t):
    """im uint8 BGR -> graded uint8"""
    f=im.astype(np.float32)/255
    # bloom
    h,w=f.shape[:2];s=cv2.resize(f,(w//4,h//4),interpolation=cv2.INTER_AREA);hi=np.clip(s-.62,0,1)*1.6
    b=cv2.GaussianBlur(hi,(0,0),w/210)*.5+cv2.GaussianBlur(hi,(0,0),w/60)*.42;f=1-(1-f)*(1-np.clip(cv2.resize(b,(w,h)),0,1)*.55)
    # contrast curve
    f=np.clip(f,0,1);c=f*f*(3-2*f);k=float(np.interp(t,[0,.1,.14,.2,.25,.8,.87,1],[.42,.40,.18,.20,.45,.45,.22,.25]));f=f*(1-k)+c*k
    g=float(np.interp(t,[0,.08,.14,.2,.25,.86,.9,.96,1],[.80,.84,.90,.88,.90,.88,.84,.76,.68]));f=np.power(f,g)
    # warm highlights early and at the golden hour, cool shadows
    L=(f@np.array([.114,.587,.299],np.float32))[...,None];a=float(np.interp(t,[0,.09,.13,.25,.76,.83,.87,1],[1,1,.1,.25,.3,1,.35,.35]))
    warm=np.array([.80,.985,1.10],np.float32);cool=np.array([1.07,.99,.95],np.float32);m=np.clip((L-.18)/.6,0,1);f=f*(1+(warm-1)*m*a+(cool-1)*(1-m)*.6*a)
    s_=float(np.interp(t,[0,.1,.14,.25,1],[1.34,1.3,1.0,1.18,1.12]));L=(f@np.array([.114,.587,.299],np.float32))[...,None];f=L+(f-L)*s_
    return (np.clip(f,0,1)*255+.5).astype(np.uint8)
if __name__=='__main__':
    o=[grade(cv2.imread(f'/home/claude/film/s_{k:04d}.png'),k/1000) for k in(0,660,1000)]
    q=[cv2.resize(cv2.imread(f'/home/claude/film/s_{k:04d}.png'),(1280,720)) for k in(140,840,910)];o+=[grade(a,k/1000) for a,k in zip(q,(140,840,910))]
    cv2.imwrite('/home/claude/film/g.jpg',np.vstack([np.hstack(o[i:i+2]) for i in(0,2,4)]),[1,88])
