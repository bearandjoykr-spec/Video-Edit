"""성인 영유 1기 · 입학 준비 키트 (Joy, 7 Dec 2026): what to send the students who paid, before the 12/21 prep room opens.
Six 1080×1350 cards in the join-kit look (cream, Jua + Pretendard, 어른이영유 blocks), Cub Class 🐻:
  Ready01 환영 + 입학까지 일정 · Ready02 준비물 체크리스트 · Ready03 카톡방 두 개 · Ready04 숙제 보내는 법
  Ready05 영어 이름 정하기 · Ready06 첫 주 미리보기
Follows Joy's rules: homework Mon–Thu in each student's 숙제방 (student + Joy + Mark), written check + stamp on weekdays, voice
feedback Saturday only, Friday show by video or recording, missed homework by the next day, diary optional, Mark Mon–Fri.
Writes remotion/public/adult/html/Ready0N.html and projects/2026-12-adult-yeongyu/ready-kit/입학준비_0N.png.
Run (repo root): .venv/bin/python projects/2026-12-adult-yeongyu/make_ready_kit.py"""
import os, subprocess
R = os.path.abspath(os.path.join(os.path.dirname(__file__), "../.."))
HT = f"{R}/remotion/public/adult/html"; OUT = f"{R}/projects/2026-12-adult-yeongyu/ready-kit"; os.makedirs(OUT, exist_ok=True)
PINK, YEL, GRN, BLU, PUR = "#EF8A92", "#F2B935", "#6CC07A", "#5B97E8", "#B58CE8"
INK, SUB, ACC = "#2F3B2E", "#5A6659", "#2F7D47"
HEAD = """<!doctype html><html lang="ko"><head><meta charset="utf-8"><title>{t}</title>
<style>body{{margin:0}}@font-face{{font-family:'Jua';src:url('../../fonts/Jua-Regular.ttf')}}@font-face{{font-family:'P';font-weight:500;src:url('../../fonts/Pretendard-Bold.woff2')}}@font-face{{font-family:'P';font-weight:700;src:url('../../fonts/Pretendard-ExtraBold.woff2')}}@font-face{{font-family:'P';font-weight:900;src:url('../../fonts/Pretendard-Black.woff2')}}b{{font-weight:900}}.e{{font-family:'Apple Color Emoji','Noto Color Emoji'}}</style></head><body>
<div style="width:1080px;height:1350px;box-sizing:border-box;background:#FBF7EE;font-family:P,sans-serif;color:#2F3B2E;padding:64px 72px;display:flex;flex-direction:column;gap:26px;word-break:keep-all;position:relative;overflow:hidden">
<div style="position:absolute;right:-90px;top:-90px;width:280px;height:280px;border-radius:50%;background:#CFEFCB"></div>"""
FOOT = '<div style="margin-top:auto;display:flex;justify-content:space-between;font-size:20px;font-weight:700;color:#8A938A;position:relative"><span>어른이 영유 1기 · 🐻 Cub Class</span><span>입학 준비 {n} / 6</span></div></div></body></html>'
blocks = lambda s=52: "".join(f'<div style="width:{s}px;height:{s}px;border-radius:14px;background:{c};display:flex;align-items:center;justify-content:center;font-family:Jua;font-size:{int(s*.64)}px;color:#fff;transform:rotate({r}deg)">{t}</div>'
                              for t, c, r in zip("어른이영유", [PINK, YEL, GRN, BLU, PUR], [-5, 4, -3, 5, -4]))
def title(ko, en, sub=None):
    return (f'<div style="position:relative"><div style="display:flex;gap:7px;margin-bottom:22px">{blocks()}</div>'
            f'<div style="font-family:Jua;font-size:64px;line-height:1.15">{ko}</div><div style="font-size:22px;font-weight:700;color:{ACC};margin-top:6px">{en}</div>'
            + (f'<div style="font-size:26px;color:{SUB};margin-top:14px;line-height:1.5">{sub}</div>' if sub else "") + "</div>")
card = lambda inner, bg="#fff", pad="26px 30px": f'<div style="background:{bg};border-radius:28px;padding:{pad};position:relative">{inner}</div>'
chip = lambda t, c: f'<span style="display:inline-block;background:{c};color:#fff;border-radius:12px;padding:4px 14px;font-family:Jua;font-size:24px">{t}</span>'
PAGES = {}

# 1 · welcome + timeline to day 1
tl = [("지금", PINK, "영어 이름 정하기 · 카톡 준비", "준비물은 다음 장에"),
      ("12/21 (월)", YEL, "보너스 예습 2주 시작", "2주 동안 저녁 8시, 예습 카드 22장"),
      ("12/25 · 1/1", "#B9B0A0", "<span class='e'>🎄</span> Merry Christmas! <span class='e'>🎉</span> Happy New Year!", "이날은 카드 없이 쉬어 가요"),
      ("1/3 (일)", GRN, "입학 숙제 마감", "영어 이름 + “지금 내 영어” 첫 녹음"),
      ("1/4 (월) 7시", BLU, "첫 등원!", "“Good morning, Cub Class!”")]
rows = "".join(f'<div style="display:flex;gap:22px;align-items:center;padding:14px 0;border-top:{"none" if i == 0 else "2px dashed #EEE8DC"}">'
               f'<div style="width:190px;flex:none">{chip(d, c)}</div><div><div style="font-size:30px;font-weight:900">{a}</div><div style="font-size:22px;color:{SUB};margin-top:2px">{b}</div></div></div>'
               for i, (d, c, a, b) in enumerate(tl))
PAGES[1] = HEAD.format(t="Ready01") + title("Cub Class에 오신 걸<br>환영해요! <span class='e'>🐻</span>", "Welcome to Cub Class, 1st intake") + card(
    f'<div style="font-size:26px;line-height:1.65">입학을 진심으로 축하해요 <span class="e">🎉</span><br>1월 4일 첫 등원까지 할 일을 한눈에 정리했어요.<br>'
    f'천천히 읽고, <b>준비물만 챙겨 오시면 돼요.</b><br>틀려도 괜찮아요. 우리 같이 <b style="color:{ACC}">Keep going!</b></div>'
    f'<div style="font-family:Jua;font-size:26px;color:{ACC};margin-top:14px;text-align:right">— Joy T <span class="e">🇰🇷</span> &amp; Mark T <span class="e">🇬🇧</span></div>') + card(rows, pad="12px 30px") + FOOT.format(n=1)

# 2 · checklist
ck = [("영어 이름 정하기", "1/3(일)까지 · 고르는 법은 5장에", True), ("카카오톡 업데이트 + 알림 켜기", "아침 7시 등원 음성을 놓치지 않게", True),
      ("카톡 닉네임은 영어 이름으로", "예습방 들어올 때 · 실명, 전화번호는 안 보여요", True), ("이어폰 하나", "출근길에 수업 영상 8~10분", True),
      ("하루 30분, 시간 정해 두기", "출근길 10분 + 밤 9시 전 숙제 5분 + 자기 전 5~10분", True), ("작은 공책 하나 (선택)", "한 줄 일기를 손글씨로 쓰고 싶다면", False),
      ("틀려도 부끄러워하지 않을 마음", "이게 제일 중요해요 <span class='e'>😊</span>", True)]
items = "".join(f'<div style="display:flex;gap:20px;align-items:flex-start;padding:15px 0;border-top:{"none" if i == 0 else "2px dashed #EEE8DC"}">'
                f'<div style="width:40px;height:40px;flex:none;border-radius:10px;border:4px solid {ACC if must else "#C9C2B3"};margin-top:2px"></div>'
                f'<div><div style="font-size:30px;font-weight:900">{a}</div><div style="font-size:22px;color:{SUB};margin-top:3px">{b}</div></div></div>' for i, (a, b, must) in enumerate(ck))
PAGES[2] = HEAD.format(t="Ready02") + title("입학 전 준비물", "Before day 1: your checklist", "12월 21일 예습방 오픈 전에 챙겨 두면 좋아요.") + card(items, pad="12px 34px") + FOOT.format(n=2)

# 3 · the two KakaoTalk rooms
def room(icon, name, who, gets, mine, bg):
    li = lambda xs: "".join(f'<div style="font-size:23px;line-height:1.5;margin-top:4px">· {x}</div>' for x in xs)
    return card(f'<div style="display:flex;align-items:center;gap:14px"><span class="e" style="font-size:52px">{icon}</span><div><div style="font-family:Jua;font-size:38px">{name}</div>'
                f'<div style="font-size:21px;color:{SUB};font-weight:700">{who}</div></div></div>'
                f'<div style="display:grid;grid-template-columns:1fr 1fr;gap:22px;margin-top:16px"><div><div style="font-size:22px;font-weight:900;color:{ACC}">올라오는 것</div>{li(gets)}</div>'
                f'<div><div style="font-size:22px;font-weight:900;color:{ACC}">내가 하는 것</div>{li(mine)}</div></div>', bg=bg)
PAGES[3] = HEAD.format(t="Ready03") + title("카톡방은 딱 두 개", "Two KakaoTalk rooms") + room(
    "📢", "공지방 · Cub Class", "오픈채팅 · 선생님만 글쓰기 · 닉네임은 영어 이름",
    ["아침 7시 등원 음성 + 문장 카드", "수업 영상, 금요일 발표 시범", "밤 굿나잇 스토리"], ["듣고, 보고, 따라 하기", "이모지 리액션 <span class='e'>👏</span>", "(원하면) 발표 자랑"], "#FFFFFF") + room(
    "🏠", "숙제방 · 나만의 방", "나 + Joy쌤 + Mark쌤, 딱 셋",
    ["평일: 글로 체크 <span class='e'>✅</span> + 등원 도장", "토요일: 음성 피드백 <span class='e'>🎧</span> (주 1회)"], ["숙제 녹음, 금요일 발표", "궁금한 것 (한국어 OK)", "(선택) 한 줄 일기"], "#FFFFFF") + card(
    f'<div style="font-size:25px;line-height:1.55"><b>숙제는 다른 사람이 듣지 않아요.</b> 부담 없이 입을 여는 게 먼저예요.<br>'
    f'<span style="color:{SUB}">음성 피드백은 매일이 아니라 <b style="color:{INK}">토요일에 한 번</b>, 한 주 배운 걸 모아서 보내 드려요.</span></div>', bg="#FDEFC2") + FOOT.format(n=3)

# 4 · how to send homework
steps = [("①", PINK, "소리", "오늘의 소리 단어 3개", "apple, cat, bag."), ("②", YEL, "따라 말하기", "마크쌤 문장 그대로 두 번", "Hello! I’m Mark. ×2"),
         ("③", GRN, "내 문장 ⭐", "빈칸에 내 이야기 (진짜 숙제!)", "Hello! I’m Jenny. I’m a mum!")]
st = "".join(f'<div style="display:flex;gap:18px;align-items:center;padding:13px 0;border-top:{"none" if i == 0 else "2px dashed #EEE8DC"}">{chip(n, c)}'
             f'<div style="flex:1"><div style="font-size:28px;font-weight:900">{a} <span style="font-size:21px;color:{SUB};font-weight:700">{b}</span></div>'
             f'<div style="font-family:Georgia,serif;font-size:27px;margin-top:4px">{ex}</div></div></div>' for i, (n, c, a, b, ex) in enumerate(steps))
PAGES[4] = HEAD.format(t="Ready04") + title("숙제는 이렇게 보내요", "Homework: Mon–Thu, before 9 pm", "월~목 밤 9시 전, 내 숙제방에 3분이면 끝나요.") + card(
    f'<div style="display:flex;gap:16px;align-items:center"><div style="background:#FEE500;border-radius:18px;padding:12px 20px;font-size:28px;font-weight:900">Day 1 · Jenny</div>'
    f'<div style="font-size:24px;color:{SUB}">→</div><div style="background:#FEE500;border-radius:18px;padding:12px 20px;font-size:28px;font-weight:900"><span class="e">▶️</span> 음성 메시지 1개</div></div>'
    f'<div style="font-size:22px;color:{SUB};margin-top:12px">한 줄 쓰고, 카톡 음성 메시지로 녹음해서 보내요.</div>') + card(st, pad="10px 30px") + card(
    f'<div style="display:grid;grid-template-columns:1fr 1fr;gap:20px;font-size:23px;line-height:1.5">'
    f'<div><b style="color:{ACC}">놓쳤다면?</b><br>다음 날까지라도 꼭 보내 주세요. 숙제가 곧 복습이에요!</div>'
    f'<div><b style="color:{ACC}">막히면?</b><br>모르는 단어는 한국어로 OK. “I like 떡볶이!”</div></div>', bg="#DCF1DF") + FOOT.format(n=4)

# 5 · choosing an English name
names = ["Jenny", "Amy", "Lucy", "Grace", "Hannah", "Chloe", "Ella", "Sophie", "Mia", "Lily", "Daisy", "Coco", "Sunny", "Kate", "Emma", "Olivia"]
nm = "".join(f'<span style="display:inline-block;background:#fff;border-radius:999px;padding:8px 22px;margin:0 10px 12px 0;font-family:Georgia,serif;font-size:28px;box-shadow:0 3px 10px rgba(60,50,30,.06)">{n}</span>' for n in names)
tips = [("부르기 쉽게", "한두 음절이면 마크쌤도 나도 편해요"), ("좋아하는 것에서", "Sunny, Coco, Daisy처럼 나다운 이름도 좋아요"),
        ("한글 이름 그대로도 OK", "Seohee, Hyejin… 내 이름이 제일 익숙하다면"), ("불렸을 때 기분 좋은 이름", "“Good morning, ___!” 하고 소리 내 보세요")]
tp = "".join(f'<div style="padding:12px 0;border-top:{"none" if i == 0 else "2px dashed #EEE8DC"}"><div style="font-size:28px;font-weight:900">{a}</div><div style="font-size:22px;color:{SUB};margin-top:3px">{b}</div></div>' for i, (a, b) in enumerate(tips))
PAGES[5] = HEAD.format(t="Ready05") + title("영어 이름 정하기", "Pick your English name", "영어 이름을 부르는 순간, 나는 영국인 <span class='e'>🇬🇧</span>") + card(tp, pad="10px 30px") + (
    f'<div style="position:relative"><div style="font-size:22px;font-weight:900;color:{ACC};margin-bottom:12px">고민되면 여기서 골라도 돼요</div>{nm}</div>') + card(
    f'<div style="font-size:24px;line-height:1.5">정한 이름은 <b>1/3(일)까지</b> Joy쌤·Mark쌤께 보내 주세요. 카톡 닉네임도 같은 이름으로!</div>', bg="#FDEFC2") + FOOT.format(n=5)

# 6 · week 1 preview
w1 = [("월", "Hello! I’m ___.", "/æ/ apple"), ("화", "I’m from ___. I live in ___.", "/e/ egg"), ("수", "I like ___. / I don’t like ___.", "/ɪ/ sit"),
      ("목", "I have ___.", "/ʌ/ cup"), ("금", "발표회: 30초 자기소개", "영상 또는 녹음")]
wr = "".join(f'<div style="display:flex;gap:20px;align-items:baseline;padding:13px 0;border-top:{"none" if i == 0 else "2px dashed #EEE8DC"}">'
             f'<div style="width:40px;flex:none;font-size:28px;font-weight:900;color:{ACC}">{d}</div><div style="flex:1;font-size:{26 if d == "금" else 30}px;{"font-weight:900" if d == "금" else "font-family:Georgia,serif"}">{s}</div>'
             f'<div style="flex:none;font-size:22px;color:{SUB};font-weight:700">{x}</div></div>' for i, (d, s, x) in enumerate(w1))
PAGES[6] = HEAD.format(t="Ready06") + title("첫 주엔 이걸 배워요", "Week 1: 입학, 나를 소개해요", "예습 키트로 미리 입을 풀어 두면 첫 주가 훨씬 편해요.") + card(wr, pad="10px 30px") + card(
    f'<div style="font-size:22px;font-weight:900;color:{ACC}">금요일엔 이렇게 말하게 돼요</div><div style="font-family:Georgia,serif;font-size:30px;line-height:1.45;margin-top:8px">'
    f'“Hello! I’m Jenny. I’m from Seoul. I like coffee. I have two kids. Nice to meet you!”</div>', bg="#DCF1DF") + card(
    f'<div style="font-size:25px;line-height:1.5"><span class="e">🎧</span> 첫 주 숙제와 발표는 <b>1/9(토)</b>에 Joy쌤·Mark쌤이 음성으로 피드백해 드려요.</div>', bg="#FDEFC2") + FOOT.format(n=6)

ZOOM = {1: 1.08, 2: 1.2, 3: 1.2, 4: 1.18, 5: 1.1, 6: 1.18}   # fill the card (Joy dislikes empty space at the bottom); footer stays put
for n, html in PAGES.items():
    k = html.index('<div style="position:absolute;right:-90px'); k = html.index("</div>", k) + 6; f = html.rindex('<div style="margin-top:auto;display:flex')
    html = html[:k] + f'<div style="zoom:{ZOOM[n]};display:flex;flex-direction:column;gap:26px">' + html[k:f] + "</div>" + html[f:]
    nm_ = f"Ready0{n}"; open(f"{HT}/{nm_}.html", "w").write(html)
    subprocess.run(["npx", "remotion", "still", "src/index.ts", "CurriculumPage", f"{OUT}/입학준비_0{n}.png", f'--props={{"name":"{nm_}"}}', "--log=error"],
                   cwd=f"{R}/remotion", check=True, stdin=subprocess.DEVNULL)
    print(nm_)
