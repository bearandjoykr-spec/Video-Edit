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
VER_KO, VER_EN = ("v2, 2026년 12월 26일", "v2, 26 December 2026") if MID else ("v6, 2026년 12월 26일", "v6, 26 December 2026")
LEN = "9" if MID else "8"
if MID:
    BUILD = ["월 / Mon: I'm Jenny, and I work in marketing. I'm a bit of a foodie.",
             "화 / Tue: + I've been working here for five years. I've been doing yoga for ages, too.",
             "수 / Wed: + What I like most about my job is the people. I'm not keen on Mondays, though.",
             "목 / Thu: + I'm the sort of person who plans everything.",
             "금 / Fri: + Lovely to meet you! → 1분 / 1 minute"]
else:
    BUILD = ["월 / Mon: Hello! I'm Jenny, and I'm a coffee lover.", "화 / Tue: + I'm from Busan. I live in a flat in Seoul.",
             "수 / Wed: + I love K-dramas. I don't like Mondays!", "목 / Thu: + I've got a dog.", "금 / Fri: + Lovely to meet you! → 30초 / 30 seconds"]

GOAL = ("1분", "one minute") if MID else ("30초", "30 seconds")
IDEA_KO = [f"1. **느는 게 느껴지게:** 매일 같은 질문을 수업 처음과 끝에 두 번 받아요. 금요일에는 월요일 녹음을 듣고 {GOAL[0]} 발표를 해요.",
           "2. **영국 사람 마크 티쳐 × 한국 사람 조이쌤:** 마크 티쳐는 진짜 영국 영어를, 조이쌤은 한국 사람이 막히는 이유와 두 나라 이야기를 맡아요.",
           "3. **영어 소리는 전부 마크 티쳐:** 조이쌤은 발음을 가르치지 않고, 영어를 말하지 않아요. 필요한 영어는 화면 카드에 나와요.",
           "4. **대화 연습은 소리 내서:** 학생이 화면 속 질문에 소리 내어 대답해요. 힌트를 보고 한 번, 힌트 없이 한 번. 녹화 영상이니 '마크 티쳐와 직접 대화한다'고 말하지 않아요.",
           "5. **🇬🇧 영국식 한 끗은 하루 딱 1개.** 조이쌤 말은 꼭 필요한 곳에만 있어요."]
IDEA_EN = [f"1. **Students feel they're improving.** They get the same question at the start and end of every lesson. On Friday they listen to Monday's recording, then speak for {GOAL[1]}.",
           "2. **British Mark × Korean Joy.** You bring real British English; Joy explains why Koreans get stuck and links British life to Korean life.",
           "3. **All the English is in your voice.** Joy doesn't teach pronunciation or speak English on camera, so speak clearly and warmly.",
           "4. **Conversation practice, out loud.** Students answer your on-screen questions aloud: once with hints, once without. It's a recording, so we never say they are talking to you live.",
           "5. **🇬🇧 One British twist a day.** Change any detail that isn't true for you, and tell Joy."]

# timing, speaking count and card placeholders
def spoke(t):
    return t.count("⏸") + t.count("⏳") + t.count("⏱")
def secs(it):
    if it[0] == "M":
        t = it[1]; return len(re.findall(r"[A-Za-z']+", t)) / (2.0 if MID else 1.6) + t.count("⏸") * 2.5 + t.count("⏳") * 5.5 + t.count("⏱") * 10
    if it[0] == "J":
        return len(re.sub(r"[^가-힣0-9]", "", it[1])) / 6.0 + 0.5
    return 0.7
def clock(s):
    return f"{int(s // 60)}:{int(s % 60):02d}"
week = 0
for day in DAYS:
    q = [it for it in day["sections"][0][1] if it[0] == "M" and "⏱" in it[1]]
    n = t = 0; last = None; day["times"] = {}
    for (sk, _), items in day["sections"]:
        start = t
        for it in items:
            if it[0] == "C" and it[1].startswith("🔁"):
                r = q[-1] if "오늘의 질문" in it[1] else last
                n += spoke(r[1]); t += secs(r) + (10 if "20초" in it[1] else 0)
            else:
                t += secs(it)
                if it[0] == "M":
                    n += spoke(it[1]); last = it
        day["times"][sk.split()[0]] = f"{clock(start)}–{clock(t)}"
    week += n; day["n"], day["min"] = n, t / 60
    for _, items in day["sections"]:
        for i, it in enumerate(items):
            if it[0] == "C":
                items[i] = ("C",) + tuple(x.replace("{N}", str(n)).replace("{W}", str(week)) for x in it[1:])
STEPS_KO = [(a, DAYS[0]["times"][a.split()[0]], c) for a, _, c in STEPS_KO]
STEPS_EN = [(a, DAYS[0]["times"][a.split()[0]], c) for a, _, c in STEPS_EN]
LEN = "8–10" if MID else "8"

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
         f"월~목 수업 4편(**각 약 {LEN}분**) + 금요일 발표회 시범 1편 · {VER_KO} · 조이쌤과 마크 티쳐가 따로 찍어서 합쳐요", "",
         "## 이번 버전의 원칙",
         *IDEA_KO, "",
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
    return _build(o, "**이어 말하기 → 금요일 30초 자기소개**", "**한 문장씩 길게 → 금요일 1분 자기소개**")

def _build(o, head, mid_head):
    i = o.index(head); o[i:i+6] = [mid_head if MID else head] + ["> " + b for b in BUILD]
    return o

def head_en():
    o = [f"# 🐻 {LV_EN} · Week 1 lesson video scripts (English version)", "",
         f"4 lessons Mon–Thu (**about {LEN} min each**) + 1 Friday show video · {VER_EN} · Joy and Mark film separately; the editor joins the cuts", "",
         "## The idea behind this version",
         *IDEA_EN, "",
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
             "**조이쌤 컷만** 순서대로 모았어요. 마크 티쳐는 따로 찍고, 편집에서 번호대로 이어 붙여요.",
             "(마크 티쳐: …)은 바로 앞에 마크 티쳐가 하는 말이에요. 흐름만 보시면 돼요. 전체 대본: " + LV_KO + "_1주차_수업영상대본_한국어", ""]
    if en:
        o += ["**New version (26 Dec).** The lessons and all cut numbers are new, so please use only this list.",
              "**The students are your conversation partners.** After a question, stop for a moment and look into the lens as if you're listening. Then say your reply.", ""]
    else:
        o += ["**새 대본이에요 (12월 26일).** 수업 흐름과 컷 번호가 모두 바뀌었으니 예전 대본과 섞지 마세요.",
              "**적힌 그대로 읽으시면 돼요.** 조이쌤 대사는 모두 우리말이에요. 영어는 마크 티쳐 목소리와 화면 카드로 나와요.", ""]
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
                    cue = f"> *(Joy: {prev[1]})*" if en else f"> (마크 티쳐: {prev[1]})"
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
              "마크 티쳐는 영국, 조이쌤은 한국이라 같이 찍을 수 없어서, 이 짧은 컷들로 대화가 같이 있는 것처럼 보이게 이어 붙여요. "
              "수업과 같은 자리·같은 화면에서 하나씩 따로 찍고, 파일 이름에 번호(예: Joy_R-03)를 붙여 주세요. "
              "마크 티쳐가 방금 말했다고 생각하고 렌즈를 보면 돼요.", ""]
        o += [f"**[Joy_{r}]** {t}" for r, t, _ in REACT_J]
    o += ["", ("**Matching the two cameras:** face a window (daylight), plain light wall behind, phone at eye level, "
               "chest up. The editor matches colour and size." if en else
               "**두 화면 맞추기:** 창문을 마주 보고(자연광), 뒤는 밝은 민무늬 벽, 휴대폰은 눈높이, 가슴 위까지. "
               "색감과 크기는 편집에서 맞춰요.")]
    return "\n".join(o)


def both():
    o = [f"# 🐻 성인 영유 {LV_KO} · 1주차 수업영상 대본 (마크 티쳐 + 조이쌤 합본)",
         "# Week 1 lesson video scripts (Mark + Joy, combined)", "",
         f"월~목 수업 4편(각 약 {LEN}분) + 금요일 발표회 시범 1편 · {VER_KO} · 4 lessons + 1 Friday show video", "",
         "## 읽는 법 · How to read",
         "- **Mark** 영어로 말해요. Speaks English.",
         "- **Joy** 한국어로 말해요. 괄호 안 영어는 마크 티쳐를 위한 뜻이에요(화면에는 안 나와요). "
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

for day in DAYS:
    print(day["tag"][1], "≈ %.1f min" % day["min"], "speaks", day["n"], "Joy cuts", sum(it[0] == "J" for _, x in day["sections"] for it in x))
