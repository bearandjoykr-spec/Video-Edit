"""성인 영유 1기 · 일주일 예습 키트 (Joy, 27 Dec 2026: 2주가 아니라 일주일 남았어, 초급·중급 버전). 22 cards per class (Joy: 22장으로), 3-4 a day,
28 Dec - 3 Jan (1 Jan off): week 1 first, then a taste of weeks 2-4. No first recording, no English-name task (Joy). Replaces the 22-card, two-week kit. Same look (cream, Jua + Pretendard). No Korean
pronunciation: sounds come from Mark. Usage: python3 make_prep_week.py <out folder>  -> <out>/예습키트_Beginner, 예습키트_Intermediate"""
import os, re, sys, subprocess, tempfile
from concurrent.futures import ThreadPoolExecutor
R = os.path.abspath(os.path.join(os.path.dirname(__file__), "../..")); OUT = sys.argv[1]
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"; F = "file://" + R + "/remotion/public/fonts"
C5 = ["#EF8A92", "#F2B935", "#6CC07A", "#5B97E8", "#A287E8"]; N = 22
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

DAY = {"mon": ("12/28 월 Mon", "#F9D3D6"), "tue": ("12/29 화 Tue", "#FCE6AE"), "wed": ("12/30 수 Wed", "#CFEFCB"), "thu": ("12/31 목 Thu", "#D6E4FB"), "sat": ("1/2 토 Sat", "#E3DAFA"), "sun": ("1/3 일 Sun", "#F9D3D6")}
def top(L, i, d=None, wk=None):
    tag = f'<span class="day" style="background:{DAY[d][1]}">{DAY[d][0]}</span>' if d else ""
    if wk: tag += f'<span class="day" style="background:#fff">{wk}주차에 배워요 · Week {wk}</span>'
    return f'<div class="top"><div><span class="pill">{L["name"]} 예습</span>{tag}</div><span>{i:02d} / {N:02d}</span></div>'
def cover(L):
    bl = "".join(f'<div style="width:96px;height:96px;border-radius:24px;background:{c};color:#fff;font:400 62px Jua;display:flex;align-items:center;justify-content:center;transform:rotate({r}deg)">{t}</div>' for t, c, r in zip("어른이영유", C5, (-5, 4, -3, 5, -4)))
    return (f'<div style="position:absolute;right:-170px;top:-150px;width:560px;height:560px;border-radius:50%;background:{L["c"]}"></div><div style="position:absolute;left:-120px;top:960px;width:230px;height:230px;border-radius:50%;background:#F9D3D6"></div>'
            f'<div class="top" style="position:relative;margin-top:24px"><div style="align-items:center"><span class="pill" style="font-weight:900">BEAR &amp; JOY</span><span style="color:#2F3B2E">1기 {L["name"]}</span></div></div>'
            f'<div style="margin-top:56px"><span class="day" style="background:#F9D3D6;font-size:32px">일주일 예습 키트</span></div><div style="display:flex;gap:10px;margin-top:6px">{bl}</div>'
            f'<h1 style="font-size:98px;margin-top:10px">{L["title"]}</h1><div style="font-size:35px;line-height:1.6;margin-top:10px">{L["lead"]}</div>'
            f'<div style="margin-top:auto;display:flex;gap:14px;font-size:30px;margin-bottom:24px"><span class="pill" style="padding:16px 30px">12/28(월) ~ 1/3(일)</span><span class="pill" style="padding:16px 30px;background:none;color:#2F3B2E;border:3px solid #2F3B2E">22장</span><span class="pill" style="padding:16px 30px;background:none;color:#2F3B2E;border:3px solid #2F3B2E">하루 서너 장</span></div>')
def plan(L):
    rows = L["plan"]
    cs = [C5[0], C5[1], C5[2], C5[3], "#C9CFC4", C5[4], C5[0]]
    b = "".join(f'<div class="ln row"><span style="background:{c};color:#fff;border-radius:14px;padding:8px 0;width:214px;text-align:center;font-size:27px;flex:none">{d}</span><span style="font-size:29px;line-height:1.35">{t}</span></div>' for (d, t), c in zip(rows, cs))
    return top(L, 2) + f'<div><h2>일주일, 이렇게 해요</h2><div class="sub g">① 한국어만 보고 먼저 말해 보기 ② 영어로 소리 내서 세 번<br>③ 내 이야기로 바꿔 말하기</div></div><div class="box">{b}</div><div class="dark">1월 4일 월요일, 첫 등원! 🐻<br>못 한 날은 넘어가도 괜찮아요.</div>'
def pat(L, i, d, p):
    b = "".join(f'<div class="ln"><div class="ko">{k}</div><div class="en">{e}</div></div>' for k, e in p["l"])
    return top(L, i, d, p["wk"]) + f'<div><h2 style="font-size:{p.get("s", 70)}px">{p["t"]}</h2><div class="sub">{p["ko"]}</div></div><div class="box">{b}</div><div class="tip"><span>Tip</span><div>{p["tip"]}</div></div><div class="me"><b>내 차례! 내 이야기로 바꿔 말해 보세요</b><p>{p["me"]}</p><i>{p["hint"]}</i></div>'
def helpc(L, i, d, _):
    h = L["help"]; b = "".join(f'<div class="ln row"><span class="num" style="background:{C5[n % 5]}">{n + 1}</span><div><div class="en">{e}</div><div class="ko">{k}</div></div></div>' for n, (e, k) in enumerate(h["l"]))
    return top(L, i, d) + f'<div><h2>{h["t"]}</h2><div class="sub g">{h["sub"]}</div></div><div class="box">{b}</div><div class="dark">{h["end"]}</div>'
def intro(L, i, d, _):
    b = "".join(f'<div class="ln"><div class="en">{a}</div></div>' for a in L["frame"])
    return top(L, i, d) + f'<div><h2>내 자기소개 만들기</h2><div class="sub g">{L["fsub"]}</div></div><div class="box">{b}</div><div class="me"><b>예시</b><div style="font-size:30px;line-height:1.5;margin-top:8px">{L["ex"]}</div></div><div class="dark" style="padding:22px 38px">1월 4일, 첫 등원에서 만나요! 🐻</div>'
def head(h, s): return f'<div><h2>{h}</h2><div class="sub g">{s}</div></div>'
def me(p): return f'<div class="me"><b>내 차례! 내 이야기로 바꿔 말해 보세요</b><p>{p["me"]}</p><i>{p["hint"]}</i></div>'
def dark(s): return f'<div class="dark">{s}</div>'
def frame(L, i, d, p):
    b = "".join(f'<div class="ln"><div class="en" style="font-size:{p.get("s", 42)}px">{a} <span style="background:{C5[n % 5]};color:#fff;border-radius:14px;padding:2px 20px">{z}</span></div></div>' for n, (a, z) in enumerate(p["l"]))
    return top(L, i, d) + head(p["t"], p["sub"]) + f'<div class="box">{b}</div>' + dark(p["end"])
def words(L, i, d, p):
    b = "".join(f'<div style="background:#fff;border-radius:24px;padding:0 28px;display:flex;flex-direction:column;justify-content:center"><div style="font-size:{p.get("s", 36)}px;line-height:1.25">{e}</div><div class="ko" style="font-size:25px;margin-top:4px">{k}</div></div>' for e, k in p["l"])
    return top(L, i, d) + head(p["t"], p["sub"]) + f'<div style="flex:1;display:grid;grid-template-columns:1fr 1fr;grid-auto-rows:1fr;gap:14px">{b}</div>' + (f'<div class="tip"><span>Tip</span><div>{p["tip"]}</div></div>' if "tip" in p else "") + (me(p) if "me" in p else dark(p["end"]))
def six(L, i, d, p):
    b = "".join(f'<div style="background:#fff;border-radius:26px;padding:0 30px;display:flex;flex-direction:column;justify-content:center"><div style="font:400 48px Jua;color:{C5[n % 5]}">{w} <span class="ko" style="font-family:P;font-size:25px">{k}</span></div><div style="font-size:31px;line-height:1.3;margin-top:8px">{e}</div><div class="ko" style="font-size:24px">{ek}</div></div>' for n, (w, k, e, ek) in enumerate(p["l"]))
    return top(L, i, d) + head(p["t"], p["sub"]) + f'<div style="flex:1;display:grid;grid-template-columns:1fr 1fr;grid-auto-rows:1fr;gap:16px">{b}</div>' + dark(p["end"])
def snd(L, i, d, p):
    b = "".join(f'<div class="ln row"><span class="num" style="background:{C5[n]};width:120px;height:104px;border-radius:26px;font-family:P;font-weight:900;font-size:{p.get("ns", 42)}px">{s}</span><div><div class="en" style="font-size:{p.get("s", 40)}px">{e}</div><div class="ko">{k}</div></div></div>' for n, (s, e, k) in enumerate(p["l"]))
    return top(L, i, d) + head(p["t"], p["sub"]) + f'<div class="box">{b}</div>' + dark(p["end"])
def talk(L, i, d, p):
    b = "".join(f'<div style="align-self:flex-start;background:#fff;border-radius:8px 28px 28px 28px;padding:15px 28px;max-width:88%"><div style="font-size:22px;color:#2F7D47">마크쌤</div><div style="font-size:32px;line-height:1.3">{q}</div></div><div style="align-self:flex-end;background:#CFEFCB;border-radius:28px 8px 28px 28px;padding:15px 28px;max-width:88%"><div style="font-size:22px;color:#2F7D47">나</div><div style="font-size:32px;line-height:1.3">{a}</div></div>' for q, a in p["l"])
    return top(L, i, d) + head(p["t"], p["sub"]) + f'<div style="flex:1;display:flex;flex-direction:column;justify-content:space-between">{b}</div>' + dark(p["end"])

BEG = dict(name="Beginner", c="#A3B88C", title="첫 등원까지<br>일주일,<br>입부터 풀어요", lead="하루 서너 장, 소리 내서 세 번.<br>1월에 배울 문장을 미리 만나요.", pat=[
  dict(wk=1, t="I’m ___.", ko="저는 ~예요", l=[("저는 제니예요.", "I’m Jenny."), ("저는 엄마예요.", "I’m a mum."), ("저는 회사원이에요.", "I’m an office worker."), ("저는 커피를 정말 좋아해요.", "I’m a coffee lover."), ("저 피곤해요.", "I’m tired.")],
       tip="직업을 말할 때는 앞에 a나 an을 붙여요.", me="I’m ______.", hint="내 영어 이름을 넣어 보세요."),
  dict(wk=1, t="I’m from ___.<br>I live in ___.", ko="저는 ~ 출신이에요 / ~에 살아요", s=64, l=[("저는 부산 출신이에요.", "I’m from Busan."), ("저는 한국에서 왔어요.", "I’m from Korea."), ("저는 서울에 살아요.", "I live in Seoul."), ("저는 아파트에 살아요.", "I live in a flat.")],
       tip="영국에선 아파트를 flat이라고 해요. 마크쌤 영어!", me="I’m from ____. I live in ____.", hint="태어난 곳과 지금 사는 곳을 넣어 보세요."),
  dict(wk=1, t="I like ___.<br>I don’t like ___.", ko="저는 ~를 좋아해요 / 안 좋아해요", s=64, l=[("저는 커피를 좋아해요.", "I like coffee."), ("저는 고양이를 좋아해요.", "I like cats."), ("저는 오이를 안 좋아해요.", "I don’t like cucumbers."), ("저는 월요일을 안 좋아해요.", "I don’t like Mondays.")],
       tip="고양이처럼 하나, 둘 셀 수 있는 건 뒤에 s를 붙여요. 커피는 그대로!", me="I like ____. I don’t like ____.", hint="좋아하는 것 하나, 안 좋아하는 것 하나!"),
  dict(wk=1, t="I have ___.", ko="저는 ~가 있어요", l=[("저는 아이가 둘 있어요.", "I have two kids."), ("저는 강아지가 있어요.", "I have a dog."), ("저는 언니가 있어요.", "I have a sister."), ("저는 오빠가 있어요.", "I have a brother."), ("질문 있어요.", "I have a question.")],
       tip="언니도 누나도 여동생도 모두 sister예요.", me="I have ______.", hint="가족, 반려동물, 지금 가방 속 물건도 좋아요.")],
  help=dict(t="막힐 때 살려 주는 말 6개", sub="모르는 게 당연해요. 이 말만 있으면 대화가 안 끊겨요.", l=[("Sorry?", "네? (잘 못 들었을 때)"), ("Can you say that again?", "다시 말해 줄래요?"), ("Slowly, please.", "천천히 말해 주세요."), ("I don’t understand.", "이해가 안 돼요."), ("I don’t know.", "잘 모르겠어요."), ("How do you say ___ in English?", "___를 영어로 뭐라고 해요?")], end="마크쌤한테도 써 보세요.<br>“Slowly, please!”"),
  fsub="이번 주에 배운 문장을 이어 붙이면 끝이에요.", frame=["Hello! I’m <mark>영어 이름</mark>.", "I’m from <mark>태어난 곳</mark>.", "I live in <mark>사는 곳</mark>.", "I like <mark>좋아하는 것</mark>.", "I have <mark>가족·반려동물</mark>.", "Nice to meet you!"],
  ex="Hello! I’m Jenny. I’m from Busan. I live in Seoul. I like coffee. I have two kids. Nice to meet you!")
MID = dict(name="Intermediate", c="#AECCE6", title="첫 등원까지<br>일주일,<br>한 문장 더!", lead="짧은 대답에서 멈추지 않는 연습.<br>1월에 배울 표현을 미리 만나요.", pat=[
  dict(wk=1, t="I’m ___, and I work ___.", ko="저는 ~이고, ~ 일을 해요", s=66, l=[("저는 제니이고, 간호사로 일해요.", "I’m Jenny, and I work as a nurse."), ("저는 톰이고, 마케팅 일을 해요.", "I’m Tom, and I work in marketing."), ("저는 미나이고, 은행에서 일해요.", "I’m Mina, and I work for a bank."), ("저는 회사원이에요.", "I work in an office."), ("저는 전업맘이에요.", "I’m a full-time mum.")],
       tip="as + 직업 · in + 분야 · for + 회사", me="I’m ____, and I work ____.", hint="한 문장 더! 그 일이 어떤지도 말해 보세요. (예: It’s busy, but I like it.)"),
  dict(wk=1, t="I’ve been ___ing for ___.", ko="~한 지 ~ 됐어요", s=66, l=[("서울에 산 지 10년 됐어요.", "I’ve been living in Seoul for ten years."), ("여기서 일한 지 2년 됐어요.", "I’ve been working here for two years."), ("영어를 배운 지 1년 됐어요.", "I’ve been learning English for a year."), ("지난여름부터 요가를 하고 있어요.", "I’ve been doing yoga since last summer.")],
       tip="for + 기간 (two years) · since + 시작한 때 (last summer)", me="I’ve been ____ing for ____.", hint="한 문장 더! 왜 시작했는지도 말해 보세요."),
  dict(wk=1, t="What I like most about<br>___ is ___.", ko="~에서 제일 좋은 건 ~예요", s=64, l=[("제 일에서 제일 좋은 건 사람들이에요.", "What I like most about my job is the people."), ("서울에서 제일 좋은 건 음식이에요.", "What I like most about Seoul is the food."), ("이 드라마에서 제일 좋은 건 스토리예요.", "What I like most about this drama is the story."), ("겨울에 제일 좋은 건 스키 타는 거예요.", "What I like most about winter is skiing.")],
       tip="답이 행동이면 -ing를 붙여요. (skiing)", me="What I like most about<br>____ is ____.", hint="한 문장 더! 왜 좋은지도 말해 보세요."),
  dict(wk=1, t="I’m the kind of person<br>who ___.", ko="저는 ~하는 사람이에요", s=64, l=[("저는 뭐든지 계획하는 사람이에요.", "I’m the kind of person who plans everything."), ("저는 포기하지 않는 사람이에요.", "I’m the kind of person who doesn’t give up."), ("저는 커피부터 마셔야 하는 사람이에요.", "I’m the kind of person who needs coffee first."), ("저는 영화 보면서 우는 사람이에요.", "I’m the kind of person who cries at films.")],
       tip="who 뒤에 오는 동사에는 s를 붙여요. (plans, needs, cries)", me="I’m the kind of person<br>who ____.", hint="한 문장 더! 예를 하나 들어 보세요.")],
  help=dict(t="생각할 시간을 버는 말 6개", sub="말이 막혀도 조용해지지 마세요. 이 말로 이어 가면 돼요.", l=[("Let me think.", "잠깐 생각해 볼게요."), ("How can I put it?", "뭐라고 말하면 좋을까요?"), ("What I mean is …", "제 말은요…"), ("It’s on the tip of my tongue.", "입안에서 맴도는데 생각이 안 나요."), ("Sorry, could you say that again?", "죄송하지만 다시 말씀해 주시겠어요?"), ("What does ___ mean?", "___가 무슨 뜻이에요?")], end="Intermediate 약속은 하나예요.<br>대답하고, 한 문장 더!"),
  fsub="문장마다 한마디씩 더 붙이면 30초가 금방 채워져요.", frame=["Hello, I’m <mark>이름</mark>, and I work <mark>하는 일</mark>.", "I’ve been <mark>꾸준히 하는 일 -ing</mark> for <mark>기간</mark>.", "What I like most about<br><mark>내 일·동네</mark> is <mark>제일 좋은 것</mark>.", "I’m the kind of person<br>who <mark>나는 이런 사람</mark>.", "Nice to meet you!"],
  ex="Hello, I’m Jenny, and I work in marketing. It’s busy, but I like it. I’ve been doing yoga for two years. It helps me sleep. What I like most about my job is the people. I’m the kind of person who needs coffee first. Nice to meet you!")

X = lambda wk, t, ko, l, tip, me, hint, **k: dict(wk=wk, t=t, ko=ko, l=l, tip=tip, me=me, hint=hint, **k)
BEG["plan"] = [("12/28 월 Mon", "내 소개 시작 · I’m / I’m from / I live in"), ("12/29 화 Tue", "좋아하는 것, 우리 가족 · I like / I have"), ("12/30 수 Wed", "나의 하루 · I wake up / I don’t / I’m ___ing"), ("12/31 목 Thu", "하고 싶은 말 · Let’s / I need to / I want to"), ("1/1 금 Fri", "🎉 새해 첫날, 쉬어 가요 · Day off"), ("1/2 토 Sat", "묻고 부탁하기 · Do you / Can I have"), ("1/3 일 Sun", "마크쌤과 첫 대화, 자기소개 · First chat, intro")]
B = BEG["pat"]
BEG["cards"] = [
 (frame, "mon", dict(t="단어보다 ‘틀’부터", sub="틀 하나에 단어만 바꾸면 문장이 계속 생겨요.", l=[("I like", "coffee."), ("I like", "cats."), ("I like", "London."), ("I like", "K-dramas."), ("I like", "my job.")], end="이 키트에는 1월에 배울 틀<br>12가지를 미리 담았어요.")),
 (pat, "mon", B[0]), (pat, "mon", B[1]), (pat, "tue", B[2]), (pat, "tue", B[3]),
 (words, "tue", dict(t="우리 가족, 영어로", sub="I have a ___. 에 넣어서 말해 보세요.", l=[("mum", "엄마"), ("dad", "아빠"), ("husband", "남편"), ("wife", "아내"), ("son", "아들"), ("daughter", "딸"), ("sister", "언니 · 누나 · 여동생"), ("brother", "오빠 · 형 · 남동생"), ("grandma", "할머니"), ("grandad", "할아버지")], tip="미국에선 mom, 영국에선 mum! 마크쌤은 mum이라고 해요.", me="I have a ______.", hint="예: I have a sister. / I have two sons.")),
 (pat, "wed", X(2, "I + 동사", "저는 (매일) ~해요", [("저는 7시에 일어나요.", "I wake up at seven."), ("저는 커피를 마셔요.", "I drink coffee."), ("저는 버스로 출근해요.", "I go to work by bus."), ("저는 저녁을 만들어요.", "I cook dinner."), ("저는 11시에 자요.", "I go to bed at eleven.")], "영국에선 7시 30분을 half past seven이라고 해요.", "I ______ every day.", "매일 하는 일 하나를 넣어 보세요.")),
 (words, "wed", dict(t="내 하루를 말하는 동사", sub="I 뒤에 붙이면 바로 문장이 돼요.", l=[("wake up", "일어나다"), ("brush my teeth", "이를 닦다"), ("have breakfast", "아침을 먹다"), ("go to work", "출근하다"), ("have lunch", "점심을 먹다"), ("come home", "집에 오다"), ("cook dinner", "저녁을 만들다"), ("watch TV", "TV를 보다"), ("have a shower", "샤워하다"), ("go to bed", "자러 가다")], me="I wake up at ___. I go to bed at ___.", hint="일어나는 시간과 자는 시간을 넣어 보세요.")),
 (pat, "wed", X(2, "I don’t + 동사", "저는 ~ 안 해요", [("잘 모르겠어요.", "I don’t know."), ("이해가 안 돼요.", "I don’t understand."), ("저는 아침을 안 먹어요.", "I don’t eat breakfast."), ("저는 술을 안 마셔요.", "I don’t drink."), ("저는 일요일엔 일 안 해요.", "I don’t work on Sundays.")], "I don’t know.와 I don’t understand.는 수업에서 바로 쓸 수 있어요.", "I don’t ______.", "내가 안 하는 일 하나를 넣어 보세요.")),
 (pat, "wed", X(2, "I’m ___ing.", "저 지금 ~하는 중이에요", [("커피 마시는 중이에요.", "I’m having a coffee."), ("저녁 만드는 중이에요.", "I’m making dinner."), ("영어 공부하는 중이에요.", "I’m studying English."), ("지금 가요!", "I’m coming!"), ("(가게에서) 그냥 구경하는 중이에요.", "I’m just looking.")], "I’m just looking.은 여행 가서 가게에서 바로 쓰는 말이에요.", "I’m ______ing.", "지금 이 순간 하고 있는 일을 말해 보세요.")),
 (pat, "thu", X(2, "Let’s ___!", "우리 ~해요!", [("같이 먹어요!", "Let’s eat!"), ("가요!", "Let’s go!"), ("사진 찍어요!", "Let’s take a photo!"), ("커피 한잔해요.", "Let’s get a coffee."), ("내일 만나요.", "Let’s meet tomorrow.")], "같이 하자고 말할 때 제일 쉬운 말이에요.", "Let’s ______!", "가족이나 친구에게 같이 하자고 말해 보세요.")),
 (pat, "thu", X(2, "I need to ___.", "저 ~해야 해요", [("저 이제 가야 해요.", "I need to go now."), ("화장실에 가야 해요.", "I need to go to the toilet."), ("일하러 가야 해요.", "I need to go to work."), ("우유를 사야 해요.", "I need to buy some milk."), ("좀 쉬어야 해요.", "I need to rest.")], "자리에서 일어날 때는 앞에 Sorry를 붙이면 자연스러워요.", "I need to ______.", "오늘 꼭 해야 하는 일 하나!")),
 (pat, "thu", X(4, "I want to ___.", "저 ~하고 싶어요", [("런던에 가고 싶어요.", "I want to go to London."), ("영어로 말하고 싶어요.", "I want to speak English."), ("새 친구를 사귀고 싶어요.", "I want to make new friends."), ("커피 마시고 싶어요.", "I want to have a coffee."), ("일찍 자고 싶어요.", "I want to go to bed early.")], "want to 뒤에는 동사를 그대로 붙여요.", "I want to ______.", "2027년에 꼭 하고 싶은 일 하나!")),
 (pat, "sat", X(3, "Do you ___?", "~하세요? → Yes, I do. / No, I don’t.", [("커피 좋아하세요?", "Do you like coffee?"), ("아이 있으세요?", "Do you have kids?"), ("영어 공부하세요?", "Do you study English?"), ("차 드실래요?", "Do you want some tea?"), ("김치 좋아하세요?", "Do you like kimchi?")], "차를 권하는 말에는 Yes, please. / No, thank you.로 대답해요.", "Do you ______?", "마크쌤에게 물어보고 싶은 것 하나!")),
 (pat, "sat", X(3, "Can I have ___?", "~ 주세요 (주문할 때)", [("라떼 한 잔 주세요.", "Can I have a latte, please?"), ("물 좀 주세요.", "Can I have some water, please?"), ("메뉴판 주세요.", "Can I have the menu, please?"), ("영수증 주세요.", "Can I have the receipt, please?"), ("이걸로 주세요.", "Can I have this one, please?")], "끝에 please를 붙이면 영국에선 훨씬 공손하게 들려요.", "Can I have ____, please?", "제일 좋아하는 카페 메뉴를 넣어 보세요.")),
 (six, "sat", dict(t="질문은 이 6개로 시작해요", sub="물어볼 때 맨 앞에 오는 단어예요.", l=[("What", "뭐", "What’s your name?", "이름이 뭐예요?"), ("Who", "누구", "Who’s that?", "저 사람 누구예요?"), ("When", "언제", "When’s your birthday?", "생일이 언제예요?"), ("Where", "어디", "Where’s the toilet?", "화장실 어디예요?"), ("Why", "왜", "Why are you late?", "왜 늦었어요?"), ("How", "어떻게", "How are you?", "잘 지내요?")], end="What’s = What is, Where’s = Where is.<br>줄여 말하면 더 자연스러워요!")),
 (snd, "sun", dict(t="1주차에 만날 소리 4개", sub="지금은 단어와 뜻만 봐 두세요.", l=[("/æ/", "apple · cat · bag", "사과 · 고양이 · 가방"), ("/e/", "egg · bed · pen", "달걀 · 침대 · 펜"), ("/ɪ/", "sit · big · fish", "앉다 · 큰 · 물고기"), ("/ʌ/", "cup · bus · sun", "컵 · 버스 · 해")], end="소리는 글로 배우지 않아요.<br>1월에 마크쌤 목소리로 들어요!")),
 (helpc, "sun", 0),
 (talk, "sun", dict(t="마크쌤과 첫 대화", sub="대답을 내 이야기로 바꿔서 소리 내어 말해 보세요.", l=[("Hello! I’m Mark. What’s your name?", "Hi, Mark! I’m <mark>Jenny</mark>."), ("Where are you from?", "I’m from <mark>Busan</mark>."), ("Do you like coffee?", "Yes, I do. I like <mark>lattes</mark>."), ("Lovely to meet you!", "Lovely to meet you, too!")], end="지금까지 배운 말로 대화가 돼요!")),
 (intro, "sun", 0)]

MID["plan"] = [("12/28 월 Mon", "하는 일, 해 온 일 · I work / I’ve been ___ing"), ("12/29 화 Tue", "나를 더 말하기 · What I like most about ___"), ("12/30 수 Wed", "있었던 일 말하기 · The other day / At first"), ("12/31 목 Thu", "내 생각 말하기 · I think / To be honest"), ("1/1 금 Fri", "🎉 새해 첫날, 쉬어 가요 · Day off"), ("1/2 토 Sat", "예전, 기대 · I used to / looking forward to"), ("1/3 일 Sun", "마크쌤과 첫 대화, 자기소개 · First chat, intro")]
M = MID["pat"]
MID["cards"] = [
 (frame, "mon", dict(t="대답하고, 한 문장 더", sub="Do you like coffee? 에 어디까지 말할 수 있나요?", s=36, l=[("①", "Yes, I do."), ("② 이유", "It helps me wake up."), ("③ 예시", "I have two cups a day."), ("④ 속마음", "Actually, I can’t start without it."), ("⑤ 되묻기", "How about you?")], end="①에서 멈추지 않고<br>하나만 더 말하면 대화가 돼요.")),
 (pat, "mon", M[0]), (pat, "mon", M[1]),
 (words, "mon", dict(t="내 일을 말하는 표현", sub="직업 이름보다 ‘하는 일’을 말하면 대화가 이어져요.", s=33, l=[("I work in sales.", "영업 일을 해요"), ("I work in IT.", "IT 쪽에서 일해요"), ("I run a café.", "카페를 운영해요"), ("I teach children.", "아이들을 가르쳐요"), ("I work from home.", "재택근무를 해요"), ("I work part-time.", "파트타임으로 일해요"), ("I’m between jobs.", "새 일을 찾고 있어요"), ("I’m on parental leave.", "육아휴직 중이에요")], me="I ____. It’s ____, but I like it.", hint="예: I run a café. It’s hard work, but I like it.")),
 (pat, "tue", M[2]), (pat, "tue", M[3]),
 (six, "tue", dict(t="문장을 이어 주는 말 6개", sub="이 말을 꺼내면 한 문장 더 말하게 돼요.", l=[("because", "왜냐하면", "I walk because it’s fun.", "재미있어서 걸어요."), ("so", "그래서", "It rained, so I stayed in.", "비가 와서 집에 있었어요."), ("but", "하지만", "It’s hard, but I like it.", "힘들지만 좋아요."), ("actually", "사실은", "Actually, I’m quite shy.", "사실 저 수줍음이 꽤 많아요."), ("for example", "예를 들면", "For example, I love jazz.", "예를 들면 재즈를 좋아해요."), ("especially", "특히", "I love food, especially pasta.", "먹는 거 좋아해요, 특히 파스타요.")], end="오늘은 because 하나만<br>꼭 써 보세요!")),
 (pat, "wed", X(2, "The other day, I ___.", "며칠 전에 ~했어요", [("며칠 전에 옛 친구를 만났어요.", "The other day, I met an old friend."), ("며칠 전에 버스에 우산을 두고 내렸어요.", "The other day, I left my umbrella on the bus."), ("며칠 전에 새 카페에 가 봤어요.", "The other day, I tried a new café."), ("며칠 전에 정말 좋은 영화를 봤어요.", "The other day, I saw a really good film.")], "정확한 날짜를 몰라도 이야기를 시작할 수 있는 말이에요.", "The other day, I ______.", "한 문장 더! 그래서 기분이 어땠는지도 말해 보세요.", s=66)),
 (pat, "wed", X(2, "At first, ___.<br>But then ___.", "처음엔 ~했는데, 그러다 ~했어요", [("처음엔 떨렸는데, 그러다 편해졌어요.", "At first, I was nervous. But then I relaxed."), ("처음엔 별로였는데, 그러다 푹 빠졌어요.", "At first, I didn’t like it. But then I loved it."), ("처음엔 쉬웠는데, 그러다 어려워졌어요.", "At first, it was easy. But then it got hard."), ("처음엔 길을 잃었는데, 그러다 찾았어요.", "At first, I got lost. But then I found it.")], "두 문장만으로 이야기에 반전이 생겨요.", "At first, ____. But then ____.", "처음과 달라진 일 하나를 떠올려 보세요.", s=64)),
 (pat, "wed", X(2, "It turned out ___.", "알고 보니 ~였어요", [("결국 아주 잘됐어요.", "It turned out great."), ("알고 보니 문이 닫혀 있었어요.", "It turned out it was closed."), ("알고 보니 우리는 이웃이었어요.", "It turned out we were neighbours."), ("알고 보니 제가 틀렸어요.", "It turned out I was wrong."), ("알고 보니 공짜였어요.", "It turned out it was free.")], "영국에선 이웃을 neighbour라고 써요. u가 들어가요!", "It turned out ______.", "한 문장 더! 원래는 어떻게 생각했는지도 말해 보세요.")),
 (pat, "thu", X(3, "I think ___ because ___.", "~인 것 같아요, ~니까요", [("걷기가 최고예요. 공짜니까요.", "I think walking is best because it’s free."), ("겨울이 좋아요. 아늑하니까요.", "I think winter is nice because it’s cosy."), ("이 앱은 좋아요. 간단하니까요.", "I think this app is good because it’s simple."), ("기차가 좋아요. 편하니까요.", "I think trains are great because they’re easy.")], "생각 뒤에 이유 하나만 붙여도 훨씬 또렷하게 들려요.", "I think ____ because ____.", "요즘 제일 좋아하는 것과 이유를 말해 보세요.", s=62)),
 (pat, "thu", X(3, "To be honest, ___.", "솔직히 말하면 ~예요", [("솔직히 저 좀 피곤해요.", "To be honest, I’m a bit tired."), ("솔직히 안 좋아해요.", "To be honest, I don’t like it."), ("솔직히 깜빡했어요.", "To be honest, I forgot."), ("솔직히 집에 있는 게 더 좋아요.", "To be honest, I’d rather stay in."), ("솔직히 생각보다 좋았어요.", "To be honest, it was better than I thought.")], "a bit을 넣으면 솔직한 말도 부드럽게 들려요.", "To be honest, ______.", "한 문장 더! 왜 그런지도 살짝 말해 보세요.")),
 (pat, "thu", X(3, "It depends on ___.", "~에 따라 달라요", [("날씨에 따라 달라요.", "It depends on the weather."), ("그날그날 달라요.", "It depends on the day."), ("제 기분에 따라 달라요.", "It depends on my mood."), ("가격에 따라 달라요.", "It depends on the price."), ("누구와 있는지에 따라 달라요.", "It depends on who I’m with.")], "네, 아니요로 답하기 어려울 때 쓰기 좋은 말이에요.", "It depends on ______.", "질문: Do you cook at home? 한 문장 더 붙여 대답해 보세요.")),
 (pat, "sat", X(3, "I used to ___,<br>but now ___.", "예전엔 ~했는데, 지금은 ~해요", [("예전엔 수줍음이 많았는데, 지금은 말이 많아요.", "I used to be shy, but now I talk a lot."), ("예전엔 운전했는데, 지금은 걸어요.", "I used to drive, but now I walk."), ("예전엔 커피를 싫어했는데, 지금은 좋아해요.", "I used to hate coffee, but now I love it."), ("예전엔 늦게 잤는데, 지금은 안 그래요.", "I used to stay up late, but now I don’t.")], "지금은 안 하는 예전 습관을 말할 때 써요.", "I used to ____, but now ____.", "10년 전의 나와 지금의 나, 뭐가 달라졌나요?", s=64)),
 (pat, "sat", X(4, "I’m looking forward to ___.", "~가 정말 기대돼요", [("주말이 기대돼요.", "I’m looking forward to the weekend."), ("첫 수업이 기대돼요.", "I’m looking forward to the first class."), ("여행이 기대돼요.", "I’m looking forward to my trip."), ("마크쌤 만나는 게 기대돼요.", "I’m looking forward to meeting Mark.")], "to 뒤에 행동이 오면 -ing를 붙여요. (meeting)", "I’m looking forward to ____.", "2027년에 기대되는 일 하나! 이유도 한 문장 더.", s=62)),
 (words, "sat", dict(t="대화를 이어 주는 되묻기", sub="내 이야기를 했다면 이제 상대에게 공을 넘겨요.", s=33, l=[("How about you?", "당신은요?"), ("What’s it like?", "그건 어때요?"), ("How long have you …?", "~한 지 얼마나 됐어요?"), ("What made you start?", "어떻게 시작하게 됐어요?"), ("How did it go?", "어떻게 됐어요?"), ("What do you mean?", "어떤 의미예요?"), ("Really? How come?", "정말요? 어쩌다가요?"), ("Tell me more!", "더 얘기해 주세요!")], end="대답 하나, 한 문장 더,<br>그리고 질문 하나!")),
 (snd, "sun", dict(t="1주차에 배울 말하기 습관", sub="하루에 하나씩, 자연스럽게 말하는 법을 배워요.", ns=36, s=33, l=[("월", "I’m Jenny, <mark>and</mark> I work in IT.", "두 문장을 and로 이어 말하기"), ("화", "I’ve <mark>been living</mark> here for years.", "단어와 단어를 붙여 말하기"), ("수", "What I like <mark>MOST</mark> is the food.", "중요한 단어에 힘주기"), ("목", "I’m the kind of person <mark>/</mark> who …", "긴 문장을 끊어 말하기")], end="소리는 글로 배우지 않아요.<br>1월에 마크쌤 목소리로 들어요!")),
 (helpc, "sun", 0),
 (talk, "sun", dict(t="마크쌤과 첫 대화", sub="대답하고 한 문장 더! 내 이야기로 바꿔 말해 보세요.", l=[("Hello, I’m Mark. What do you do?", "I work <mark>in marketing</mark>. It’s <mark>busy, but I like it</mark>."), ("How long have you been learning English?", "<mark>For about a year</mark>. I want to <mark>travel more</mark>."), ("What do you like most about your city?", "What I like most is <mark>the food</mark>. How about you?")], end="마지막에 되묻기까지 하면 완벽해요!")),
 (intro, "sun", 0)]

EN = {'일주일, 이렇게 해요': 'Your week: say it from the Korean, say it 3 times, make it yours', '단어보다 ‘틀’부터': 'Sentence patterns before words', '우리 가족, 영어로': 'My family', '내 하루를 말하는 동사': 'Verbs for my day', '질문은 이 6개로 시작해요': '6 question words', '1주차에 만날 소리 4개': '4 sounds in Week 1', '막힐 때 살려 주는 말 6개': '6 phrases for when you’re stuck', '마크쌤과 첫 대화': 'First chat with Mark', '내 자기소개 만들기': 'Build your introduction', '대답하고, 한 문장 더': 'Answer, then add one more sentence', '내 일을 말하는 표현': 'Talking about your work', '문장을 이어 주는 말 6개': '6 linking words', '대화를 이어 주는 되묻기': 'Follow-up questions', '1주차에 배울 말하기 습관': 'Speaking habits in Week 1: linking, stress, pausing', '생각할 시간을 버는 말 6개': '6 phrases that buy you time'}
def bilingual(h):  # short English line under Korean headings, so Mark can follow (Joy)
    for k, v in EN.items(): h = h.replace(k + "</h2>", f'{k}</h2><div style="font-size:27px;color:#2F7D47;margin-top:4px">{v}</div>')
    return h.replace("내 차례! 내 이야기로 바꿔 말해 보세요", "내 차례! 내 이야기로 바꿔 말해 보세요 · Your turn")
def shot(a):
    html, png = a
    with tempfile.TemporaryDirectory() as t:
        p = t + "/a.html"; open(p, "w", encoding="utf8").write(f'<!doctype html><meta charset="utf-8"><style>{CSS}</style><div class="pg">{html}</div>')
        subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--allow-file-access-from-files", f"--user-data-dir={t}/u", "--window-size=1080,1350", f"--screenshot={png}", "file://" + p], check=True, capture_output=True, timeout=60)
jobs = []
for L in (BEG, MID):
    d = f'{OUT}/예습키트_{L["name"]}'; os.makedirs(d, exist_ok=True)
    P = [cover(L), plan(L)] + [f(L, i, d, x) for i, (f, d, x) in enumerate(L["cards"], 3)]; assert len(P) == N, len(P)
    jobs += [(bilingual(h), f'{d}/{L["name"]}_{i:02d}.png') for i, h in enumerate(P, 1)]
with ThreadPoolExecutor(4) as ex: list(ex.map(shot, jobs))
print(len(jobs), "cards")
