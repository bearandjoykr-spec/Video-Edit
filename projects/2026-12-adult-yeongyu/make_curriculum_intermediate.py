"""어른이 영유 중급반 (🐻 Bear Class) · 4주 동안 받는 것 + 하루 흐름 + 20일 커리큘럼 for the website (Joy, 12 Dec 2026: "중급반 커리큘럼도
새로 만들어줘, 사이트에 올려야 해"). Same look, schedule and rules as the 1기 왕초보반 page (make_curriculum_clear.py); the content steps up:
longer answers, linking ideas, past/future stories, opinions, 1→2-minute talks. Writes exports/website/adult-yeongyu-intermediate/
curriculum-intermediate.html and 중급_4주_구성.png, 중급_하루_흐름.png, 중급_20일_커리큘럼.png.
Run (repo root): .venv/bin/python projects/2026-12-adult-yeongyu/make_curriculum_intermediate.py"""
import os, subprocess
R = os.path.abspath(os.path.join(os.path.dirname(__file__), "../.."))
OUT = f"{R}/exports/website/adult-yeongyu-intermediate"; HT = f"{R}/remotion/public/adult/html"; os.makedirs(OUT, exist_ok=True)
WK = [("1주", "#F08A93", "나를 길게 말해요"), ("2주", "#F2B935", "있었던 일 말하기"), ("3주", "#6CC27A", "내 생각 말하기"), ("4주", "#5B9BE8", "계획과 꿈")]

# 1. what you get, counted
GET = [("☀️", "등원 음성", "20개", "월~금 아침 7시, 마크쌤 “Good morning!” + 오늘의 표현 카드"),
       ("🎬", "수업 영상", "16편", "월~목, 10~12분. 오늘의 표현 1개 + 자연스럽게 말하는 법 1개"),
       ("🎤", "발표 시범 영상", "4편", "금요일 아침, 마크쌤 시범 + 내 말로 채우는 대본 틀"),
       ("🌙", "굿나잇 스토리", "20편", "월~금 밤, 마크쌤이 2분 동안 읽어 주는 이야기"),
       ("✅", "숙제 체크", "16번", "월~목, 숙제방에서 조이쌤·마크쌤이 글로 체크 + 등원 도장"),
       ("📣", "금요일 발표회", "4번", "1분 → 2분, 한 주 표현으로 내 이야기. 영상 또는 녹음으로"),
       ("🎧", "음성 피드백", "4번", "토요일에만, 주 1회. 한 주 숙제와 발표를 듣고 내 이름 불러 가며"),
       ("🎓", "졸업 꾸러미", "3가지", "졸업장, 마크쌤 편지, 입학·졸업 녹음 비교 파일")]
LEARN = [("표현", "16개"), ("자연스럽게 말하기", "16개"), ("말하기 숙제", "16번"), ("발표", "4번")]

# 2. a day (Mon–Thu), then Friday and the weekend
DAY = [("07:00", "등원", "마크쌤 음성 + 오늘의 표현 카드가 공지방에", "1분"),
       ("출근길", "수업 영상", "오늘의 표현, 자연스럽게 말하는 법", "10~12분"),
       ("12:00", "간식 시간", "오늘의 표현으로 내 문장 하나 만들어 말하기", "1분"),
       ("틈틈이", "혼잣말 영어", "지금 하는 일, 드는 생각을 영어로", "수시로"),
       ("21:00 전", "숙제", "오늘의 표현으로 1분 말하기 녹음 → 내 숙제방 (다음 날 오전까지 체크 + 도장)", "5~10분"),
       ("자기 전", "굿나잇 스토리", "듣고 따라 읽기 · (선택) 세 줄 일기", "5~10분")]
WEEK = [("금", "발표회", "아침에 마크쌤 시범 → 밤 9시 전 내 발표를 영상 또는 녹음으로"),
        ("토", "음성 피드백 🎧", "조이쌤·마크쌤이 한 주 숙제 + 발표를 듣고 음성으로 (주 1회)"),
        ("일", "휴원", "주말에 한 일 세 줄 적어 두기 → 월요일 숙제에 써먹기")]

# 3. the 20 days (중급)
DAYS = [
    [("I’m ___, and I work as ___.", "and로 이어 말하기"), ("I’ve been ___ing for ___.", "연음 been_ing"), ("What I like most about ___ is ___.", "강세 MOST"), ("I’m the kind of person who ___.", "끊어 읽기"), ("1분 자기소개", "발표회")],
    [("The other day, I ___.", "과거 -ed 소리"), ("At first, ___. But then ___.", "but, then으로 잇기"), ("It turned out ___.", "연음 turned_out"), ("I was about to ___ when ___.", "억양 ↗↘"), ("1분 “있었던 일”", "발표회")],
    [("I think ___ because ___.", "because로 이유 말하기"), ("To be honest, ___.", "강세 HONest"), ("It depends on ___.", "연음 depends_on"), ("I used to ___, but now ___.", "used to 소리"), ("마크쌤 질문에 내 생각", "발표회")],
    [("I’m planning to ___.", "-ing 소리"), ("If I ___, I would ___.", "would 약하게"), ("I’m looking forward to ___.", "끊어 읽기"), ("By the end of 2027, I want to ___.", "강세 리듬"), ("2분 졸업 스피치 🎓", "발표회")]]

CSS = """
.bj-cur{word-break:keep-all;background:#F5F0E6;padding:44px 40px;font-family:'Pretendard','Noto Sans KR',sans-serif;color:#2B3444;box-sizing:border-box}
.bj-cur *{box-sizing:border-box}
.bj-blk+.bj-blk{margin-top:56px}
.bj-h{font-weight:800;font-size:38px;margin:0 0 6px;letter-spacing:-.5px}
.bj-sub{font-size:20px;color:#6B7280;margin:0 0 24px;font-weight:500}
.bj-get{display:grid;grid-template-columns:repeat(4,minmax(0,1fr));gap:22px}
.bj-g{background:#fff;border-radius:30px;padding:28px 30px;display:flex;gap:20px;align-items:flex-start;box-shadow:0 6px 24px rgba(60,50,30,.06)}
.bj-ic{font-size:46px;line-height:1;font-family:'Apple Color Emoji','Noto Color Emoji',sans-serif}
.bj-gt{font-weight:800;font-size:25px}
.bj-n{font-weight:900;font-size:40px;color:#20305A;margin-left:8px}
.bj-gd{font-size:19px;color:#6B7280;line-height:1.45;margin-top:6px}
.bj-learn{display:flex;gap:16px;flex-wrap:wrap;margin:22px 0 0}
.bj-lc{background:#20305A;color:#fff;border-radius:999px;padding:12px 26px;font-size:22px;font-weight:700}
.bj-lc b{color:#FFE29A;font-weight:900;margin-left:6px}
.bj-day{background:#fff;border-radius:30px;padding:14px 34px;box-shadow:0 6px 24px rgba(60,50,30,.06)}
.bj-r{display:grid;grid-template-columns:150px 200px 1fr 110px;gap:20px;align-items:center;padding:18px 0;border-top:2px dashed #EEE8DC;font-size:22px}
.bj-r:first-child{border-top:none}
.bj-t{font-weight:900;color:#20305A;font-size:23px}
.bj-w{font-weight:800}
.bj-m{text-align:right;color:#6B7280;font-weight:700}
.bj-wk3{display:grid;grid-template-columns:repeat(3,minmax(0,1fr));gap:22px;margin-top:22px}
.bj-wc{background:#fff;border-radius:30px;padding:26px 30px;box-shadow:0 6px 24px rgba(60,50,30,.06)}
.bj-wd{display:inline-flex;width:56px;height:56px;border-radius:18px;background:#20305A;color:#fff;align-items:center;justify-content:center;font-weight:900;font-size:24px;margin-right:14px;vertical-align:middle}
.bj-wt{font-weight:800;font-size:25px;vertical-align:middle}
.bj-wx{font-size:19px;color:#4B5563;line-height:1.5;margin-top:14px}
.bj-tbl{background:#fff;border-radius:30px;padding:16px 30px 10px;box-shadow:0 6px 24px rgba(60,50,30,.06);overflow-x:auto}
.bj-tr{display:grid;grid-template-columns:230px repeat(5,minmax(0,1fr));gap:16px;padding:16px 0;border-top:2px dashed #EEE8DC;align-items:start}
.bj-tr.hd{border-top:none;font-weight:900;color:#6B7280;font-size:20px;padding:10px 0}
.bj-wkb{display:flex;align-items:center;gap:12px}
.bj-wkb span{width:56px;height:56px;border-radius:16px;display:inline-flex;align-items:center;justify-content:center;color:#fff;font-weight:800;font-size:20px;flex:none}
.bj-wkb b{font-size:20px;line-height:1.3}
.bj-s{font-family:'Playfair Display',Georgia,serif;font-size:22px;line-height:1.3}
.bj-sd{font-size:16px;color:#6B7280;margin-top:6px;font-weight:600}
.bj-fr{font-weight:800;font-size:20px;color:#20305A}
@media(max-width:1100px){.bj-get,.bj-wk3{grid-template-columns:1fr 1fr}.bj-tr{min-width:1000px}}
@media(max-width:620px){.bj-get,.bj-wk3{grid-template-columns:1fr}.bj-r{grid-template-columns:90px 1fr;}.bj-r .bj-m{display:none}.bj-cur{padding:28px 16px}}
"""
def blk_get():
    g = "".join(f'<div class="bj-g"><div class="bj-ic">{i}</div><div><div class="bj-gt">{t}<span class="bj-n">{n}</span></div><div class="bj-gd">{d}</div></div></div>' for i, t, n, d in GET)
    l = "".join(f'<span class="bj-lc">{t}<b>{n}</b></span>' for t, n in LEARN)
    return (f'<div class="bj-blk"><h3 class="bj-h">4주 동안 받는 것</h3><p class="bj-sub">2027년 1월 4일(월) ~ 1월 29일(금) · 월~금 20일 · 하루 약 30~40분 · 🐻 Bear Class</p>'
            f'<div class="bj-get">{g}</div><div class="bj-learn">{l}</div></div>')
def blk_day():
    r = "".join(f'<div class="bj-r"><div class="bj-t">{a}</div><div class="bj-w">{b}</div><div>{c}</div><div class="bj-m">{d}</div></div>' for a, b, c, d in DAY)
    w = "".join(f'<div class="bj-wc"><span class="bj-wd">{a}</span><span class="bj-wt">{b}</span><div class="bj-wx">{c}</div></div>' for a, b, c in WEEK)
    return (f'<div class="bj-blk"><h3 class="bj-h">하루는 이렇게 흘러가요</h3><p class="bj-sub">월~목 · 수업은 공지방으로, 숙제는 나·조이쌤·마크쌤 셋만 있는 숙제방으로</p>'
            f'<div class="bj-day">{r}</div><div class="bj-wk3">{w}</div></div>')
def blk_20():
    hd = '<div class="bj-tr hd"><div></div>' + "".join(f"<div>{d}</div>" for d in "월화수목금") + "</div>"
    rows = ""
    for (w, c, th), days in zip(WK, DAYS):
        cells = "".join((f'<div><div class="bj-fr">{s}</div><div class="bj-sd">{d} · 영상 또는 녹음</div></div>' if k == 4 else
                         f'<div><div class="bj-s">{s}</div><div class="bj-sd">{d}</div></div>') for k, (s, d) in enumerate(days))
        rows += f'<div class="bj-tr"><div class="bj-wkb"><span style="background:{c}">{w}</span><b>{th}</b></div>{cells}</div>'
    return (f'<div class="bj-blk"><h3 class="bj-h">20일 커리큘럼</h3><p class="bj-sub">하루에 표현 1개 + 자연스럽게 말하는 법 1개. 금요일은 새로 배우지 않고, 한 주 표현으로 발표해요.</p>'
            f'<div class="bj-tbl">{hd}{rows}</div></div>')
FONTS = ('<link rel="preconnect" href="https://fonts.googleapis.com"><link href="https://fonts.googleapis.com/css2?family=Playfair+Display&family=Noto+Sans+KR:wght@500;800&display=swap" rel="stylesheet">'
         '<link href="https://cdn.jsdelivr.net/gh/orioncactus/pretendard/dist/web/static/pretendard.css" rel="stylesheet">')
page = lambda body: f'<!doctype html><html lang="ko"><head><meta charset="utf-8">{FONTS}<style>body{{margin:0;background:#F5F0E6}}{CSS}</style></head><body style="width:2000px">{body}</body></html>'
allb = f'<section class="bj-cur">{blk_get()}{blk_day()}{blk_20()}</section>'
open(f"{OUT}/curriculum-intermediate.html", "w").write(f"<!-- 어른이 영유 중급반 (Bear Class) · 4주 동안 받는 것 / 하루 흐름 / 20일 커리큘럼. Paste as one block. -->\n{FONTS}\n<style>{CSS}</style>\n{allb}\n")
for name, b, h in [("중급_4주_구성", blk_get(), 620), ("중급_하루_흐름", blk_day(), 830), ("중급_20일_커리큘럼", blk_20(), 680)]:
    open(f"{HT}/{name}.html", "w").write(page(f'<section class="bj-cur">{b}</section>'))
    subprocess.run(["npx", "remotion", "still", "src/index.ts", "HtmlShot", f"{OUT}/{name}.png", f'--props={{"name":"{name}","w":2000,"h":{h}}}', "--log=error"],
                   cwd=f"{R}/remotion", check=True, stdin=subprocess.DEVNULL)
    print(name)
