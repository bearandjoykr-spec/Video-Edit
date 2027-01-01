# patch.py projectdir W scene who srcframe0 scene0 n : rebuild frames scene0..scene0+n (keyframe borders) and put them back losslessly
import sys,os,subprocess,cv2,numpy as np
P,W,s,w=sys.argv[1:5]; f0,a,n=map(int,sys.argv[5:8]); os.environ.setdefault('TH','4'); sys.path.insert(0,P); os.chdir(P); sys.argv=['plate.py',W,'x']; import plate
e=plate.enc(f'{W}/patch_{s}.mp4'); g=plate.stream(w,f0-4)
for _ in range(4): next(g)
R=[]
for i in range(n):
    _,x=next(g); e.stdin.write(x.tobytes())
    if i%3==0: R.append(cv2.putText(cv2.resize(x[200:,:1300,::-1],None,fx=.3,fy=.3,interpolation=cv2.INTER_AREA).copy(),str(a+i),(8,24),0,.7,(0,0,255),2))
g.close(); e.stdin.close(); e.wait()
while len(R)%6: R.append(np.zeros_like(R[0]))
cv2.imwrite(f'{W}/patch_{s}.jpg',np.vstack([np.hstack(R[i:i+6]) for i in range(0,len(R),6)])); print('patched',n)
