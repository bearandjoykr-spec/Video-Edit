"""4주 커리큘럼 두 가지 버전 (Joy, 7 Dec 2026): some people said the curriculum looks easy, so the website shows the original
(기본 · 왕초보) and a harder one (도전 · 한 단계 더) underneath, same weekly themes and Friday shows. Same look as the site's cards
(white rounded cards on cream, coloured week badges, serif English). Writes:
  exports/website/adult-yeongyu-1/curriculum-2-levels.html  (a section Mark can paste into the site; cards wrap on phones)
  exports/website/adult-yeongyu-1/커리큘럼_기본.png, 커리큘럼_도전.png, 커리큘럼_2버전.png
Run (repo root): .venv/bin/python projects/2026-12-adult-yeongyu/make_curriculum_levels.py"""
import os, subprocess
R = os.path.abspath(os.path.join(os.path.dirname(__file__), "../.."))
OUT = f"{R}/exports/website/adult-yeongyu-1"; os.makedirs(OUT, exist_ok=True)
WEEKS = [("1주", "#F08A93", "입학: 나를 소개해요"), ("2주", "#F2B935", "나의 하루"), ("3주", "#6CC27A", "묻고 답하기"), ("4주", "#5B9BE8", "내 이야기")]
BASIC = [
    (["Hello! I’m ___.", "I’m from ___. I live in ___.", "I like ___. / I don’t like ___.", "I have ___."], "30초 자기소개"),
    (["I’m ___ing.", "I usually ___.", "Let’s ___!", "I need to ___."], "30초 “내 아침” 말하기"),
    (["Can I have ___?", "Do you ___? → Yes, I do.", "Where is ___?", "How much is it?"], "마크쌤 질문 3개에 답하기"),
    (["Yesterday, I ___ed.", "I went to ___. / I ate ___.", "I want to ___.", "I’m learning English because ___."], "1분 졸업 스피치 🎓"),
]
HARD = [
    (["I’m ___, but you can call me ___.", "I’ve lived in ___ for ___ years.", "I’m really into ___ these days.", "I have a ___ who ___."], "1분 자기소개 + 질문 받기"),
    (["Before I ___, I usually ___.", "I’m in the middle of ___ing.", "I’m supposed to ___, but ___.", "I’ve been ___ing since ___."], "1분 “내 하루” 말하기"),
    (["Could I get ___, please?", "Have you ever ___? → Yes, I have.", "Do you know where ___ is?", "Would you mind ___ing?"], "마크쌤 질문 5개 + 되묻기"),
    (["Last weekend, I ___, and then I ___.", "I was going to ___, but ___.", "I’m planning to ___.", "The reason I’m learning English is that ___."], "2분 졸업 스피치 🎓"),
]
LEVELS = [("basic", "기본", "#CFEFCB", "왕초보", "영어가 정말 처음이라면, 여기서부터", BASIC),
          ("hard", "도전", "#FFD9C7", "한 단계 더", "기본이 쉽게 느껴진다면, 같은 주제를 더 길고 자연스러운 문장으로", HARD)]
CSS = """
.bj-cur{word-break:keep-all;background:#F5F0E6;padding:44px 40px;font-family:'Pretendard','Noto Sans KR',sans-serif;color:#2B3444;box-sizing:border-box}
.bj-cur *{box-sizing:border-box}
.bj-lv{margin:0 0 26px}
.bj-lv+.bj-lv{margin-top:54px}
.bj-head{display:flex;align-items:center;gap:14px;flex-wrap:wrap;margin:0 0 6px}
.bj-chip{padding:6px 18px;border-radius:999px;font-weight:800;font-size:20px}
.bj-title{font-weight:800;font-size:34px;margin:0}
.bj-sub{font-size:19px;color:#6B7280;margin:0 0 22px;font-weight:500}
.bj-grid{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:32px}
@media(max-width:1100px){.bj-grid{grid-template-columns:repeat(2,minmax(0,1fr))}}
@media(max-width:620px){.bj-grid{grid-template-columns:1fr}.bj-cur{padding:28px 18px}}
.bj-card{background:#fff;border-radius:40px;padding:42px 42px 34px;box-shadow:0 6px 24px rgba(60,50,30,.06)}
.bj-wk{width:96px;height:96px;border-radius:26px;display:flex;align-items:center;justify-content:center;color:#fff;font-weight:800;font-size:28px}
.bj-theme{font-weight:800;font-size:31px;margin:26px 0 22px;letter-spacing:-.5px}
.bj-ln{font-family:'Playfair Display',Georgia,serif;font-size:27px;line-height:1.35;padding:16px 0;border-top:2px dashed #EEE8DC}
.bj-fri{border-top:2px dashed #EEE8DC;padding-top:16px;font-weight:800;font-size:23px;color:#20305A}
.bj-tag{display:inline-block;margin-left:8px;padding:2px 10px;border-radius:8px;font-size:15px;font-weight:800;vertical-align:3px}
"""
def section(lv):
    key, name, col, tag, sub, rows = lv
    cards = "".join(
        f'<div class="bj-card"><div class="bj-wk" style="background:{c}">{w}</div><div class="bj-theme">{th}</div>'
        + "".join(f'<div class="bj-ln">{x}</div>' for x in lines) + f'<div class="bj-fri">금 발표회: {fri}</div></div>'
        for (w, c, th), (lines, fri) in zip(WEEKS, rows))
    return (f'<div class="bj-lv" id="bj-{key}"><div class="bj-head"><span class="bj-chip" style="background:{col}">{name} 버전</span>'
            f'<h3 class="bj-title">4주 커리큘럼 · {tag}</h3></div><p class="bj-sub">{sub}</p><div class="bj-grid">{cards}</div></div>')
FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Playfair+Display&family=Noto+Sans+KR:wght@500;800&display=swap" rel="stylesheet">'
         '<link href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard/dist/web/static/pretendard.css" rel="stylesheet">')
def page(body, width):
    return f'<!doctype html><html lang="ko"><head><meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">{FONTS}<style>body{{margin:0;background:#F5F0E6}}{CSS}</style></head><body style="width:{width}px">{body}</body></html>'
both = f'<section class="bj-cur">{section(LEVELS[0])}{section(LEVELS[1])}</section>'
# the snippet for the site: fonts + style + section, no page shell
open(f"{OUT}/curriculum-2-levels.html", "w").write(f"<!-- 어른이 영유 1기 · 4주 커리큘럼 2가지 버전 (기본 / 도전). Paste as one block. -->\n{FONTS}\n<style>{CSS}</style>\n{both}\n")
tmp = f"{R}/remotion/public/adult/html"   # rendered with Remotion's HtmlShot (Chrome) at 2000 px wide
for name, body, h in [("커리큘럼_2버전", both, 1650), ("커리큘럼_기본", f'<section class="bj-cur">{section(LEVELS[0])}</section>', 860),
                      ("커리큘럼_도전", f'<section class="bj-cur">{section(LEVELS[1])}</section>', 860)]:
    open(f"{tmp}/{name}.html", "w").write(page(body, 2000))
    subprocess.run(["npx", "remotion", "still", "src/index.ts", "HtmlShot", f"{OUT}/{name}.png", f'--props={{"name":"{name}","w":2000,"h":{h}}}', "--log=error"],
                   cwd=f"{R}/remotion", check=True, stdin=subprocess.DEVNULL)
    print(name)
