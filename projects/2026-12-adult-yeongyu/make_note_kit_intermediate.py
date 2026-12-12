"""틈틈이 영어 노트 · 중급 (Joy, 12 Dec 2026). Same layout as make_note_kit.py (its CSS and page builder are reused), content from
note_kit_intermediate_content.py. Writes exports/kakao/틈틈이노트_중급/틈틈이노트_중급_NN.png.
Run (repo root): .venv/bin/python projects/2026-12-adult-yeongyu/make_note_kit_intermediate.py"""
import os, subprocess, sys
H = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, H)
import note_kit_intermediate_content as C
src = open(f"{H}/make_note_kit.py", encoding="utf8").read()
src = src[:src.index("P = []")].replace('<span class="tag">틈틈이 영어 노트</span>', f'<span class="tag">{C.TAG}</span>')
ns = {"__file__": f"{H}/make_note_kit.py"}; exec(src, ns)
ns["PR"].clear(); ns["PR"].update(C.PR)
pr, rows, pattern, page = ns["pr"], ns["rows"], ns["pattern"], ns["page"]
OUT = f"{ns['R']}/exports/kakao/틈틈이노트_중급"; os.makedirs(OUT, exist_ok=True)

def feel(t1, c1, L1, t2, c2, L2):
    b = lambda t, c, L: f'<div class="box" style="background:{c}"><h3>{t}</h3>' + "".join(f'<div class="w"><span class="e">{e}<small>{pr(e)}</small></span><span class="k">{k}</span></div>' for e, k in L) + "</div>"
    return f'<div class="two">{b(t1, c1, L1)}{b(t2, c2, L2)}</div>'

P = list(C.P)
lad = "".join(f'<div class="lad"><div class="k">{k}<small>🗣 {pr(a + " " + (m + " " if m else "") + v)}</small></div><div class="e">{a}'
              + (f'<b style="background:{C.COL[i]}">{m}</b>' if m else " ") + f'{v}</div></div>' for i, (k, a, m, v) in enumerate(C.LAD))
P.append((1, f'<div class="kick">지나간 일, 한 단어로 마음이 달라져요</div><h1>I ___ have <em>called.</em></h1><div class="sub">have + 과거분사로 ‘그때’를 말해요</div>{lad}', C.TIPS["ladder"]))
P.append((2, '<div class="kick">부탁·질문을 부드럽게</div><h1>부드럽게 묻는 <em>6가지</em></h1><div class="sub">문장 앞에 붙이기만 하면 훨씬 공손해져요</div>'
          + "".join(f'<div class="qt"><div class="q" style="font-size:36px">{q}<small>{k}</small></div><div class="x">{e}<u>🗣 {pr(e)}</u><i>{t}</i></div></div>' for q, k, e, t in C.Q), None))
FX = '<style>.w .e{font-size:33px}.w .k{font-size:23px;max-width:140px}.two{gap:22px}</style>'
P.append((0, FX + '<div class="kick">good, tired 말고 한 단계 더</div><h1>기분 단어 <em>①</em></h1><div class="sub">chuffed · knackered · gutted = 영국에서 정말 자주 써요 🇬🇧</div>' + feel(*C.FEEL1), C.TIPS["f1"]))
P.append((4, FX + '<div class="kick">통째로 외워 두면 바로 쓰는 말</div><h1>기분 표현 <em>②</em></h1><div class="sub">It ___ / I’m ___ 에 넣어 말해요</div>' + feel(*C.FEEL2), C.TIPS["f2"]))
P.append((1,) + pattern("마크쌤이 약속 잡을 때 쓰는 말 🇬🇧", "약속 <em>잡기</em>", "만나는 시간 정하고, 늦고, 미룰 때", C.SCHED, C.TIPS["sched"]))
for th, kick, title, sub, L, tip in C.PATTERNS: P.append((th,) + pattern(kick, title, sub, L, tip))

for i, (th, body, tip) in enumerate(P, 1):
    name = f"NoteB{i:02d}"
    open(f"{ns['HT']}/{name}.html", "w", encoding="utf8").write(page(i, th, body, tip))
    subprocess.run(["npx", "remotion", "still", "src/index.ts", "HtmlShot", f"{OUT}/틈틈이노트_중급_{i:02d}.png", f'--props={{"name":"{name}","w":1080,"h":1350}}', "--log=error"],
                   cwd=f"{ns['R']}/remotion", check=True, stdin=subprocess.DEVNULL)
    print(name)
