# flash.py W scene [out.jpg] : holes that flash for one or two frames. Paper colour where the frames just before and after show the person, as one solid patch
import subprocess,sys,collections,numpy as np,cv2; cv2.setNumThreads(1)
W,s=sys.argv[1:3]; w,h=960,540; K=np.ones((3,3),np.uint8); import os
T=cv2.dilate(np.load(f'{W}/torso.npy'),np.ones((25,25),np.uint8)) if s[0]=='j' and os.path.exists(f'{W}/torso.npy') else 1   # Joy: only on and close to her body, her waving hands are no fault
def rd():
    p=subprocess.Popen(['ffmpeg','-v','error','-i',f'{W}/plate/{s}.mp4','-vf',f'scale={w}:{h}:flags=area','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
    while len(b:=p.stdout.read(w*h*3))==w*h*3: yield np.frombuffer(b,np.uint8).reshape(h,w,3)
q=collections.deque(maxlen=7); v=[]; A={}
for i,f in enumerate(rd()):
    q.append((np.abs(f.astype(np.int16)-[249,246,237]).max(2)<7).astype(np.uint8))
    if len(q)<7: continue
    for a,b in ((2,4),(2,5)):   # one or two frames
        x=T*q[3]&(1-q[a])&(1-q[b])&(1-q[1])&(1-q[6 if b==5 else 5]); x=cv2.morphologyEx(x,cv2.MORPH_OPEN,K); n,lb,st,_=cv2.connectedComponentsWithStats(x)
        if n>1:
            k=1+int(st[1:,4].argmax())
            if st[k,4]>25: v.append((i-3,int(st[k,4]),int(st[k,0]*2),int(st[k,1]*2)))
v=sorted({t[0]:t for t in v}.values(),key=lambda t:-t[1]); print(W[-2:],s,len(v),v[:10])
if len(sys.argv)>3 and v:
    c=cv2.VideoCapture(f'{W}/plate/{s}.mp4'); R=[]
    for f,a,x,y in v[:8]: c.set(1,f); x=min(max(x-250,0),1420); y=min(max(y-180,0),705); R.append(cv2.putText(c.read()[1][y:y+375,x:x+500].copy(),f'{s}:{f}',(8,26),0,.9,(0,0,255),2))
    while len(R)%4: R.append(R[-1]*0)
    cv2.imwrite(sys.argv[3],np.vstack([np.hstack(R[i:i+4]) for i in range(0,len(R),4)]))
