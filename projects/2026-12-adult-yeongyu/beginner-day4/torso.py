# torso.py W : often.npy = body in more than 55 % of the frames; where Joy herself is in more than 99 % of the frames -> W/torso.npy (from the built j plates)
import subprocess,sys,numpy as np,cv2
W=sys.argv[1]; s=np.zeros((540,960),np.float32); n=0
for j in ('j1','j2'):
    p=subprocess.Popen(['ffmpeg','-v','error','-i',f'{W}/plate/{j}.mp4','-vf','scale=960:540:flags=area','-f','rawvideo','-pix_fmt','rgb24','-'],stdout=subprocess.PIPE)
    while len(b:=p.stdout.read(960*540*3))==960*540*3: s+=(np.abs(np.frombuffer(b,np.uint8).reshape(540,960,3).astype(np.int16)-[249,246,237]).max(2)>14); n+=1
t=(s>.99*n).astype(np.uint8); t=cv2.morphologyEx(t,cv2.MORPH_CLOSE,np.ones((7,7),np.uint8)); t=cv2.copyMakeBorder(t,0,20,0,0,cv2.BORDER_REPLICATE); k,lb,st,_=cv2.connectedComponentsWithStats(t); t=(lb==1+st[1:,4].argmax()).astype(np.uint8); t=cv2.erode(t,cv2.getStructuringElement(cv2.MORPH_ELLIPSE,(13,13)))[:540]
np.save(f'{W}/often.npy',cv2.erode((s>.55*n).astype(np.uint8),np.ones((3,3),np.uint8))); np.save(f'{W}/torso.npy',t); print(W,n,t.mean()); cv2.imwrite(f'{W}/torso.jpg',t*255)
