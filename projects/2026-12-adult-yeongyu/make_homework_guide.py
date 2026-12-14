"""성인 영유 1기 · 숙제 내는 법 안내 카드 3장 (Joy, 14 Dec 2026), in the 입학 준비 키트 look (make_ready_kit.py helpers reused).
Rules from ops/1기_운영규칙_공지문.md: homework Mon–Thu, voice or video, by 9 pm (next day OK) in each student's own 숙제방, Joy checks + stamps;
lessons go up in the open chat, where students tap an emoji to show they did it; Friday show (recording or video) by midnight,
Mark gives voice feedback on Saturday (pronunciation); certificate only if every homework is done.
Writes exports/kakao/숙제안내/숙제안내_0N.png. Run (repo root): .venv/bin/python projects/2026-12-adult-yeongyu/make_homework_guide.py [N]"""
import os, subprocess, sys
H = os.path.dirname(os.path.abspath(__file__))
src = open(f"{H}/make_ready_kit.py", encoding="utf8").read(); ns = {"__file__": f"{H}/make_ready_kit.py"}
exec(src[:src.index("PAGES = {}")], ns)
HEAD, FOOT, title, card, chip = ns["HEAD"], ns["FOOT"], ns["title"], ns["card"], ns["chip"]
SUB, ACC, R, HT = ns["SUB"], ns["ACC"], ns["R"], ns["HT"]
PINK, YEL, GRN, BLU, PUR = ns["PINK"], ns["YEL"], ns["GRN"], ns["BLU"], ns["PUR"]
OUT = f"{R}/exports/kakao/숙제안내"; os.makedirs(OUT, exist_ok=True)
LAB = lambda n: f"숙제 안내 {n} / 3"
dash = lambda i: "none" if i == 0 else "2px dashed #EEE8DC"
P = {}

# 1 · four steps, every weekday
st = [("1", GRN, "수업영상 보기", "응원방에 올라온 오늘 영상 (8~10분)"),
      ("2", YEL, "이모티콘 꾹 <span class='e'>👍</span>", "‘오늘도 했어요!’ 같은 반에 보여 주기"),
      ("3", PINK, "오늘 문장 녹음하기", "음성 <span class='e'>🎙️</span> 또는 영상 <span class='e'>📹</span>, 편한 걸로"),
      ("4", BLU, "내 숙제방에 올리기", "<b>밤 9시까지</b> · 조이쌤이 확인하고 도장 <span class='e'>💮</span>")]
s1 = "".join(f'<div style="display:flex;gap:24px;align-items:center;padding:28px 0;border-top:{dash(i)}">'
             f'<div style="width:62px;height:62px;flex:none;border-radius:18px;background:{c};color:#fff;font-family:Jua;font-size:38px;display:flex;align-items:center;justify-content:center">{n}</div>'
             f'<div><div style="font-size:34px;font-weight:900">{a}</div><div style="font-size:24px;color:{SUB};margin-top:5px">{b}</div></div></div>' for i, (n, c, a, b) in enumerate(st))
P[1] = HEAD.format(t="Homework01") + title("숙제는 이렇게 내요", "How to hand in your homework", "월~목, 매일 네 단계면 끝!") + card(s1, pad="6px 34px") + card(
    f'<div style="font-size:26px;line-height:1.55"><span class="e">⏰</span> 바쁜 날은 <b>다음 날까지</b> 괜찮아요.<br>그래도 영어는 <b style="color:{ACC}">매일 조금씩</b> 들어야 늘어요!</div>', bg="#FDEFC2") + FOOT.format(lab=LAB(1))

# 2 · how to record in KakaoTalk + tips
how = [("<span class='e'>🎙️</span>", "음성으로", "내 숙제방 채팅창 <b>＋</b> → <b>음성메시지</b>"),
       ("<span class='e'>📹</span>", "영상으로", "내 숙제방 채팅창 <b>＋</b> → <b>카메라</b>로 찍어서 보내기")]
s2 = "".join(f'<div style="display:flex;gap:22px;align-items:center;padding:24px 0;border-top:{dash(i)}"><div style="font-size:52px;width:66px;text-align:center;flex:none">{e}</div>'
             f'<div><div style="font-size:32px;font-weight:900">{a}</div><div style="font-size:25px;color:{SUB};margin-top:5px">{b}</div></div></div>' for i, (e, a, b) in enumerate(how))
tips = [("조용한 곳에서", "목소리가 또렷하게 들려요"), ("천천히, 또박또박", "빨리보다 정확하게가 먼저예요"),
        ("틀려도 그대로 보내기", "다시 찍지 않아도 돼요. 틀린 게 제일 좋은 숙제예요 <span class='e'>😊</span>")]
s3 = "".join(f'<div style="padding:14px 0;border-top:{dash(i)}"><div style="font-size:29px;font-weight:900"><span style="color:{ACC}">✔</span> {a}</div>'
             f'<div style="font-size:23px;color:{SUB};margin-top:3px;padding-left:34px">{b}</div></div>' for i, (a, b) in enumerate(tips))
P[2] = HEAD.format(t="Homework02") + title("녹음은 이렇게", "Recording in KakaoTalk", "얼굴이 부담되면 음성만으로도 충분해요.") + card(s2, pad="6px 34px") + card(
    f'<div style="font-family:Jua;font-size:32px;color:{ACC};margin-bottom:4px">녹음 꿀팁</div>{s3}', bg="#DCF1DF", pad="26px 34px") + FOOT.format(lab=LAB(2))

# 3 · the week
wk = [("월~목", GRN, "매일 숙제", "녹음해서 <b>밤 9시까지</b> 내 숙제방에"),
      ("금", PINK, "발표회 <span class='e'>🎤</span>", "녹음 or 영상으로 <b>자정 전까지</b>"),
      ("토", BLU, "마크쌤 음성 피드백 <span class='e'>🇬🇧</span>", "발표회를 듣고 <b>발음까지</b> 봐 드려요"),
      ("일", "#B9B2A3", "쉬어요 <span class='e'>☕</span>", "한 주 동안 수고했어요!")]
s4 = "".join(f'<div style="display:flex;gap:24px;align-items:center;padding:24px 0;border-top:{dash(i)}">'
             f'<div style="width:118px;flex:none;text-align:center">{chip(d, c).replace("font-size:24px", "font-size:30px")}</div>'
             f'<div><div style="font-size:32px;font-weight:900">{a}</div><div style="font-size:24px;color:{SUB};margin-top:5px">{b}</div></div></div>' for i, (d, c, a, b) in enumerate(wk))
P[3] = HEAD.format(t="Homework03") + title("한 주는 이렇게 흘러가요", "Your week at a glance") + card(s4, pad="6px 30px") + card(
    f'<div style="font-family:Jua;font-size:38px;line-height:1.35;color:#fff"><span class="e">🎓</span> 숙제를 모두 내면<br><span style="color:#FFE7A3">4주 뒤 수료증을 드려요!</span></div>', bg="#2F3B2E", pad="30px 36px") + FOOT.format(lab=LAB(3))

ZOOM = {1: 1.22, 2: 1.3, 3: 1.32}
ONLY = {int(x) for x in sys.argv[1:]}
for n, html in P.items():
    if ONLY and n not in ONLY: continue
    k = html.index('<div style="position:absolute;right:-90px'); k = html.index("</div>", k) + 6; f = html.rindex('<div style="margin-top:auto;display:flex')
    html = html[:k] + f'<div style="zoom:{ZOOM[n]};display:flex;flex-direction:column;gap:26px">' + html[k:f] + "</div>" + html[f:]
    name = f"Homework0{n}"; open(f"{HT}/{name}.html", "w", encoding="utf8").write(html)
    subprocess.run(["npx", "remotion", "still", "src/index.ts", "CurriculumPage", f"{OUT}/숙제안내_0{n}.png", f'--props={{"name":"{name}"}}', "--log=error"],
                   cwd=f"{R}/remotion", check=True, stdin=subprocess.DEVNULL)
    print(name)
