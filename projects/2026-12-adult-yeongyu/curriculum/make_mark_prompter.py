"""Mark's Beginner lines as plain text he can read word for word: a silent count at every pause and short stage directions
(Mark asked, 28 Dec 2026). Reads Week1_Shot_list_Mark.md, so run make_week1_scripts.py first if lines change.
python3 make_mark_prompter.py "<성인영유>/1_대본/1주차/초급반/마크_텍스트대본" """
import os, re, sys
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
MD = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "Week1_Shot_list_Mark.md")).read()
SAY = {"⏸": ("Students repeat after you.", 3), "⏳": ("Students answer.", 5), "⏱": ("Students give a longer answer. Keep a listening face.", 10)}
SLOW3 = "Say it three times: slowly, a bit faster, then at your normal speed."
QUIZ = "Say each quiz word clearly, once. After the pause, give the answer with a big smile."
DO = {
 "Mon-01": "Big smile. Wave when you say hello.", "Mon-04": "Ask like you really want to know.", "Mon-05": "Say each word slowly and clearly.",
 "Mon-06": "Point to your mouth. Open it wide on every word.", "Mon-07": QUIZ, "Mon-09": "Friendly and natural, like meeting someone new.",
 "Mon-10": "Point to the camera on 'your name'.", "Mon-12": SLOW3, "Mon-13": "Say it warmly. Smile on 'lovely'.", "Mon-15": "Make 'too' a little stronger.",
 "Mon-16": "Clear and steady. Same speed each time.", "Mon-19": "Students see Korean and speak first. You give the answer after each pause.",
 "Mon-21": "A real chat. Nod while you wait.", "Mon-22": "Storytelling voice. Look a bit unsure on 'Hmm', then smile.", "Mon-24": "Clear and proud. This is the whole introduction.",
 "Mon-28": "Wave goodbye.",
 "Tue-01": "Wave. Warm and happy to see them again.", "Tue-03": "Ask both questions, then wait.", "Tue-04": "Say each word slowly and clearly.",
 "Tue-05": "Make the two sounds clearly different.", "Tue-06": QUIZ, "Tue-07": "Clear and friendly.", "Tue-09": SLOW3, "Tue-10": "Point to the camera on 'Now you'.",
 "Tue-12": "Say 'flat' clearly the first time.", "Tue-13": "Clear and steady. Same speed each time.", "Tue-14": "Students see Korean and speak first. You give the answer after each pause.",
 "Tue-16": "A real chat. Nod while you wait.", "Tue-17": "Storytelling voice. Sound more tired each time you say 'up'.", "Tue-19": "Clear and proud.", "Tue-21": "Wave goodbye.",
 "Wed-01": "Wave. Warm and happy.", "Wed-03": "Ask both questions, then wait.", "Wed-04": "Keep the sound short and quick.", "Wed-05": "First word short, second word long.",
 "Wed-06": QUIZ, "Wed-07": "Smile for tea and coffee. Pull a face for Mondays.", "Wed-08": "Clear and friendly.", "Wed-10": SLOW3, "Wed-11": "Put lots of feeling into 'LOVE'.",
 "Wed-13": "Lots of feeling on 'LOVE' again.", "Wed-14": "Clear and steady. Same speed each time.", "Wed-15": "Students see Korean and speak first. You give the answer after each pause.",
 "Wed-16": "A real chat. Nod while you wait.", "Wed-17": "Funny storytelling voice. Happy, sad, then shiver on 'Brrr!'", "Wed-19": "Clear and proud.", "Wed-21": "Wave goodbye.",
 "Thu-01": "Wave. Warm and happy.", "Thu-03": "Ask both questions, then wait.", "Thu-04": "Say each word slowly and clearly.", "Thu-05": "Make the two sounds clearly different.",
 "Thu-06": QUIZ, "Thu-07": "Show one finger, then two fingers for 'two'.", "Thu-08": SLOW3, "Thu-10": "Friendly and natural.", "Thu-11": "Clear and steady. Raise a finger on 'question'.",
 "Thu-13": "Students see Korean and speak first. You give the answer after each pause.", "Thu-14": "Light and friendly, not sad.", "Thu-15": "A real chat. Nod while you wait.",
 "Thu-16": "Storytelling voice. Shake your head on 'Oh, no!' and light up on 'But a dog?'", "Thu-18": "Short and cheerful.", "Thu-19": "Natural speed. No pauses here, just keep going.",
 "Thu-20": "Start each line, then let the students finish it.", "Thu-23": "Excited. Wave goodbye.",
 "Fri-01": "Your biggest, happiest hello of the week.", "Fri-03": "Four quick words first, then your introduction with no pauses.", "Fri-05": "Start each line, then let the students finish it.",
 "Fri-07": "Take a real breath in and out before 'smile'.",
}
def pause(k):
    why, n = SAY[k]; return f"(PAUSE {n} SECONDS. {why} In your head: " + "... ".join(map(str, range(1, n + 1))) + ")"
def lines(t):
    s = [x for x in re.split(r"(?<=[.?!])\s+|(?<=[.?!]')\s+", t.strip()) if x]; o = []
    for x in s:
        if o and (o[-1].endswith("Hello!") or o[-1] == "Next." or (re.search(r"(^|\s)'\w", o[-1]) and not re.search(r"[.?!]'$", o[-1]) and "'lovely'" not in o[-1]) or (re.fullmatch(r"\w+\.", o[-1]) and re.fullmatch(r"\w+\.", x) and o[-1] != "Slowly.")): o[-1] += " " + x
        else: o.append(x)
    return o
def cut(c, t):
    o = [f"[{c}]", f"(DO: {DO[c]})", "(Smile. Count in your head: 1)", ""]
    for p in re.split(r"([⏸⏳⏱])", t):
        p = p.strip()
        if not p: continue
        if p in SAY: o += [pause(p), ""]
        else:
            o += lines(p)
            if p.endswith("…"): o.append("(Stop there. Don't finish the sentence.)")
            o.append("")
    return "\n".join(o + ["(Hold still and smile. Count in your head: 1. CUT.)"])
HEAD = """HOW TO READ THIS
- Read the normal lines out loud, word for word.
- Anything in (brackets) is for you to do. Don't say it.
- When you see PAUSE, stop talking, keep looking at the camera, and count in your head. One number is one second.
- Film sideways. Sit on the right of the frame, chest up. Leave the left side empty for the cards.
- Make one clip for each number, like Mon-01. If you slip, just do that clip again.
"""
R = """REACTION CLIPS
(Film these once. We use them all week. Don't speak unless there is a line to say. Look at the camera.)

[Mark_R-01]
(Laugh out loud. Count in your head: 1, 2, 3)

[Mark_R-02]
(Nod and smile. Count in your head: 1, 2, 3)

[Mark_R-03]
(Listening face, small nods, like a student is talking. Count in your head: 1, 2, 3, 4, 5, 6, 7, 8)

[Mark_R-04]
(Look surprised.)
Oh!
(Count in your head: 1, 2)
Really?

[Mark_R-05]
(Clap.)
Well done!

[Mark_R-06]
(Thumbs up.)
Lovely!
(Count in your head: 1, 2)
Brilliant!

[Mark_R-07]
(Warm face, like you see a cute puppy.)
Aww!

[Mark_R-08]
(Wave.)
Hello!
(Count in your head: 1, 2. Wave again.)
Bye!

[Mark_R-09]
(Hold up a mug of tea and smile. Count in your head: 1, 2, 3)
"""
days = re.findall(r"^## DAY (\d) \((\w+)\) · (.+?)\n(.*?)(?=^## )", MD, re.S | re.M); allt = []; src = []; n = 0
for d, w, title, body in days:
    cs = re.findall(r"^\*\*\[(\w+-\d+a?)\]\*\* (.+)$", body, re.M); src += cs; n += len(cs)
    b = f"DAY {d} ({w}): {len(cs)} CLIPS\n\n\n" + "\n\n\n".join(cut(c, t) for c, t in cs) + "\n"; allt.append(b)
    open(f"{OUT}/Beginner_Week1_{d}_{w}_Mark.txt", "w").write(HEAD + "\n\n" + b)
open(f"{OUT}/Beginner_Week1_Reactions_Mark.txt", "w").write(HEAD.replace("like Mon-01", "like Mark_R-01") + "\n\n" + R)
open(f"{OUT}/Beginner_Week1_ALL_Mark.txt", "w").write(HEAD + "\n\n" + "\n\n\n".join(allt) + "\n\n\n" + R)
# check: with brackets removed, every clip must equal the shot list; every pause must be there
got = open(f"{OUT}/Beginner_Week1_ALL_Mark.txt").read(); norm = lambda x: re.sub(r"\s+", " ", x).strip()
for c, t in src:
    blk = re.search(re.escape(f"[{c}]") + r"\n(.*?CUT\.\))", got, re.S)[1]
    assert norm(re.sub(r"^\(.*\)$", "", blk, flags=re.M)) == norm(re.sub("[⏸⏳⏱]", "", t)), c
    assert blk.count("(PAUSE") == sum(t.count(k) for k in SAY), c
assert set(DO) == {c for c, _ in src}, set(DO) ^ {c for c, _ in src}
print(n, "clips match the shot list;", got.count("(PAUSE"), "pauses")
