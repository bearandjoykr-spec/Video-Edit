"""성인 영유 1기: what students actually get, shown as KakaoTalk-style phone mockups (Joy, 6 Dec 2026:
"폰 이미지 만들어서 그 안에 카톡이 온 걸 예시로"). One image per timetable slot, Day 1 content from week1-content.md, KO + EN.
Writes remotion/public/adult/html/Kakao1..6.html; render each with CurriculumPage (name Kakao1..6)."""
PINK, YEL, GRN, BLU, PUR = "#EF8A92", "#F2B935", "#6CC07A", "#5B97E8", "#B58CE8"
PHOTO = "../../promo/mark-joy-photo.jpg"
TS = lambda t: f"<span style='font-size:10px;color:#556;white-space:nowrap'>{t}</span>"
LB = lambda s: f"<span style='color:#667;font-size:11.5px;white-space:nowrap'>{s}</span>"
def av(who):  # face crop from the Mark & Joy photo
    pos = {"M": "30% 19%", "J": "72% 33%"}[who]
    return (f'<div style="width:38px;height:38px;border-radius:14px;flex:none;background:url({PHOTO});'
            f'background-size:200px auto;background-position:{pos}"></div>')
NAME = {"M": "Mark쌤 🇬🇧", "J": "Joy쌤 🇰🇷"}
def them(who, *bubbles, t="오전 7:00", react=""):
    bs = "".join(f'<div style="display:flex;align-items:flex-end;gap:5px;margin-top:4px">{b}'
                 f'{TS(t) if i == len(bubbles) - 1 else ""}</div>' for i, b in enumerate(bubbles))
    r = f'<div style="margin-top:3px;font-size:11px;background:#fff;border-radius:10px;padding:1px 7px;display:inline-block">{react}</div>' if react else ""
    return (f'<div style="display:flex;gap:8px;margin:10px 0"> {av(who)}<div style="max-width:265px"><div style="font-size:12px;color:#334">{NAME[who]}</div>{bs}{r}</div></div>')
def me(*bubbles, t="오후 8:41"):
    bs = "".join(f'<div style="display:flex;justify-content:flex-end;align-items:flex-end;gap:5px;margin-top:4px">'
                 f'{TS(t) if i == len(bubbles) - 1 else ""}{b}</div>' for i, b in enumerate(bubbles))
    return f'<div style="margin:10px 0 10px 60px">{bs}</div>'
txt = lambda s, bg="#fff": f'<div style="background:{bg};border-radius:13px;padding:8px 11px;font-size:13.5px;line-height:1.45;max-width:250px">{s}</div>'
mytxt = lambda s: txt(s, "#FEE500")
def voice(sec, label="", bg="#fff"):
    bars = "".join(f'<div style="width:2.5px;height:{h}px;background:#556;border-radius:2px"></div>' for h in [6,11,16,9,14,18,7,12,15,8,13,6,10,16,9,5])
    return (f'<div style="background:{bg};border-radius:13px;padding:8px 11px;display:flex;align-items:center;gap:8px;font-size:13px">'
            f'<div style="width:26px;height:26px;border-radius:50%;background:#3A3F4A;color:#fff;display:flex;align-items:center;justify-content:center;font-size:11px">▶</div>'
            f'<div style="display:flex;align-items:center;gap:2px">{bars}</div><b>{sec}</b>{LB(label) if label else ""}</div>')
def card(inner, bg="#FBF7EE", w=245):
    return f'<div style="width:{w}px;border-radius:13px;overflow:hidden;background:{bg};box-shadow:0 1px 2px rgba(0,0,0,.08)">{inner}</div>'
def video(title, dur):
    return card(f'<div style="height:150px;background:url({PHOTO}) center/cover;position:relative">'
                f'<div style="position:absolute;inset:0;background:linear-gradient(transparent 40%,rgba(0,0,0,.65))"></div>'
                f'<div style="position:absolute;left:50%;top:42%;transform:translate(-50%,-50%);width:46px;height:46px;border-radius:50%;background:rgba(255,255,255,.9);display:flex;align-items:center;justify-content:center;font-size:18px;color:#333">▶</div>'
                f'<div style="position:absolute;left:10px;bottom:8px;color:#fff;font-weight:900;font-size:14px">{title}</div>'
                f'<div style="position:absolute;right:8px;bottom:8px;color:#fff;font-size:11px;background:rgba(0,0,0,.5);border-radius:6px;padding:1px 5px">{dur}</div></div>', "#000")
def phone(room, sub, body, clock="7:00", w=390, h=720):
    return f'''<div style="width:{w}px;height:{h}px;border-radius:52px;background:#14161A;padding:12px;box-shadow:0 20px 50px rgba(40,50,40,.25)">
<div style="width:100%;height:100%;border-radius:41px;overflow:hidden;background:#B2C7DA;display:flex;flex-direction:column;font-family:P,sans-serif;color:#1E2228;position:relative">
<div style="height:44px;display:flex;align-items:center;justify-content:space-between;padding:0 26px;font-size:14px;font-weight:900;background:#B2C7DA"><span>{clock}</span>
<div style="width:96px;height:28px;border-radius:15px;background:#14161A;position:absolute;left:50%;top:9px;transform:translateX(-50%)"></div><span style="font-size:12px">LTE ▮</span></div>
<div style="display:flex;align-items:center;gap:10px;padding:6px 14px 10px;background:#B2C7DA"><span style="font-size:20px">‹</span>
<div style="flex:1"><div style="font-size:15.5px;font-weight:900">{room}</div><div style="font-size:11px;color:#445">{sub}</div></div><span style="font-size:15px">🔍 ☰</span></div>
<div style="flex:1;padding:0 12px;overflow:hidden">{body}</div>
<div style="height:58px;background:#fff;display:flex;align-items:center;gap:10px;padding:0 14px 6px"><span style="font-size:20px;color:#889">＋</span>
<div style="flex:1;height:34px;border-radius:17px;background:#F1F2F4"></div><span style="font-size:18px">🙂</span><span style="font-size:18px">#</span></div></div></div>'''
day = lambda s: f'<div style="text-align:center;margin:10px 0 4px"><span style="background:rgba(0,0,0,.18);color:#fff;font-size:11px;border-radius:10px;padding:3px 10px">{s}</span></div>'
ROOM, ROOMSUB = "어른이 영유 1기 공지방", "👥 12 · 선생님만 글쓰기"
def sentence_card(tag, color, big, small, extra=""):
    return card(f'<div style="background:{color};color:#fff;font-family:Jua;font-size:15px;padding:6px 12px">{tag}</div>'
                f'<div style="padding:12px 14px 14px"><div style="font-family:Jua;font-size:27px;line-height:1.15">{big}</div>'
                f'<div style="font-size:12.5px;color:#5A6659;margin-top:5px;line-height:1.45">{small}</div>{extra}</div>')
S = {}
S[1] = ("07:00", PINK, "🔔 등원", "Morning check-in", "월~금 아침 공지방에 마크쌤 음성과 오늘의 문장 카드가 와요", "Mon–Fri mornings: Mark's voice note + today's sentence card",
        phone(ROOM, ROOMSUB, day("2027년 1월 4일 월요일") +
              them("M", voice("0:35", "Good morning, class!"), react="❤️ 12") +
              them("J", sentence_card("DAY 1 · 오늘의 문장", PINK, "Hello!<br>I'm ___.", "처음 만난 사람에게 내 이름 말하기<br>Today's sound <b>/æ/</b> apple · cat · bag"),
                   txt("Good morning! ☀️<br>1기 첫 등원을 환영해요 🎒<br>오늘은 <b>내 이름 말하기</b>, 딱 하나만!")), "7:01"))
S[2] = ("출근길", YEL, "🎬 수업 영상", "Class video", "등원과 함께 8~10분 수업 영상이 올라와요. 출근길에 보면 끝!", "An 8–10 min class video with Mark & Joy, watch on the way to work",
        phone(ROOM, ROOMSUB, day("2027년 1월 4일 월요일") +
              them("J", video("DAY 1 · Hello! I'm ___.", "9:12"),
                   txt("📺 <b>Day 1 수업 영상</b><br>① 오늘의 소리 /æ/ (입을 양옆으로 크게!)<br>② Hello! I'm ___. 빈칸 바꿔 말하기<br>③ 카페에서 처음 만난 미니 대화<br><br>🙋 숙제: 4주 동안 쓸 <b>영어 이름</b> 정해 오기!"), t="오전 7:02", react="👏 9  ❤️ 6"), "8:12"))
S[3] = ("12:00", GRN, "🍪 간식 시간", "Snack time", "점심에 1분! 오늘의 문장을 소리 내서 세 번", "A 1-minute lunch card: say today's sentence out loud × 3",
        phone(ROOM, ROOMSUB, day("2027년 1월 4일 월요일") +
              them("J", card('<div style="padding:16px 14px;text-align:center"><div style="font-size:40px">🍪</div>'
                             '<div style="font-family:Jua;font-size:22px">간식 시간!</div><div style="font-size:12.5px;color:#5A6659">소리 내서 세 번 · Say it 3 times</div>'
                             '<div style="margin-top:10px;background:#DCF1DF;border-radius:10px;padding:10px;font-family:Jua;font-size:22px">Hello! I\'m Jenny.</div>'
                             '<div style="font-size:11.5px;color:#8A958A;margin-top:6px">Jenny 자리에 내 이름 넣기 ✏️</div></div>'),
                   txt("🔈 작게라도 꼭 소리 내서!<br>세 번 하셨으면 💚 눌러 주세요"), t="오후 12:00", react="💚 11") +
              them("M", txt("Lovely! Say it with a smile 😄"), t="오후 12:04"), "12:04"))
S[4] = ("~21:00", PINK, "🎙️ 숙제", "Homework", "평일엔 Joy쌤·Mark쌤이 체크 ✅ + 도장만! 음성 피드백은 매일이 아니라 토요일에 한 번", "Weekdays: a check and a stamp. Voice feedback comes once a week, on Saturday",
        phone("숙제방 · Jenny", "👥 3 · Joy쌤 · Mark쌤 · 나", day("2027년 1월 4일 월요일") +
              me(mytxt("Day 1 · Jenny"), voice("0:21", "", "#FEE500"), t="오후 8:41") +
              them("J", txt("⭐ <b>Jenny님, Day 1 도장 쾅!</b><br><br>👍 좋았던 것: \"I'm a mum!\"까지 붙인 거 최고예요. 진짜 내 문장!<br><br>🔧 딱 하나만: apple의 /æ/, 입을 양옆으로 더 크게!"), t="오후 9:20") +
              them("M", txt("Great job, Jenny! 👏<br>Lovely and clear. ✅"), t="오후 9:24") +
              them("J", txt("🎧 음성 피드백은 매일이 아니라<br><b>토요일에 한 번</b>, 이번 주 배운 걸 모아서 보내 드려요!"), t="오후 9:25") +
              me(mytxt("감사합니다!! 내일도 할게요 💪"), t="오후 9:28") +
              '<div style="margin:6px 0 0 46px;font-size:11px;color:#445">🔒 Joy쌤·Mark쌤만 들어요 · Only Joy &amp; Mark hear it</div>', "9:28"))
S[5] = ("21:30~", PUR, "🌙 굿나잇 스토리", "Goodnight story", "자기 전, 마크쌤이 1분짜리 이야기를 읽어 줘요. 오늘 배운 문장이 나와요", "A 1-min bedtime story from Mark, using today's sentence",
        phone(ROOM, ROOMSUB, day("2027년 1월 4일 월요일") +
              them("M", voice("1:02", "A Bag, a Map… and a Cat?"),
                   card('<div style="padding:12px 14px"><div style="font-family:Jua;font-size:17px;color:#8459C9">🌙 Goodnight Story · Day 1</div>'
                        '<div style="font-family:Jua;font-size:20px;margin:2px 0 6px">A Bag, a Map… and a Cat?</div>'
                        '<div style="font-size:12.5px;line-height:1.55">I grab my <b>bag</b>. In my bag: an <b>apple</b>, a map… and a <b>cat</b>?<br>'
                        '"<b>Hello! I\'m Mark.</b> Who are you?"<br>"Meow! <b>I\'m Pat.</b> I\'m a cat." 🐱</div>'
                        '<div style="font-size:11.5px;color:#8A958A;margin-top:6px">한국어 해석은 아래에 · Korean below</div></div>', "#F5EFFC"), t="오후 9:30", react="🥰 10") +
              them("J", txt("오늘 하루 수고했어요 🌙<br>(선택) 한 줄 일기도 숙제방에 보내 주세요<br><i>Hello! I'm Jenny. I'm a mum of two.</i>"), t="오후 9:31"), "9:31"))
fri_a = phone(ROOM, ROOMSUB, day("2027년 1월 8일 금요일 · 발표회") +
              them("M", video("Friday Show · 자기소개", "0:34"), t="오전 7:00") +
              them("J", card('<div style="padding:12px 14px"><div style="font-family:Jua;font-size:17px;color:#3F78C9">🎤 1주 발표 대본</div>'
                             '<div style="font-size:13px;line-height:1.6;margin-top:4px">Hello! I\'m <u>Jenny</u>.<br>I\'m from <u>Busan</u>. I live in <u>Seoul</u>.<br>I like <u>coffee</u>. I don\'t like <u>Mondays</u>.<br>I have <u>two kids</u>.<br>Nice to meet you!</div>'
                             '<div style="font-size:11.5px;color:#8A958A;margin-top:5px">밑줄을 내 이야기로 바꾸기</div></div>', "#EAF1FD"), txt("밤 9시 전, <b>🎥 영상 또는 🎙️ 녹음</b>으로<br>숙제방에 보내 주세요! (얼굴은 선택 😊)"), t="오전 7:01"), "7:01", 360, 760)
fri_b = phone("숙제방 · Jenny", "👥 3 · Joy쌤 · Mark쌤 · 나", day("2027년 1월 9일 토요일 · 1주차 음성 피드백") +
              them("J", voice("0:40", "1주차 복습"), t="오전 10:05") +
              them("M", voice("0:48", "Jenny, lovely!"),
                   txt("Your \"Nice to meet you\" was so natural 👏<br>Next week: try <b>I'm from</b> a little slower 🙂"), t="오전 10:12") +
              me(mytxt("Thank you, Mark & Joy! 😭🙏<br>제 이름 불러 주시니 너무 신기해요"), t="오전 10:15"), "10:15", 360, 760)
S[6] = ("금 · Fri", BLU, "🎤 금요일 발표회", "Friday show", "발표는 🎥 영상 또는 🎙️ 녹음으로! → 토요일에 한 주 음성 피드백 (주 1회)", "Send your show as a video or voice note; weekly voice feedback on Saturday",
        f'<div style="display:flex;gap:34px;align-items:flex-start;transform:scale(1.18);transform-origin:top center"><div>{fri_a}<div style="text-align:center;font-family:Jua;font-size:20px;margin-top:10px">① 금 07:00 공지방</div></div>'
        f'<div>{fri_b}<div style="text-align:center;font-family:Jua;font-size:20px;margin-top:10px">② 토요일 · 한 주 배운 것 음성 피드백</div></div></div>')
for k, (t, c, ko, en, d, de, ph) in S.items():
    scale = "" if k == 6 else "transform:scale(1.42);transform-origin:top center;"
    html = f"""<!doctype html><html lang="ko"><head><meta charset="utf-8"><title>Kakao {k}</title>
<style>body{{margin:0}}@font-face{{font-family:'Jua';src:url('../../fonts/Jua-Regular.ttf')}}@font-face{{font-family:'P';font-weight:500;src:url('../../fonts/Pretendard-Bold.woff2')}}@font-face{{font-family:'P';font-weight:700;src:url('../../fonts/Pretendard-ExtraBold.woff2')}}@font-face{{font-family:'P';font-weight:900;src:url('../../fonts/Pretendard-Black.woff2')}}b{{font-weight:900}}</style></head><body>
<div style="width:1080px;height:1350px;box-sizing:border-box;background:#FBF7EE;font-family:P,sans-serif;color:#2F3B2E;padding:44px 60px 0;word-break:keep-all;position:relative;overflow:hidden">
<div style="position:absolute;right:-90px;top:-90px;width:280px;height:280px;border-radius:50%;background:#CFEFCB"></div>
<div style="display:flex;align-items:center;gap:20px;position:relative">
<div style="flex:none;border-radius:16px;background:{c};color:#fff;font-family:Jua;font-size:34px;padding:8px 18px">{t}</div>
<div><div style="font-family:Jua;font-size:46px;line-height:1.1">{ko} <span style="font-family:P;font-size:24px;font-weight:700;color:#2F7D47">{en}</span></div></div>
<div style="margin-left:auto;font-family:Jua;font-size:20px;color:#2F7D47;position:relative">어른이 영유 · {k}/6</div></div>
<div style="font-size:22px;font-weight:700;margin:12px 2px 0">{d}</div><div style="font-size:18px;font-weight:500;color:#8A958A;margin:2px 2px 0">{de}</div>
<div style="display:flex;justify-content:center;margin-top:24px;{scale}">{ph}</div>
</div></body></html>"""
    open(f"remotion/public/adult/html/Kakao{k}.html", "w").write(html)
print("ok")
