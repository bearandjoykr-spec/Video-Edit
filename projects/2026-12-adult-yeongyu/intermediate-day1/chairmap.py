# where the chair back is and what it looks like: from all frames where it peeps out
import glob,re,subprocess,numpy as np,cv2
from concurrent.futures import ThreadPoolExecutor
fs=sorted(glob.glob('rg/M_*.mp4'))
def f(p):
    r=subprocess.run(['ffmpeg','-v','error','-i',p,'-vf',"select='not(mod(n,12))',crop=1000:200:620:670",'-fps_mode','passthrough','-pix_fmt','rgb24','-f','rawvideo','-'],capture_output=True).stdout
    return np.frombuffer(r,np.uint8).reshape(-1,200,1000,3)
with ThreadPoolExecutor(4) as ex: X=np.concatenate(list(ex.map(f,fs)))
print(X.shape)
g=np.stack([cv2.GaussianBlur(x,(5,5),0) for x in X]).astype(np.int16); R,G,B=g[...,0],g[...,1],g[...,2]
m=(R-G>14)&(R-G<36)&(R-B>28)&(R-B<68)&(R+G+B<460)&(R+G+B>230)
c=m.sum(0); np.savez('chair_raw.npz',c=c); med=np.zeros((200,1000,3),np.float32)
for y in range(200):
    for x in np.flatnonzero(c[y]>=8): med[y,x]=np.median(X[m[:,y,x],y,x],0)
np.savez('chairmap.npz',count=c,med=med)
v=np.clip(c*255/ max(1,np.percentile(c,99.5)),0,255).astype(np.uint8); cv2.imwrite('chairmap.jpg',np.vstack([cv2.cvtColor(v,cv2.COLOR_GRAY2BGR),med[...,::-1].astype(np.uint8),X[len(X)//2][...,::-1]])); print(np.percentile(c,[50,90,95,99,99.9]))
