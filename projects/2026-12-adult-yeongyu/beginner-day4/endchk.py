# sound left just after the end / just before the start of every spoken cut: a voice going on there means a clipped word
import sys,subprocess,numpy as np
p,W=sys.argv[1:]; sys.path.insert(0,p); import os; os.chdir(p); from edl import layout
ld=lambda f:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-vn','-ac','1','-ar','16000','-af','highpass=f=90','-f','f32le','-'],capture_output=True).stdout,np.float32)
S={'M':ld(W+'/b.mp4'),'J':ld(W+'/a.mp4')}; S['V']=S['M']; L,n=layout()
def db(x): return 20*np.log10(np.sqrt((x**2).mean())+1e-6) if len(x) else -99
ref={k:np.percentile([db(v[i:i+1600]) for i in range(0,len(v)-1600,1600)],85) for k,v in S.items()}; seen=set()
for s in L:
    if not s['who']: continue
    x=S[s['who']]
    for i,q in enumerate(s['pieces']):
        if q['k']!='s' or (s['who'],q['a'],q['b']) in seen: continue
        seen.add((s['who'],q['a'],q['b'])); R=ref[s['who']]; A,B=int(q['a']*16000),int((q['a']+q['n']/30)*16000)
        g=lambda a,b:round(db(x[max(a,0):b])-R)
        before,start,end,after=g(A-1600,A),g(A,A+800),g(B-1280,B),g(B,B+4800)
        # loudest 50 ms in the second after the cut
        nxt=[g(B+k,B+k+800) for k in range(0,9600,800)]
        if end>-22 or before>-20 or max(nxt+[g(B+k,B+k+800) for k in range(9600,14400,800)])>-16: print(s['id'],q['a'],round(B/16000,2),'before',before,'start',start,'end',end,'after',nxt)
