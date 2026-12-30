"""Week 1, new format. Edit beginner.txt / intermediate.txt (lessons) and *_daily.txt, then: python3 build.py <out folder>
-> <out>/Beginner and <out>/Intermediate, four files each. Also checks the rules and stops if one is broken."""
import re, sys, os, html, subprocess, tempfile
from concurrent.futures import ThreadPoolExecutor
OUT = sys.argv[1]; CH = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"; H = re.compile('[가-힣]')
KO = ['Day 1', 'Day 2', 'Day 3', 'Day 4', 'Day 5']
TOPIC = {'Beginner': ['처음 만나서 안부 주고받기', '고향과 사는 곳', '좋아하는 것, 별로인 것', '내 가족 이야기', '발표하는 날'],
         'Intermediate': ['하는 일과 나는 어떤 사람', '꾸준히 해 온 일', '제일 좋은 점, 별로인 점', '나는 이런 사람', '발표하는 날']}
CSS = """@page{size:A4;margin:14mm 14mm}*{box-sizing:border-box}body{font-family:'Helvetica Neue','Apple SD Gothic Neo',sans-serif;color:#1d2a44;margin:0;font-size:12pt;line-height:1.6;word-break:keep-all}
.d{break-before:page}.d:first-child{break-before:auto}h1{font-size:19pt;margin:0 0 1mm;color:#fff;background:#1d3557;border-radius:10px;padding:3mm 5mm}h1 small{font-size:12pt;font-weight:500;margin-left:3mm}
.goal{background:#f4f1e6;border-radius:8px;padding:2.5mm 4mm;margin:3mm 0;font-size:10.5pt;line-height:1.45}.b{border-left:5px solid #a9d3ff;padding:0 0 0 4mm;margin:4.5mm 0}.b.j{border-color:#f2b8c0;background:#fdf3f4;padding:2.5mm 4mm;border-radius:0 8px 8px 0}
.b h3{margin:0 0 1mm;font-size:12pt;color:#2a6fb0;break-after:avoid}.j h3{color:#c4495b}p{margin:.6mm 0;break-inside:avoid}.ps{display:inline-block;background:#fff2b8;border-radius:20px;padding:0 3mm;font-size:9.5pt;font-weight:700}
.joy{font-size:17pt;line-height:1.85}.joy .b h3{font-size:14pt}.joy h1{font-size:20pt}.joy p{break-inside:auto}.k{border-radius:8px;padding:3mm 4mm;margin:4mm 0;background:#f2f6fb;break-inside:avoid}.k b{color:#2a6fb0}"""
e = html.escape
def days(f): return [x.strip() for x in re.split(r'(?m)^=====$', open(f).read())]
def blocks(d): return re.split(r'\n\n(?=MARK \d+\n|조이쌤 \d\n)', d)
def head(c, i): return f'<h1>{KO[i]} <small>{c} · {TOPIC[c][i]}</small></h1>'
def blk(x):
    t, *L = x.split('\n'); j = t.startswith('조이쌤')
    P = []
    for l in L:   # the pause sits at the end of its line, so it can never land alone on the next page
        if l.startswith('PAUSE'): P[-1] += f' <span class="ps">{l}</span>'
        else: P.append(e(l))
    return f'<div class="b{" j" if j else ""}"><h3>{t}</h3>' + ''.join(f'<p>{x}</p>' for x in P) + '</div>'
def pdf(body, out):
    with tempfile.TemporaryDirectory() as d:
        open(d + '/a.html', 'w').write(f'<meta charset="utf-8"><style>{CSS}</style>{body}')
        subprocess.run([CH, '--headless=new', '--disable-gpu', f'--user-data-dir={d}/p', '--no-pdf-header-footer', f'--print-to-pdf={out}', f'file://{d}/a.html'], check=True, capture_output=True, timeout=90)
jobs = []; bad = []
for c in ('Beginner', 'Intermediate'):
    o = f'{OUT}/{c}'; os.makedirs(o, exist_ok=True); D = days(c.lower() + '.txt'); X = days(c.lower() + '_daily.txt'); assert len(D) == len(X) == 5
    both = joy = kk = ''; mk = f'{c.upper()} CLASS · WEEK 1 · MARK\nEach day: 1. Morning voice note  2. Lesson video  3. Goodnight story\nPAUSE 3 = stay quiet and count three seconds.' + ('\nPAUSE 5 = stay quiet and count five seconds.' if c == 'Intermediate' else '')
    for i, (d, x) in enumerate(zip(D, X)):
        h, *B = blocks(d); J = [b for b in B if b[0] == '조']; M = [b for b in B if b[0] == 'M']; g = h.split('\n\n', 1)[1]; w = f'{c} {KO[i]}'
        if len(J) != 2: bad.append(w + ' Joy blocks')
        if [b.split('\n')[0] for b in M] != [f'MARK {n+1}' for n in range(len(M))]: bad.append(w + ' Mark numbering')
        for b in J:
            if re.search('[A-Za-z]|마크쌤|부탁해요|직접 얘기', re.sub('“[^”]*”', '', b.split('\n', 1)[1])) or len(b.split('\n')) != 2: bad.append(w + ' Joy text ' + b[:8])
        if '그럼 시작해 볼까요?' not in J[0] or not J[1].split('\n')[1].startswith('고마워요, 마크 티쳐!'): bad.append(w + ' hand-over')
        t = '\n'.join(M)
        if H.search(t + g) or '—' in d or not any('Yes, let\'s start!' in b for b in M) or 'Over to you, Joy!' not in M[-1]: bad.append(w + ' Mark text')
        ps = [int(n) for n in re.findall(r'(?m)^PAUSE (\d+)$', t)]
        if set(ps) - ({3} if c == 'Beginner' else {3, 5}) or len(ps) != t.count('PAUSE'): bad.append(w + ' pauses')
        en = len(re.findall(r"[A-Za-z']+", t)) - len(ps) - len(M); k = sum(len(H.findall(b)) for b in J)
        print(f'{w}: about {en/118 + sum(ps)/60 + k/5.5/60:.1f} min, Joy {k/5.5:.0f} s, Mark {en/118*60 + sum(ps):.0f} s, pauses {len(ps)}')
        S = dict((s.split('\n', 1)[0].split(':')[0], s) for s in x.split('\n\n')[1:]); body = lambda n: S[n].split('\n', 1)[1]; st = S['GOODNIGHT STORY'].split('\n')[0].split(': ', 1)[1]
        both += f'<div class="d">{head(c, i)}<div class="goal">' + '<br>'.join(e(l) for l in g.split('\n')) + '</div>' + ''.join(map(blk, B)) + '</div>'
        joy += f'<div class="d joy">{head(c, i)}' + ''.join(map(blk, J)) + '</div>'
        sn = body('간식 카드').split('\n')
        kk += f'<div class="d" style="font-size:10pt;line-height:1.45">{head(c, i)}<div class="k"><b>12시 간식 카드</b><p>{e(sn[0])}</p><p style="font-size:16pt;font-weight:700">{e(sn[1])}</p><p>{e(sn[2])}</p></div><div class="k"><b>아침 음성 (마크 티쳐)</b>' + ''.join(f'<p>{e(l)}</p>' for l in body('MORNING VOICE NOTE').split('\n') if 'PAUSE' not in l) + f'</div><div class="k"><b>굿나잇 스토리 · {e(st)}</b>' + ''.join(f'<p>{e(l)}</p>' for l in body('GOODNIGHT STORY').split('\n')) + f'<p style="margin-top:3mm;font-size:10.5pt;color:#55617a">{e(body("스토리 우리말"))}</p></div><div class="k"><b>한 줄 일기 예시 (선택)</b><p>{e(body("한 줄 일기 예시 (선택)"))}</p></div></div>'
        mk += '\n\n\n' + '=' * 36 + f'\n{h.split(chr(10))[0]}\n' + '=' * 36 + f'\n\n--- 1. MORNING VOICE NOTE ---\n{body("MORNING VOICE NOTE")}\n\n--- 2. LESSON VIDEO ---\n{g}\n\n' + '\n\n'.join(M) + f'\n\n--- 3. GOODNIGHT STORY: {st} ---\n{body("GOODNIGHT STORY")}'
    if H.search(mk): bad.append(c + ' Hangul in Mark file')
    open(f'{o}/{c}_3_Mark.txt', 'w').write(mk + '\n')
    jobs += [(both, f'{o}/{c}_1_합본.pdf'), (joy, f'{o}/{c}_2_조이쌤.pdf'), (kk, f'{o}/{c}_4_카톡_카드와스토리.pdf')]
if bad: sys.exit('RULES BROKEN: ' + '; '.join(bad))
with ThreadPoolExecutor(3) as ex: list(ex.map(lambda j: pdf(*j), jobs))
print('built', len(jobs), 'PDFs')
