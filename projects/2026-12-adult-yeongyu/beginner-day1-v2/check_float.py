# limbs that hang in the air: something in the lower part of the picture with cream under it down to the bottom edge
import sys,subprocess,numpy as np
W=sys.argv[1]
for i in sys.argv[2].split(','):
    p=subprocess.Popen(['ffmpeg','-v','error','-i',f'{W}/plate/{i}.mp4','-vf','scale=960:540:flags=area','-pix_fmt','rgb24','-f','rawvideo','-'],stdout=subprocess.PIPE,bufsize=10**8); n=0; bad=[]
    while len(b:=p.stdout.read(960*540*3))==960*540*3:
        f=np.frombuffer(b,np.uint8).reshape(540,960,3).astype(int); m=np.abs(f-f[4,4]).max(2)>14; low=m[440:530].sum(0)>12; k=low&~m[536:539].any(0)
        if k.sum()>14: bad.append((n,int(np.flatnonzero(k).mean()*2),int(k.sum()*2)))
        n+=1
    print(i,n,'floating',len(bad),bad[:8],sorted(bad,key=lambda x:-x[2])[:6],flush=True)
