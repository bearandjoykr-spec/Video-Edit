# how much pale there is inside the jacket's upper left shoulder, frame by frame
import subprocess,sys,numpy as np,cv2; cv2.setNumThreads(1)
W,s=sys.argv[1:3]; X,Y,w,h=600,660,420,420
p=subprocess.Popen(['ffmpeg','-v','error','-i',f'{W}/plate/{s}.mp4','-vf',f'crop={w}:{h}:{X}:{Y}','-f','rawvideo','-pix_fmt','gray','-'],stdout=subprocess.PIPE); v=[]
while len(b:=p.stdout.read(w*h))==w*h:
    g=cv2.resize(np.frombuffer(b,np.uint8).reshape(h,w),None,fx=.5,fy=.5,interpolation=cv2.INTER_AREA); m=(g<185).astype(np.uint8); top=np.cumsum(m,0)>2; v.append(int((top&(g>195)).sum()))
v=np.array(v); i=np.where(v>40)[0]; r=[]
for k in i:
    if r and k-r[-1][1]<=3: r[-1][1]=int(k); r[-1][2]=max(r[-1][2],int(v[k]))
    else: r.append([int(k),int(k),int(v[k])])
print(W,s,len(v),'median',np.median(v),r)
