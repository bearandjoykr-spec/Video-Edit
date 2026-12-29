import json,numpy as np,subprocess
A={w:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-ac','1','-ar','16000','-f','s16le','-'],capture_output=True).stdout,np.int16).astype(np.float32)/32768 for w,f in (('J','a.mp4'),('M','b.mp4'))}
def env(w,a,b,h=.02): return [(round(a+k*h,2),20*np.log10(np.sqrt(np.mean(A[w][int((a+k*h)*16000):int((a+k*h+h)*16000)]**2))+1e-6)) for k in range(int((b-a)/h))]
def gaps(w,a,b,th=-41,mn=.08):
    g=[];s=None
    for t,v in env(w,a,b)+[(b,0)]:
        if v<th: s=t if s is None else s
        elif s is not None:
            if t-s>=mn: g.append((s,t))
            s=None
    return g
if __name__=='__main__':
    for i,w,a,e,b,f in json.load(open('caps.json')):
        g=gaps(w,a-1,a+1); near=[x for x in g if x[0]-.02<=a<=x[1]+.12]
        off=(near[0][1]-a) if near else None
        if off is None or off>.1 or off<-.1: print(i,a,b[:22],'offset',None if off is None else round(off,2),'gaps',g)
    for w,a,b in (('J',22.3,25.2),('M',305.8,307.4),('J',42.3,45.2)): print(w,a,gaps(w,a,b,-41,.04))
