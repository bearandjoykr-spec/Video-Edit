# The cream arm of the chair beside Mark's sleeve (lower left). nochair(rgb) paints it out of a finished frame.
# nochair.py in.mp4 out.mp4 : the same for a finished scene
import sys,subprocess,cv2,numpy as np
CR=np.array([251,247,238],np.float32); Y0,X0,X1=880,560,1010; EL=lambda n:cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(n,n))
def nochair(im, cream=None):
    p=im[Y0:,X0:X1].astype(np.float32); cream=im[20,20].astype(np.float32) if cream is None else cream
    b=cv2.GaussianBlur(p,(5,5),0); y=b.mean(2); red=(b[...,0]-b[...,1])/np.maximum(b[...,0],1)
    pale=((y>154)&(red<.19)).astype(np.uint8); diff=np.abs(p-cream).max(2)>6
    n,lb,st,_=cv2.connectedComponentsWithStats(cv2.morphologyEx(pale,cv2.MORPH_OPEN,EL(5)))      # everything pale that hangs together with the empty cream on the left
    l=lb[5,2]
    if l==0 or not (diff&(lb==l)).any(): return im
    m=(lb==l).astype(np.uint8); m=cv2.morphologyEx(m,cv2.MORPH_CLOSE,EL(15))
    thin=cv2.morphologyEx((1-m),cv2.MORPH_OPEN,EL(19)); m=1-thin                                     # the seam line of the chair
    n,lb,st,_=cv2.connectedComponentsWithStats(1-m); big=max(range(1,n),key=lambda i:st[i,4],default=0)
    if not big: return im
    him=(lb==big).astype(np.uint8); near=cv2.dilate((diff&(him==0)).astype(np.uint8),EL(9))          # only where the chair was; the rest of his edge is left alone
    a=cv2.GaussianBlur(cv2.erode(him,EL(5)).astype(np.float32),(3,3),0); z=cv2.GaussianBlur(near.astype(np.float32),(5,5),0)[...,None]
    z=z*np.clip(np.arange(len(p),dtype=np.float32)/70,0,1)[:,None,None]   # eases in, no step at the top
    o=p*a[...,None]+cream*(1-a[...,None]); im=im.copy(); im[Y0:,X0:X1]=np.clip(p*(1-z)+o*z+.5,0,255).astype(np.uint8); return im
if __name__=='__main__':
    i,o=sys.argv[1:3]; W,H=1920,1080
    r=subprocess.Popen(['ffmpeg','-v','error','-threads','2','-i',i,'-vf','scale=in_color_matrix=bt709:in_range=tv','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
    e=subprocess.Popen(['ffmpeg','-v','error','-y','-f','rawvideo','-pix_fmt','rgb24','-s',f'{W}x{H}','-r','30','-i','-','-vf','scale=out_color_matrix=bt709:out_range=tv','-c:v','h264_videotoolbox','-b:v','26M','-g','30','-pix_fmt','yuv420p','-colorspace','bt709','-color_primaries','bt709','-color_trc','bt709',o],stdin=subprocess.PIPE)
    while len(b:=r.stdout.read(W*H*3))==W*H*3: e.stdin.write(nochair(np.frombuffer(b,np.uint8).reshape(H,W,3)).tobytes())
    e.stdin.close(); e.wait()
