import cv2,numpy as np
# exterior pictures use the film's grade at a matching moment; indoor ones use a gentle warm grade
EXT={'town':0.0,'lot':.25,'stakes':.27,'clip':.62,'night':.92}
def pgrade(im,nm):
    from grade import grade
    if nm in EXT:
        o=grade(im,EXT[nm]);return o
    f=im.astype(np.float32)/255;h,w=f.shape[:2];s=cv2.resize(f,(w//4,h//4),interpolation=cv2.INTER_AREA);hi=np.clip(s-.66,0,1)*1.5;b=cv2.GaussianBlur(hi,(0,0),w/200)*.5+cv2.GaussianBlur(hi,(0,0),w/55)*.4;f=1-(1-f)*(1-np.clip(cv2.resize(b,(w,h)),0,1)*.5)
    c=f*f*(3-2*f);k=.10 if nm=='outage' else .30;f=f*(1-k)+c*k;f=np.power(np.clip(f,0,1),{'outage':.72,'counter':.80}.get(nm,.86));L=(f@np.array([.114,.587,.299],np.float32))[...,None];f=L+(f-L)*1.10
    return (np.clip(f,0,1)*255+.5).astype(np.uint8)
def depthmap(p,w=720,h=405):
    import OpenEXR
    for q in OpenEXR.File(p,separate_channels=True).parts:
        if q.name().endswith('Depth'):d=list(q.channels.values())[0].pixels.astype(np.float32)
    d=cv2.medianBlur(np.clip(d,.05,4000),5);i=1/d;lo,hi=np.percentile(i,[1,99]);n=np.clip((i-lo)/(hi-lo),0,1)
    n=cv2.dilate(n,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(9,9)));n=cv2.GaussianBlur(n,(0,0),2.6);return (cv2.resize(n,(w,h),interpolation=cv2.INTER_AREA)*255+.5).astype(np.uint8)
if __name__=='__main__':
    import sys,os
    o='/home/claude/redesign/o/g3c-photo-'
    for nm in sys.argv[1:]:
        on={'about':'stamps','contact':'letter'}.get(nm,nm)   # the pages use these names
        p=f'/home/claude/film/pg/f_{nm}'
        if not os.path.exists(p+'.png'):print('missing',nm);continue
        g=pgrade(cv2.imread(p+'.png'),nm);cv2.imwrite(o+on+'.webp',g,[cv2.IMWRITE_WEBP_QUALITY,76]);cv2.imwrite(o+on+'-depth.webp',cv2.cvtColor(depthmap(p+'.exr'),cv2.COLOR_GRAY2BGR),[cv2.IMWRITE_WEBP_QUALITY,92]);print(on,os.path.getsize(o+on+'.webp'),os.path.getsize(o+on+'-depth.webp'))
