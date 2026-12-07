"""성인 영유 1기 학사일정 (Joy, 6 Dec 2026: "달력처럼"; 7 Dec: period bars like the sales-calendar story she liked).
One continuous Monday-first calendar, 30 Nov – 31 Jan (dates outside 12/5–1/31 faded), bars for periods, KO + EN legend for Mark.
No class/seat talk. Uses bar_calendar.py. Writes remotion/public/adult/html/CalendarGrid.html and 학사일정_1기_달력.png.
Run (repo root): .venv/bin/python projects/2026-12-adult-yeongyu/make_calendar_grid.py"""
import datetime as dt, os, subprocess
from bar_calendar import bar_cal, legend
R = os.path.abspath(os.path.join(os.path.dirname(__file__), "../.."))
D = dt.date
PINK, YEL, GRN, BLU, PUR, GREY = "#E0707C", "#E0A21C", "#3FA05A", "#4A86D8", "#9A72D6", "#8A938A"
bars = [(D(2026, 12, 5), D(2026, 12, 20), "입학 접수 Enrolment", PINK, 0),
        (D(2026, 12, 21), D(2027, 1, 3), "보너스 예습 · 접수는 1/3까지", YEL, 0),
        (D(2027, 1, 4), D(2027, 1, 29), "수업 (월–금) Class days", GRN, 0)]
marks = {D(2026, 12, 5): [("접수 시작", PINK)], D(2026, 12, 18): [("얼리버드 마감", PINK)], D(2026, 12, 21): [("예습방 오픈", YEL)],
         D(2026, 12, 25): [("🎄 쉬어 가요", GREY)], D(2027, 1, 1): [("🎉 쉬어 가요", GREY)], D(2027, 1, 3): [("최종 마감", PINK)],
         D(2027, 1, 4): [("개강 🎒", GRN)], **{D(2027, 1, d): [("발표회", BLU)] for d in (8, 15, 22)},
         D(2027, 1, 29): [("졸업 스피치", BLU)], D(2027, 1, 30): [("졸업 꾸러미", PUR)], D(2027, 1, 31): [("종강", GREY)]}
cal = bar_cal(D(2026, 11, 30), 9, bars, marks, row_h=98, num=22, bar_h=26, bar_font=16, mark_font=15, dim=(D(2026, 12, 5), D(2027, 1, 31)),
              tint={D(2026, 12, 25): "#F3F1EC", D(2027, 1, 1): "#F3F1EC", D(2027, 1, 4): "#EAF6EC"})
leg = legend([("입학 접수 <span style='font-weight:700;color:#7A857A'>Enrolment</span>", "12/5 – 1/3", PINK),
              ("얼리버드 <span style='font-weight:700;color:#7A857A'>Early bird</span>", "~ 12/18", PINK),
              ("보너스 예습 <span style='font-weight:700;color:#7A857A'>Bonus prep</span>", "12/21 – 1/3", YEL),
              ("수업 월–금 <span style='font-weight:700;color:#7A857A'>Classes</span>", "1/4 – 1/29", GRN),
              ("발표회 <span style='font-weight:700;color:#7A857A'>Friday show</span>", "1/8 · 15 · 22", BLU),
              ("졸업 <span style='font-weight:700;color:#7A857A'>Graduation</span>", "1/29 – 30", PUR)], font=19)
blocks = "".join(f'<div style="width:58px;height:58px;border-radius:15px;background:{c};display:flex;align-items:center;justify-content:center;font-family:Jua;font-size:37px;color:#fff;transform:rotate({r}deg)">{t}</div>'
                 for t, c, r in zip("어른이영유", ["#EF8A92", "#F2B935", "#6CC07A", "#5B97E8", "#B58CE8"], [-5, 4, -3, 5, -4]))
html = f"""<!doctype html><html lang="ko"><head><meta charset="utf-8"><title>학사일정 달력</title>
<style>body{{margin:0}}@font-face{{font-family:'Jua';src:url('../../fonts/Jua-Regular.ttf')}}@font-face{{font-family:'P';font-weight:500;src:url('../../fonts/Pretendard-Bold.woff2')}}@font-face{{font-family:'P';font-weight:700;src:url('../../fonts/Pretendard-ExtraBold.woff2')}}@font-face{{font-family:'P';font-weight:900;src:url('../../fonts/Pretendard-Black.woff2')}}</style></head><body>
<div style="width:1080px;height:1350px;box-sizing:border-box;background:#FBF7EE;font-family:P,sans-serif;color:#2F3B2E;padding:40px 44px;display:flex;flex-direction:column;gap:18px;word-break:keep-all;position:relative;overflow:hidden">
<div style="position:absolute;right:-90px;top:-90px;width:280px;height:280px;border-radius:50%;background:#CFEFCB"></div>
<div style="display:flex;align-items:center;gap:22px;position:relative"><div style="display:flex;gap:8px">{blocks}</div>
<div><div style="font-family:Jua;font-size:48px;line-height:1.1">1기 학사일정</div><div style="font-size:20px;font-weight:700;color:#2F7D47">Academic Calendar · First Intake · Dec 2026 – Jan 2027</div></div></div>
<div style="position:relative">{cal}</div>
{leg}
<div style="display:flex;justify-content:space-between;align-items:center;font-size:19px;font-weight:700;color:#7A857A">
<span>🎄 12/25 · 🎉 1/1 쉬어 가요 <span style="font-weight:500">Rest days</span></span><span style="font-family:Jua;font-size:24px;color:#2F7D47">Bear &amp; Joy</span></div>
</div></body></html>"""
open(f"{R}/remotion/public/adult/html/CalendarGrid.html", "w").write(html)
out = f"{R}/projects/2026-12-adult-yeongyu/학사일정_1기_달력.png"
subprocess.run(["npx", "remotion", "still", "src/index.ts", "CurriculumPage", out, '--props={"name":"CalendarGrid"}', "--log=error"], cwd=f"{R}/remotion", check=True, stdin=subprocess.DEVNULL)
print(out)
