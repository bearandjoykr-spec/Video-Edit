# Builds the Week 1 lesson scripts from week1_script_data.py:
#   Week1_수업영상대본_KO.md       full script, Korean (Joy)
#   Week1_lesson_scripts_EN.md      full script, English (Mark)
#   Week1_촬영대본_조이.md          Joy's own cuts only, numbered (Korean)
#   Week1_Shot_list_Mark.md         Mark's own cuts only, numbered (English)
import os, re
HERE = os.path.dirname(os.path.abspath(__file__))
exec(open(os.path.join(HERE, "week1_script_data.py"), encoding="utf8").read())

def cuts(day):
    """Number every spoken item (M/J/HW) in order: 월-01, 월-02 …"""
    n = 0
    for (sk, se), items in day["sections"]:
        for it in items:
            if it[0] in ("M", "J", "HW"):
                n += 1
                yield (sk, se), it, n
            else:
                yield (sk, se), it, None

def cid(day, n, en=False):
    return f"{day['tag'][1 if en else 0]}-{n:02d}"

FILM_KO = """## 따로 찍을 때 규칙 (두 분 똑같이)
- **가로(16:9), 민무늬 벽, 사람은 화면 오른쪽.** 화면 **왼쪽 40%는 비워 두기**: 설명 카드 자리예요.
- **카메라는 눈높이, 가슴 위까지(같은 거리).** 두 분 화면 크기가 같아야 이어 붙였을 때 자연스러워요.
- **렌즈를 보고 말해요.** 대화 컷도 상대 대신 렌즈(학생)를 보고 말하면 돼요.
- **컷마다 따로 녹화, 파일 이름에 컷 번호**(예: 월-05). 앞뒤로 1초씩 웃으며 가만히 있어 주세요.
- **⏸ ⏳ 쉬는 시간은 기다리지 않아도 돼요.** 문장 하나 말하고 잠깐 멈추면, 2초·5초 쉼은 편집에서 넣어요.
- 틀리면 그 컷만 다시. 자연스러운 웃음은 그대로 써요.
"""
FILM_EN = """## Filming separately: rules for both of you
- **Landscape (16:9), plain wall, you on the right of the frame.** Leave the **left 40% empty** for the cards.
- **Camera at eye level, chest up, same distance for both.** Then the cuts match when joined.
- **Look into the lens.** In dialogue cuts too, talk to the lens (the students), not off to the side.
- **One clip per cut, file named with the cut number** (e.g. Mon-04). Hold still and smile for 1 second before and after.
- **No need to wait out ⏸ / ⏳ pauses.** Say a line, pause briefly; the 2- and 5-second gaps are added in editing.
- If you slip, redo just that cut. Natural laughs stay in.
"""

def head_ko():
    o = ["# 🐻 Cub Class · 1주차 수업영상 대본 (한국어판)", "",
         "월~목 4편, **각 약 8분** · v4, 2026년 12월 17일 · 조이쌤과 마크쌤이 따로 찍어서 합쳐요", "",
         "## 이번 버전의 원칙",
         "1. **기본 문장은 쉽게:** 진짜 왕초보도 안심하고 따라와요.",
         "2. **🇬🇧 영국식 한 끗은 하루 딱 1개:** 아는 문장이어도 \"이건 새롭네\"가 하루 하나 남아요.",
         "3. **이어 말하기:** 매일 한 줄씩 붙여서 금요일에 30초 자기소개가 돼요.",
         "4. **8분은 새 내용이 아니라 '내가 말하는 시간'으로 채워요:** 쉐도잉, 두 바퀴 바꿔 말하기, 대답해 보기, 역할극.",
         "5. **마크쌤의 1분 영국 이야기:** 우리 반만의 차별점이에요.", "",
         "**이어 말하기 → 금요일 30초 자기소개**",
         "> 월 Hello! I'm Jenny, and I'm a coffee lover.",
         "> 화 + I'm from Busan. I live in a flat in Seoul.",
         "> 수 + I love K-dramas. I don't like Mondays!",
         "> 목 + I've got a dog.",
         "> 금 + Lovely to meet you!", "",
         "## 표기",
         "- **Mark**(영어) · **Joy**(한국어) · 🖥 = 화면 카드(편집) · `⏸` = 따라 말하기 2초 · `⏳` = 대답하기 5초",
         "- 대사 앞 **[월-05]** 같은 번호는 촬영 컷 번호예요. 사람별 촬영 대본과 같아요.", "",
         "## 매번 같은 순서 (약 8분)", "| 단계 | 시간 | 내용 |", "|---|---|---|"]
    o += [f"| {a} | {b} | {c} |" for a, b, c in STEPS_KO]
    return o

def head_en():
    o = ["# 🐻 Cub Class · Week 1 lesson video scripts (English version)", "",
         "Mon–Thu, 4 videos, **about 8 min each** · v4, 17 December 2026 · Joy and Mark film separately; the editor joins the cuts", "",
         "## The idea behind this version",
         "1. **Easy base sentences.** Even true beginners can follow.",
         "2. **🇬🇧 One British twist a day.** Even students who know the sentence learn one thing a real Brit says.",
         "3. **Build-up.** Each day adds one line; by Friday it's a 30-second self-introduction.",
         "4. **The 8 minutes are filled with students speaking, not new content:** shadowing, two swap rounds, answering Mark, role-play.",
         "5. **Mark's 1-minute British story** each day: what makes this class different. Change any detail to fit your own life.", "",
         "**Build-up → Friday's 30-second self-intro**",
         "> Mon: Hello! I'm Jenny, and I'm a coffee lover.",
         "> Tue: + I'm from Busan. I live in a flat in Seoul.",
         "> Wed: + I love K-dramas. I don't like Mondays!",
         "> Thu: + I've got a dog.",
         "> Fri: + Lovely to meet you!", "",
         "## How to read this script",
         "- **Mark** speaks English. **Joy** speaks Korean; her lines are given here in English, *in italics*.",
         "- 🖥 = on-screen card (editor) · `⏸` = 2-second pause to repeat · `⏳` = 5-second pause to answer",
         "- **[Mon-05]** etc. is the cut number, the same as in your shot list.", "",
         "## Every lesson runs the same way (about 8 min)", "| Step | Time | What |", "|---|---|---|"]
    o += [f"| {a} | {b} | {c} |" for a, b, c in STEPS_EN]
    return o

def full(en):
    o = head_en() if en else head_ko()
    for day in DAYS:
        o += ["", "---", "", f"## {day['en' if en else 'ko']}"]
        last = None
        for (sk, se), it, n in cuts(day):
            sec = se if en else sk
            if sec != last:
                o += ["", f"### {sec}"]; last = sec
            tag = f"[{cid(day, n, en)}] " if n else ""
            k = it[0]
            if k == "M":
                o.append(f"{tag}**Mark** {it[1]}")
            elif k == "J":
                o.append(f"{tag}**Joy** *{it[2]}*" if en else f"{tag}**Joy** {it[1]}")
            elif k == "C":
                o.append(f"> 🖥 {it[2] if en else it[1]}")
            elif k == "Q":
                o.append(f"> {it[1]}")
            elif k == "HW":
                o.append(f"{tag}**Joy** " + ("*(reads the homework)*" if en else "(숙제 읽어 주기)"))
                o += [f"{i}. {t}" for i, t in enumerate(it[2] if en else it[1], 1)]
    o += ["", "---", "", FILM_EN if en else FILM_KO]
    return "\n".join(o)

def shots(who):
    en = who == "M"
    if en:
        o = ["# 🎬 Mark's shot list · Cub Class Week 1 (Mon–Thu)", "",
             "Only **your** cuts, in order. Joy films hers separately; the editor joins them by number.",
             "*(Joy: …)* in grey shows what Joy has just said, so you know where you are. Full script: Week1_Lesson_Scripts_English.", ""]
    else:
        o = ["# 🎬 조이쌤 촬영 대본 · Cub Class 1주차 (월~목)", "",
             "**조이쌤 컷만** 순서대로 모았어요. 마크쌤은 따로 찍고, 편집에서 번호대로 이어 붙여요.",
             "(마크쌤: …)은 바로 앞에 마크쌤이 하는 말이에요. 흐름만 보시면 돼요. 전체 대본: 1주차_수업영상대본_한국어", ""]
    o.append(FILM_EN if en else FILM_KO)
    for day in DAYS:
        o += ["---", "", f"## {day['en' if en else 'ko']}"]
        prev = None; last = None; count = 0
        for (sk, se), it, n in cuts(day):
            k = it[0]
            if n is None:
                continue
            spk = "M" if k == "M" else "J"
            if spk == who:
                sec = se if en else sk
                cue = None
                if prev and prev[0] != who:
                    cue = f"> *(Joy: {prev[1]})*" if en else f"> (마크쌤: {prev[1]})"
                if sec != last:
                    if cue and last is not None:
                        o.append(cue); cue = None
                    o += ["", f"### {sec}"]; last = sec
                if cue:
                    o.append(cue)
                if k == "M":
                    o.append(f"**[{cid(day, n, True)}]** {it[1]}")
                elif k == "J":
                    o.append(f"**[{cid(day, n)}]** {it[1]}")
                else:
                    o.append(f"**[{cid(day, n)}]** 숙제 읽어 주기:")
                    o += [f"{i}. {t}" for i, t in enumerate(it[1], 1)]
                count += 1
            if k == "M":
                prev = ("M", it[1][:70] + ("…" if len(it[1]) > 70 else ""))
            elif k == "J":
                prev = ("J", it[2][:80] + ("…" if len(it[2]) > 80 else ""))
            else:
                prev = ("J", "reads the homework" if en else "숙제")
        o += ["", (f"*{count} cuts*" if en else f"*컷 {count}개*"), ""]
    o += ["---", ""]
    if en:
        o += ["## 🎭 Reaction cuts (film once, used all week)",
              "Joy is in Korea and you are in the UK, so these short clips make the dialogues feel like you're together. "
              "Film each one on its own, same set-up as the lessons, file named with its number (e.g. Mark_R-03). "
              "Look into the lens, as if Joy has just spoken.", ""]
        o += [f"**[Mark_{r}]** {t}" for r, t in REACT_M]
    else:
        o += ["## 🎭 리액션 컷 (한 번만 찍으면 일주일 내내 써요)",
              "마크쌤은 영국, 조이쌤은 한국이라 같이 찍을 수 없어서, 이 짧은 컷들로 대화가 같이 있는 것처럼 보이게 이어 붙여요. "
              "수업과 같은 자리·같은 화면에서 하나씩 따로 찍고, 파일 이름에 번호(예: Joy_R-03)를 붙여 주세요. "
              "마크쌤이 방금 말했다고 생각하고 렌즈를 보면 돼요.", ""]
        o += [f"**[Joy_{r}]** {t}" for r, t, _ in REACT_J]
    o += ["", ("**Matching the two cameras:** face a window (daylight), plain light wall behind, phone at eye level, "
               "chest up. The editor matches colour and size." if en else
               "**두 화면 맞추기:** 창문을 마주 보고(자연광), 뒤는 밝은 민무늬 벽, 휴대폰은 눈높이, 가슴 위까지. "
               "색감과 크기는 편집에서 맞춰요.")]
    return "\n".join(o)


def both():
    o = ["# 🐻 Cub Class · 1주차 수업영상 대본 (마크쌤 + 조이쌤 합본)",
         "# Week 1 lesson video scripts (Mark + Joy, combined)", "",
         "월~목 4편, 각 약 8분 · v4, 2026년 12월 17일 · Mon–Thu, about 8 min each", "",
         "## 읽는 법 · How to read",
         "- **Mark** 영어로 말해요. Speaks English.",
         "- **Joy** 한국어로 말해요. 괄호 안 영어는 마크쌤을 위한 뜻이에요(화면에는 안 나와요). "
         "Joy speaks Korean; the English in brackets is what she means, for Mark (not shown on screen).",
         "- 🖥 화면 카드 · on-screen card (editor) · `⏸` 2초 따라 말하기 · 2 s to repeat · `⏳` 5초 대답하기 · 5 s to answer",
         "- **[월-05 / Mon-05]** 촬영 컷 번호 · cut number (same in each shot list)", "",
         "## 매번 같은 순서 · Every lesson (about 8 min)", "| 단계 · Step | 시간 · Time | 내용 · What |", "|---|---|---|"]
    o += [f"| {a[0]} · {b[0].split(' ',1)[1] if ' ' in b[0] else b[0]} | {a[1]} | {a[2]} · {b[2]} |" for a, b in zip(STEPS_KO, STEPS_EN)]
    for day in DAYS:
        o += ["", "---", "", f"## {day['ko']}", f"*{day['en']}*"]
        last = None
        for (sk, se), it, n in cuts(day):
            if sk != last:
                o += ["", f"### {sk} · " + (se[2:] if se[0] in "①②③④⑤⑥⑦⑧" else se.split(' · ', 1)[-1])]; last = sk
            tag = f"[{cid(day, n)} / {cid(day, n, True)}] " if n else ""
            k = it[0]
            if k == "M":
                o.append(f"{tag}**Mark** {it[1]}")
            elif k == "J":
                same = it[2].endswith("(in English)")
                o.append(f"{tag}**Joy** {it[1]}" + ("" if same else f" *({it[2]})*"))
            elif k == "C":
                o.append(f"> 🖥 {it[1]}" + ("" if it[1] == it[2] else f" *({it[2]})*"))
            elif k == "Q":
                o.append(f"> {it[1]}")
            elif k == "HW":
                o.append(f"{tag}**Joy** 숙제 읽어 주기 *(reads the homework)*")
                o += [f"{i}. {a}" + ("" if a == b else f" *({b})*") for i, (a, b) in enumerate(zip(it[1], it[2]), 1)]
    o += ["", "---", "", "## 🎭 리액션 컷 · Reaction cuts",
          "따로 찍은 두 분을 같이 있는 것처럼 이어 주는 짧은 컷이에요. 한 번 찍으면 일주일 내내 써요. "
          "*(Short clips that make the separately filmed dialogues feel shared. Film once, use all week.)*", "",
          "| Joy | Mark |", "|---|---|"]
    o += [f"| {j[0]} {j[1]} *({j[2]})* | {m[0]} {m[1]} |" for j, m in zip(REACT_J, REACT_M)]
    o += ["", "---", "", FILM_KO, FILM_EN]
    return "\n".join(o)

files = {"Week1_대본_합본_KO-EN.md": both(), "Week1_수업영상대본_KO.md": full(False), "Week1_lesson_scripts_EN.md": full(True),
         "Week1_촬영대본_조이.md": shots("J"), "Week1_Shot_list_Mark.md": shots("M")}
for name, text in files.items():
    open(os.path.join(HERE, name), "w", encoding="utf8").write(text + "\n")

# rough length check: English 1.8 words/s, Korean 6.5 syllables/s, ⏸ 2.5 s, ⏳ 5.5 s, +4 s per card
for day in DAYS:
    sec = 0
    for _, it, _ in cuts(day):
        if it[0] == "M" or it[0] == "Q":
            t = it[1]; sec += len(re.findall(r"[A-Za-z']+", t)) / 1.4 + t.count("⏸") * 2.5 + t.count("⏳") * 5.5
        elif it[0] == "J":
            sec += len(re.sub(r"[^가-힣]", "", it[1])) / 6.5 + len(re.findall(r"[A-Za-z']+", it[1])) / 2.5
        elif it[0] == "HW":
            sec += sum(len(x) for x in it[1]) / 8
        elif it[0] == "C":
            sec += 4
    print(day["tag"][1], "≈ %.1f min" % (sec / 60))
