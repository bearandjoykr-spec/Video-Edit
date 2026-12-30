# strip2.py out.jpg  "video audio videoOffset audioOffset x0 y0 x1 y1 t" ...   picture time t+videoOffset beside sound time t+audioOffset
import subprocess,numpy as np,cv2,sys
from scipy.signal import stft
R=[]; n=20; CW=120
for q in sys.argv[2:]:
    v,au,vo,ao,x0,y0,x1,y1,c=q.split(); vo,ao,c=map(float,(vo,ao,c)); x0,y0,x1,y1=map(int,(x0,y0,x1,y1)); f0=round((c+vo)*30)-n//2
    raw=subprocess.run(['ffmpeg','-v','error','-ss',str(max(0,f0/30-.012)),'-i',v,'-an','-vf','fps=30,scale=1920:1080','-frames:v',str(n),'-pix_fmt','rgb24','-f','rawvideo','-'],capture_output=True).stdout
    X=np.frombuffer(raw,np.uint8).reshape(-1,1080,1920,3); t0=f0/30-vo+ao
    s=np.frombuffer(subprocess.run(['ffmpeg','-v','error','-ss',str(t0),'-i',au,'-t',str(n/30),'-vn','-ac','1','-ar','16000','-f','f32le','-'],capture_output=True).stdout,np.float32)
    row=[]
    for k in range(n):
        y=cv2.resize(X[k][y0:y1,x0:x1],(CW,104)).copy(); cv2.putText(y,'%.2f'%(t0+k/30),(2,12),0,.38,(0,0,255),1); row.append(y)
    fr,t,Z=stft(s,16000,nperseg=256,noverlap=224); S=20*np.log10(abs(Z)+1e-6); S=np.clip((S-S.max()+65)/65,0,1)[:128][::-1]; S=cv2.applyColorMap(cv2.resize((S*255).astype(np.uint8),(CW*n,100)),cv2.COLORMAP_VIRIDIS)
    for k in range(n): S[:,k*CW]=90
    R+=[cv2.cvtColor(np.hstack(row),cv2.COLOR_RGB2BGR),S]
cv2.imwrite(sys.argv[1],np.vstack(R))
