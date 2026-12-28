import cv2,numpy as np,sys
k=sys.argv[1].split(',');c=int(sys.argv[2]);t=sys.argv[3] if len(sys.argv)>3 else 'q'
f=[cv2.resize(cv2.imread(f'/home/claude/film/pg/{t}_{x}.png'),(960,540),interpolation=cv2.INTER_CUBIC) for x in k]
while len(f)%c:f.append(f[0]*0)
cv2.imwrite('/home/claude/film/pg/sheet.jpg',np.vstack([np.hstack(f[i:i+c]) for i in range(0,len(f),c)]),[1,90])
