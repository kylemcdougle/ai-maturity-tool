import sys,glob,os
from playwright.sync_api import sync_playwright as S
import cv2,numpy as np
w,h,c=int(sys.argv[1]),int(sys.argv[2]),int(sys.argv[3]);sc=float(sys.argv[4])
ks=sorted(os.path.basename(f)[:-5] for f in glob.glob('loc/*.html'));ks=[k for k in ks if k not in('index','home')]
f=[]
with S() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox','--disable-gpu']);x=b.new_context(viewport={'width':w,'height':h},is_mobile=w<600);g=x.new_page()
    for q in('**/g3c.io/**','**/fonts.g*/**'):g.route(q,lambda r:r.abort())
    for k in ks:
        g.goto(f'http://localhost:8131/loc/{k}.html');g.wait_for_timeout(350);g.screenshot(path='o/tmp.png')
        i=cv2.resize(cv2.imread('o/tmp.png'),None,fx=sc,fy=sc,interpolation=cv2.INTER_AREA);cv2.rectangle(i,(0,i.shape[0]-16),(i.shape[1],i.shape[0]),(255,255,255),-1);cv2.putText(i,k,(4,i.shape[0]-4),0,.42,(0,0,200),1,cv2.LINE_AA);f.append(i)
    b.close()
while len(f)%c:f.append(f[0]*0+255)
n=int(sys.argv[5]);R=[np.hstack(f[i:i+c]) for i in range(0,len(f),c)]
for j in range(0,len(R),n):cv2.imwrite(f'o/op{w}_{j//n}.jpg',np.vstack(R[j:j+n]),[1,88])
print(len(ks),len(R))
