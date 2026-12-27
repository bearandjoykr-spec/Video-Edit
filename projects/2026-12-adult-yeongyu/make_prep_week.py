"""성인 영유 1기 · 일주일 예습 키트 (Joy, 27 Dec 2026: 2주가 아니라 일주일 남았어, 초급·중급 버전). 9 cards per class, one topic a day,
28 Dec - 3 Jan (1 Jan off), only what week 1 uses. Replaces the 22-card, two-week kit. Same look (cream, Jua + Pretendard). No Korean
pronunciation: sounds come from Mark. Usage: python3 make_prep_week.py <out folder>  -> <out>/예습키트_일주일_초급반, _중급반"""
import os, re, sys, subprocess, tempfile
from concurrent.futures import ThreadPoolExecutor
R = os.path.abspath(os.path.join(os.path.dirname(__file__), "../..")); OUT = sys.argv[1]
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"; F = "file://" + R + "/remotion/public/fonts"
C5 = ["#EF8A92", "#F2B935", "#6CC07A", "#5B97E8", "#A287E8"]; N = 9
CSS = f"""@font-face{{font-family:Jua;src:url({F}/Jua-Regular.ttf)}}@font-face{{font-family:P;font-weight:500;src:url({F}/Pretendard-Bold.woff2)}}
@font-face{{font-family:P;font-weight:700;src:url({F}/Pretendard-ExtraBold.woff2)}}@font-face{{font-family:P;font-weight:900;src:url({F}/Pretendard-Black.woff2)}}
*{{box-sizing:border-box}}body{{margin:0}}.pg{{width:1080px;height:1350px;background:#FBF7EE;color:#2F3B2E;font-family:P,'Apple Color Emoji';font-weight:700;position:relative;overflow:hidden;word-break:keep-all;padding:64px 76px;display:flex;flex-direction:column;gap:26px}}
.top{{display:flex;justify-content:space-between;align-items:center;font-size:25px;color:#5A6659}}.top div{{display:flex;gap:12px}}.pill{{background:#2F3B2E;color:#FBF7EE;border-radius:99px;padding:9px 22px}}.day{{border-radius:14px;padding:9px 20px;color:#2F3B2E}}
h1,h2{{font-family:Jua,'Apple Color Emoji';font-weight:400;margin:0;line-height:1.18}}h2{{font-size:70px}}.sub{{font-size:31px;color:#2F7D47;margin-top:8px}}.sub.g{{color:#5A6659;font-size:28px;line-height:1.5}}
.box{{background:#fff;border-radius:30px;padding:8px 38px;flex:1;display:flex;flex-direction:column}}.ln{{flex:1;display:flex;flex-direction:column;justify-content:center;border-top:2px solid #F1ECE0}}.ln:first-child{{border:0}}
.ko{{font-size:26px;font-weight:500;color:#5A6659}}.en{{font-size:39px;line-height:1.3}}.tip{{font-size:26px;line-height:1.45;display:flex;gap:14px;align-items:baseline}}.tip span{{background:#D6E4FB;border-radius:10px;padding:2px 14px;font-weight:900;flex:none}}
.me{{background:#CFEFCB;border-radius:28px;padding:26px 38px}}.me b{{font-size:25px;color:#2F7D47;font-weight:900}}.me p{{font-family:Jua;font-weight:400;font-size:44px;line-height:1.3;margin:6px 0}}.me i{{font-style:normal;font-size:24px;color:#5A6659}}
.num{{width:62px;height:62px;border-radius:18px;color:#fff;font-family:Jua;font-weight:400;font-size:36px;display:flex;align-items:center;justify-content:center;flex:none}}.row{{flex-direction:row;align-items:center;justify-content:flex-start;gap:24px}}
.dark{{background:#2F3B2E;color:#FBF7EE;border-radius:28px;padding:30px 38px;font-family:Jua;font-weight:400;font-size:42px;line-height:1.4}}mark{{background:#FCE6AE;border-radius:12px;padding:0 14px;color:inherit}}"""

def top(L, i, day=None, c="#F9D3D6"):
    return f'<div class="top"><div><span class="pill">{L["name"]} 예습</span>' + (f'<span class="day" style="background:{c}">{day}</span>' if day else "") + f'</div><span>{i:02d} / {N:02d}</span></div>'
def cover(L):
    bl = "".join(f'<div style="width:96px;height:96px;border-radius:24px;background:{c};color:#fff;font:400 62px Jua;display:flex;align-items:center;justify-content:center;transform:rotate({r}deg)">{t}</div>' for t, c, r in zip("어른이영유", C5, (-5, 4, -3, 5, -4)))
    return (f'<div style="position:absolute;right:-170px;top:-150px;width:560px;height:560px;border-radius:50%;background:{L["c"]}"></div><div style="position:absolute;left:-120px;top:960px;width:230px;height:230px;border-radius:50%;background:#F9D3D6"></div>'
            f'<div class="top" style="position:relative;margin-top:24px"><div style="align-items:center"><span class="pill" style="font-weight:900">BEAR &amp; JOY</span><span style="color:#2F3B2E">1기 {L["name"]}</span></div></div>'
            f'<div style="margin-top:56px"><span class="day" style="background:#F9D3D6;font-size:32px">일주일 예습 키트</span></div><div style="display:flex;gap:10px;margin-top:6px">{bl}</div>'
            f'<h1 style="font-size:98px;margin-top:10px">{L["title"]}</h1><div style="font-size:35px;line-height:1.6;margin-top:10px">{L["lead"]}</div>'
            f'<div style="margin-top:auto;display:flex;gap:14px;font-size:30px;margin-bottom:24px"><span class="pill" style="padding:16px 30px">12/28(월) ~ 1/3(일)</span><span class="pill" style="padding:16px 30px;background:none;color:#2F3B2E;border:3px solid #2F3B2E">하루 5분</span></div>')
def plan(L):
    rows = [("12/28 월", L["pat"][0]["t"]), ("12/29 화", L["pat"][1]["t"]), ("12/30 수", L["pat"][2]["t"]), ("12/31 목", L["pat"][3]["t"]), ("1/1 금", "🎉 새해 첫날, 쉬어 가요"), ("1/2 토", L["help"]["t"]), ("1/3 일", "자기소개 이어 말하기 + 첫 녹음")]
    cs = [C5[0], C5[1], C5[2], C5[3], "#C9CFC4", C5[4], C5[0]]
    b = "".join(f'<div class="ln row"><span style="background:{c};color:#fff;border-radius:14px;padding:8px 0;width:164px;text-align:center;font-size:27px;flex:none">{d}</span><span style="font-size:{33 if len(t) < 34 else 29}px;line-height:1.3">{t.replace("<br>", " ")}</span></div>' for (d, t), c in zip(rows, cs))
    return top(L, 2) + f'<div><h2>일주일, 이렇게 해요</h2><div class="sub g">① 한국어만 보고 먼저 말해 보기 ② 영어로 소리 내서 세 번<br>③ 내 이야기로 바꿔 말하기</div></div><div class="box">{b}</div><div class="dark">1월 4일 월요일, 첫 등원! 🐻<br>못 한 날은 넘어가도 괜찮아요.</div>'
def pat(L, i, p, day, c):
    b = "".join(f'<div class="ln"><div class="ko">{k}</div><div class="en">{e}</div></div>' for k, e in p["l"])
    return top(L, i, day, c) + f'<div><h2 style="font-size:{p.get("s", 70)}px">{p["t"]}</h2><div class="sub">{p["ko"]}</div></div><div class="box">{b}</div><div class="tip"><span>Tip</span><div>{p["tip"]}</div></div><div class="me"><b>내 차례! 내 이야기로 바꿔 말해 보세요</b><p>{p["me"]}</p><i>{p["hint"]}</i></div>'
def helpc(L):
    h = L["help"]; b = "".join(f'<div class="ln row"><span class="num" style="background:{C5[n % 5]}">{n + 1}</span><div><div class="en">{e}</div><div class="ko">{k}</div></div></div>' for n, (e, k) in enumerate(h["l"]))
    return top(L, 7, "1/2 토요일", "#E3DAFA") + f'<div><h2>{h["t"]}</h2><div class="sub g">{h["sub"]}</div></div><div class="box">{b}</div><div class="dark">{h["end"]}</div>'
def intro(L):
    b = "".join(f'<div class="ln"><div class="en">{a}</div></div>' for a in L["frame"])
    return top(L, 8, "1/3 일요일") + f'<div><h2>내 자기소개 만들기</h2><div class="sub g">{L["fsub"]}</div></div><div class="box">{b}</div><div class="me"><b>예시</b><div style="font-size:30px;line-height:1.5;margin-top:8px">{L["ex"]}</div></div>'
def hw(L):
    item = lambda n, t, s: f'<div class="box" style="flex:none;padding:36px 38px"><div class="row" style="display:flex;align-items:flex-start"><span class="num" style="background:{C5[n - 1]}">{n}</span><div><div style="font-size:42px;line-height:1.3">{t}</div><div style="font-size:29px;line-height:1.55;font-weight:500;color:#5A6659;margin-top:12px">{s}</div></div></div></div>'
    return (top(L, 9, "1/3 일요일") + '<div><h2>첫 등원 전,<br>딱 두 가지만 해 오세요</h2></div>'
            + item(1, "영어 이름 정하기", "수업에서 불릴 이름이에요. 한글 이름 그대로도 좋아요!")
            + item(2, "‘지금 내 영어’ 첫 녹음", L["rec"] + "<br>졸업하는 날, 이 녹음과 나란히 들려드려요.")
            + '<div class="tip" style="font-size:30px"><span>보내는 곳</span><div>조이쌤에게 1월 3일(일) 밤 12시까지</div></div>'
            + '<div class="dark" style="margin-top:auto;font-size:48px">못해도 괜찮아요.<br>지금이 제일 서툰 날이에요.<br><span style="color:#F9D3D6">1월 4일, 첫 등원에서 만나요!</span></div>')

BEG = dict(name="초급반", c="#A3B88C", title="첫 등원까지<br>일주일,<br>입부터 풀어요", lead="하루 한 장, 소리 내서 세 번.<br>첫 주에 바로 쓰는 문장만 담았어요.", pat=[
  dict(t="I’m ___.", ko="저는 ~예요", l=[("저는 제니예요.", "I’m Jenny."), ("저는 엄마예요.", "I’m a mum."), ("저는 회사원이에요.", "I’m an office worker."), ("저는 커피를 정말 좋아해요.", "I’m a coffee lover."), ("저 피곤해요.", "I’m tired.")],
       tip="직업을 말할 때는 앞에 a나 an을 붙여요.", me="I’m ______.", hint="내 영어 이름을 넣어 보세요. 한글 이름도 좋아요!"),
  dict(t="I’m from ___.<br>I live in ___.", ko="저는 ~ 출신이에요 / ~에 살아요", s=64, l=[("저는 부산 출신이에요.", "I’m from Busan."), ("저는 한국에서 왔어요.", "I’m from Korea."), ("저는 서울에 살아요.", "I live in Seoul."), ("저는 아파트에 살아요.", "I live in a flat.")],
       tip="영국에선 아파트를 flat이라고 해요. 마크쌤 영어!", me="I’m from ____. I live in ____.", hint="태어난 곳과 지금 사는 곳을 넣어 보세요."),
  dict(t="I like ___.<br>I don’t like ___.", ko="저는 ~를 좋아해요 / 안 좋아해요", s=64, l=[("저는 커피를 좋아해요.", "I like coffee."), ("저는 고양이를 좋아해요.", "I like cats."), ("저는 오이를 안 좋아해요.", "I don’t like cucumbers."), ("저는 월요일을 안 좋아해요.", "I don’t like Mondays.")],
       tip="고양이처럼 하나, 둘 셀 수 있는 건 뒤에 s를 붙여요. 커피는 그대로!", me="I like ____. I don’t like ____.", hint="좋아하는 것 하나, 안 좋아하는 것 하나!"),
  dict(t="I have ___.", ko="저는 ~가 있어요", l=[("저는 아이가 둘 있어요.", "I have two kids."), ("저는 강아지가 있어요.", "I have a dog."), ("저는 언니가 있어요.", "I have a sister."), ("저는 오빠가 있어요.", "I have a brother."), ("질문 있어요.", "I have a question.")],
       tip="언니도 누나도 여동생도 모두 sister예요.", me="I have ______.", hint="가족, 반려동물, 지금 가방 속 물건도 좋아요.")],
  help=dict(t="막힐 때 살려 주는 말 6개", sub="모르는 게 당연해요. 이 말만 있으면 대화가 안 끊겨요.", l=[("Sorry?", "네? (잘 못 들었을 때)"), ("Can you say that again?", "다시 말해 줄래요?"), ("Slowly, please.", "천천히 말해 주세요."), ("I don’t understand.", "이해가 안 돼요."), ("I don’t know.", "잘 모르겠어요."), ("How do you say ___ in English?", "___를 영어로 뭐라고 해요?")], end="마크쌤한테도 써 보세요.<br>“Slowly, please!”"),
  fsub="이번 주에 배운 문장을 이어 붙이면 끝이에요.", frame=["Hello! I’m <mark>영어 이름</mark>.", "I’m from <mark>태어난 곳</mark>.", "I live in <mark>사는 곳</mark>.", "I like <mark>좋아하는 것</mark>.", "I have <mark>가족·반려동물</mark>.", "Nice to meet you!"],
  ex="Hello! I’m Jenny. I’m from Busan. I live in Seoul. I like coffee. I have two kids. Nice to meet you!", rec="앞 장에서 만든 자기소개를 녹음해 주세요. 보고 읽어도 괜찮아요.")
MID = dict(name="중급반", c="#AECCE6", title="첫 등원까지<br>일주일,<br>한 문장 더!", lead="짧은 대답에서 멈추지 않는 연습.<br>첫 주에 바로 쓰는 표현만 담았어요.", pat=[
  dict(t="I’m ___, and I work ___.", ko="저는 ~이고, ~ 일을 해요", s=66, l=[("저는 제니이고, 간호사로 일해요.", "I’m Jenny, and I work as a nurse."), ("저는 톰이고, 마케팅 일을 해요.", "I’m Tom, and I work in marketing."), ("저는 미나이고, 은행에서 일해요.", "I’m Mina, and I work for a bank."), ("저는 회사원이에요.", "I work in an office."), ("저는 전업맘이에요.", "I’m a full-time mum.")],
       tip="as + 직업 · in + 분야 · for + 회사", me="I’m ____, and I work ____.", hint="한 문장 더! 그 일이 어떤지도 말해 보세요. (예: It’s busy, but I like it.)"),
  dict(t="I’ve been ___ing for ___.", ko="~한 지 ~ 됐어요", s=66, l=[("서울에 산 지 10년 됐어요.", "I’ve been living in Seoul for ten years."), ("여기서 일한 지 2년 됐어요.", "I’ve been working here for two years."), ("영어를 배운 지 1년 됐어요.", "I’ve been learning English for a year."), ("지난여름부터 요가를 하고 있어요.", "I’ve been doing yoga since last summer.")],
       tip="for + 기간 (two years) · since + 시작한 때 (last summer)", me="I’ve been ____ing for ____.", hint="한 문장 더! 왜 시작했는지도 말해 보세요."),
  dict(t="What I like most about<br>___ is ___.", ko="~에서 제일 좋은 건 ~예요", s=64, l=[("제 일에서 제일 좋은 건 사람들이에요.", "What I like most about my job is the people."), ("서울에서 제일 좋은 건 음식이에요.", "What I like most about Seoul is the food."), ("이 드라마에서 제일 좋은 건 스토리예요.", "What I like most about this drama is the story."), ("일요일에 제일 좋은 건 늦잠이에요.", "What I like most about Sundays is sleeping in.")],
       tip="답이 행동이면 -ing를 붙여요. (sleeping in)", me="What I like most about<br>____ is ____.", hint="한 문장 더! 왜 좋은지도 말해 보세요."),
  dict(t="I’m the kind of person<br>who ___.", ko="저는 ~하는 사람이에요", s=64, l=[("저는 뭐든지 계획하는 사람이에요.", "I’m the kind of person who plans everything."), ("저는 포기하지 않는 사람이에요.", "I’m the kind of person who doesn’t give up."), ("저는 커피부터 마셔야 하는 사람이에요.", "I’m the kind of person who needs coffee first."), ("저는 영화 보면서 우는 사람이에요.", "I’m the kind of person who cries at films.")],
       tip="who 뒤에 오는 동사에는 s를 붙여요. (plans, needs, cries)", me="I’m the kind of person<br>who ____.", hint="한 문장 더! 예를 하나 들어 보세요.")],
  help=dict(t="생각할 시간을 버는 말 6개", sub="말이 막혀도 조용해지지 마세요. 이 말로 이어 가면 돼요.", l=[("Let me think.", "잠깐 생각해 볼게요."), ("How can I put it?", "뭐라고 말하면 좋을까요?"), ("What I mean is …", "제 말은요…"), ("It’s on the tip of my tongue.", "입안에서 맴도는데 생각이 안 나요."), ("Sorry, could you say that again?", "죄송하지만 다시 말씀해 주시겠어요?"), ("What does ___ mean?", "___가 무슨 뜻이에요?")], end="중급반 약속은 하나예요.<br>대답하고, 한 문장 더!"),
  fsub="문장마다 한마디씩 더 붙이면 30초가 금방 채워져요.", frame=["Hello, I’m <mark>이름</mark>, and I work <mark>하는 일</mark>.", "I’ve been <mark>꾸준히 하는 것</mark> for <mark>기간</mark>.", "What I like most about<br><mark>내 일·동네</mark> is <mark>제일 좋은 것</mark>.", "I’m the kind of person<br>who <mark>나는 이런 사람</mark>.", "Nice to meet you!"],
  ex="Hello, I’m Jenny, and I work in marketing. It’s busy, but I like it. I’ve been doing yoga for two years. It helps me sleep. What I like most about my job is the people. I’m the kind of person who needs coffee first. Nice to meet you!", rec="앞 장에서 만든 자기소개를 30초쯤 녹음해 주세요. <br>막혀도 멈추지 말고 끝까지!")

def shot(a):
    html, png = a
    with tempfile.TemporaryDirectory() as t:
        p = t + "/a.html"; open(p, "w", encoding="utf8").write(f'<!doctype html><meta charset="utf-8"><style>{CSS}</style><div class="pg">{html}</div>')
        subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--allow-file-access-from-files", f"--user-data-dir={t}/u", "--window-size=1080,1350", f"--screenshot={png}", "file://" + p], check=True, capture_output=True, timeout=60)
jobs = []
for L in (BEG, MID):
    d = f'{OUT}/예습키트_일주일_{L["name"]}'; os.makedirs(d, exist_ok=True)
    days = [("12/28 월요일", "#F9D3D6"), ("12/29 화요일", "#FCE6AE"), ("12/30 수요일", "#CFEFCB"), ("12/31 목요일", "#D6E4FB")]
    P = [cover(L), plan(L)] + [pat(L, n + 3, p, *days[n]) for n, p in enumerate(L["pat"])] + [helpc(L), intro(L), hw(L)]
    jobs += [(h, f'{d}/예습_{L["name"]}_{i:02d}.png') for i, h in enumerate(P, 1)]
with ThreadPoolExecutor(4) as ex: list(ex.map(shot, jobs))
print(len(jobs), "cards")
