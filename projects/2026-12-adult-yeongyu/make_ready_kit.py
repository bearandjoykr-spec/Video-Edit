"""성인 영유 1기 · 입학 준비 키트 (Joy, 7 Dec 2026): everything about the 2 bonus prep weeks before day 1 (1/4), short (Joy: 글밥 많으면 안 읽어요).
  입학준비_01 환영 + 링크·문의 · 02 준비물 4가지 · 03 카톡방 두 개 · 04 영어 이름 · 05 이제 Cub Class예요 (보너스 키트 22장, 숙제 없음, 안심)
  (+ 첫등원_마음가짐.png from make_mindset_card.py for 1/3). Class homework and week-1 cards were dropped from the kit (Joy: 입학 전 2주 자료로).
1080×1350 cards in the join-kit look (cream, Jua + Pretendard, 어른이영유 blocks), Cub Class 🐻.
Follows Joy's rules: homework Mon–Thu in each student's 숙제방 (student + Joy + Mark), written check + stamp on weekdays, voice
feedback Saturday only (Mark, on the Friday show; Joy, 14 Dec), Friday show by video or recording, missed homework by the next day, diary optional, Mark Mon–Fri.
Writes remotion/public/adult/html/<key>.html and the PNGs in projects/2026-12-adult-yeongyu/ready-kit/.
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
FOOT = '<div style="margin-top:auto;display:flex;justify-content:space-between;font-size:20px;font-weight:700;color:#8A938A;position:relative"><span>어른이 영유 1기 · 🐻 Cub Class</span><span>{lab}</span></div></div></body></html>'
blocks = lambda s=52: "".join(f'<div style="width:{s}px;height:{s}px;border-radius:14px;background:{c};display:flex;align-items:center;justify-content:center;font-family:Jua;font-size:{int(s*.64)}px;color:#fff;transform:rotate({r}deg)">{t}</div>'
                              for t, c, r in zip("어른이영유", [PINK, YEL, GRN, BLU, PUR], [-5, 4, -3, 5, -4]))
def title(ko, en, sub=None):
    return (f'<div style="position:relative"><div style="display:flex;gap:7px;margin-bottom:22px">{blocks()}</div>'
            f'<div style="font-family:Jua;font-size:64px;line-height:1.15">{ko}</div><div style="font-size:22px;font-weight:700;color:{ACC};margin-top:6px">{en}</div>'
            + (f'<div style="font-size:26px;color:{SUB};margin-top:14px;line-height:1.5">{sub}</div>' if sub else "") + "</div>")
card = lambda inner, bg="#fff", pad="26px 30px": f'<div style="background:{bg};border-radius:28px;padding:{pad};position:relative">{inner}</div>'
chip = lambda t, c: f'<span style="display:inline-block;background:{c};color:#fff;border-radius:12px;padding:4px 14px;font-family:Jua;font-size:24px">{t}</span>'
PAGES = {}
LAB = {1: "입학 준비 1 / 5", 2: "입학 준비 2 / 5", 3: "입학 준비 3 / 5", 5: "입학 준비 4 / 5", 4: "입학 준비 5 / 5"}

# 1 · welcome (calendar tried and dropped, Joy 7 Dec)
PAGES[1] = HEAD.format(t="Ready01") + title("Cub Class에 오신 걸<br>환영해요! <span class='e'>🐻</span>", "Welcome to Cub Class, 1st intake") + card(
    f'<div style="font-size:26px;line-height:1.65">입학을 진심으로 축하해요 <span class="e">🎉</span><br>1월 4일 첫 등원까지 필요한 것만 담았어요.<br>'
    f'우리 같이 <b style="color:{ACC}">Keep going!</b></div>'
    f'<div style="font-family:Jua;font-size:26px;color:{ACC};margin-top:14px;text-align:right">— Joy T <span class="e">🇰🇷</span> &amp; Mark T <span class="e">🇬🇧</span></div>') + card(
    f'<div style="font-size:24px;line-height:1.6"><span class="e">💬</span> 궁금한 건 언제든 여기에 편하게 물어보세요.</div>', bg="#FDEFC2") + FOOT.format(lab=LAB[1])

# 2 · checklist
ck = [("영어 이름 정하기", "1/3(일)까지 · 고르는 법은 4장에", True), ("카톡 닉네임은 영어 이름으로", "이름을 정하면 바로 바꿔 주세요", True),
      ("1/4부터 하루 30분, 시간 정해 두기", "출근길 · 점심 · 자기 전, 언제든 좋아요", True),
      ("틀려도 괜찮다는 마음", "이게 제일 중요해요 <span class='e'>😊</span>", True)]   # Joy: short — no 알림/이어폰/공책
items = "".join(f'<div style="display:flex;gap:24px;align-items:flex-start;padding:40px 0;border-top:{"none" if i == 0 else "2px dashed #EEE8DC"}">'
                f'<div style="width:48px;height:48px;flex:none;border-radius:12px;border:5px solid {ACC if must else "#C9C2B3"};margin-top:2px"></div>'
                f'<div><div style="font-size:36px;font-weight:900">{a}</div><div style="font-size:25px;color:{SUB};margin-top:6px">{b}</div></div></div>' for i, (a, b, must) in enumerate(ck))
PAGES[2] = HEAD.format(t="Ready02") + title("입학 전 준비물", "Before day 1: your checklist", "첫 등원 전에, 딱 네 가지만.") + card(items, pad="12px 34px") + FOOT.format(lab=LAB[2])

# 3 · the two KakaoTalk rooms (short: Joy 7 Dec)
def room(icon, name, who, lines):
    return card(f'<div style="display:flex;align-items:center;gap:16px"><span class="e" style="font-size:60px">{icon}</span><div><div style="font-family:Jua;font-size:42px">{name}</div>'
                f'<div style="font-size:23px;color:{SUB};font-weight:700">{who}</div></div></div>'
                + "".join(f'<div style="font-size:28px;line-height:1.5;margin-top:12px">{x}</div>' for x in lines), pad="30px 34px")
PAGES[3] = HEAD.format(t="Ready03") + title("카톡방은 딱 두 개", "Two KakaoTalk rooms") + room(
    "📢", "공지방 · Cub Class", "같은 반 다 같이 · 개강하면 수업도 여기서",
    ["12/21부터 <b>예습 카드</b>가 올라와요", "1/4부터 <b>아침 7시 등원 음성</b>과 수업 영상", "보고 나면 <b>이모티콘 꾹!</b> ‘오늘도 했어요’ <span class='e'>👍</span>"]) + room(
    "🏠", "숙제방 · 나만의 방", "나 + Joy쌤 + Mark쌤, 딱 셋",
    ["<b>숙제 보내는 곳</b> (다른 사람은 안 들어요)", "평일엔 조이쌤 체크 <span class='e'>✅</span> + 도장", "금요일 발표는 <b>마크쌤 음성 피드백</b> <span class='e'>🎧</span>"]) + FOOT.format(lab=LAB[3])

# 4 · you're in (Joy, 7 Dec): the 22-card prep kit stays (people already know "22장"), but the message is "you're safe,
#     you've already joined" — no schedule, no sentence lists, no extra info yet
safe = [("<span class='e'>🎁</span>", "보너스 예습 키트 22장", "12/21부터, 보고 싶을 때 한 장씩"),
        ("<span class='e'>🙆</span>", "숙제도 피드백도 없어요", "안 봐도 괜찮아요. 자리는 이미 맡아 뒀어요"),
        ("<span class='e'>📮</span>", "필요한 건 그때그때", "첫 등원 안내는 1/3에 다시 보내 드려요")]
sf = "".join(f'<div style="display:flex;gap:22px;align-items:center;padding:26px 0;border-top:{"none" if i == 0 else "2px dashed #EEE8DC"}">'
             f'<div style="font-size:50px;width:64px;text-align:center;flex:none">{e}</div><div><div style="font-size:33px;font-weight:900">{a}</div>'
             f'<div style="font-size:24px;color:{SUB};margin-top:5px">{b}</div></div></div>' for i, (e, a, b) in enumerate(safe))
PAGES[4] = HEAD.format(t="Prep2w01") + title("이제 Cub Class예요 <span class='e'>🐻</span>", "You’re in!", "1월 4일까지는 마음 편히 기다리면 돼요.") + card(sf, pad="8px 32px") + card(
    f'<div style="font-family:Jua;font-size:40px;line-height:1.35;color:#fff">You’re already one of us.<br><span style="color:#FFE7A3">1월 4일에 만나요!</span></div>', bg="#2F3B2E", pad="30px 36px") + FOOT.format(lab=LAB[4])

# 5 · choosing an English name
names = ["Jenny", "Amy", "Lucy", "Grace", "Hannah", "Chloe", "Ella", "Sophie", "Mia", "Lily", "Daisy", "Coco", "Sunny", "Kate", "Emma"]
nm = "".join(f'<span style="display:inline-block;background:#fff;border-radius:999px;padding:8px 22px;margin:0 10px 12px 0;font-family:Georgia,serif;font-size:28px;box-shadow:0 3px 10px rgba(60,50,30,.06)">{n}</span>' for n in names)
tips = [("부르기 쉽게", "한두 음절이면 마크쌤도 나도 편해요"), ("좋아하는 것에서", "Sunny, Coco, Daisy처럼 나다운 이름도 좋아요"),
        ("한글 이름 그대로도 OK", "Minji, Jiwoo… 내 이름이 제일 익숙하다면"), ("불렸을 때 기분 좋은 이름", "“Good morning, ___!” 하고 소리 내 보세요")]
tp = "".join(f'<div style="padding:12px 0;border-top:{"none" if i == 0 else "2px dashed #EEE8DC"}"><div style="font-size:28px;font-weight:900">{a}</div><div style="font-size:22px;color:{SUB};margin-top:3px">{b}</div></div>' for i, (a, b) in enumerate(tips))
PAGES[5] = HEAD.format(t="Ready05") + title("영어 이름 정하기", "Pick your English name", "영어 이름이 생기면, 영어가 조금 더 내 것 같아져요.") + (   # Joy: tips list was 투머치
    f'<div style="position:relative"><div style="font-size:24px;font-weight:900;color:{ACC};margin-bottom:14px">이런 이름은 어때요?</div>{nm}</div>') + card(
    f'<div style="font-size:30px;font-weight:900;line-height:1.4">내 한글 이름 그대로도 좋아요</div>'
    f'<div style="font-size:26px;color:{SUB};margin-top:8px">민지 → <span style="font-family:Georgia,serif;color:{INK}">Minji</span> · 지우 → <span style="font-family:Georgia,serif;color:{INK}">Jiwoo</span></div>') + card(
    f'<div style="font-size:30px;font-weight:900;line-height:1.4">그래도 고민되면? <span style="color:{ACC}">Mark쌤이 지어 드려요</span> <span class="e">🇬🇧</span></div>'
    f'<div style="font-size:24px;color:{SUB};margin-top:8px">좋아하는 것 세 가지만 알려 주세요.</div>', bg="#DCF1DF") + card(
    f'<div style="font-size:24px;line-height:1.5">정한 이름은 <b>1/3(일)까지</b> 이 대화방으로 알려 주세요. 카톡 닉네임도 같은 이름으로!</div>', bg="#FDEFC2") + FOOT.format(lab=LAB[5])

# 6 · (prep sentence list dropped, Joy 7 Dec: 벌써부터 너무 많은 정보는 X)

ZOOM = {1: 1.55, 2: 1.2, 3: 1.45, 4: 1.25, 5: 1.25, 6: 1.36}
FILE = {1: ("Ready01", "입학준비_01"), 2: ("Ready02", "입학준비_02"), 3: ("Ready03", "입학준비_03"), 5: ("Ready04", "입학준비_04"),
        4: ("Prep2w01", "입학준비_05_이제CubClass")}   # fill the card (Joy dislikes empty space at the bottom); footer stays put
import sys
ONLY = {int(x) for x in sys.argv[1:]}   # e.g. "2" renders page 2 only
for n, html in PAGES.items():
    if ONLY and n not in ONLY: continue
    k = html.index('<div style="position:absolute;right:-90px'); k = html.index("</div>", k) + 6; f = html.rindex('<div style="margin-top:auto;display:flex')
    html = html[:k] + f'<div style="zoom:{ZOOM[n]};display:flex;flex-direction:column;gap:26px">' + html[k:f] + "</div>" + html[f:]
    nm_, png = FILE[n]; html = html.replace(f"<title>Ready0{n}</title>", f"<title>{nm_}</title>"); open(f"{HT}/{nm_}.html", "w").write(html)
    subprocess.run(["npx", "remotion", "still", "src/index.ts", "CurriculumPage", f"{OUT}/{png}.png", f'--props={{"name":"{nm_}"}}', "--log=error"],
                   cwd=f"{R}/remotion", check=True, stdin=subprocess.DEVNULL)
    print(nm_)
