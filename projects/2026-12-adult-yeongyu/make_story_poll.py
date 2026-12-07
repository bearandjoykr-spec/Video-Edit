"""Instagram story with room for a poll sticker (Joy, 7 Dec 2026): about 500 people took the admissions-guide link, 4 paid — ask the
undecided what holds them back. Kind wording only (Joy: nothing like "생각보다 쉬운데?" that could upset the students who joined).
Same look as make_story_level.py. The empty rounded area (y 900–1380) is where Joy places the poll sticker in the Instagram app.
Writes projects/2026-12-adult-yeongyu/story/스토리_투표.png. Run (repo root): .venv/bin/python projects/2026-12-adult-yeongyu/make_story_poll.py"""
import os, subprocess
R = os.path.abspath(os.path.join(os.path.dirname(__file__), "../.."))
OUT = f"{R}/projects/2026-12-adult-yeongyu/story"; os.makedirs(OUT, exist_ok=True)
EMO = "'Apple Color Emoji','Noto Color Emoji'"
PAL = [("어", "#F7B7B2"), ("른", "#F9D98A"), ("이", "#A9DDF3"), ("영", "#B3C4F5"), ("유", "#D5BFF2")]
blocks = "".join(f'<div style="width:66px;height:66px;border-radius:16px;background:{c};display:flex;align-items:center;justify-content:center;font-family:Jua;font-size:42px;color:#fff;'
                 f'text-shadow:0 2px 4px rgba(0,0,0,.15);transform:rotate({r}deg);margin-left:{18 if i == 3 else 0}px">{t}</div>'
                 for i, ((t, c), r) in enumerate(zip(PAL, [-6, 4, -3, 5, -4])))
html = f"""<!doctype html><html><head><meta charset="utf-8"><style>
body{{margin:0}}
@font-face{{font-family:'Jua';src:url('../../fonts/Jua-Regular.ttf')}}
@font-face{{font-family:'P';font-weight:500;src:url('../../fonts/Pretendard-SemiBold.woff2')}}
@font-face{{font-family:'P';font-weight:700;src:url('../../fonts/Pretendard-Bold.woff2')}}
@font-face{{font-family:'P';font-weight:900;src:url('../../fonts/Pretendard-Black.woff2')}}
.e{{font-family:{EMO}}}
</style></head><body>
<div style="width:1080px;height:1920px;box-sizing:border-box;background:#FBF7EE;font-family:P,sans-serif;color:#22304A;padding:250px 90px 0;position:relative;word-break:keep-all">
 <div style="display:flex;gap:8px;align-items:center">{blocks}<span class="e" style="font-size:60px;margin-left:16px">🚌</span></div>
 <div style="font-family:Jua;font-size:88px;line-height:1.2;margin-top:44px">아직 고민 중이신가요?</div>
 <div style="margin-top:30px;font-size:40px;line-height:1.6;font-weight:500">
  안내서를 받아 가신 분들, 정말 고마워요 💛<br>
  <span style="background:linear-gradient(transparent 55%,#FFE7A3 55%);font-weight:900">어떤 게 제일 망설여지세요?</span><br>
  알려 주시면 하나씩 답을 준비해 올게요.
 </div>
 <div style="position:absolute;left:90px;right:90px;top:800px;height:440px;border-radius:40px;border:4px dashed #E4DCCB;display:flex;align-items:flex-end;justify-content:center;padding-bottom:26px">
  <span style="font-size:28px;color:#B9B0A0;font-weight:700"><span class="e">👆</span> 여기에 투표해 주세요</span></div>
 <div style="position:absolute;left:90px;right:90px;top:1300px;font-size:32px;line-height:1.55;font-weight:700;color:#4B5563;text-align:center">
  얼리버드는 <span style="color:#22304A;font-weight:900">12/18(금)</span>까지 · 첫 등원 <span style="color:#22304A;font-weight:900">1/4(월)</span></div>
 <div style="position:absolute;left:90px;right:90px;top:1690px;display:flex;justify-content:space-between;align-items:center;font-size:28px;font-weight:700;color:#7A8291">
  <span>어른이 영유 1기 <span class="e">🇬🇧🇰🇷</span></span><span>@thebearandjoy</span></div>
</div></body></html>"""
open(f"{R}/remotion/public/adult/html/StoryPoll.html", "w").write(html)
subprocess.run(["npx", "remotion", "still", "src/index.ts", "HtmlShot", f"{OUT}/스토리_투표.png", '--props={"name":"StoryPoll","w":1080,"h":1920}', "--log=error"],
               cwd=f"{R}/remotion", check=True, stdin=subprocess.DEVNULL)
print(f"{OUT}/스토리_투표.png")
