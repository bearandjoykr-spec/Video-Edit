# teeth.py W scene : frames where background cream shows through inside Mark's head (teeth, eyes)
import subprocess,sys,numpy as np,cv2; cv2.setNumThreads(1)
W,s=sys.argv[1:3]; p=subprocess.Popen(['ffmpeg','-v','error','-threads','2','-i',f'{W}/plate/{s}.mp4','-vf','crop=960:800:900:40,scale=480:400:flags=area','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE); R=[]; k=0
K=cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(25,25))
while len(b:=p.stdout.read(576000))==576000:
    f=np.frombuffer(b,np.uint8).reshape(400,480,3); g=f.min(2); c=(g>205).astype(np.uint8)
    n,lb,st,ce=cv2.connectedComponentsWithStats(c,connectivity=4); inside=0; out=np.zeros(n,bool); out[[i for i in range(1,n) if st[i,4]>3000]]=True; far=cv2.distanceTransform((~out[lb]).astype(np.uint8),cv2.DIST_L2,3)
    for i in range(1,n):                                   # cream spots that touch nothing outside, with skin all round
        x,y,w,h,a=st[i]
        if a<3 or y<170 or far[lb==i].min()<14 or x==0 or y==0 or x+w==480 or y+h==400 or a>3000: continue
        q=f[max(0,y-14):y+h+14,max(0,x-14):x+w+14].reshape(-1,3).astype(int); red=(q[:,0]-q[:,1])/np.maximum(q[:,0],30)
        if (red>.18).mean()>.4: inside+=a
    if inside>2: R.append((k,int(inside)))
    k+=1
G=[]
for f,v in R:
    if G and f-G[-1][1]<=3: G[-1][1]=f; G[-1][2:]=max([v,f],G[-1][2:])
    else: G.append([f,f,v,f])
print(W.split('/')[-1],s,k,G[:40])
