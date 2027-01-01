# scan.py W out.jpg : in every Mark scene find the frames that jump against both neighbours (flicker) and those with the most black beside the cream; sheet of the worst
import sys,cv2,numpy as np,subprocess,json; from concurrent.futures import ProcessPoolExecutor
cv2.setNumThreads(1); W,out=sys.argv[1:3]; IDS=sys.argv[3:]; L={s['id']:s for s in json.load(open(W+'/layout.json'))['scenes'] if s['id'] in IDS}
def run(i):
    p=subprocess.Popen(['ffmpeg','-v','error','-threads','2','-i',f'{W}/plate/{i}.mp4','-vf','scale=640:360:flags=area','-f','rawvideo','-pix_fmt','bgr24','-'],stdout=subprocess.PIPE); q=[]; fl=[]; bl=[]; k=0
    while len(b:=p.stdout.read(640*360*3))==640*360*3:
        f=np.frombuffer(b,np.uint8).reshape(360,640,3).astype(np.int16); lum=f.mean(2); bg=(lum>236).astype(np.uint8); near=cv2.dilate(bg,np.ones((5,5),np.uint8)); bl.append(int(((lum<42)&(near>0))[:215].sum())); q.append(f)
        if len(q)==3:
            a,c,d=q; r=np.minimum(np.abs(c-a).max(2),np.abs(c-d).max(2)); still=np.abs(a-d).max(2)<25; m=((r>45)&still).astype(np.uint8); fl.append(int(cv2.erode(m,np.ones((2,2),np.uint8)).sum())); q.pop(0)
        else: fl.append(0) if k==0 else None
        k+=1
    fl.append(0); return i,k,fl,bl
def pick(v,n,gap=15):
    o=[]; v=np.array(v)
    for j in np.argsort(-v):
        if v[j]>0 and all(abs(j-x)>gap for x in o): o.append(int(j))
        if len(o)==n: break
    return o
if __name__=='__main__':
    rows=[]
    with ProcessPoolExecutor(3) as e:
        for i,k,fl,bl in e.map(run,L):
            F=pick(fl,3); B=pick(np.array(bl)-cv2.blur(np.float32(bl)[None],(61,1))[0],2); print(i,k,L[i]['n'],'flicker',[(j,fl[j]) for j in F],'black',[(j,bl[j]) for j in B],'median',int(np.median(bl)))
            v=cv2.VideoCapture(f'{W}/plate/{i}.mp4'); r=[]
            for j in F+B:
                v.set(1,j); ok,x=v.read(); x=cv2.resize(x[80:1000,560:1800],(496,368),interpolation=3); cv2.putText(x,f'{i}:{j}',(5,20),0,.65,(0,0,255),2); r.append(x)
            while len(r)<5: r.append(np.full((368,496,3),255,np.uint8))
            rows.append(np.hstack(r))
    cv2.imwrite(out,np.vstack(rows))
