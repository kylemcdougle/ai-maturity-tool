cd /home/claude/redesign; python3 t_film.py $1 $2 $3 $4 x; python3 - $3 $4 $5 <<'P'
import cv2,numpy as np,sys
n=len(sys.argv[2].split(','));c=int(sys.argv[3]);f=[cv2.imread(f'o/f_{sys.argv[1]}{i}.jpg') for i in range(n)]
while len(f)%c:f.append(f[0]*0)
cv2.imwrite('o/fd.jpg',np.vstack([np.hstack(f[i:i+c]) for i in range(0,len(f),c)]))
P
