"""Week 2 (Days 6-10) lesson scripts. Edit beginner.txt / intermediate.txt, then: python3 build.py <out folder>
Source line = English :: Korean /pause.  -> <out>/<Class>/<Class>_1_합본.pdf (Korean under Mark's lines), _2_조이쌤.pdf, _3_Mark.txt (chat layout). Stops if a rule is broken."""
import re, sys, os, html, subprocess, tempfile
OUT = sys.argv[1]; CH = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"; e = html.escape; H = re.compile('[가-힣]')
CSS = """@page{size:A4;margin:13mm}*{box-sizing:border-box}body{font-family:'Helvetica Neue','Apple SD Gothic Neo',sans-serif;color:#1d2a44;margin:0;font-size:11.5pt;line-height:1.5;word-break:keep-all}
.d{break-before:page}.d:first-child{break-before:auto}h1{font-size:18pt;margin:0 0 3mm;color:#fff;background:#1d3557;border-radius:10px;padding:3mm 5mm}h1 small{font-size:12pt;font-weight:500;margin-left:3mm}
.b{border-left:5px solid #a9d3ff;padding:0 0 0 4mm;margin:5mm 0}.b.j{border-color:#f2b8c0;background:#fdf3f4;padding:2.5mm 4mm;border-radius:0 8px 8px 0;break-inside:avoid;line-height:1.7}
h3{margin:0 0 1.5mm;font-size:12pt;color:#2a6fb0;break-after:avoid}h3 span{color:#55617a;font-weight:500;font-size:10.5pt;margin-left:2mm}.j h3{color:#c4495b}
.l{margin:0 0 2mm;break-inside:avoid}.l i{font-style:normal;display:block;color:#66728a;font-size:10.5pt}.w{display:inline-block;font-size:9pt;font-weight:700;color:#fff;background:#2a6fb0;border-radius:5px;padding:0 2mm;margin-right:2mm}.w.n{background:#c98a1b}
.ps{display:inline-block;background:#fff2b8;border-radius:20px;padding:0 2.5mm;font-size:9pt;font-weight:700}
.joy .b{font-size:17pt;line-height:1.85;break-inside:auto}.joy h3{font-size:14pt}"""
def pdf(body, out):
    with tempfile.TemporaryDirectory() as d:
        open(d + '/a.html', 'w').write(f'<meta charset="utf-8"><style>{CSS}</style>{body}')
        subprocess.run([CH, '--headless=new', '--disable-gpu', f'--user-data-dir={d}/p', '--no-pdf-header-footer', f'--print-to-pdf={out}', f'file://{d}/a.html'], check=True, capture_output=True, timeout=90)
bad = []; made = []
for c in ('Beginner', 'Intermediate'):
    D = [x.strip() for x in re.split(r'(?m)^=====$', open(c.lower() + '.txt').read())]; assert len(D) == 5
    both = joy = ''; mk = []
    for n, d in enumerate(D, 6):
        top, *B = re.split(r'\n\n(?=MARK \d+ \||조이쌤 \d\n)', d); hd, *goal = top.split('\n'); day, topic = hd.split(' | '); w = f'{c} {day}'
        if day != f'DAY {n}': bad.append(w + ' day number')
        H1 = f'<h1>{c} · Day {n} <small>{topic}</small></h1>'; f = jj = ''; m = J = en = ps = ko = 0; allen = ''
        t = f'{c.upper()} · DAY {n}\n(Same clothes as {"Intermediate" if c == "Beginner" else "Beginner"} Day {n})\n\n[TODAY\'S GOAL — read first, not spoken]\n' + '\n'.join(goal)
        for b in B:
            h, *ls = b.split('\n')
            if h[0] == '조':
                J += 1; x = ls[0]; ko += len(H.findall(x)); r = f'<div class="b j"><h3>{h}</h3>{e(x)}</div>'; f += r; jj += r
                if len(ls) != 1 or re.search('[A-Za-z]|마크쌤|부탁해요|직접 얘기|[월화수목금토일]요일|이번 주|주차|[세네] 번째 시간', re.sub('“[^”]*”', '', x)): bad.append(f'{w} {h}')
                if J == 1 and not x.endswith('그럼 시작해 볼까요?') or J == 2 and w != 'Beginner DAY 6' and not x.startswith('고마워요, 마크 티쳐!'): bad.append(f'{w} {h} hand-over')
                continue
            m += 1; name, lab = h.split(' | ')
            if name != f'MARK {m}': bad.append(w + ' Mark numbering')
            f += f'<div class="b"><h3>{name}<span>{e(lab)}</span></h3>'; t += f'\n\n\n━━━━━━━━━━  {name}  ━━━━━━━━━━'
            for l in ls:
                g = re.fullmatch(r'(?:\[([^\]]+)\] )?(.+?) :: (.+?)(?: /([35]))?', l)
                if not g: bad.append(f'{w} {name}: {l[:40]}'); continue
                who, a, k, p = g.groups(); allen += a + '\n'; en += len(re.findall(r"[A-Za-z']+", a)); ps += int(p or 0)
                if H.search(a) or '—' in a or not H.search(k) or (c == 'Beginner' and p == '5'): bad.append(f'{w} {name}: {l[:40]}')
                if re.search('(Mon|Tues|Wednes|Thurs|Fri|Satur|Sun)day|this week', a): bad.append(f'{w} {name} weekday')
                tag = f'<span class="w{" n" if "Jenny" in who else ""}">{"Jenny" if "Jenny" in who else "Mark"}</span>' if who else ''
                f += f'<div class="l">{tag}{e(a)}' + (f' <span class="ps">{p}초 쉬기</span>' if p else '') + f'<i>{e(k)}</i></div>'
                if who in ('as Jenny', 'back to Mark'): t += f'\n\n[{who}]'; pre = ''
                else: pre = f'[{who}]'.ljust(10) if who else ''
                # one sentence per line; a sentence that ends inside quotes stays with what follows
                S = re.split(r'(?<=[.!?])(?<!\.\.\.) (?=[A-Z"])', a)
                t += ''.join(f'\n\n{pre if i == 0 else " " * len(pre)}{s}' for i, s in enumerate(S)) + (f'\n\n   · · · PAUSE {p} · · ·' if p else '')
            f += '</div>'
        if J != 2 or "Yes, let's start!" not in allen or not allen.strip().endswith('Over to you, Joy!'): bad.append(w + ' frame')
        print(f'{w}: about {en/118 + ps/60 + ko/330:.1f} min, Joy {ko/5.5:.0f} s, pauses {ps} s')
        both += f'<div class="d">{H1}{f}</div>'; joy += f'<div class="d joy">{H1}{jj}</div>'; mk.append(t)
    made.append((c, both, joy, mk))
if bad: sys.exit('RULES BROKEN:\n' + '\n'.join(bad))
for c, both, joy, mk in made:
    o = f'{OUT}/{c}'; os.makedirs(o, exist_ok=True)
    pdf(both, f'{o}/{c}_1_합본.pdf'); pdf(joy, f'{o}/{c}_2_조이쌤.pdf'); open(f'{o}/{c}_3_Mark.txt', 'w').write(('\n\n\n' + '=' * 40 + '\n\n').join(mk) + '\n')
print('built 6 files')
