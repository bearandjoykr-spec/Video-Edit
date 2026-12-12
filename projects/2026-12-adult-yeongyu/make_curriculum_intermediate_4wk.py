"""중급반 (Bear Class) '4주 커리큘럼' section for the website, same layout as the 초급반 section (Joy, 12 Dec 2026: '이건 초급반 기준인데
중급반으로도 만들어줘'): 4 week cards (4 expressions + Friday show) and a navy '4주 뒤엔 이렇게 돼요' panel. Content = the 20-day plan in
make_curriculum_intermediate.py. Writes exports/website/adult-yeongyu-intermediate/curriculum-4weeks-intermediate.html and 중급_4주_커리큘럼.png.
Run (repo root): .venv/bin/python projects/2026-12-adult-yeongyu/make_curriculum_intermediate_4wk.py"""
import os, subprocess
R = os.path.abspath(os.path.join(os.path.dirname(__file__), "../.."))
OUT = f"{R}/exports/website/adult-yeongyu-intermediate"; HT = f"{R}/remotion/public/adult/html"; os.makedirs(OUT, exist_ok=True)
WEEKS = [("1주", "#F08A93", "나를 길게 말해요", ["I’m ___, and I work as ___.", "I’ve been ___ing for ___.", "What I like most about ___ is ___.", "I’m the kind of person who ___."], "1분 자기소개"),
         ("2주", "#F2B935", "있었던 일 말하기", ["The other day, I ___.", "At first, ___. But then ___.", "It turned out ___.", "I was about to ___ when ___."], "1분 “있었던 일” 말하기"),
         ("3주", "#6CC27A", "내 생각 말하기", ["I think ___ because ___.", "To be honest, ___.", "It depends on ___.", "I used to ___, but now ___."], "마크쌤 질문에 내 생각 말하기"),
         ("4주", "#5B9BE8", "계획과 꿈", ["I’m planning to ___.", "If I ___, I would ___.", "I’m looking forward to ___.", "By the end of 2027, I want to ___."], "2분 졸업 스피치 🎓")]
GOALS = [("🎤", "2분 동안 영어로<br>내 이야기 하기"), ("📖", "있었던 일을<br>순서대로 이어 말하기"), ("💬", "내 생각을<br>이유와 함께 말하기"), ("🌍", "외국인 친구·동료와<br>대화 길게 이어가기")]
CSS = """
.bj4{word-break:keep-all;background:#F5F0E6;padding:30px 112px 30px;font-family:'Pretendard','Noto Sans KR',sans-serif;color:#20305A;box-sizing:border-box;text-align:center}
.bj4 *{box-sizing:border-box}
.bj4-k{font-size:20px;font-weight:800;letter-spacing:.28em;color:#A07C2C}
.bj4-h{font-size:76px;font-weight:900;margin:14px 0 26px;letter-spacing:-1px}
.bj4-s{font-size:26px;color:#6B7280;margin:0 0 86px}
.bj4-g{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:30px;text-align:left}
.bj4-c{background:#fff;border-radius:40px;padding:40px 38px 44px;box-shadow:0 8px 30px rgba(60,50,30,.07)}
.bj4-b{width:88px;height:88px;border-radius:24px;display:flex;align-items:center;justify-content:center;color:#fff;font-weight:800;font-size:25px}
.bj4-t{font-size:30px;font-weight:800;margin:36px 0 26px}
.bj4-l{font-family:'Playfair Display',Georgia,serif;font-size:25px;color:#2B3444;padding:16px 0;border-top:2px dashed #EEE8DC;line-height:1.35}
.bj4-f{font-size:22px;font-weight:800;padding-top:18px;border-top:2px dashed #EEE8DC}
.bj4-n{background:#1E2D50;border-radius:44px;margin-top:46px;padding:56px 52px 52px}
.bj4-nh{color:#E9B949;font-size:36px;font-weight:900;margin:0 0 40px}
.bj4-ng{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:24px}
.bj4-o{background:#2A3A5E;border-radius:30px;padding:34px 20px 38px;color:#fff;font-size:26px;font-weight:700;line-height:1.5}
.bj4-o i{display:block;font-style:normal;font-size:46px;margin-bottom:18px;font-family:'Apple Color Emoji','Noto Color Emoji',sans-serif}
@media(max-width:1100px){.bj4{padding:30px 20px}.bj4-g,.bj4-ng{grid-template-columns:1fr 1fr}.bj4-h{font-size:52px}}
@media(max-width:620px){.bj4-g,.bj4-ng{grid-template-columns:1fr}}
"""
cards = "".join(f'<div class="bj4-c"><div class="bj4-b" style="background:{c}">{w}</div><div class="bj4-t">{t}</div>'
                + "".join(f'<div class="bj4-l">{s}</div>' for s in L) + f'<div class="bj4-f">금 발표회: {f}</div></div>' for w, c, t, L, f in WEEKS)
goals = "".join(f'<div class="bj4-o"><i>{i}</i>{t}</div>' for i, t in GOALS)
body = (f'<section class="bj4"><div class="bj4-k">4-WEEK CURRICULUM · 중급반</div><h2 class="bj4-h">4주 커리큘럼</h2>'
        f'<p class="bj4-s">매일 표현 하나, 자연스럽게 말하는 법 하나. 금요일 발표회는 녹음이든 영상이든 편한 걸로 내면 돼요!</p>'
        f'<div class="bj4-g">{cards}</div><div class="bj4-n"><div class="bj4-nh">4주 뒤엔 이렇게 돼요</div><div class="bj4-ng">{goals}</div></div></section>')
FONTS = ('<link href="https://fonts.googleapis.com/css2?family=Playfair+Display&display=swap" rel="stylesheet">'
         '<link href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard/dist/web/static/pretendard.css" rel="stylesheet">')
open(f"{OUT}/curriculum-4weeks-intermediate.html", "w").write(f"<!-- 어른이 영유 중급반 (Bear Class) · 4주 커리큘럼. Paste as one block. -->\n{FONTS}\n<style>{CSS}</style>\n{body}\n")
name = "중급_4주_커리큘럼"
open(f"{HT}/{name}.html", "w").write(f'<!doctype html><html lang="ko"><head><meta charset="utf-8">{FONTS}<style>body{{margin:0;background:#F5F0E6}}{CSS}</style></head><body style="width:2000px">{body}</body></html>')
subprocess.run(["npx", "remotion", "still", "src/index.ts", "HtmlShot", f"{OUT}/{name}.png", f'--props={{"name":"{name}","w":2000,"h":1480}}', "--log=error"],
               cwd=f"{R}/remotion", check=True, stdin=subprocess.DEVNULL)
print(name)
