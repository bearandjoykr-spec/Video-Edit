"""성인 영유 1기 하루 타임테이블 image (Joy, 6 Dec 2026), KO + EN for Mark. Source: academic-calendar.md §3 (student side).
Writes remotion/public/adult/html/Timetable.html; render with
  cd remotion && npx remotion still src/index.ts CurriculumPage ../projects/2026-12-adult-yeongyu/하루_타임테이블.png --props='{"name":"Timetable"}'"""
PINK, YEL, GRN, BLU, PUR = "#EF8A92", "#F2B935", "#6CC07A", "#5B97E8", "#B58CE8"
R = [("07:00", "🔔", "등원", "Check-in", "마크쌤 음성 + 오늘의 문장 카드", "Mark's voice + today's sentence card", "1분 · 1 min", PINK),
     ("출근길", "🎬", "수업 영상", "Class video", "오늘의 소리 1개 + 오늘의 문장 1개", "Today's sound + today's sentence", "8–10분 · min", YEL),
     ("12:00", "🍪", "간식 시간", "Snack time", "오늘의 문장, 소리 내서 세 번", "Say today's sentence out loud × 3", "1분 · 1 min", GRN),
     ("틈틈이", "💬", "영어 혼잣말", "Self-talk", "\"Time to eat!\" 하루 일과를 영어로", "Say your day in English", "수시로 · anytime", BLU),
     ("~21:00", "🎙️", "숙제 녹음 → 숙제방", "Homework", "① 소리 ② 따라 말하기 ③ 내 문장 · 평일엔 체크 ✅ + 도장", "① Sounds ② Repeat ③ My sentence · weekdays: check + stamp", "3분 · 3 min", PINK),
     ("21:30~", "🌙", "굿나잇 스토리", "Goodnight story", "듣고 따라 읽기 + (선택) 한 줄 일기", "Listen & read along + (optional) diary", "5–10분 · min", PUR)]
rows = "".join(f"""<div style="display:flex;align-items:center;gap:18px;padding:23px 22px;border-radius:22px;background:#fff">
<div style="width:128px;flex:none;border-radius:16px;background:{c};color:#fff;text-align:center;padding:10px 0;font-family:Jua;font-size:{34 if t[0].isdigit() or t[0]=='~' else 30}px;line-height:1.1">{t}</div>
<div style="font-size:46px;width:56px;text-align:center;flex:none">{ic}</div>
<div style="flex:1;min-width:0"><div style="font-size:28px;font-weight:900;line-height:1.2">{ko} <span style="font-size:21px;font-weight:700;color:#2F7D47">{en}</span></div>
<div style="font-size:19px;font-weight:500;color:#5A6659;margin-top:3px">{d}</div><div style="font-size:17px;font-weight:500;color:#8A958A">{de}</div></div>
<div style="flex:none;font-size:17px;font-weight:700;color:#2F7D47;background:#E6F4E8;border-radius:999px;padding:6px 14px">{dur}</div></div>"""
               for t, ic, ko, en, d, de, dur, c in R)
blocks = "".join(f'<div style="width:58px;height:58px;border-radius:15px;background:{c};display:flex;align-items:center;justify-content:center;font-family:Jua;font-size:37px;color:#fff;transform:rotate({r}deg)">{t}</div>'
                 for t, c, r in zip("어른이영유", [PINK, YEL, GRN, BLU, PUR], [-5, 4, -3, 5, -4]))
box = lambda bg, title, en, body: (f'<div style="flex:1;border-radius:22px;background:{bg};padding:20px 22px"><div style="font-size:24px;font-weight:900">{title} '
                                   f'<span style="font-size:18px;color:#2F7D47">{en}</span></div><div style="font-size:18px;font-weight:500;line-height:1.45;margin-top:6px">{body}</div></div>')
html = f"""<!doctype html><html lang="ko"><head><meta charset="utf-8"><title>하루 타임테이블</title>
<style>body{{margin:0}}@font-face{{font-family:'Jua';src:url('../../fonts/Jua-Regular.ttf')}}@font-face{{font-family:'P';font-weight:500;src:url('../../fonts/Pretendard-Bold.woff2')}}@font-face{{font-family:'P';font-weight:700;src:url('../../fonts/Pretendard-ExtraBold.woff2')}}@font-face{{font-family:'P';font-weight:900;src:url('../../fonts/Pretendard-Black.woff2')}}</style></head><body>
<div style="width:1080px;height:1350px;box-sizing:border-box;background:#FBF7EE;font-family:P,sans-serif;color:#2F3B2E;padding:48px 56px;display:flex;flex-direction:column;gap:14px;word-break:keep-all;position:relative;overflow:hidden">
<div style="position:absolute;right:-90px;top:-90px;width:280px;height:280px;border-radius:50%;background:#CFEFCB"></div>
<div style="display:flex;align-items:center;gap:22px;position:relative"><div style="display:flex;gap:8px">{blocks}</div>
<div><div style="font-family:Jua;font-size:50px;line-height:1.1">하루 타임테이블</div><div style="font-size:21px;font-weight:700;color:#2F7D47">Daily Timetable · Mon–Thu</div></div></div>
<div style="font-size:22px;font-weight:700;color:#5A6659;margin:2px 4px 4px">평일 하루 <span style="color:#E0605F">약 30분</span>이면 충분해요 <span style="color:#8A958A">· About 30 minutes a day</span></div>
{rows}
<div style="display:flex;gap:12px;margin-top:4px">
{box("#DDE9FB", "🎤 금요일 발표회", "Friday show", "07:00 마크쌤 시범 + 대본 틀<br>~자정 내 발표를 🎥 영상 또는 🎙️ 녹음으로 → 숙제방<br>토 🎧 마크쌤 발표 음성 피드백 (발음까지)<br><span style='color:#6A7A6A;font-size:16px'>Model + script → send a video or voice note by midnight → Sat: Mark’s voice feedback on your show</span>")}
{box("#F3ECFB", "🧺 주말", "Weekend", "토 🎧 마크쌤 발표 음성 피드백 (주 1회)<br>토 (선택) 섞어 말하기 30초<br>일 휴원, 주말 한 줄만 적어 두기<br><span style='color:#6A7A6A;font-size:16px'>Sat: Mark’s feedback on your show · optional free talk<br>Sun: no class, jot one line</span>")}
</div>
<div style="text-align:right;font-family:Jua;font-size:24px;color:#2F7D47;margin-top:auto">Bear &amp; Joy</div>
</div></body></html>"""
open("remotion/public/adult/html/Timetable.html", "w").write(html); print("ok")
