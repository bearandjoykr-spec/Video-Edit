# snap.py tsx workdir [write]: move every caption / card line to the moment the voice really starts; then compare words in order
import sys,re,json,subprocess,difflib,numpy as np
tsx,W,ms,js=sys.argv[1:5]; WR=len(sys.argv)>5; t=open(tsx).read(); L=json.load(open(W+'/layout.json')); i0,i1=t.index('const V: Record'),t.index('const steps = '); V=t[i0:i1]
ld=lambda f:np.frombuffer(subprocess.run(['ffmpeg','-v','error','-i',f,'-vn','-ac','1','-ar','16000','-af','highpass=f=90','-f','f32le','-'],capture_output=True).stdout,np.float32)
def lev(x): n=len(x)//160; return 20*np.log10(np.sqrt((x[:n*160].reshape(-1,160)**2).mean(1))+1e-6)
sec=lambda s:sum(float(x)*m for x,m in zip(s.replace(',','.').split(':'),(3600,60,1)))
words=lambda f:[(sec(a),sec(b),x.strip()) for a,b,x in re.findall(r'(\S+) --> (\S+)\n(.*?)\n\n',open(f).read()+'\n\n',re.S)]
A={'m':(lev(ld(W+'/b.mp4')),words(ms)),'j':(lev(ld(W+'/a.mp4')),words(js))}
out=[]; parts=re.split(r'(\n  (?=[mj]\d: ))',V); moved=0; D={'m':.042,'j':.01}
for p in parts:
    m=re.match(r'([mj]\d): ',p)
    if not m: out.append(p); continue
    sid=m[1]; lv,wd=A[sid[0]]; th=np.percentile(lv,85)-24; sc=next(s for s in L['scenes'] if s['id']==sid); S=[q for q in sc['pieces'] if q['k']=='s']; mp={}
    for a in sorted({float(x) for x in re.findall(r'(?:\[|at=\{)(\d+\.\d+|\d+(?=, [\'<]))',p)}):
        q=next((q for q in S if q['a']-.05<=a<=q['b']+.05),None)
        if not q: continue
        k=int(round(a*100)); loud=lv>th; on=None
        if loud[max(k-4,0):k+4].sum()<3 or True:
            z=next((z for z in range(k-2,k+95) if loud[z:z+5].sum()>=4),None)
            if z is not None: on=z/100
        if on is not None and on-a>.1: n=on-.03
        else:   # voice already running: back to where it began, if that was after a real rest
            z=k
            while z>k-50 and loud[z-6:z].any(): z-=1
            n=(z/100-.03) if z>k-50 and k-z>10 else a
        n=round(min(max(n,q['a']),q['b']),2)
        if abs(n-a)>.08: mp[a]=n
    moved+=len(mp); 
    for a,n in mp.items(): print(sid,a,'->',n,end='; ')
    def f(x): v=float(x[2]); return x[1]+(str(mp[v]) if v in mp else x[2])
    out.append(re.sub(r'(\[|at=\{)(\d+\.\d+|\d+(?=, [\'<]))',f,p))
V2=''.join(out); print('\nmoved',moved)
if WR: open(tsx,'w').write(t[:i0]+V2+t[i1:])
cl=lambda s:re.findall(r"[a-z0-9']+|[가-힣]+",re.sub(r'&amp;|&nbsp;|<[^>]+>|\{__\}',' ',s).replace('’',"'").lower())
for p in re.split(r'\n  (?=[mj]\d: )',V2)[1:]:
    sid=p[:2]; wd=A[sid[0]][1]; S=[q for s in L['scenes'] if s['id']==sid for q in s['pieces'] if q['k']=='s']; i=p.rindex('\n    [[')
    cues=[(float(a),x) for a,x in re.findall(r"\[(\d+\.?\d*), '((?:[^'\\]|\\.)*)'",p[i:])]; rows=[(float(a),x) for a,x in re.findall(r"\[(\d+\.?\d*), (?:'[MJ]', )?<>(.*?)</>",p[:i])]
    use=sorted([c for c in cues if c[1]]+[r for r in rows if not [c for c in cues if c[0]<=r[0]+.3][-1:] or not [c for c in cues if c[0]<=r[0]+.3][-1][1]])
    a=[w for _,x in use for w in cl(x)]; b=[w for s,e,x in wd if any(q['a']-.3<=(s+e)/2<=q['b']+.3 for q in S) for w in cl(x)]
    if sid[0]=='j': a,b=list(''.join(a)),list(''.join(b))
    d=[(''.join(a[x0:x1]) if sid[0]=='j' else ' '.join(a[x0:x1]),''.join(b[y0:y1]) if sid[0]=='j' else ' '.join(b[y0:y1])) for o,x0,x1,y0,y1 in difflib.SequenceMatcher(None,a,b,False).get_opcodes() if o!='equal']
    print(sid,'screen|heard:',d)
