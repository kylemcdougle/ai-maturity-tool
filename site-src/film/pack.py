"""frames -> one file. header length (3 bytes + 0), header json, then pictures, rough ones first"""
import cv2,json,sys,os,numpy as np,io
from PIL import Image
from grade import grade
try:import pillow_avif
except Exception:pass
def enc(im,fmt,q):
    b=io.BytesIO();Image.fromarray(im[...,::-1]).save(b,fmt.upper(),quality=q,**({'speed':7} if fmt=='avif' else {'method':6}));return b.getvalue()
def order(n):
    o=[];s=set()
    for st in(16,8,4,2,1):
        for i in list(range(0,n,st))+([n-1] if st==16 else []):
            if i not in s:s.add(i);o.append(i)
    return o
def pack(frames,paper,out,fmt='avif',q=50):
    n=len(frames);o=order(n);data=[enc(frames[i]() if callable(frames[i]) else frames[i],fmt,q) for i in o];at=[0]
    for d in data:at.append(at[-1]+len(d))
    h=json.dumps(dict(n=n,type='image/'+fmt,order=o,at=at,paper=paper),separators=(',',':')).encode();L=len(h)
    open(out,'wb').write(bytes([L&255,L>>8&255,L>>16&255,0])+h+b''.join(data));print(out,n,round(os.path.getsize(out)/1e6,2),'MB','first look',round(at[min(n,14)]/1e6,2),'MB')
def corners(j,ts,frm=.93):
    # paper corners between film time frm and 1, sampled at 24 points, top-left origin
    T=[f['t'] for f in j['f']];Q=[]
    for k in range(25):
        t=frm+(1-frm)*k/24;Q.append([[round(float(np.interp(t,T,[f['paper'][c][0] for f in j['f']])),5),round(1-float(np.interp(t,T,[f['paper'][c][1] for f in j['f']])),5)] for c in range(4)])
    return dict(**{'from':frm},q=Q)
if __name__=='__main__' and sys.argv[1]=='draft':
    m=sys.argv[2];r=f'/home/claude/film/{m}/';ks=[i for i in range(0,97,16)]
    j=json.load(open(r+'cam.json'));fr=[grade(cv2.imread(f'{r}k{i:03d}.png'),i/99) for i in ks[:-1]]+[grade(cv2.imread(f'{r}k099.png'),1)]
    for fmt,q in(('avif',50),('avif',42),('webp',62)):print(fmt,q,[round(len(enc(f,fmt,q))/1000) for f in fr])
    pack(fr,corners(j,None),'/home/claude/redesign/o/g3c-film-'+('wide' if m=='l' else 'tall')+'.bin')
