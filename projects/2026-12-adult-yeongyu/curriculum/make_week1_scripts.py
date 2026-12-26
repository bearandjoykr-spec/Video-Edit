# Builds the Week 1 lesson scripts from week1_script_data.py:
#   Week1_수업영상대본_KO.md       full script, Korean (Joy)
#   Week1_lesson_scripts_EN.md      full script, English (Mark)
#   Week1_촬영대본_조이.md          Joy's own cuts only, numbered (Korean)
#   Week1_Shot_list_Mark.md         Mark's own cuts only, numbered (English)
#   WEEK1_LEVEL=intermediate builds the 중급반 set (Week1_중급_*) from week1_intermediate_data.py.
import os, re
HERE = os.path.dirname(os.path.abspath(__file__))
MID = os.environ.get("WEEK1_LEVEL") == "intermediate"
exec(open(os.path.join(HERE, "week1_intermediate_data.py" if MID else "week1_script_data.py"), encoding="utf8").read())
LV_KO, LV_EN = ("중급반", "Intermediate Class") if MID else ("초급반", "Beginner Class")
VER_KO, VER_EN = ("v1, 2026년 12월 26일", "v1, 26 December 2026") if MID else ("v5, 2026년 12월 26일", "v5, 26 December 2026")
LEN = "9" if MID else "8"
if MID:
    BUILD = ["월 / Mon: I'm Jenny, and I work in marketing. I'm a bit of a foodie.",
             "화 / Tue: + I've been working here for five years. I've been doing yoga for ages, too.",
             "수 / Wed: + What I like most about my job is the people. I'm not keen on Mondays, though.",
             "목 / Thu: + I'm the sort of person who plans everything.",
             "금 / Fri: + Lovely to meet you! → 1분 / 1 minute"]
    IDEA_KO = ["1. **대답 + 한 문장 더:** 짧은 정답보다 이어 가는 힘을 길러요.", "2. **하루에 표현 하나, 자연스럽게 말하는 법 하나:** 이어 말하기 → 연음 → 강세 → 끊어 읽기.",
               "3. **🇬🇧 영국식 한 끗은 하루 딱 1개:** a bit of a · for ages · not keen on · the sort of.", "4. **한국인이 자주 틀리는 곳을 콕 집어요:** work as an office worker, I'm learning for 3 years 같은 문장.",
               "5. **영국 이야기는 질문을 먼저:** 답을 찾으며 듣는 듣기 연습이에요."]
    IDEA_EN = ["1. **Answer + one more sentence.** Keeping going matters more than a short correct answer.", "2. **One expression and one way to sound natural a day:** linking → joined sounds → stress → pausing.",
               "3. **🇬🇧 One British twist a day:** a bit of a · for ages · not keen on · the sort of.", "4. **We target the mistakes Koreans really make,** e.g. 'I work as an office worker', 'I'm learning for 3 years'.",
               "5. **Mark's British story starts with a question,** so it's listening practice too. Change any detail to fit your own life."]
else:
    BUILD = ["월 / Mon: Hello! I'm Jenny, and I'm a coffee lover.", "화 / Tue: + I'm from Busan. I live in a flat in Seoul.",
             "수 / Wed: + I love K-dramas. I don't like Mondays!", "목 / Thu: + I've got a dog.", "금 / Fri: + Lovely to meet you! → 30초 / 30 seconds"]

def cuts(day):
    """Number every spoken item (M/J/HW) in order: 월-01, 월-02 …"""
    n = 0; extra = 0
    for (sk, se), items in day["sections"]:
        for it in items:
            if it[0] in ("M", "J", "HW"):
                n += 1; extra = 0
                yield (sk, se), it, f"{n:02d}"
            elif it[0] == "X":                   # removed cut: its number stays unused
                n += 1; extra = 0
            elif it[0] in ("M+", "J+"):          # inserted later: keeps every other number the same
                extra += 1
                yield (sk, se), (it[0][0],) + it[1:], f"{n:02d}{chr(96 + extra)}"
            else:
                yield (sk, se), it, None

def cid(day, n, en=False):
    return f"{day['tag'][1 if en else 0]}-{n}"

FILM_KO = """## 따로 찍을 때 규칙 (두 분 똑같이)
- **가로(16:9), 민무늬 벽, 사람은 화면 오른쪽.** 화면 **왼쪽 40%는 비워 두기**: 설명 카드 자리예요.
- **카메라는 눈높이, 가슴 위까지(같은 거리).** 두 분 화면 크기가 같아야 이어 붙였을 때 자연스러워요.
- **렌즈를 보고 말해요.** 대화 컷도 상대 대신 렌즈(학생)를 보고 말하면 돼요.
- **컷마다 따로 녹화, 파일 이름에 컷 번호**(예: 월-05). 앞뒤로 1초씩 웃으며 가만히 있어 주세요.
- **⏸ ⏳ ⏱ 쉬는 시간은 기다리지 않아도 돼요.** 문장 하나 말하고 잠깐 멈추면, 2초·5초·10초 쉼은 편집에서 넣어요.
- 틀리면 그 컷만 다시. 자연스러운 웃음은 그대로 써요.
"""
FILM_EN = """## Filming separately: rules for both of you
- **Landscape (16:9), plain wall, you on the right of the frame.** Leave the **left 40% empty** for the cards.
- **Camera at eye level, chest up, same distance for both.** Then the cuts match when joined.
- **Look into the lens.** In dialogue cuts too, talk to the lens (the students), not off to the side.
- **One clip per cut, file named with the cut number** (e.g. Mon-04). Hold still and smile for 1 second before and after.
- **No need to wait out ⏸ / ⏳ / ⏱ pauses.** Say a line, pause briefly; the 2-, 5- and 10-second gaps are added in editing.
- If you slip, redo just that cut. Natural laughs stay in.
"""

def head_ko():
    o = [f"# 🐻 성인 영유 {LV_KO} · 1주차 수업영상 대본 (한국어판)", "",
         f"월~목 수업 4편(**각 약 {LEN}분**) + 금요일 발표회 시범 1편 · {VER_KO} · 조이쌤과 마크쌤이 따로 찍어서 합쳐요", "",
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
         "- **Mark**(영어) · **Joy**(한국어) · 🖥 = 화면 카드(편집) · `⏸` = 따라 말하기 2초 · `⏳` = 대답하기 5초 · `⏱` = 길게 말하기 10초",
         "- 대사 앞 **[월-05]** 같은 번호는 촬영 컷 번호예요. 사람별 촬영 대본과 같아요.", "",
         "## 매번 같은 순서 (월~목)", "| 단계 | 시간 | 내용 |", "|---|---|---|"]
    o += [f"| {a} | {b} | {c} |" for a, b, c in STEPS_KO]
    if MID:
        i = o.index("## 이번 버전의 원칙"); j = o.index("**이어 말하기 → 금요일 30초 자기소개**"); o[i+1:j] = IDEA_KO + [""]
    return _build(o, "**이어 말하기 → 금요일 30초 자기소개**", "**한 문장씩 길게 → 금요일 1분 자기소개**")

def _build(o, head, mid_head):
    i = o.index(head); o[i:i+6] = [mid_head if MID else head] + ["> " + b for b in BUILD]
    return o

def head_en():
    o = [f"# 🐻 {LV_EN} · Week 1 lesson video scripts (English version)", "",
         f"4 lessons Mon–Thu (**about {LEN} min each**) + 1 Friday show video · {VER_EN} · Joy and Mark film separately; the editor joins the cuts", "",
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
         "- 🖥 = on-screen card (editor) · `⏸` = 2-second pause to repeat · `⏳` = 5-second pause to answer · `⏱` = 10 seconds to speak longer",
         "- **[Mon-05]** etc. is the cut number, the same as in your shot list.", "",
         "## Every lesson runs the same way (Mon–Thu)", "| Step | Time | What |", "|---|---|---|"]
    o += [f"| {a} | {b} | {c} |" for a, b, c in STEPS_EN]
    if MID:
        a = o.index("## The idea behind this version"); b = o.index("**Build-up → Friday's 30-second self-intro**"); o[a+1:b] = IDEA_EN + [""]
    return _build(o, "**Build-up → Friday's 30-second self-intro**", "**Build-up → Friday's 1-minute self-intro**")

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
        o = [f"# 🎬 Mark's shot list · {LV_EN}, Week 1 (Mon–Fri)", "",
             "Only **your** cuts, in order. Joy films hers separately; the editor joins them by number.",
             "*(Joy: …)* in grey shows what Joy has just said, so you know where you are. Full script: " + ("Intermediate" if MID else "Beginner") + "_Week1_Lesson_Scripts_English.", ""]
    else:
        o = [f"# 🎬 조이쌤 촬영 대본 · {LV_KO} 1주차 (월~금)", "",
             "**조이쌤 컷만** 순서대로 모았어요. 마크쌤은 따로 찍고, 편집에서 번호대로 이어 붙여요.",
             "(마크쌤: …)은 바로 앞에 마크쌤이 하는 말이에요. 흐름만 보시면 돼요. 전체 대본: " + LV_KO + "_1주차_수업영상대본_한국어", ""]
    if not en and not MID:
        o += ["**v4.2로 이미 찍으셨다면** 월-23, 월-41, 화-13, 화-22, 화-26, 수-24, 수-26, 수-28, 목-12, 목-18, 목-21, 목-23, R-09만 다시 찍고, 금요일 컷을 새로 찍으면 돼요. 나머지 대사는 그대로예요. 중간에 비는 번호는 설명을 줄이면서 뺀 컷이라 찍지 않아도 돼요.", ""]
    if en and not MID:
        o += ["**Already filmed v4.2?** Redo only Mon-01, Tue-27, Tue-32, Wed-29, Wed-33, Thu-24, Thu-26, Thu-30, and add Tue-21a, Thu-20a, Thu-30a and Friday. Everything else is unchanged.", ""]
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
    o = [f"# 🐻 성인 영유 {LV_KO} · 1주차 수업영상 대본 (마크쌤 + 조이쌤 합본)",
         "# Week 1 lesson video scripts (Mark + Joy, combined)", "",
         f"월~목 수업 4편(각 약 {LEN}분) + 금요일 발표회 시범 1편 · {VER_KO} · 4 lessons + 1 Friday show video", "",
         "## 읽는 법 · How to read",
         "- **Mark** 영어로 말해요. Speaks English.",
         "- **Joy** 한국어로 말해요. 괄호 안 영어는 마크쌤을 위한 뜻이에요(화면에는 안 나와요). "
         "Joy speaks Korean; the English in brackets is what she means, for Mark (not shown on screen).",
         "- 🖥 화면 카드 · on-screen card (editor) · `⏸` 2초 따라 말하기 · 2 s to repeat · `⏳` 5초 대답하기 · 5 s to answer · `⏱` 10초 길게 말하기 · 10 s to speak longer",
         "- **[월-05 / Mon-05]** 촬영 컷 번호 · cut number (same in each shot list)", "",
         "## 매번 같은 순서 · Every lesson (Mon–Thu)", "| 단계 · Step | 시간 · Time | 내용 · What |", "|---|---|---|"]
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
    name = name.replace("Week1_", "Week1_중급_") if MID else name
    open(os.path.join(HERE, name), "w", encoding="utf8").write(text + "\n")

# rough length check: English 1.8 words/s, Korean 6.5 syllables/s, ⏸ 2.5 s, ⏳ 5.5 s, +4 s per card
for day in DAYS:
    sec = 0; lastM = 0
    for _, it, _ in cuts(day):
        before = sec
        if it[0] == "M" or it[0] == "Q":
            t = it[1]; sec += len(re.findall(r"[A-Za-z']+", t)) / (1.9 if MID else 1.4) + t.count("⏸") * 2.5 + t.count("⏳") * 5.5 + t.count("⏱") * 10; lastM = sec - before
        elif it[0] == "J":
            sec += len(re.sub(r"[^가-힣]", "", it[1])) / 6.5 + len(re.findall(r"[A-Za-z']+", it[1])) / 2.5
        elif it[0] == "HW":
            sec += sum(len(x) for x in it[1]) / 8
        elif it[0] == "C":
            sec += 2 + (lastM if it[1].startswith('🔁 역할극 한 번 더') else 0)
    print(day["tag"][1], "≈ %.1f min" % (sec / 60))
