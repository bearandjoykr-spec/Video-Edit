# holes.py k s : cream spots shut in by skin or shirt (a hole in a hand), frame by frame
import sys,cv2,numpy as np
cv2.setNumThreads(1); k,s=sys.argv[1:3]; v=cv2.VideoCapture(f'{k}/plate/{s}.mp4'); i=0; H=[]
while v.grab():
    f=cv2.resize(v.retrieve()[1],(960,540),interpolation=cv2.INTER_NEAREST).astype(np.int16); B,G,R=cv2.split(f); c=(B>188).astype(np.uint8)
    n,lb,st,ce=cv2.connectedComponentsWithStats(c,connectivity=4); skin=((R-G>28)&(G>60)).astype(np.uint8)
    for j in range(1,n):
        x,y,w,h,a=st[j]
        if 8<a<3000 and y>150:
            x0,y0=max(x-3,0),max(y-3,0); q=(lb[y0:y+h+3,x0:x+w+3]==j).astype(np.uint8); r=cv2.dilate(q,np.ones((5,5),np.uint8))-q
            if (skin[y0:y+h+3,x0:x+w+3]*r).sum()/max(r.sum(),1)>.45: H.append((i,int(a),int(x*2),int(y*2),int(w*2),int(h*2)))
    i+=1
print(k,s,[h for h in H if h[4]>=18 and h[4]>.5*h[5] and h[1]>20])
