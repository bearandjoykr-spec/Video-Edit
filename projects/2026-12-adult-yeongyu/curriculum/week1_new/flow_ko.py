"""Days 3-5 in video order with Korean under Mark's lines. python3 flow_ko.py out.pdf  (flow_ko.txt must match the lessons line by line)"""
import re,sys,html,subprocess,tempfile
CH="/Applications/Google Chrome.app/Contents/MacOS/Google Chrome";e=html.escape
CSS="""@page{size:A4;margin:13mm}*{box-sizing:border-box}body{font-family:'Helvetica Neue','Apple SD Gothic Neo',sans-serif;color:#1d2a44;margin:0;font-size:11.5pt;line-height:1.5;word-break:keep-all}
.d{break-before:page}.d:first-child{break-before:auto}h1{font-size:18pt;margin:0 0 3mm;color:#fff;background:#1d3557;border-radius:10px;padding:3mm 5mm}h1 small{font-size:12pt;font-weight:500;margin-left:3mm}
.b{border-left:5px solid #a9d3ff;padding:0 0 0 4mm;margin:5mm 0}.b.j{border-color:#f2b8c0;background:#fdf3f4;padding:2.5mm 4mm;border-radius:0 8px 8px 0;break-inside:avoid;line-height:1.7}
h3{margin:0 0 1.5mm;font-size:12pt;color:#2a6fb0;break-after:avoid}h3 span{color:#55617a;font-weight:500;font-size:10.5pt;margin-left:2mm}.j h3{color:#c4495b}
.l{margin:0 0 2mm;break-inside:avoid}.l i{font-style:normal;display:block;color:#66728a;font-size:10.5pt}.w{display:inline-block;font-size:9pt;font-weight:700;color:#fff;background:#2a6fb0;border-radius:5px;padding:0 2mm;margin-right:2mm}.w.n{background:#c98a1b}
.ps{display:inline-block;background:#fff2b8;border-radius:20px;padding:0 2.5mm;font-size:9pt;font-weight:700}
.o{margin:0 0 4mm;break-inside:avoid;background:#f2f6fb;border-radius:10px;padding:3mm 5mm}.o b{font-size:12.5pt}.o em{font-style:normal;color:#2a6fb0;font-weight:700}.o ol{margin:1.5mm 0 0;padding-left:6mm;font-size:10.5pt;line-height:1.55}.o .jj{color:#c4495b;font-weight:700}"""
K={}
for s in open('flow_ko.txt').read().split('@')[1:]:
    h,*B=s.strip().split('\n#');k,t,p=h.split('|');K[k]=(t,p,[b.split('\n') for b in B])
out='';ov={}
for c in('beginner','intermediate'):
    D=open(c+'.txt').read().split('\n=====\n')
    for n in(3,4,5):
        t,p,T=K[f'{c} {n}'];_,*B=re.split(r'\n\n(?=MARK \d+\n|조이쌤 \d\n)',D[n-1].strip());m=0;f='';L=[]
        for b in B:
            h,*ls=b.split('\n')
            if h[0]=='조':
                s='오늘 배울 것 소개' if h[-1]=='1' else '칭찬과 오늘 해 볼 것'
                if n==5:s='첫 녹음 다시 듣기 안내' if h[-1]=='1' else '발표 방법 안내'
                f+=f'<div class="b j"><h3>{h}<span>{s}</span></h3>{e(ls[0])}</div>';L.append(f'<li><span class="jj">조이쌤</span> {s}</li>');continue
            lab,*ko=T[m];m+=1;en=[x for x in ls if not x.startswith('PAUSE')];assert len(en)==len(ko),(c,n,h,len(en),len(ko))
            i=-1;R=[]
            for x in ls:
                if x.startswith('PAUSE'):R[-1][2]=x[6:];continue
                i+=1;R.append([x,ko[i],''])
            f+=f'<div class="b"><h3>{h}<span>{e(lab)}</span></h3>'
            for i,(x,y,z) in enumerate(R):
                w=''
                if n<5 and h=='MARK 2' and i:w='<span class="w">Mark</span>' if i%2 else '<span class="w n">Jenny</span>'
                if n==5 and h=='MARK 1' and i==1:w='<span class="w n">Jenny</span>'
                f+=f'<div class="l">{w}{e(x)}'+(f' <span class="ps">{z}초 쉬기</span>' if z else '')+f'<i>{e(y)}</i></div>'
            f+='</div>';L.append(f'<li>마크 티쳐 · {e(lab)}</li>')
        assert m==len(T)
        ov.setdefault(c,'');ov[c]+=f'<div class="o"><b>Day {n} · {t}</b><br><em>{e(p)}</em><ol>{"".join(L)}</ol></div>'
        out+=f'<div class="d"><h1>{c.capitalize()} · Day {n} <small>{t}</small></h1>{f}</div>'
body=''.join(f'<div class="d"><h1>{c.capitalize()} <small>Day 3, 4, 5 한눈에 보기</small></h1>{ov[c]}</div>'+''.join('<div class="d">'+x for x in out.split('<div class="d">')[1:] if x.startswith('<h1>'+c.capitalize())) for c in ov)
with tempfile.TemporaryDirectory() as d:
    open(d+'/a.html','w').write(f'<meta charset="utf-8"><style>{CSS}</style>{body}')
    subprocess.run([CH,'--headless=new','--disable-gpu',f'--user-data-dir={d}/p','--no-pdf-header-footer',f'--print-to-pdf={sys.argv[1]}',f'file://{d}/a.html'],check=True,capture_output=True,timeout=90)
