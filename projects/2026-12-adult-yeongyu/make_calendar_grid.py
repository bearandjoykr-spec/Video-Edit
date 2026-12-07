"""성인 영유 1기 학사일정, month-grid version (Joy, 6 Dec 2026: "달력처럼"). KO + EN for Mark. No class/seat talk.
Writes remotion/public/adult/html/CalendarGrid.html; render with
  cd remotion && npx remotion still src/index.ts CurriculumPage ../projects/2026-12-adult-yeongyu/학사일정_1기_달력.png --props='{"name":"CalendarGrid"}'"""
import calendar, datetime as dt
D = dt.date
PINK, YEL, GRN, BLU, GREY = "#EF8A92", "#F2B935", "#6CC07A", "#5B97E8", "#A7ADA6"
EV = {D(2026,12,5): ("접수 시작", "Enrolment opens", PINK), D(2026,12,18): ("얼리버드 마감", "Early-bird", PINK),
      D(2026,12,21): ("예습방 오픈", "Prep room opens", YEL), D(2026,12,25): ("🎄 쉬어 가요", "Merry Christmas!", GREY),
      D(2027,1,1): ("🎉 쉬어 가요", "Happy New Year!", GREY), D(2027,1,3): ("최종 마감", "Final deadline", PINK),
      D(2027,1,4): ("개강 🎒", "First day", GRN), **{D(2027,1,d): ("발표회", "Friday show", BLU) for d in (8,15,22)},
      D(2027,1,29): ("졸업 스피치", "Grad speech", BLU), D(2027,1,30): ("졸업 꾸러미", "Grad pack", BLU),
      D(2027,1,31): ("종강", "Course ends", GREY)}
def tint(d):
    if d in (D(2026,12,25), D(2027,1,1)): return "#ECEDEA"
    if D(2026,12,21) <= d <= D(2027,1,3): return "#FDEFC2"
    if D(2026,12,5) <= d <= D(2026,12,20): return "#FBE1E4"
    if D(2027,1,4) <= d <= D(2027,1,29) and d.weekday() < 5: return "#DCF1DF"
    return "#FFFFFF"
def month(y, m, title, en):
    cal = calendar.Calendar(firstweekday=6)  # Sunday first
    h = [f'<div style="display:flex;align-items:baseline;gap:14px;margin:6px 4px 6px"><span style="font-family:Jua;font-size:44px">{title}</span>'
         f'<span style="font-size:22px;font-weight:700;color:#2F7D47">{en}</span></div>',
         '<div style="display:grid;grid-template-columns:repeat(7,1fr);gap:6px">']
    for i, (k, e) in enumerate(zip("일월화수목금토", "Sun Mon Tue Wed Thu Fri Sat".split())):
        c = "#D9534F" if i == 0 else "#3F78C9" if i == 6 else "#5A6659"
        h.append(f'<div style="text-align:center;font-size:17px;font-weight:700;color:{c}">{k} <span style="opacity:.7">{e}</span></div>')
    for d in cal.itermonthdates(y, m):
        if d.month != m: h.append('<div></div>'); continue
        col = "#D9534F" if d.weekday() == 6 else "#3F78C9" if d.weekday() == 5 else "#2F3B2E"
        ev = EV.get(d); lab = ""
        if ev:
            ko, en, c = ev
            lab = (f'<div style="margin-top:3px;background:{c};color:#fff;border-radius:9px;padding:3px 4px 4px;text-align:center">'
                   f'<div style="font-size:17px;font-weight:900;line-height:1.1;white-space:nowrap">{ko}</div>'
                   f'<div style="font-size:12.5px;font-weight:700;line-height:1.1;opacity:.95;white-space:nowrap">{en}</div></div>')
        h.append(f'<div style="height:{82 if not ev else 82}px;box-sizing:border-box;border-radius:14px;background:{tint(d)};padding:5px 6px;'
                 f'box-shadow:0 1px 0 rgba(0,0,0,.05)"><div style="font-family:Jua;font-size:25px;line-height:1;color:{col}">{d.day}</div>{lab}</div>')
    return "".join(h) + "</div>"
blocks = "".join(f'<div style="width:62px;height:62px;border-radius:16px;background:{c};display:flex;align-items:center;justify-content:center;font-family:Jua;font-size:40px;color:#fff;transform:rotate({r}deg)">{t}</div>'
                 for t, c, r in zip("어른이영유", [PINK, YEL, GRN, BLU, "#B58CE8"], [-5, 4, -3, 5, -4]))
leg = "".join(f'<div style="display:flex;align-items:center;gap:8px"><div style="width:24px;height:24px;border-radius:7px;background:{c}"></div>'
              f'<div style="font-size:18px;font-weight:700">{k} <span style="color:#7A857A;font-weight:500">{e}</span></div></div>'
              for c, k, e in [("#FBE1E4", "입학 접수", "Enrolment"), ("#FDEFC2", "보너스 예습", "Bonus prep"), ("#DCF1DF", "수업 (월–금)", "Class days"), ("#ECEDEA", "쉬어 가요", "Rest day")])
html = f"""<!doctype html><html lang="ko"><head><meta charset="utf-8"><title>학사일정 달력</title>
<style>body{{margin:0}}@font-face{{font-family:'Jua';src:url('../../fonts/Jua-Regular.ttf')}}@font-face{{font-family:'P';font-weight:500;src:url('../../fonts/Pretendard-Bold.woff2')}}@font-face{{font-family:'P';font-weight:700;src:url('../../fonts/Pretendard-ExtraBold.woff2')}}@font-face{{font-family:'P';font-weight:900;src:url('../../fonts/Pretendard-Black.woff2')}}</style></head><body>
<div style="width:1080px;height:1350px;box-sizing:border-box;background:#FBF7EE;font-family:P,sans-serif;color:#2F3B2E;padding:40px 44px;display:flex;flex-direction:column;gap:4px;word-break:keep-all;position:relative;overflow:hidden">
<div style="position:absolute;right:-90px;top:-90px;width:280px;height:280px;border-radius:50%;background:#CFEFCB"></div>
<div style="display:flex;align-items:center;gap:22px;position:relative"><div style="display:flex;gap:8px">{blocks}</div>
<div><div style="font-family:Jua;font-size:50px;line-height:1.1">1기 학사일정</div><div style="font-size:21px;font-weight:700;color:#2F7D47">Academic Calendar · First Intake</div></div></div>
{month(2026, 12, "2026년 12월", "December 2026")}
{month(2027, 1, "2027년 1월", "January 2027")}
<div style="display:flex;justify-content:space-between;align-items:center;margin-top:12px"><div style="display:flex;gap:20px">{leg}</div>
<div style="font-family:Jua;font-size:24px;color:#2F7D47">Bear &amp; Joy</div></div>
</div></body></html>"""
open("remotion/public/adult/html/CalendarGrid.html", "w").write(html)
print("ok")
