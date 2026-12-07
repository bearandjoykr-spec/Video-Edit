"""첫 등원 전 마음가짐 카드 (Joy, 7 Dec 2026): "우리는 영어를 공부하는 게 아니라 사용한다", enjoy speaking, shyness shrinks the more you
speak, daily time adds up until it is yours. Joy's chosen letter, word for word. Same look as the 입학 준비 키트 (make_ready_kit.py).
Suggested use: KakaoTalk 공지방 on 1/3 (Sun) night, the day before the first day. Writes ready-kit/첫등원_마음가짐.png.
Run (repo root): .venv/bin/python projects/2026-12-adult-yeongyu/make_mindset_card.py"""
import os, subprocess
R = os.path.abspath(os.path.join(os.path.dirname(__file__), "../.."))
PINK, YEL, GRN, BLU, PUR = "#EF8A92", "#F2B935", "#6CC07A", "#5B97E8", "#B58CE8"
blocks = "".join(f'<div style="width:52px;height:52px;border-radius:14px;background:{c};display:flex;align-items:center;justify-content:center;font-family:Jua;font-size:33px;color:#fff;transform:rotate({r}deg)">{t}</div>'
                 for t, c, r in zip("어른이영유", [PINK, YEL, GRN, BLU, PUR], [-5, 4, -3, 5, -4]))
HL = lambda t, c="#FFE7A3": f'<span style="background:linear-gradient(transparent 58%,{c} 58%);font-weight:900">{t}</span>'
html = f"""<!doctype html><html lang="ko"><head><meta charset="utf-8"><title>Mindset</title>
<style>body{{margin:0}}@font-face{{font-family:'Jua';src:url('../../fonts/Jua-Regular.ttf')}}@font-face{{font-family:'P';font-weight:500;src:url('../../fonts/Pretendard-Bold.woff2')}}@font-face{{font-family:'P';font-weight:700;src:url('../../fonts/Pretendard-ExtraBold.woff2')}}@font-face{{font-family:'P';font-weight:900;src:url('../../fonts/Pretendard-Black.woff2')}}.e{{font-family:'Apple Color Emoji','Noto Color Emoji'}}</style></head><body>
<div style="width:1080px;height:1350px;box-sizing:border-box;background:#FBF7EE;font-family:P,sans-serif;color:#2F3B2E;padding:64px 80px;display:flex;flex-direction:column;word-break:keep-all;position:relative;overflow:hidden">
<div style="position:absolute;right:-90px;top:-90px;width:280px;height:280px;border-radius:50%;background:#CFEFCB"></div>
<div style="position:relative;display:flex;gap:7px">{blocks}</div>
<div style="position:relative;font-family:Jua;font-size:58px;line-height:1.2;margin-top:26px">첫 등원 전에,<br>딱 하나만 기억해 주세요.</div>

<div style="margin-top:34px;background:#2F3B2E;color:#fff;border-radius:30px;padding:30px 40px;font-family:Jua;font-size:46px;line-height:1.35">
 우리는 영어를 <span style="color:#B9B0A0">공부하러</span> 오는 게 아니에요.<br>영어를 <span style="color:#FFE7A3">쓰러</span> 와요.</div>

<div style="margin-top:34px;font-size:30px;line-height:1.62;font-weight:500">
 단어를 외우고 문법을 맞히는 게 아니라,<br>오늘 배운 한 문장을 내 하루에 꺼내 쓰는 것.<br>
 <span style="font-family:Georgia,serif">“Time to eat!”</span> 혼잣말 하나도 영어를 쓴 거예요.
</div>
<div style="margin-top:26px;font-size:30px;line-height:1.62;font-weight:500">
 처음엔 부끄러워요. 틀릴까 봐 입이 안 떨어져요.<br>그 마음, 정말 당연해요.<br>그런데 그 부끄러움은 {HL("말할수록 작아져요.", "#BFE4FF")}
</div>
<div style="margin-top:26px;font-size:30px;line-height:1.62;font-weight:500">
 영어로 말하는 순간을 즐겨 주세요.<br>하루 30분이 매일 쌓이면,<br>어느 날 생각보다 먼저 영어가 나와요.<br>그때부터 영어는 {HL("내 것")}이에요.
</div>

<div style="margin-top:auto;display:flex;justify-content:space-between;align-items:flex-end">
 <div style="font-family:Jua;font-size:36px;line-height:1.35">틀려도 괜찮아요.<br>우리 같이 <span style="color:#2F7D47">Keep going!</span> <span class="e">🚌</span></div>
 <div style="font-family:Jua;font-size:28px;color:#2F7D47;text-align:right">— Joy T <span class="e">🇰🇷</span> &amp; Mark T <span class="e">🇬🇧</span><br><span style="font-family:P;font-size:20px;color:#8A938A">어른이 영유 1기 · 🐻 Cub Class</span></div>
</div>
</div></body></html>"""
open(f"{R}/remotion/public/adult/html/Mindset.html", "w").write(html)
out = f"{R}/projects/2026-12-adult-yeongyu/ready-kit/첫등원_마음가짐.png"
subprocess.run(["npx", "remotion", "still", "src/index.ts", "CurriculumPage", out, '--props={"name":"Mindset"}', "--log=error"], cwd=f"{R}/remotion", check=True, stdin=subprocess.DEVNULL)
print(out)
