"""English version of the 중급반 '4주 동안 받는 것' block (Joy, 12 Dec 2026: '영어로'). Reuses the CSS and layout of
make_curriculum_intermediate.py; writes exports/website/adult-yeongyu-intermediate/Intermediate_4weeks_EN.png.
Run (repo root): .venv/bin/python projects/2026-12-adult-yeongyu/make_curriculum_intermediate_en.py"""
import os, re, subprocess
H = os.path.dirname(os.path.abspath(__file__)); src = open(f"{H}/make_curriculum_intermediate.py", encoding="utf8").read()
ns = {"__file__": f"{H}/make_curriculum_intermediate.py"}
exec(src[:src.index("allb = ")], ns)          # data, CSS and block builders only (no rendering)
ns["GET"] = [("☀️", "Morning voice notes", "20", "Mon–Fri, 7 am: Mark’s “Good morning!” + today’s expression card"),
             ("🎬", "Class videos", "16", "Mon–Thu, 8–10 min: one expression + one tip for sounding natural"),
             ("🎤", "Friday demo videos", "4", "Friday morning: Mark’s model talk + a script frame you fill in"),
             ("🌙", "Goodnight stories", "20", "Mon–Fri night: Mark reads you a 2-minute story"),
             ("✅", "Homework checks", "16", "Mon–Thu: written check + attendance stamp from Joy and Mark in your homework room"),
             ("📣", "Friday shows", "4", "1 → 2 minutes: your own story with the week’s expressions, by video or voice"),
             ("🎧", "Voice feedback", "4", "Saturdays only, once a week: on your week’s homework and talk, by name"),
             ("🎓", "Graduation pack", "3", "Certificate, a letter from Mark, and your first-day vs last-day recordings")]
ns["LEARN"] = [("Expressions", "16"), ("Sound-natural tips", "16"), ("Speaking homework", "16"), ("Talks", "4")]
b = ns["blk_get"]().replace("4주 동안 받는 것", "What you get in 4 weeks").replace(
    "2027년 1월 4일(월) ~ 1월 29일(금) · 월~금 20일 · 하루 약 30~40분 · 🐻 Bear Class",
    "Mon 4 Jan – Fri 29 Jan 2027 · 20 weekdays · about 30–40 min a day · 🐻 Bear Class")
name = "Intermediate_4weeks_EN"
open(f"{ns['HT']}/{name}.html", "w").write(ns["page"](f'<section class="bj-cur">{b}</section>'))
subprocess.run(["npx", "remotion", "still", "src/index.ts", "HtmlShot", f"{ns['OUT']}/{name}.png", f'--props={{"name":"{name}","w":2000,"h":640}}', "--log=error"],
               cwd=f"{ns['R']}/remotion", check=True, stdin=subprocess.DEVNULL)
print(name)

# 20-day curriculum in English (Joy, 12 Dec: '커리큘럼 만들어줘')
ns["WK"] = [(w, c, t) for (w, c, _), t in zip(ns["WK"], ["Talk about me, longer", "What happened", "What I think", "Plans and dreams"])]
ns["WK"] = [(f"W{i+1}", c, t) for i, (_, c, t) in enumerate(ns["WK"])]
SUB = {"and로 이어 말하기": "linking with and", "연음 been_ing": "linking been_ing", "강세 MOST": "stress: MOST", "끊어 읽기": "pausing in chunks",
       "1분 자기소개": "1-min self-intro", "발표회": "Friday show", "과거 -ed 소리": "the -ed sound", "but, then으로 잇기": "linking with but, then",
       "연음 turned_out": "linking turned_out", "억양 ↗↘": "intonation ↗↘", "1분 “있었던 일”": "1-min “what happened”",
       "because로 이유 말하기": "giving reasons with because", "강세 HONest": "stress: HONest", "연음 depends_on": "linking depends_on",
       "used to 소리": "the used to sound", "마크쌤 질문에 내 생각": "My view on Mark’s question", "-ing 소리": "the -ing sound",
       "would 약하게": "a soft would", "강세 리듬": "stress rhythm", "2분 졸업 스피치 🎓": "2-min graduation speech 🎓"}
ns["DAYS"] = [[(SUB.get(a, a), SUB.get(b, b)) for a, b in wk] for wk in ns["DAYS"]]
b = ns["blk_20"]().replace("20일 커리큘럼", "20-day curriculum").replace(
    "하루에 표현 1개 + 자연스럽게 말하는 법 1개. 금요일은 새로 배우지 않고, 한 주 표현으로 발표해요.",
    "One expression + one tip for sounding natural each day. On Fridays there is nothing new: you give a talk with the week’s expressions.")
for k, e in zip("월화수목금", ["Mon", "Tue", "Wed", "Thu", "Fri"]): b = b.replace(f"<div>{k}</div>", f"<div>{e}</div>")
b = b.replace(" · 영상 또는 녹음", " · video or voice")
name = "Intermediate_20days_EN"
open(f"{ns['HT']}/{name}.html", "w").write(ns["page"](f'<section class="bj-cur">{b}</section>'))
subprocess.run(["npx", "remotion", "still", "src/index.ts", "HtmlShot", f"{ns['OUT']}/{name}.png", f'--props={{"name":"{name}","w":2000,"h":700}}', "--log=error"],
               cwd=f"{ns['R']}/remotion", check=True, stdin=subprocess.DEVNULL)
print(name)
