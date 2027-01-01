import cv2,sys,numpy as np
cv2.setNumThreads(1); k,s=sys.argv[1:3]; v=cv2.VideoCapture(f'{k}/plate/{s}.mp4'); i=0; H=[]; best=(0,None)
while v.grab():
    f=v.retrieve()[1]; s4=cv2.resize(f,(480,270),interpolation=cv2.INTER_AREA).astype(int); B,G,R=s4[...,0],s4[...,1],s4[...,2]
    diff=np.abs(s4-np.array([238,247,251])).sum(2)
    bad=((diff>36)&(R-G<14)&(G>95)).astype(np.uint8)   # pale or grey, neither skin nor shirt
    bad=cv2.morphologyEx(bad,cv2.MORPH_OPEN,np.ones((3,3),np.uint8)); n=int(bad[:,:250].sum()); m=int(bad[:,250:].sum())
    if n>60: H.append((i,n))
    if n>best[0]: best=(n,f.copy())
    i+=1
R=[]
for a,n in H:
    if R and a-R[-1][1]<=3: R[-1][1]=a; R[-1][2]=max(R[-1][2],n)
    else: R.append([a,a,n])
print(s,i,'left ranges',R[:12],len(R))
if best[1] is not None: cv2.imwrite(f'day3/left_{k}_{s}.jpg',cv2.resize(best[1],(640,360)))
