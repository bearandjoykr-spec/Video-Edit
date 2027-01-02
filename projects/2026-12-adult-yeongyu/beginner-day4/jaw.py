# jaw.py project W out sceneframe:x:y... (x,y in the finished picture; frame = frame of the finished video): source | alpha | result, 4x
import sys,os,json,numpy as np,cv2
P,W,out=sys.argv[1:4]; sys.path.insert(0,P); args=sys.argv[4:]; sys.argv=['x',W,'none']; os.chdir(P)
import plate
L=json.load(open(W+'/layout.json'))['scenes']; R=[]
for t in args:
    F,x,y=map(int,t.split(':')); s=[s for s in L if s['at']<=F][-1]; f=F-s['at']; q=[q for q in s['pieces'] if q['at']<=f][-1]; sf=round(q['a']*30+(f-q['at'])*((q['b']-q['a'])*30/q['n']))
    a,b,n=next(c for c in plate.CH['M'] if c[0]<=sf<c[1]); o=next(plate.rd(n+'.mp4','rgb24',3,sf-a)); m=next(plate.rd(n.replace('/rg/','/vm/')+'.mkv','rgb24',3,sf-a)); setattr(getattr(plate,'FN',plate),'f',sf)
    al,fg,(x0,y0,x1,y1)=plate.mark(o,m); A=np.zeros((1080,1920),np.float32); A[y0:y1,x0:x1]=al
    sh=np.float32([[.95,0,175],[0,.95,54]]); w=lambda v:cv2.warpAffine(v,sh,(1920,1080),flags=cv2.INTER_CUBIC)
    r=plate.comp('M',o,m,None); tiles=[w(plate.grade(o).astype(np.uint8)),cv2.cvtColor((np.clip(w(A),0,1)*255).astype(np.uint8),cv2.COLOR_GRAY2RGB),r]
    R.append(np.hstack([cv2.resize(v[y:y+200,x:x+200],None,fx=4,fy=4,interpolation=cv2.INTER_NEAREST) for v in tiles])); print(t,sf)
cv2.imwrite(out,np.vstack(R)[...,::-1])
