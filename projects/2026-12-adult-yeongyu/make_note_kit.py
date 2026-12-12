"""틈틈이 영어 노트 (Joy, 12 Dec 2026; Korean pronunciation 🗣 under every English line, British, Mark's way): a save-and-review card set for learners, in a different look from the 입학 키트 and 예습 키트.
Joy's references were Korean IG study carousels (modal ladder, sight-word tables, feelings word lists, telling the time, "I can't stop
-ing" pattern pages); the content and design here are our own. Clean Pretendard for reading, Do Hyeon titles, Patrick Hand English
accents and Gaegu handwritten notes so it doesn't look dull. 10 cards, 1080x1350.
Writes exports/kakao/틈틈이노트/틈틈이노트_NN.png. Run (repo root): .venv/bin/python projects/2026-12-adult-yeongyu/make_note_kit.py"""
import os, re, subprocess
PR = {'I practise.': '아이 프랙티스', 'I can practise.': '아이 캔 프랙티스', 'I might practise.': '아이 마잇 프랙티스', 'I should practise.': '아이 슈드 프랙티스', 'I have to practise.': '아이 해브 투 프랙티스', 'I had to practise.': '아이 해드 투 프랙티스', 'I must practise.': '아이 머스트 프랙티스', 'I will practise.': '아이 윌 프랙티스', 'What': '왓', 'Who': '후', 'When': '웬', 'Where': '웨어', 'Why': '와이', 'How': '하우', 'Which': '위치', 'Whose': '후즈', 'What do you do?': '왓 두 유 두?', 'Who’s that?': '후즈 댓?', 'When do you finish?': '웬 두 유 피니시?', 'Where are you now?': '웨어 아 유 나우?', 'Why are you smiling?': '와이 아 유 스마일링?', 'How was your day?': '하우 워즈 유어 데이?', 'Which one is yours?': '위치 원 이즈 요즈?', 'Whose coffee is this?': '후즈 커피 이즈 디스?', 'happy': '해피', 'excited': '익사이티드', 'proud': '프라우드', 'relieved': '릴리-브드', 'grateful': '그레잇풀', 'thrilled': '쓰릴드', 'content': '컨텐트', 'tired': '타이어드', 'exhausted': '이그조-스티드', 'drained': '드레인드', 'stressed': '스트레스트', 'bored': '보-드', 'lonely': '로운리', 'down': '다운', 'annoyed': '어노이드', 'upset': '업셋', 'frustrated': '프러스트레이티드', 'angry': '앵그리', 'nervous': '너-버스', 'worried': '워리드', 'confused': '컨퓨-즈드', 'calm': '카-암', 'relaxed': '릴랙스트', 'fine': '파인', 'ready': '레디', 'confident': '컨피던트', 'hopeful': '호웁풀', 'cosy': '코우지', 'seven o’clock': '세븐 어클락', 'quarter past seven': '쿼-터 파-스트 세븐', 'half past seven': '하-프 파-스트 세븐', 'quarter to eight': '쿼-터 투 에잇', 'ten past seven': '텐 파-스트 세븐', 'ten to eight': '텐 투 에잇', 'I can’t stop eating these crisps.': '아이 칸-트 스탑 이-팅 디-즈 크리습스', 'I can’t stop laughing.': '아이 칸-트 스탑 라-핑', 'I can’t stop thinking about it.': '아이 칸-트 스탑 띵킹 어바웃 잇', 'I can’t stop checking my phone.': '아이 칸-트 스탑 체킹 마이 포운', 'I can’t stop listening to this song.': '아이 칸-트 스탑 리스닝 투 디스 송', 'I was going to call you, but I fell asleep.': '아이 워즈 고잉 투 콜- 유, 벗 아이 펠 어슬리-프', 'I was going to go to the gym, but it rained.': '아이 워즈 고잉 투 고우 투 더 짐, 벗 잇 레인드', 'I was going to say the same thing!': '아이 워즈 고잉 투 세이 더 세임 띵!', 'I forgot what I was going to say.': '아이 퍼갓 왓 아이 워즈 고잉 투 세이', 'What were you going to say?': '왓 워 유 고잉 투 세이?', 'How long does it take to get there?': '하우 롱 더즈 잇 테익 투 겟 데어?', 'How long does it take to walk to the station?': '하우 롱 더즈 잇 테익 투 워-크 투 더 스테이션?', 'How long does it take to cook this?': '하우 롱 더즈 잇 테익 투 쿡 디스?', 'How long does it take to get ready?': '하우 롱 더즈 잇 테익 투 겟 레디?', 'It takes about ten minutes.': '잇 테익스 어바웃 텐 미닛츠', 'Did you sleep well?': '디쥬 슬리-프 웰?', 'Did you have lunch?': '디쥬 해브 런치?', 'Did you get home safely?': '디쥬 겟 호움 세이플리?', 'Are you still working there?': '아 유 스틸 워-킹 데어?', 'Are you still learning English?': '아 유 스틸 러-닝 잉글리시?'}
def pr(t):
    k = re.sub(r'<[^>]+>', '', t).strip()
    return PR[k]
R = os.path.abspath(os.path.join(os.path.dirname(__file__), "../.."))
OUT = f"{R}/exports/kakao/틈틈이노트"; HT = f"{R}/remotion/public/adult/html"; os.makedirs(OUT, exist_ok=True)
F = "../../fonts"
FONTS = (f"@font-face{{font-family:P;font-weight:600;src:url('{F}/Pretendard-SemiBold.woff2')}}"
         f"@font-face{{font-family:P;font-weight:700;src:url('{F}/Pretendard-Bold.woff2')}}"
         f"@font-face{{font-family:P;font-weight:800;src:url('{F}/Pretendard-ExtraBold.woff2')}}"
         f"@font-face{{font-family:P;font-weight:900;src:url('{F}/Pretendard-Black.woff2')}}"
         f"@font-face{{font-family:DH;src:url('{F}/DoHyeon-Regular.ttf')}}"
         f"@font-face{{font-family:PH;src:url('{F}/PatrickHand.ttf')}}"
         f"@font-face{{font-family:GG;src:url('{F}/Gaegu-Bold.ttf')}}")
CSS = """
*{box-sizing:border-box;margin:0}
body{width:1080px;height:1350px;font-family:P,sans-serif;color:#26304A;word-break:keep-all;overflow:hidden}
.pg{position:relative;width:1080px;height:1350px;padding:84px 84px 0;background:var(--bg)}
.paper{position:absolute;inset:150px 56px 150px;background:#fff;border-radius:44px;box-shadow:0 10px 40px rgba(40,40,60,.08);
  background-image:repeating-linear-gradient(#fff 0 63px,#EEF0F5 63px 65px);background-position:0 30px}
.paper:before{content:"";position:absolute;left:96px;top:0;bottom:0;width:3px;background:var(--line);opacity:.35}
.top{position:relative;display:flex;justify-content:space-between;align-items:center;height:66px}
.tag{font-family:DH;font-size:32px;color:#fff;background:#26304A;padding:8px 26px 6px;border-radius:999px}
.no{font-family:PH;font-size:40px;color:#26304A}
.in{position:absolute;inset:150px 56px 150px;padding:56px 70px 0 140px}
.kick{font-family:GG;font-size:38px;color:var(--ac)}
h1{font-family:DH;font-weight:400;font-size:78px;line-height:1.08;margin:6px 0 10px;letter-spacing:-1px}
h1 em{font-style:normal;color:var(--ac)}
.sub{font-size:27px;color:#6B7385;font-weight:600;margin-bottom:22px}
.row{padding:8px 0;border-bottom:2px dashed #E6E8EF}
.row:last-child{border-bottom:none}
.en{font-size:32px;font-weight:800;line-height:1.25}
.en b{font-weight:900;color:var(--ac);background:linear-gradient(transparent 58%,var(--hl) 58%);padding:0 4px}
.ko{font-size:23px;color:#6B7385;font-weight:600;margin-top:3px}
.pr{font-size:23px;font-weight:700;color:var(--ac);opacity:.8;margin-top:3px}
.pr:before{content:'🗣 ';font-size:19px}
.tip{position:absolute;left:120px;right:90px;bottom:118px;font-family:GG;font-size:33px;color:#26304A;background:var(--hl);
  border-radius:24px;padding:16px 26px;transform:rotate(-1deg)}
.foot{position:absolute;left:84px;right:84px;bottom:36px;display:flex;justify-content:space-between;font-size:24px;font-weight:700;color:#6B7385}
.foot span:last-child{font-family:PH;font-size:30px}
.lad{display:grid;grid-template-columns:1fr auto;align-items:center;padding:9px 0;border-bottom:2px dashed #E6E8EF}
.lad .k{font-size:26px;font-weight:700;color:#4B5368}.lad .k small{display:block;font-size:21px;color:var(--ac);opacity:.85}
.lad .e{font-family:PH;font-size:46px;text-align:right}
.lad .e b{font-weight:400;padding:0 12px;border-radius:12px;margin:0 6px}
.two{display:grid;grid-template-columns:1fr 1fr;gap:28px}
.box{border-radius:30px;padding:18px 24px}
.box h3{font-family:DH;font-weight:400;font-size:38px;margin-bottom:4px}
.w{display:flex;justify-content:space-between;align-items:center;padding:6px 0;border-bottom:2px dotted rgba(0,0,0,.1)}
.w:last-child{border-bottom:none}
.w .e{font-family:PH;font-size:34px;line-height:1.05}.w .e small{display:block;font-family:P;font-size:19px;font-weight:700;color:#8A90A0;margin-top:4px}
.w .k{text-align:right;font-size:23px;font-weight:700;color:#4B5368}
.qt{display:grid;grid-template-columns:150px 1fr;gap:20px;align-items:center;padding:2px 0;border-bottom:2px dashed #E6E8EF}
.qt .q{font-family:PH;font-size:42px;color:var(--ac);line-height:1}
.qt .q small{display:block;font-family:P;font-weight:700;font-size:20px;color:#6B7385;margin-top:4px}
.qt .x{font-size:25px;line-height:1.25;font-weight:800}.qt .x u{display:block;text-decoration:none;font-size:20px;color:var(--ac);font-weight:700}.qt .x i{display:block;font-style:normal;font-size:21px;color:#6B7385;font-weight:600;margin-top:2px}
.clock{display:grid;grid-template-columns:200px 1fr;gap:20px;align-items:center;padding:6px 0;border-bottom:2px dashed #E6E8EF}
.clock .t{font-family:PH;font-size:54px;color:var(--ac)}
.clock .s{font-size:32px;font-weight:800}.clock .s i{display:block;font-style:normal;font-size:23px;color:#6B7385;font-weight:600}.clock .s u{display:block;text-decoration:none;font-size:23px;color:var(--ac);font-weight:700}
.cover h1{font-size:104px;margin-top:16px}
.cover .big{font-family:PH;font-size:50px;color:#26304A;margin:16px 0 24px}
.list{font-size:29px;font-weight:700;line-height:1.7}
.list span{font-family:PH;font-size:36px;color:var(--ac);display:inline-block;width:62px}
"""
TH = [("#FDF1E4", "#E2703A", "#FFD7B8"), ("#EAF3FB", "#2F6FD0", "#CFE2FA"), ("#F1EEFB", "#7A55D6", "#E2D9FB"),
      ("#EAF6EF", "#2E9A5E", "#CDEFD9"), ("#FCEDEF", "#D9415E", "#FAD3DA")]
def page(n, theme, body, tip=None):
    bg, ac, hl = TH[theme]
    t = f'<div class="tip">{tip}</div>' if tip else ""
    return (f'<!doctype html><html><head><meta charset="utf-8"><style>{FONTS}{CSS}</style></head><body>'
            f'<div class="pg" style="--bg:{bg};--ac:{ac};--hl:{hl};--line:{ac}"><div class="top"><span class="tag">틈틈이 영어 노트</span>'
            f'<span class="no">{n:02d} / 10</span></div><div class="paper"></div><div class="in">{body}</div>{t}'
            f'<div class="foot"><span>🐻 Bear &amp; Joy · 어른이 영유</span><span>save &amp; peek ✿</span></div></div></body></html>')
def rows(L): return "".join(f'<div class="row"><div class="en">{e}</div><div class="pr">{pr(e)}</div><div class="ko">{k}</div></div>' for e, k in L)
def pattern(kick, title, sub, L, tip): return f'<div class="kick">{kick}</div><h1>{title}</h1><div class="sub">{sub}</div>{rows(L)}', tip

P = []
# 1 cover
P.append((0, '<div class="cover"><div class="kick">시간 날 때 한 장씩 ✏️</div><h1>틈틈이<br><em>영어 노트</em></h1>'
             '<div class="big">save it, peek at it, say it.</div><div class="list">'
             + "".join(f"<div><span>{i:02d}</span>{t}</div>" for i, t in [(2, "한 단어로 바뀌는 내 마음 (can, should, must…)"), (3, "질문을 여는 단어 8개"),
                 (4, "기분 단어 ① 좋을 때 · 지칠 때"), (5, "기분 단어 ② 화날 때 · 괜찮을 때"), (6, "시계 읽기, 영국식도 같이"),
                 (7, "I can’t stop ___ing"), (8, "I was going to ___, but ___"), (9, "How long does it take to ___?"), (10, "Did you ___? · Are you still ___ing?")])
             + "</div></div>", None))
# 2 modal ladder
LAD = [("나는 연습해.", "I", "", "practise."), ("나는 연습할 수 있어.", "I", "can", "practise."), ("나는 연습할지도 몰라.", "I", "might", "practise."),
       ("나는 연습하는 게 좋겠어.", "I", "should", "practise."), ("나는 연습해야 해.", "I", "have to", "practise."), ("나는 연습해야 했어.", "I", "had to", "practise."),
       ("나는 꼭 연습해야 해!", "I", "must", "practise."), ("나는 연습할 거야.", "I", "will", "practise.")]
COL = ["", "#CFE2FA", "#E2D9FB", "#CDEFD9", "#FFE3A8", "#E3E6EE", "#FAD3DA", "#FFD7B8"]
lad = "".join(f'<div class="lad"><div class="k">{k}<small>🗣 {pr(a + " " + (m + " " if m else "") + v)}</small></div><div class="e">{a}' + (f'<b style="background:{COL[i]}">{m}</b>' if m else " ") + f'{v}</div></div>'
              for i, (k, a, m, v) in enumerate(LAD))
P.append((1, f'<div class="kick">단어 하나로 마음이 달라져요</div><h1>I ___ <em>practise.</em></h1><div class="sub">동사 앞에 한 단어만 넣으면 끝!</div>{lad}',
          "practise = 영국식 철자 (미국은 practice) 🇬🇧"))
# 3 question words
Q = [("What", "무엇", "What do you do?", "무슨 일 하세요?"), ("Who", "누구", "Who’s that?", "저분 누구예요?"), ("When", "언제", "When do you finish?", "언제 끝나요?"),
     ("Where", "어디", "Where are you now?", "지금 어디예요?"), ("Why", "왜", "Why are you smiling?", "왜 웃어요?"), ("How", "어떻게", "How was your day?", "오늘 어땠어요?"),
     ("Which", "어느 것", "Which one is yours?", "어느 게 당신 거예요?"), ("Whose", "누구의", "Whose coffee is this?", "이거 누구 커피예요?")]
P.append((2, '<div class="kick">대화는 질문으로 열려요</div><h1>질문을 여는 <em>8단어</em></h1><div class="sub">질문 끝은 살짝 올려요 ↗ 오늘 하나만 써 보기!</div>'
          + "".join(f'<div class="qt"><div class="q">{q}<small>{pr(q)} · {k}</small></div><div class="x">{e}<u>🗣 {pr(e)}</u><i>{t}</i></div></div>' for q, k, e, t in Q),
          None))
# 4,5 feelings
def feel(t1, c1, L1, t2, c2, L2):
    b = lambda t, c, L: f'<div class="box" style="background:{c}"><h3>{t}</h3>' + "".join(f'<div class="w"><span class="e">{e}<small>{pr(e)}</small></span><span class="k">{k}</span></div>' for e, k in L) + "</div>"
    return f'<div class="two">{b(t1, c1, L1)}{b(t2, c2, L2)}</div>'
P.append((0, '<div class="kick">I feel ___ 에 넣어 말해요</div><h1>기분 단어 <em>①</em></h1><div class="sub">“good / bad” 말고 조금 더 정확하게</div>'
          + feel("좋을 때 ☀️", "#FFF4E3", [("happy", "행복한"), ("excited", "신나는"), ("proud", "뿌듯한"), ("relieved", "안심한"), ("grateful", "고마운"), ("thrilled", "너무 신난"), ("content", "만족스러운")],
                 "지칠 때 🌧️", "#EAF2FB", [("tired", "피곤한"), ("exhausted", "녹초가 된"), ("drained", "기운 빠진"), ("stressed", "스트레스 받는"), ("bored", "지루한"), ("lonely", "외로운"), ("down", "울적한")]),
          "I feel so drained today. 오늘 너무 기운 빠져."))
P.append((4, '<div class="kick">I’m a bit ___ 처럼 부드럽게</div><h1>기분 단어 <em>②</em></h1><div class="sub">a bit(조금)을 붙이면 훨씬 자연스러워요</div>'
          + feel("화날 때 🔥", "#FDECEE", [("annoyed", "짜증 난"), ("upset", "속상한"), ("frustrated", "답답한"), ("angry", "화난"), ("nervous", "긴장한"), ("worried", "걱정되는"), ("confused", "헷갈리는")],
                 "괜찮을 때 🍵", "#EAF6EF", [("calm", "차분한"), ("relaxed", "편안한"), ("fine", "괜찮은"), ("ready", "준비된"), ("confident", "자신 있는"), ("hopeful", "기대되는"), ("cosy", "아늑한")]),
          "I’m a bit nervous, but I’m ready! 조금 떨리지만 준비됐어!"))
# 6 time
CL = [("7:00", "seven o’clock", "일곱 시 정각"), ("7:15", "quarter past seven", "일곱 시 십오 분"), ("7:30", "half past seven", "일곱 시 반"),
      ("7:45", "quarter to eight", "여덟 시 십오 분 전"), ("7:10", "ten past seven", "일곱 시 십 분"), ("7:50", "ten to eight", "여덟 시 십 분 전")]
P.append((1, '<div class="kick">마크쌤은 이렇게 말해요 🇬🇧</div><h1>시계 <em>읽기</em></h1><div class="sub">숫자 그대로(seven thirty)도 OK, 영국식도 알아 두기</div>'
          + "".join(f'<div class="clock"><div class="t">{t}</div><div class="s">{s}<u>🗣 {pr(s)}</u><i>{k}</i></div></div>' for t, s, k in CL),
          "past = 지나서 · to = 전 · half = 30분 · quarter = 15분"))
# 7-10 patterns
P.append((3,) + pattern("멈출 수가 없어! 계속 하게 돼", "I can’t stop<br><em>___ing</em>", "좋아서, 또는 어쩔 수 없이 계속할 때", [
    ("I can’t stop <b>eating</b> these crisps.", "이 과자 먹는 걸 멈출 수가 없어."), ("I can’t stop <b>laughing</b>.", "웃음이 안 멈춰."),
    ("I can’t stop <b>thinking</b> about it.", "그 생각이 계속 나."), ("I can’t stop <b>checking</b> my phone.", "자꾸 폰을 보게 돼."),
    ("I can’t stop <b>listening</b> to this song.", "이 노래 계속 듣게 돼.")], "crisps = 감자칩 (영국) · chips (미국)"))
P.append((4,) + pattern("하려고 했는데… 못 했을 때", "I was going to ___,<br><em>but</em> ___", "gonna로 줄이는 사람도 많지만, 마크쌤은 going to 그대로 말해요", [
    ("I was going to <b>call you</b>, but I fell asleep.", "전화하려고 했는데, 잠들어 버렸어."), ("I was going to <b>go to the gym</b>, but it rained.", "헬스장 가려고 했는데, 비가 왔어."),
    ("I was going to <b>say</b> the same thing!", "나도 똑같은 말 하려고 했어!"), ("I forgot what I was going to <b>say</b>.", "무슨 말 하려고 했는지 까먹었어."),
    ("What were you going to <b>say</b>?", "무슨 말 하려고 했어요?")], "마크쌤 스타일: gonna 대신 또박또박 going to 🇬🇧"))
P.append((1,) + pattern("얼마나 걸려요?", "How long does it<br>take to <em>___</em>?", "시간 물어볼 때 딱 이 틀 하나면 돼요", [
    ("How long does it take to <b>get there</b>?", "거기까지 얼마나 걸려요?"), ("How long does it take to <b>walk</b> to the station?", "역까지 걸어서 얼마나 걸려요?"),
    ("How long does it take to <b>cook</b> this?", "이거 요리하는 데 얼마나 걸려요?"), ("How long does it take to <b>get ready</b>?", "준비하는 데 얼마나 걸려?"),
    ("It takes about <b>ten minutes</b>.", "한 10분 정도 걸려요.")], "대답은 It takes about ___ 로!"))
P.append((2, '<div class="kick">안부 물을 때 두 가지 틀</div><h1><em>Did</em> you ___?<br><em>Are</em> you still ___ing?</h1><div class="sub">했어? · 아직도 하고 있어?</div>' + rows([
    ("<b>Did</b> you sleep well?", "잘 잤어요?"), ("<b>Did</b> you have lunch?", "점심 먹었어요?"), ("<b>Did</b> you get home safely?", "집에 잘 들어갔어요?"),
    ("<b>Are</b> you still working there?", "아직 거기서 일해요?"), ("<b>Are</b> you still learning English?", "아직 영어 공부하고 있어요?")]),
    "Yes, I am! 🐻 하고 오늘도 Keep going!"))

for i, (th, body, tip) in enumerate(P, 1):
    name = f"Note{i:02d}"
    open(f"{HT}/{name}.html", "w", encoding="utf8").write(page(i, th, body, tip))
    subprocess.run(["npx", "remotion", "still", "src/index.ts", "HtmlShot", f"{OUT}/틈틈이노트_{i:02d}.png", f'--props={{"name":"{name}","w":1080,"h":1350}}', "--log=error"],
                   cwd=f"{R}/remotion", check=True, stdin=subprocess.DEVNULL)
    print(name)
