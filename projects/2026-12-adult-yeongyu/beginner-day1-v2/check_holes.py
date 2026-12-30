# small page-coloured holes inside him (buttons, logo, clasp), every frame, lower half
import sys,subprocess,numpy as np,cv2
W=sys.argv[1]
for i in sys.argv[2].split(','):
    p=subprocess.Popen(['ffmpeg','-v','error','-i',f'{W}/plate/{i}.mp4','-vf','crop=1920:480:0:600','-pix_fmt','rgb24','-f','rawvideo','-'],stdout=subprocess.PIPE,bufsize=10**8); n=0; bad=[]
    while len(b:=p.stdout.read(1920*480*3))==1920*480*3:
        f=np.frombuffer(b,np.uint8).reshape(480,1920,3); m=(f.min(2)>228).astype(np.uint8); q,l,s,_=cv2.connectedComponentsWithStats(m)
        k=[(int(s[j,0]),int(s[j,1]+600),int(s[j,4])) for j in range(1,q) if 12<s[j,4]<1500 and s[j,0]>2 and s[j,1]>2 and s[j,0]+s[j,2]<1918]
        if k: bad.append((n,)+max(k,key=lambda x:x[2]))
        n+=1
    print(i,n,'holes',len(bad),sorted(bad,key=lambda x:-x[3])[:9],flush=True)
