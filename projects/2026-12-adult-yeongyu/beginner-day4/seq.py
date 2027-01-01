# seq.py projectdir W out.jpg M|J start n step : consecutive frames in one stream, left part, 4 across
import sys,os,cv2,numpy as np
P,W,out,w=sys.argv[1:5]; f0,n,st=map(int,sys.argv[5:8]); sys.path.insert(0,P); os.chdir(P); sys.argv=['plate.py',W,'x']; import plate
g=plate.stream(w,f0); R=[]
for i in range(n):
    print('F',f0+i,flush=True); _,x=next(g)
    if i%st==0: R.append(cv2.putText(cv2.resize(x[200:,100:1300,::-1],None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA).copy(),str(f0+i),(10,30),0,.9,(0,0,255),2))
g.close()
while len(R)%4: R.append(np.zeros_like(R[0]))
cv2.imwrite(out,np.vstack([np.hstack(R[i:i+4]) for i in range(0,len(R),4)]))
