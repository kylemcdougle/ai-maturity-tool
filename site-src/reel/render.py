# one full render: python3 render.py  -> g3c-house-plan-reel.mp4 (1080x1920, 30 fps, with sound)
import base64,subprocess,json,os,wave
import numpy as np
from playwright.sync_api import sync_playwright as S
FPS=30;ENC=['-c:v','libx264','-crf','18','-preset','veryfast','-pix_fmt','yuv420p','-r',str(FPS)]
D={}
with S() as p:
    b=p.chromium.launch(executable_path='/usr/bin/google-chrome',args=['--no-sandbox']);g=b.new_page(viewport={'width':1080,'height':1920});g.goto('http://localhost:8132/reel.html');D=g.evaluate('ready')
    for k,d in D.items():
        f=subprocess.Popen(['ffmpeg','-y','-loglevel','error','-f','image2pipe','-framerate',str(FPS),'-c:v','mjpeg','-i','-',*ENC,f'tmp_{k}.mp4'],stdin=subprocess.PIPE)
        for i in range(round(d*FPS)): f.stdin.write(base64.b64decode(g.evaluate('([k,t])=>grab(k,t)',[k,i/FPS])))
        f.stdin.close();assert f.wait()==0;os.replace(f'tmp_{k}.mp4',f's_{k}.mp4')
    b.close()
open('list.txt','w').write(''.join(f"file 's_{k}.mp4'\n" for k in D))
subprocess.run(['ffmpeg','-y','-loglevel','error','-f','concat','-safe','0','-i','list.txt','-c','copy','silent.mp4'],check=True)
# ---- sound, all made here: a light plucked tune, a tick for each house, a thump for each stamp ----
R=44100;L=sum(round(d*FPS)/FPS for d in D.values());N=int(L*R);o=np.zeros((N,2));rng=np.random.default_rng(4)
def put(t,s,v=1,pan=0):
    i=int(t*R);j=min(N,i+len(s))
    if i<N:o[i:j,0]+=s[:j-i]*v*(1-max(0,pan));o[i:j,1]+=s[:j-i]*v*(1+min(0,pan))
def pluck(f,d=.7):
    t=np.arange(int(d*R))/R;return (np.sin(2*np.pi*f*t)+.35*np.sin(4*np.pi*f*t)*np.exp(-t*9)+.12*np.sin(6*np.pi*f*t)*np.exp(-t*16))*np.exp(-t*6)*np.minimum(1,t/.004)
def bass(f,d=1.2):
    t=np.arange(int(d*R))/R;return np.sin(2*np.pi*f*t)*np.exp(-t*2.6)*np.minimum(1,t/.01)
def tick(f):
    t=np.arange(int(.03*R))/R;return np.sin(2*np.pi*f*t)*np.exp(-t*210)
def thump():
    t=np.arange(int(.38*R))/R;return np.sin(2*np.pi*(46*t+(1-np.exp(-t*30))*3.2))*np.exp(-t*11)+.35*rng.normal(size=len(t))*np.exp(-t*70)
n=lambda m:440*2**((m-69)/12);beat=60/104;st=beat/2;prog=[(48,[60,64,67,71]),(45,[60,64,69,72]),(41,[60,65,69,72]),(43,[59,62,67,74])];i=0;t=0
while t<L-1.2:
    root,ch=prog[(i//8)%4];pat=[0,2,1,3,2,1,3,2]
    if i%8==0:put(t,bass(n(root-12),2*beat),.34)
    if i%8==4:put(t,bass(n(root-12),beat),.2)
    put(t,pluck(n(ch[pat[i%8]])),.17,.25*(-1)**i);i+=1;t+=st
put(L-1.15,pluck(n(60),1.1),.2);put(L-1.15,pluck(n(64),1.1),.17);put(L-1.15,pluck(n(67),1.1),.17);put(L-1.15,bass(n(36),1.1),.3)
q=json.load(open('days.json'));A,B,C=3.2,1.1,4.7;t0=D['a'];when=lambda d:A*d/24 if d<=24 else A+B+C*(d-24)/111;last=-1
for d,k in sorted((d,k) for k in q for d in q[k]['q'] if d<=135):
    w=max(when(d),last+.028);last=w
    if w<A+B+C:put(t0+w,tick(1500 if k=='repeat' else 980),.16,-.35 if k=='repeat' else .35)
for w in(A,A+B+C):put(t0+w,thump(),.75)
o/=max(1,np.abs(o).max()/.9)
with wave.open('sound.wav','wb') as w:w.setnchannels(2);w.setsampwidth(2);w.setframerate(R);w.writeframes((o*32767).astype('<i2').tobytes())
subprocess.run(['ffmpeg','-y','-loglevel','error','-i','silent.mp4','-i','sound.wav','-map','0:v','-map','1:a','-c:v','copy','-af','loudnorm=I=-17:TP=-3:LRA=9','-ar','44100','-c:a','aac','-b:a','192k','-movflags','+faststart','-shortest','tmp_out.mp4'],check=True);os.replace('tmp_out.mp4','g3c-house-plan-reel.mp4');print(L,'seconds')
