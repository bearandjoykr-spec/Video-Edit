# pj.py k scene : any step in the picture far bigger than its neighbours (a jump from one moment to another), 3-frame dissolves included
import subprocess,numpy as np,sys,json
k,s=sys.argv[1:3]; p=subprocess.Popen(['ffmpeg','-v','error','-threads','2','-i',f'{k}/plate/{s}.mp4','-vf','scale=160:90:flags=area,format=gray','-f','rawvideo','-'],stdout=subprocess.PIPE); F=[]
while len(b:=p.stdout.read(14400))==14400: F.append(np.frombuffer(b,np.uint8).reshape(90,160).astype(np.int16))
F=np.array(F); at=[x['at'] for x in json.load(open(k+'/layout.json'))['scenes'] if x['id']==s][0]; R=[]
d=np.abs(F[4:]-F[:-4]).mean((1,2)); o=np.abs(np.diff(F,axis=0)).mean((1,2))
for i in range(8,len(d)-8):
    nb=np.median(np.r_[d[i-8:i-4],d[i+5:i+9]])
    if d[i]>1.6 and d[i]==d[i-4:i+5].max() and d[i]>4*max(nb,.25): R.append((i+2,'%d:%05.2f'%divmod((at+i+2)/30,60),round(float(d[i]),1),round(float(nb),1)))
print(k,s,len(F),R)
