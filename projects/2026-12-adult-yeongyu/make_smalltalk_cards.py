"""스몰톡 카드 5장 (Joy, 23 Dec 2026): British small talk as mini chats, to DM to Instagram commenters.
Bear & Joy brand (wordmark, cream, deep blue), no 어른이 영유 marks (Joy). 1080x1350.
Run (repo root): .venv/bin/python projects/2026-12-adult-yeongyu/make_smalltalk_cards.py   -> exports/instagram/smalltalk-cards/"""
import os, subprocess
_f = os.path.abspath(__file__) if "__file__" in globals() else ""
src = open(os.path.join(os.path.dirname(_f), "make_ready_kit.py"), encoding="utf-8").read()
exec(src[:src.index("PAGES = {}")])          # shared colours, title(), card(), chip()
OUT = f"{R}/exports/instagram/smalltalk-cards"; os.makedirs(OUT, exist_ok=True)
import base64, tempfile
def uri(name, px):
    t = os.path.join(tempfile.mkdtemp(), "a.png"); subprocess.run(["sips", "-Z", str(px), f"{R}/brand/assets/{name}", "--out", t], check=True, capture_output=True)
    return "data:image/png;base64," + base64.b64encode(open(t, "rb").read()).decode()
WORD = uri("wordmark-navy.png", 700)
# our own pixel minimi characters instead of photos (Joy): Joy as in the travel game, Mark without the officer cap, in a jumper
_m = open(f"{R}/projects/2026-12-travel-game/minimi.py", encoding="utf-8").read(); G = {"__file__": ""}; exec(_m[_m.index("PAL = {"):_m.index("def svg")], G)
_mk = G["MARK"].strip().splitlines()
_mk[:5] = ["....KKKKKKKK....", "...KRRRRRRRRK...", "..KRRRRRRRRRRK..", "..KRRRRRRRRRRK..", "..KRRRRRRRRRRK.."]
_mk[13:17] = ["..KLLLWWWWLLLK..", ".KLLLLLWWLLLLLK.", ".KSLLLLLLLLLLSK.", "..KLLLLLLLLLLK.."]
def mini(rows):
    q = "".join(f"<rect x='{x}' y='{y}' width='1.02' height='1.02' fill='{G['PAL'][c]}'/>" for y, w in enumerate(rows) for x, c in enumerate(w) if c != ".")
    return f"<svg xmlns='http://www.w3.org/2000/svg' viewBox='0 0 16 {len(rows)}' width='112' height='147' shape-rendering='crispEdges' style='display:block'>{q}</svg>"
MARK, JOY = mini(_mk), mini(G["JOY"].strip().splitlines())
INK, SUB, ACC = "#1E2D4D", "#5B6478", "#173B5C"
HEAD = HEAD.replace("#FBF7EE", "#F5F0E6").replace("#2F3B2E", INK).replace("#CFEFCB", "#AECCE6")
blocks = lambda: f'<img src="{WORD}" style="height:46px">'
FT = FOOT.replace("margin-top:auto;", "").replace("어른이 영유 1기 · 🐻 Cub Class", "@thebearandjoy").replace("#8A938A", "#7C8496")
e = lambda t: f"<span class='e'>{t}</span>"
def wrap(k, body, n): return HEAD.format(t=k) + '<div style="flex:1;display:flex;flex-direction:column;justify-content:space-between;gap:20px;position:relative">' + body + "</div>" + FT.format(lab=f"스몰톡 {n} / 5")
def bub(who, en, pr, ko):
    m = who == "M"
    face = f'<div style="flex:none;width:112px;text-align:center">{MARK if m else JOY}<div style="font-family:Jua;font-size:22px;color:{SUB}">{"Mark" if m else "Joy"}</div></div>'
    b = (f'<div style="background:{"#fff" if m else "#D5E5F3"};border-radius:30px;padding:24px 32px;max-width:760px">'
         f'<div style="font-size:42px;font-weight:900;line-height:1.22;text-wrap:balance">{en}</div>'
         f'<div style="font-size:25px;font-weight:700;color:#3B78C9;margin-top:8px;text-wrap:balance">{pr}</div>'
         f'<div style="font-size:28px;color:{SUB};margin-top:4px;text-wrap:balance">{ko}</div></div>')
    return f'<div style="display:flex;gap:18px;align-items:center;justify-content:{"flex-start" if m else "flex-end"}">{face + b if m else b + face}</div>'
def talk(k, n, ko, en, oops, lines, tip):
    o = f'<div style="font-size:28px;font-weight:700;color:#B4535B;background:#FBE4E4;border-radius:20px;padding:14px 26px;align-self:flex-start">{e("😶")} {oops}</div>'
    t = card(f'<div style="font-size:28px;line-height:1.5;text-wrap:balance">{tip}</div>', bg="#F6F0BA", pad="22px 30px")
    return wrap(k, title(ko, en) + o + "".join(bub(*x) for x in lines) + t, n)
steps = [("받고", "Answer", "I know!", "그러니까요!", PINK), ("보태고", "Add", "It's gorgeous today.", "오늘 날씨 정말 좋네요.", YEL), ("넘기기", "Ask back", "Any plans?", "계획 있으세요?", BLU)]
st = "".join(card(f'<div style="display:flex;align-items:center;gap:34px"><div style="flex:none;width:210px;height:132px;border-radius:26px;background:{c};color:#fff;display:flex;flex-direction:column;align-items:center;justify-content:center">'
     f'<div style="font-family:Jua;font-size:52px;line-height:1.1">{a}</div><div style="font-size:23px;font-weight:700">{b}</div></div>'
     f'<div><div style="font-size:44px;font-weight:900">{x}</div><div style="font-size:29px;color:{SUB};margin-top:4px">{y}</div></div></div>', pad="28px 32px") for a, b, x, y, c in steps)
P = {1: ("Small01", "스몰톡_01", wrap("Small01", title("“Yes.” 하고<br>대화가 끝났다면?", "Small talk in three beats", "스몰톡은 딱 세 박자면 돼요.") + st +
        card(f'<div style="font-size:30px;line-height:1.5">영국 사람들이 진짜 쓰는 말로<br>하나씩 같이 해 볼게요 {e("🇬🇧")}</div>', bg="#F6F0BA"), 1)),
     2: ("Small02", "스몰톡_02_날씨", talk("Small02", 2, "날씨로 말 걸기", "Talking about the weather", "“Yes.” … 그리고 정적",
        [("M", "Gorgeous day, isn’t it?", "고저스 데이, 이즌 잇?", "날씨 정말 좋네요, 그렇죠?"), ("J", "I know! Makes a change!", "아이 노우! 메익스 어 체인지!", "그러니까요! 웬일이래요!"), ("M", "It really does!", "잇 리얼리 더즈!", "진짜 그러네요!")],
        f'{e("🥶")} 추운 날엔 <b>Bit chilly, isn’t it?</b><br>좀 쌀쌀하네요, 그렇죠?')),
     3: ("Small03", "스몰톡_03_옷칭찬", talk("Small03", 3, "옷 칭찬 주고받기", "Giving and taking a compliment", "“No, no, no…” 손사래는 그만!",
        [("M", "That’s so your colour!", "댓츠 쏘 유어 컬러!", "그 색 완전 네 컬러다!"), ("J", "Oh, thank you!<br>I’ve had it for ages.", "오, 땡큐! 아이브 해드 잇 포 에이지즈", "고마워! 진짜 오래된 거야."), ("M", "Really? It looks brand new!", "리얼리? 잇 룩스 브랜드 뉴!", "정말? 완전 새 옷 같은데!")],
        f'{e("👗")} 더 정중하게는 <b>That colour really suits you.</b><br>그 색 정말 잘 어울리세요.')),
     4: ("Small04", "스몰톡_04_주말", talk("Small04", 4, "주말 계획 묻기", "Asking about the weekend", "“No.” … 계획 없으면 끝?",
        [("M", "Up to anything nice<br>this weekend?", "업 투 애니띵 나이스 디스 위켄드?", "주말에 뭐 재밌는 거 해?"), ("J", "Not much, just a quiet one.<br>How about you?", "낫 머치, 저스트 어 콰이엇 원. 하우 어바웃 유?", "그냥 조용히 쉬려고. 너는?"), ("M", "Same here! Have a good one!", "세임 히어! 해브 어 굿 원!", "나도! 잘 보내!")],
        f'{e("💡")} 별일 없어도 괜찮아요.<br><b>How about you?</b> 하나면 대화가 이어져요.'))}
ans = "".join(f'<div style="padding:24px 0;border-top:{"none" if i == 0 else "2px dashed #EEE8DC"}"><div style="font-size:40px;font-weight:900">{a}</div><div style="font-size:24px;font-weight:700;color:#3B78C9;margin-top:4px">{p}</div><div style="font-size:27px;color:{SUB};margin-top:2px">{b}</div></div>'
              for i, (a, p, b) in enumerate([("Just a quiet one.", "저스트 어 콰이엇 원", "그냥 조용히 쉬려고요."), ("I’m seeing friends.", "아임 씨잉 프렌즈", "친구들 만나요."), ("I’m going to ______.", "아임 고잉 투 ____", "저는 ____ 할 거예요.")]))
P[5] = ("Small05", "스몰톡_05_내차례", wrap("Small05", title("이제 내 차례!", "Your turn") + bub("M", "Up to anything nice<br>this weekend?", "업 투 애니띵 나이스 디스 위켄드?", "주말에 뭐 재밌는 거 해요?") +
        card(f'<div style="font-family:Jua;font-size:32px;color:{ACC}">하나 골라 답해 보세요</div>' + ans, pad="28px 36px 14px") +
        card(f'<div style="font-size:31px;line-height:1.5">끝에 <b>How about you?</b>까지 붙이면 완벽! {e("👏")}<br>답장으로 한 문장 보내 주세요 {e("💛")}</div>', bg="#F6F0BA"), 5))
for n, (k, png, html) in P.items():
    open(f"{HT}/{k}.html", "w").write(html)
    subprocess.run(["npx", "remotion", "still", "src/index.ts", "CurriculumPage", f"{OUT}/{png}.png", f'--props={{"name":"{k}"}}', "--log=error"], cwd=f"{R}/remotion", check=True, stdin=subprocess.DEVNULL)
    print(png)
