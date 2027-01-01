# Mark's empty room from the Vision masks: median of every 30th frame wherever he is not. -> room.npz (960x540)
import subprocess,glob,os,numpy as np,cv2,warnings
from concurrent.futures import ThreadPoolExecutor
def r(f,fmt): return np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-vf',"select='not(mod(n,30))',scale=960:540:flags=area",'-fps_mode','passthrough','-f','rawvideo','-pix_fmt',fmt,'-'],capture_output=True).stdout,np.uint8).reshape(-1,540,960,3)
def one(n): return [(x,cv2.dilate(y.max(2),np.ones((25,25)))<8) for x,y in zip(r(n,'rgb24'),r('vm/'+os.path.basename(n)[:-4]+'.mkv','rgb24'))]
F=[f for c in ThreadPoolExecutor(6).map(one,[v.replace('vm/','rg/')[:-3]+'mp4' for v in sorted(glob.glob('vm/M*.mkv'))]) for f in c]
O=np.stack([f[0] for f in F]).astype(np.float32); K=np.stack([f[1] for f in F]); O[~K]=np.nan; warnings.simplefilter('ignore')
med=np.concatenate([np.nanmedian(O[:,y:y+90],0) for y in range(0,540,90)]); known=K.sum(0)>3; m8=np.nan_to_num(med); near=(cv2.dilate(known.astype(np.uint8),np.ones((61,61)))>0)&~known
ip=cv2.resize(cv2.inpaint(cv2.resize(np.clip(m8,0,255).astype(np.uint8),(480,270)),cv2.resize((~known).astype(np.uint8),(480,270),interpolation=cv2.INTER_NEAREST),5,cv2.INPAINT_TELEA),(960,540)); med=np.where(known[...,None],m8,ip); known=known|near
np.savez('room.npz',med=np.nan_to_num(med).astype(np.float32),known=known); print(len(F),known.mean()); cv2.imwrite('room.jpg',cv2.cvtColor(np.where(known[...,None],med,0).astype(np.uint8),cv2.COLOR_RGB2BGR))
