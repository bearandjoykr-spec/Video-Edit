"""성인 영유 1기 · 'comment → payment' kit (6 Dec 2026). Joy asked what we lack; the biggest gap is people who comment "저요"
but never pay. Makes: Join4Steps (how to join), FAQ (answers the usual hesitations), Welcome_<seat> (입학 확정 card to send
the moment payment lands). KO + EN for Mark. No 반 talk, no price figure (Joy: '하루 커피 한 잔 값' only).
Usage: .venv/bin/python projects/2026-12-adult-yeongyu/make_join_kit.py [NAME SEAT]   (default sample: Jenny 7)
Render: cd remotion && npx remotion still src/index.ts CurriculumPage OUT.png --props='{"name":"Join4Steps"}'"""
import sys
PINK, YEL, GRN, BLU, PUR = "#EF8A92", "#F2B935", "#6CC07A", "#5B97E8", "#B58CE8"
HEAD = """<!doctype html><html lang="ko"><head><meta charset="utf-8"><title>{t}</title>
<style>body{{margin:0}}@font-face{{font-family:'Jua';src:url('../../fonts/Jua-Regular.ttf')}}@font-face{{font-family:'P';font-weight:500;src:url('../../fonts/Pretendard-Bold.woff2')}}@font-face{{font-family:'P';font-weight:700;src:url('../../fonts/Pretendard-ExtraBold.woff2')}}@font-face{{font-family:'P';font-weight:900;src:url('../../fonts/Pretendard-Black.woff2')}}b{{font-weight:900}}</style></head><body>
<div style="width:1080px;height:1350px;box-sizing:border-box;background:#FBF7EE;font-family:P,sans-serif;color:#2F3B2E;padding:{pad};display:flex;flex-direction:column;gap:{gap}px;word-break:keep-all;position:relative;overflow:hidden">
<div style="position:absolute;right:-90px;top:-90px;width:280px;height:280px;border-radius:50%;background:#CFEFCB"></div>"""
FOOT = "</div></body></html>"
blocks = lambda s=58: "".join(f'<div style="width:{s}px;height:{s}px;border-radius:15px;background:{c};display:flex;align-items:center;justify-content:center;font-family:Jua;font-size:{int(s*.64)}px;color:#fff;transform:rotate({r}deg)">{t}</div>'
                              for t, c, r in zip("어른이영유", [PINK, YEL, GRN, BLU, PUR], [-5, 4, -3, 5, -4]))
def title(ko, en):
    return (f'<div style="display:flex;align-items:center;gap:22px;position:relative"><div style="display:flex;gap:8px">{blocks()}</div>'
            f'<div><div style="font-family:Jua;font-size:50px;line-height:1.1">{ko}</div><div style="font-size:21px;font-weight:700;color:#2F7D47">{en}</div></div></div>')
def bus(hi=None, w=760):
    seats = "".join(f'<div style="height:64px;border-radius:12px;background:{"#E0605F" if i == hi else "#FFF7D6"};color:{"#fff" if i == hi else "#B08A1E"};'
                    f'display:flex;align-items:center;justify-content:center;font-family:Jua;font-size:26px;{"box-shadow:0 0 0 4px #fff;transform:scale(1.12)" if i == hi else ""}">{i}</div>' for i in range(1, 13))
    return f'''<div style="position:relative;width:{w}px;margin:0 auto">
<div style="background:#FFD23F;border-radius:40px 70px 26px 26px;padding:26px 30px 62px;box-shadow:inset 0 -10px 0 #E8B820">
<div style="font-family:Jua;font-size:30px;color:#2F3B2E;margin-bottom:12px">🚌 어른이 영유 1기</div>
<div style="display:grid;grid-template-columns:repeat(6,1fr);gap:10px">{seats}</div></div>
<div style="position:absolute;left:70px;bottom:-30px;width:62px;height:62px;border-radius:50%;background:#2F3B2E;border:10px solid #5A6659;box-sizing:border-box"></div>
<div style="position:absolute;right:70px;bottom:-30px;width:62px;height:62px;border-radius:50%;background:#2F3B2E;border:10px solid #5A6659;box-sizing:border-box"></div></div>'''
OUT = "remotion/public/adult/html/"
# 1 · How to join
steps = [("1", PINK, "💬", "댓글에 \"저요\"", "Comment \"저요\"", "입학 안내서를 DM으로 보내 드려요", "We DM you the guide"),
         ("2", YEL, "📝", "신청서 + 입금, 링크 하나로", "One link: form + payment", "입금자명은 신청서 이름과 똑같이!", "Use the same name as on the form"),
         ("3", GRN, "🎟️", "입학 확정 카드 도착", "Your welcome card", "내 영어 이름 + 노란 버스 내 자리 번호", "Your English name + your seat number"),
         ("4", BLU, "🎒", "12.21 예습방 → 1.4 개강", "Prep room → first day", "카톡 응원방에 초대해 드려요", "We invite you to the class KakaoTalk room")]
rows = "".join(f'''<div style="display:flex;align-items:center;gap:22px;padding:32px 28px;border-radius:24px;background:#fff">
<div style="width:62px;height:62px;flex:none;border-radius:50%;background:{c};color:#fff;font-family:Jua;font-size:36px;display:flex;align-items:center;justify-content:center">{n}</div>
<div style="font-size:44px;flex:none">{ic}</div>
<div><div style="font-size:34px;font-weight:900;line-height:1.2">{ko} <span style="font-size:21px;font-weight:700;color:#2F7D47">{en}</span></div>
<div style="font-size:22px;font-weight:500;color:#5A6659;margin-top:6px">{d} <span style="color:#8A958A">· {de}</span></div></div></div>''' for n, c, ic, ko, en, d, de in steps)
html = HEAD.format(t="입학 신청 방법", pad="56px 64px", gap=22) + title("입학 신청, 이렇게 해요", "How to join · First intake") + \
    '<div style="font-size:23px;font-weight:700;color:#5A6659;margin:2px 4px">"저요"만 남기면 아직 <span style="color:#E0605F">자리가 잡힌 게 아니에요!</span> <span style="color:#8A958A">· A comment alone doesn\'t save a seat</span></div>' + rows + \
    f'''<div style="display:flex;gap:14px;margin-top:4px">
<div style="flex:1;border-radius:24px;background:#FDEFC2;padding:26px 26px"><div style="font-size:27px;font-weight:900">⏰ 얼리버드 12.18 (금)</div><div style="font-size:21px;font-weight:500;margin-top:8px;line-height:1.5">마크쌤이 <b>내 영어 이름</b>을 불러 주는<br>환영 음성 🎧 + 예습방 첫날부터<br><span style="color:#8A958A;font-size:17px">Mark's welcome voice note, with your name</span></div></div>
<div style="flex:1;border-radius:24px;background:#FBE1E4;padding:26px 26px"><div style="font-size:27px;font-weight:900">🔒 최종 마감 1.3 (일)</div><div style="font-size:21px;font-weight:500;margin-top:8px;line-height:1.5">한 기수 <b>12자리</b>,<br>입금 순서대로 자리가 정해져요<br><span style="color:#8A958A;font-size:17px">12 seats, first paid, first seated</span></div></div></div>
<div style="text-align:right;font-family:Jua;font-size:24px;color:#2F7D47;margin-top:auto">Bear &amp; Joy</div>''' + FOOT
open(OUT + "Join4Steps.html", "w").write(html)
# 2 · FAQ
Q = [("😳", "완전 왕초보인데 괜찮을까요?", "I'm a total beginner. Is that OK?", "그래서 만들었어요. 첫날은 <b>\"Hello! I'm ___.\"</b> 한 문장만 해요.", "Yes! Day 1 is just one sentence."),
     ("⏰", "회사 다니느라 바빠요", "I'm busy with work", "평일 하루 <b>약 30분</b>. 출근길 영상 + 밤에 3분 녹음이면 끝.", "About 30 min a day: a video on the way, a 3-min recording at night."),
     ("🙈", "얼굴이나 목소리가 공개되나요?", "Will others see or hear me?", "아니요. 숙제는 <b>Joy쌤·Mark쌤만</b> 들어요. 응원방에는 이모티콘과 응원만 올라가요. 닉네임은 영어 이름.", "No. Only Joy & Mark hear your homework; the class room is just for emoji and cheering."),
     ("📱", "앱을 깔아야 하나요?", "Do I need an app?", "<b>카카오톡만</b> 있으면 돼요.", "Just KakaoTalk."),
     ("😅", "숙제를 놓치면요?", "What if I miss my homework?", "<b>다음 날까지는</b> 꼭 보내 주세요! 영어는 복습이 쌓여야 입에 붙어요. 숙제가 곧 복습이에요.", "Send it by the next day. Homework is your review, and review is what makes it stick."),
     ("🇬🇧", "마크쌤한테 직접 배우나요?", "Do I learn from Mark himself?", "<b>월~금</b> 마크쌤 음성·영상. 숙제는 Joy쌤이 평일에 체크하고, <b>금요일 발표는 마크쌤이 토요일에 음성으로</b> 발음까지 봐 드려요.", "Mark Mon–Fri. Joy checks homework on weekdays; on Saturday Mark sends voice feedback on your Friday show."),
     ("💸", "환불은요?", "Refunds?", "개강 전에는 <b>전액 환불</b>, 개강 후 첫 주 안에는 남은 기간만큼.", "Full refund before 4 Jan; pro-rata in week 1.")]
qa = "".join(f'''<div style="display:flex;gap:16px;padding:21px 24px;border-radius:22px;background:#fff">
<div style="font-size:36px;flex:none;width:46px;text-align:center">{e}</div>
<div><div style="font-size:26px;font-weight:900;line-height:1.25">Q. {q} <span style="font-size:17px;font-weight:700;color:#2F7D47">{qe}</span></div>
<div style="font-size:21px;font-weight:500;color:#3F4A3E;margin-top:6px;line-height:1.4">{a}</div><div style="font-size:16px;font-weight:500;color:#8A958A">{ae}</div></div></div>''' for e, q, qe, a, ae in Q)
html = HEAD.format(t="자주 묻는 질문", pad="50px 60px", gap=14) + title("자주 묻는 질문", "FAQ · Before you join") + qa + \
    '<div style="display:flex;justify-content:space-between;align-items:center;margin-top:auto"><div style="font-size:19px;font-weight:700;color:#5A6659">더 궁금한 건 DM으로, 한국어로 편하게 물어보세요 💌</div><div style="font-family:Jua;font-size:24px;color:#2F7D47">Bear &amp; Joy</div></div>' + FOOT
open(OUT + "FAQ.html", "w").write(html)
# 3 · Welcome card (Joy, 7 Dec: the 1기 classroom is called "Cub Class" 🐻 — Cub → Bear when the intermediate opens)
name, seat = (sys.argv[1], int(sys.argv[2])) if len(sys.argv) > 2 else ("Jenny", 7)
html = HEAD.format(t="입학 확정", pad="60px 64px", gap=0) + f'''
<div style="display:flex;justify-content:center;gap:8px;position:relative">{blocks(64)}</div>
<div style="text-align:center;margin-top:56px;font-family:Jua;font-size:46px;color:#E0605F">🎉 입학 확정 🎉</div>
<div style="text-align:center;font-size:24px;font-weight:700;color:#2F7D47">You're in! Welcome to the first intake</div>
<div style="text-align:center;margin-top:30px;font-family:Jua;font-size:190px;line-height:1">{name}</div>
<div style="text-align:center;margin-top:22px"><span style="display:inline-block;background:#F6E3C6;border-radius:999px;padding:8px 26px;font-family:Jua;font-size:40px;color:#6B4A2B">🐻 Cub Class</span></div>
<div style="text-align:center;margin-top:14px;font-size:34px;font-weight:900">1기 <span style="color:#E0605F">{seat}번</span> 자리 <span style="font-size:24px;color:#2F7D47">· Seat {seat}</span></div>
<div style="margin-top:44px">{bus(seat)}</div>
<div style="display:flex;justify-content:center;gap:16px;margin-top:64px">
<div style="border-radius:20px;background:#FDEFC2;padding:14px 26px;text-align:center"><div style="font-family:Jua;font-size:32px">12.21 (월)</div><div style="font-size:19px;font-weight:700">예습방 오픈 · Prep room</div></div>
<div style="border-radius:20px;background:#DCF1DF;padding:14px 26px;text-align:center"><div style="font-family:Jua;font-size:32px">1.4 (월)</div><div style="font-size:19px;font-weight:700">개강 · First day</div></div></div>
<div style="text-align:center;margin-top:auto;font-family:Jua;font-size:28px;color:#2F7D47">See you on the bus, Cub Class! — Mark &amp; Joy</div>''' + FOOT
open(OUT + f"Welcome_{seat}.html", "w").write(html)
print("ok", name, seat)
