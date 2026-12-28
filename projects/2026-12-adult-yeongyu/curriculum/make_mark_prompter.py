"""Mark's Beginner lines as plain text he can read word for word: a silent count at every pause
(Mark asked, 28 Dec 2026; Joy: no stage directions like smile or wave). Reads Week1_Shot_list_Mark.md, so run make_week1_scripts.py first if lines change.
python3 make_mark_prompter.py "<성인영유>/1_대본/1주차/초급반/마크_텍스트대본" """
import os, re, sys
OUT = sys.argv[1]; os.makedirs(OUT, exist_ok=True)
MD = open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "Week1_Shot_list_Mark.md")).read()
SAY = {"⏸": ("Students repeat after you.", 3), "⏳": ("Students answer.", 5), "⏱": ("Students give a longer answer.", 10)}
def pause(k):
    why, n = SAY[k]; return f"(PAUSE {n} SECONDS. {why} " + "... ".join(map(str, range(1, n + 1))) + ")"
def lines(t):
    s = [x for x in re.split(r"(?<=[.?!])\s+|(?<=[.?!]')\s+", t.strip()) if x]; o = []
    for x in s:
        if o and (o[-1].endswith("Hello!") or o[-1] == "Next." or (re.search(r"(^|\s)'\w", o[-1]) and not re.search(r"[.?!]'$", o[-1]) and "'lovely'" not in o[-1]) or (re.fullmatch(r"\w+\.", o[-1]) and re.fullmatch(r"\w+\.", x) and o[-1] != "Slowly.")): o[-1] += " " + x
        else: o.append(x)
    return o
def cut(c, t):
    o = [f"[{c}]", ""]
    for p in re.split(r"([⏸⏳⏱])", t):
        p = p.strip()
        if not p: continue
        if p in SAY: o += [pause(p), ""]
        else:
            o += lines(p)
            o.append("")
    return "\n".join(o).rstrip()
HEAD = """HOW TO READ THIS
- Read the normal lines out loud, word for word.
- When you see (PAUSE), stop talking and count the numbers in your head, not out loud. One number is one second.
- Film sideways. Sit on the right of the frame, chest up. Leave the left side empty for the cards.
- Make one clip for each number, like Mon-01. Leave one second before and after you speak.
- If you slip, just do that clip again.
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
    blk = re.search(re.escape(f"[{c}]") + r"\n(.*?)(?=\n\n\n|\Z)", got, re.S)[1]
    assert norm(re.sub(r"^\(.*\)$", "", blk, flags=re.M)) == norm(re.sub("[⏸⏳⏱]", "", t)), c
    assert blk.count("(PAUSE") == sum(t.count(k) for k in SAY), c
print(n, "clips match the shot list;", got.count("(PAUSE"), "pauses")
