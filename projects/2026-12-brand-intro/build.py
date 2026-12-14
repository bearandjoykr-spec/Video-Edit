"""Bear & Joy brand-intro reel (Joy, 14 Dec 2026: "우리 브랜드 퀄리티를 올려주는 영상 (인스타용)", "기존 영상으로 해줘").
A 35 s pinned profile reel cut only from lines Mark and Joy really said in earlier videos (no new dialogue):
  hook   day0-welcome two-shot (stacked: Mark top, Joy bottom): "안녕하세요, 조이입니다" / "마크입니다" (Joy 14 Dec: "초반 훅을 잘 잡아줘" -> greeting only, ~3.4 s, headline from frame 0)
  who    adult-eng: "교육경력 20년의 영국인 마크쌤과 그리고 영유 강사 출신인 제가 여러분들의 담임이 될 거예요"
  adults adult-recruit2: "토요일에 영국인 마크쌤이 직접 듣고 음성 피드백을 보내드려요" (+ Kakao example screen)
  kids   day1-promo Mark: "Look, it's a bear." + "Your turn." (+ Book One cover)
  why    day1-promo Joy at the logo wall: "저희 베어앤조이가 중요하게 생각하는 건 영어를 가르치려고 하기보다는 함께 사용하는 거예요"
  bye    day0-welcome two-shot: "안녕! Bye bye!" + follow CTA
Writes remotion/public/brandintro/main.mp4 (1080x1920, 30 fps, voice levelled per clip) and remotion/src/brandintro.json.
Every join is a 5-frame crossfade (small-talk smoothness rule). Run from the repo root with tools/fx-venv/bin/python."""
import json, os, subprocess
H = os.path.dirname(os.path.abspath(__file__)); R = os.path.abspath(f"{H}/../..")
RF = f"{R}/raw-footage"; OUT = f"{R}/remotion/public/brandintro"; TMP = f"{H}/work"
os.makedirs(TMP, exist_ok=True)
FPS, XF = 30, 5 / 30

# layouts: 'v' vertical source as is; 'crop' 16:9 source cropped to 9:16 around x; 'split' two-shot stacked (Mark top, Joy bottom)
SEGS = [
    dict(k="hook", src="day0-welcome/source.mp4", a=0.92, b=4.32, lay="split"),
    dict(k="who", src="adult-eng/main.mov", a=39.62, b=46.62, lay="v"),
    dict(k="adults", src="adult-recruit2/main.mov", a=25.36, b=30.90, lay="v"),
    dict(k="kids1", src="day1-promo/promo.mov", a=29.62, b=33.05, lay="crop", x=1012),
    dict(k="kids2", src="day1-promo/promo.mov", a=87.92, b=89.10, lay="crop", x=1006),
    dict(k="why", src="day1-promo/promo.mov", a=278.45, b=285.30, lay="crop", x=1036),
    dict(k="bye", src="day0-welcome/source.mp4", a=341.0, b=346.4, lay="split"),
]

def vf(s):
    if s["lay"] == "v": return "scale=1080:1920:force_original_aspect_ratio=increase,crop=1080:1920"
    if s["lay"] == "crop":
        x0 = max(0, min(1920 - 608, s["x"] - 304)); return f"crop=608:1080:{x0}:0,scale=1080:1920:flags=lanczos"
    # split: two 900x800 windows (faces at x≈660 and x≈1250 in the source), each scaled to 1080x960
    return ("split=2[m][j];[m]crop=900:800:210:30,scale=1080:960:flags=lanczos[mt];"
            "[j]crop=900:800:800:200,scale=1080:960:flags=lanczos[jb];[mt][jb]vstack=2")

parts = []
for i, s in enumerate(SEGS):
    o = f"{TMP}/{i:02d}_{s['k']}.mp4"; d = s["b"] - s["a"]
    f = (f"[0:v]{vf(s)},fps={FPS},setsar=1,format=yuv420p[v];"
         f"[0:a]aformat=sample_rates=48000:channel_layouts=stereo,highpass=f=80,loudnorm=I=-16:TP=-2:LRA=7,"
         f"afade=t=in:d=0.03,afade=t=out:st={d - 0.04:.3f}:d=0.04[a]")
    subprocess.run(["ffmpeg", "-v", "error", "-y", "-ss", f"{s['a']}", "-t", f"{d:.3f}", "-i", f"{RF}/{s['src']}", "-filter_complex", f,
                    "-map", "[v]", "-map", "[a]", "-c:v", "h264_videotoolbox", "-b:v", "20M", "-c:a", "pcm_s16le", "-ar", "48000", o], check=True)
    dur = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", o], capture_output=True, text=True).stdout)
    parts.append((o, dur))

# chain with xfade / acrossfade; record where each segment starts on the final timeline
ins, fc, starts, t = [], [], [], 0.0
for i, (o, d) in enumerate(parts): ins += ["-i", o]
lv, la = "0:v", "0:a"; starts.append(0.0); t = parts[0][1]
for i in range(1, len(parts)):
    off = t - XF
    fc.append(f"[{lv}][{i}:v]xfade=transition=fade:duration={XF:.4f}:offset={off:.4f}[v{i}]")
    fc.append(f"[{la}][{i}:a]acrossfade=d={XF:.4f}:c1=tri:c2=tri[a{i}]")
    lv, la = f"v{i}", f"a{i}"; starts.append(off); t = off + parts[i][1]
subprocess.run(["ffmpeg", "-v", "error", "-y", *ins, "-filter_complex", ";".join(fc), "-map", f"[{lv}]", "-map", f"[{la}]",
                "-c:v", "h264_videotoolbox", "-b:v", "20M", "-c:a", "aac", "-b:a", "256k", "-r", str(FPS), f"{OUT}/main.mp4"], check=True)
total = float(subprocess.run(["ffprobe", "-v", "error", "-show_entries", "format=duration", "-of", "csv=p=0", f"{OUT}/main.mp4"], capture_output=True, text=True).stdout)

def at(k, src_t):                                   # source time in segment k -> final timeline
    i = [s["k"] for s in SEGS].index(k); return round(starts[i] + src_t - SEGS[i]["a"], 3)

# captions: source-time stamps from Whisper word timings (re-measure with a sync pass after the first render if needed)
caps = [
    dict(s=at("hook", 0.95), e=at("hook", 2.95), who="joy", text="안녕하세요,\n[조이]입니다"),
    dict(s=at("hook", 2.95), e=at("who", 39.70), who="mark", text="[마크]입니다", aside="(영국인이 한국어로 😊)"),
    dict(s=at("who", 39.72), e=at("who", 42.62), text="교육 경력 [20년]의\n영국인 마크쌤", chip=["Mark 🇬🇧", "mint"], l2=at("who", 41.30)),
    dict(s=at("who", 42.62), e=at("adults", 25.36), text="그리고 [영유 강사] 출신인 제가\n여러분의 [담임]이 될 거예요", chip=["Joy 🇰🇷", "pink"], l2=at("who", 44.33)),
    dict(s=at("adults", 25.40), e=at("kids1", 29.62), text="토요일에 영국인 마크쌤이\n직접 듣고 [음성 피드백]을 보내드려요", aside="어른은 → 성인 영유 🚌", l2=at("adults", 28.02)),
    dict(s=at("kids1", 29.70), e=at("kids2", 87.92), text="[Look,] it's a bear!", sub="봐, 곰이다!", aside="아이는 → 그림책 📖"),
    dict(s=at("kids2", 87.98), e=at("why", 278.45), text="[Your turn!]", sub="따라 해 볼까요?"),
    dict(s=at("why", 278.55), e=at("why", 280.97), text="저희 [베어앤조이]가\n중요하게 생각하는 건", l2=at("why", 279.52)),
    dict(s=at("why", 280.97), e=at("bye", 341.0), text="영어를 [가르치기]보다\n[함께 사용하는] 거예요", l2=at("why", 284.02)),
    dict(s=at("bye", 341.0), e=at("bye", 342.75), who="both", text="안녕! [Bye bye!] 👋"),
]
pops = [   # real materials, bottom-right (proven style); the Kakao screen is an example screen, labelled as such
    dict(img="mark-sticker.png", s=at("who", 39.85), e=at("who", 42.62), kind="sticker", pos="top", tag=["Mark T 🇬🇧", "20년 교육 경력"]),
    dict(img="joy-sticker.png", s=at("who", 42.75), e=at("adults", 25.36), kind="sticker", pos="top", tag=["Joy T 🇰🇷", "영유 강사 출신"]),
    dict(img="kakao3.png", s=at("adults", 26.4), e=at("kids1", 29.62), kind="card", pos="top", label="카톡 수업 예시 화면"),
    dict(img="book1-cover.png", s=at("kids1", 30.6), e=at("why", 278.45), kind="book", label="Book One"),
    dict(img="logo-full.png", s=at("why", 278.75), e=at("why", 280.97), kind="logo"),
]
plan = dict(hook=["[원어민 발음]은 영국 선생님이", "[한국어 설명]은 영유 선생님이"], fps=FPS, duration=round(total, 3), frames=int(round(total * FPS)), caps=caps, pops=pops,
            seams=dict(hook=[0, at("who", 39.62)], bye=[at("bye", 341.0) + XF, round(total, 3)]), cta=at("bye", 342.75),
            segs=[dict(k=s["k"], start=round(starts[i], 3), dur=round(parts[i][1], 3)) for i, s in enumerate(SEGS)])
json.dump(plan, open(f"{R}/remotion/src/brandintro.json", "w"), ensure_ascii=False, indent=1)
print(f"total {total:.2f}s", [(s["k"], round(starts[i], 2)) for i, s in enumerate(SEGS)])
