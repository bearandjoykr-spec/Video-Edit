# Mark's empty room: average of every sampled frame wherever the matte says he is not there
import subprocess,glob,numpy as np,cv2
from concurrent.futures import ThreadPoolExecutor
def one(n):
    n=n[:-5]; r=lambda f,c,fmt,*p:np.frombuffer(subprocess.run(['ffmpeg','-v','error',*p,'-i',f,'-vf',"select='not(mod(n,30))',scale=960:540:flags=area",'-fps_mode','passthrough','-f','rawvideo','-pix_fmt',fmt,'-'],capture_output=True).stdout,np.uint8).reshape(-1,540,960,c)
    o=r(n+'.mp4',3,'rgb24'); m=r(n+'.webm',4,'rgba','-c:v','libvpx-vp9')[...,3]; return [(x,cv2.dilate(y,np.ones((15,15)))<6) for x,y in zip(o,m)]
F=[f for c in ThreadPoolExecutor(6).map(one,glob.glob('rg/M*.webm')) for f in c]
O=np.stack([f[0] for f in F]).astype(np.float32); K=np.stack([f[1] for f in F]); O[~K]=np.nan
import warnings; warnings.simplefilter('ignore'); med=np.concatenate([np.nanmedian(O[:,y:y+90],0) for y in range(0,540,90)]); cnt=K.sum(0); known=(cnt>3)
m8=np.nan_to_num(med); near=(cv2.dilate(known.astype(np.uint8),np.ones((61,61)))>0)&~known   # carry the wall a little way in behind him
sm=cv2.resize(np.clip(m8,0,255).astype(np.uint8),(480,270)); ip=cv2.resize(cv2.inpaint(sm,cv2.resize((~known).astype(np.uint8),(480,270),interpolation=cv2.INTER_NEAREST),5,cv2.INPAINT_TELEA),(960,540)); med=np.where(known[...,None],m8,ip); known=known|near
np.savez('room.npz',med=np.nan_to_num(med).astype(np.float32),known=known); print(len(F),known.mean()); cv2.imwrite('room.jpg',cv2.cvtColor(np.where(known[...,None],med,0).astype(np.uint8),cv2.COLOR_RGB2BGR))
