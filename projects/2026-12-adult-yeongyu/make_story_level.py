"""Instagram story (1080×1920): "너무 쉬워 보이는데, 나한테 필요할까?" — Joy's text (7 Dec 2026) on mixed levels: like an English
kindergarten teacher, Joy and Mark adjust to each student in the one-to-one 숙제방. Cream paper, Jua + Pretendard, pastel points,
text kept inside the story safe area (y 250–1620). Writes projects/2026-12-adult-yeongyu/story/스토리_레벨.png.
Run (repo root): .venv/bin/python projects/2026-12-adult-yeongyu/make_story_level.py"""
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
 <div style="font-family:Jua;font-size:84px;line-height:1.2;margin-top:44px">“너무 쉬워 보이는데,<br>나한테 필요할까?”</div>

 <div style="margin-top:56px;font-size:39px;line-height:1.6;font-weight:500">
  영유에서는 레벨이 조금씩 다른 아이들이<br>한 교실에서 함께 배워요.<br>
  그래도 괜찮은 건, <span style="background:linear-gradient(transparent 55%,#FFE7A3 55%);font-weight:900">담임 선생님이<br>아이마다 맞춰 주기 때문</span>이에요.
 </div>

 <div style="margin-top:54px;background:#fff;border-radius:40px;padding:44px 48px;box-shadow:0 10px 30px rgba(60,50,30,.07)">
  <div style="font-family:Jua;font-size:52px;line-height:1.2">어른이 영유도 똑같아요 <span class="e">🇬🇧🇰🇷</span></div>
  <div style="margin-top:20px;font-size:36px;line-height:1.6;font-weight:500">
   같은 문장 틀로 시작하지만,<br><span style="background:linear-gradient(transparent 55%,#BFE4FF 55%);font-weight:900">숙제방에서는 1:1이에요.</span><br>
   이미 할 수 있는 분께는 Joy쌤·Mark쌤이<br>더 길고 자연스러운 문장으로 바로 올려 드려요.
  </div>
 </div>

 <div style="margin-top:44px;display:flex;align-items:center;gap:22px">
  <div style="flex:none;background:#EFEAE0;border-radius:28px;padding:22px 30px;font-family:Georgia,serif;font-size:38px;color:#7A8291">I like coffee.</div>
  <div style="font-size:46px;color:#22304A;font-weight:900">→</div>
  <div style="flex:1;background:#22304A;border-radius:28px;padding:22px 30px;font-family:Georgia,serif;font-size:38px;line-height:1.3;color:#fff">I’m really into<br><span style="color:#FFE7A3">coffee</span> these days.</div>
 </div>
 <div style="margin-top:16px;font-size:28px;color:#7A8291;font-weight:700">쉬운 분은 이렇게, 바로 한 단계 위로!</div>

 <div style="position:absolute;left:90px;right:90px;top:1690px;display:flex;justify-content:space-between;align-items:center;font-size:28px;font-weight:700;color:#7A8291">
  <span>어른이 영유 1기 · 1월 4일 첫 등원</span><span>@thebearandjoy</span></div>
</div></body></html>"""
H = f"{R}/remotion/public/adult/html/StoryLevel.html"; open(H, "w").write(html)
subprocess.run(["npx", "remotion", "still", "src/index.ts", "HtmlShot", f"{OUT}/스토리_레벨.png", '--props={"name":"StoryLevel","w":1080,"h":1920}', "--log=error"],
               cwd=f"{R}/remotion", check=True, stdin=subprocess.DEVNULL)
print(f"{OUT}/스토리_레벨.png")
