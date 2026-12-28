"""성인 영유 1기 · 4주 소개 카드 (Joy, 27 Dec 2026): only shows what we will be saying over the 4 weeks. Not homework: no 예습, no dates,
no "week N" (the curriculum will change), no blanks or repeat-three-times. Message: English is for using, not studying. 22 cards per class,
Beginner / Intermediate in English plus a short English line so Mark can read them. Replaces the one-week prep kit.
Usage: python3 make_intro_4weeks.py <out folder>  -> <out>/4주소개_Beginner, <out>/4주소개_Intermediate"""
import os, sys, subprocess, tempfile
from concurrent.futures import ThreadPoolExecutor
R = os.path.abspath(os.path.join(os.path.dirname(__file__), "../..")); OUT = sys.argv[1]; N = 22
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"; F = "file://" + R + "/remotion/public/fonts"
C5 = ["#EF8A92", "#F2B935", "#6CC07A", "#5B97E8", "#A287E8"]; SOFT = ["#F9D3D6", "#FCE6AE", "#CFEFCB", "#D6E4FB", "#E3DAFA"]
CSS = f"""@font-face{{font-family:Jua;src:url({F}/Jua-Regular.ttf)}}@font-face{{font-family:P;font-weight:500;src:url({F}/Pretendard-Bold.woff2)}}
@font-face{{font-family:P;font-weight:700;src:url({F}/Pretendard-ExtraBold.woff2)}}@font-face{{font-family:P;font-weight:900;src:url({F}/Pretendard-Black.woff2)}}
*{{box-sizing:border-box}}body{{margin:0}}.pg{{width:1080px;height:1350px;background:#FBF7EE;color:#2F3B2E;font-family:P,'Apple Color Emoji';font-weight:700;position:relative;overflow:hidden;word-break:keep-all;padding:64px 76px;display:flex;flex-direction:column;gap:30px}}
.top{{display:flex;justify-content:space-between;align-items:center;font-size:25px;color:#5A6659}}.pill{{background:#2F3B2E;color:#FBF7EE;border-radius:99px;padding:9px 24px}}
h1,h2{{font-family:Jua,'Apple Color Emoji';font-weight:400;margin:0;line-height:1.2}}h2{{font-size:72px}}.e{{font-size:30px;color:#2F7D47;margin-top:10px}}.s{{font-size:30px;line-height:1.5;color:#5A6659;margin-top:10px}}
.ko{{font-size:28px;font-weight:500;color:#5A6659}}.b{{flex:1;display:flex;flex-direction:column;gap:20px}}.c{{flex:1;border-radius:32px;padding:0 42px;display:flex;flex-direction:column;justify-content:center}}
.use{{background:#2F3B2E;color:#FBF7EE;border-radius:28px;padding:30px 40px;font-family:Jua,'Apple Color Emoji';font-weight:400;font-size:42px;line-height:1.4}}
.g{{flex:1;display:grid;grid-template-columns:1fr 1fr;grid-auto-rows:1fr;gap:18px}}.g>div{{background:#fff;border-radius:28px;padding:0 32px;display:flex;flex-direction:column;justify-content:center}}"""
def top(L, i): return f'<div class="top"><span class="pill">{L["n"]} · 4주 소개</span><span>{i:02d} / {N}</span></div>'
def head(t, e, s=""): return f'<div><h2>{t}</h2><div class="e">{e}</div>' + (f'<div class="s">{s}</div>' if s else "") + "</div>"
use = lambda s: f'<div class="use">{s}</div>'
def cover(L, i):
    bl = "".join(f'<div style="width:96px;height:96px;border-radius:24px;background:{c};color:#fff;font:400 62px Jua;display:flex;align-items:center;justify-content:center;transform:rotate({r}deg)">{t}</div>' for t, c, r in zip("어른이영유", C5, (-5, 4, -3, 5, -4)))
    return (f'<div style="position:absolute;right:-170px;top:-150px;width:560px;height:560px;border-radius:50%;background:{L["c"]}"></div><div style="position:absolute;left:-120px;top:1010px;width:230px;height:230px;border-radius:50%;background:#F9D3D6"></div>'
            f'<div class="top" style="position:relative;margin-top:24px;justify-content:flex-start;gap:14px"><span class="pill" style="font-weight:900">BEAR &amp; JOY</span><span style="color:#2F3B2E">1기 {L["n"]}</span></div><div style="display:flex;gap:10px;margin-top:70px">{bl}</div>'
            f'<h1 style="font-size:104px">공부하는 영어 말고,<br>쓰는 영어</h1><div class="e" style="font-size:36px;margin:0">English is for using, not studying.</div><div style="font-size:37px;line-height:1.6;margin-top:16px">4주 동안 우리가 쓰게 될 말들을 소개할게요.<br>외우지 않아도 돼요. 편하게 구경하세요 🐻</div>')
def why(L, i):
    col = lambda t, bg, X, m: f'<div class="c" style="background:{bg};gap:16px"><div style="font:400 44px Jua">{t}</div>' + "".join(f'<div style="font-size:36px">{m} {x}</div>' for x in X) + "</div>"
    return top(L, i) + head("영어는 쓰면서 늘어요", "You get better by using it") + f'<div class="b">{col("걱정하지 마세요", "#fff", ["단어 시험 없어요", "문법 문제 안 풀어요", "완벽한 문장 필요 없어요"], "🙅")}{col("우리는 이렇게 해요", "#CFEFCB", ["마크 티쳐 말을 듣고", "내 이야기로 말하고", "틀려도 계속 이야기해요", "하루 한 번, 내 이야기를 짧게 녹음해요"], "💬")}</div>' + use("아는 영어를 꺼내 쓰는 4주,<br>조이쌤과 마크 티쳐가 함께해요.")
def topics(L, i):
    b = "".join(f'<div class="c" style="background:{SOFT[n]}"><div style="font:400 50px Jua">{k}</div><div style="font-size:30px;color:#2F7D47;margin-top:4px">{e}</div></div>' for n, (k, e) in enumerate(L["topics"]))
    return top(L, i) + head("이런 이야기를 하게 돼요", "What we’ll talk about") + f'<div class="b">{b}</div>' + use("전부 나에 대한 이야기예요.")
def yours(L, i):  # levels differ: Mark's voice feedback is fitted to each person (Joy)
    c = lambda bg, h, x: f'<div class="c" style="background:{bg}"><div style="font:400 46px Jua">{h}</div><div style="font-size:34px;line-height:1.5;margin-top:10px">{x}</div></div>'
    return top(L, i) + head("쉬워도, 어려워도 괜찮아요", "Feedback that fits you") + f'<div class="b">{c("#FCE6AE", "쉽게 느껴진다면", "마크 티쳐가 한 걸음 더 나아간<br>자연스러운 표현을 알려 드려요.")}{c("#F9D3D6", "어렵게 느껴진다면", "지금 할 수 있는 만큼만 말해도<br>마크 티쳐가 거기서부터 도와 드려요.")}{c("#D6E4FB", "마크 티쳐 음성 피드백 🎧", "사람마다 영어가 다 달라요.<br>마크 티쳐가 내 말을 듣고, 나에게 맞춰 답해 드려요.")}</div>' + use("제일 중요한 건<br>영어로 말하는 걸 즐기는 거예요.")
def say(p, k):
    t, e, l, u = p
    def f(L, i):
        b = "".join(f'<div class="c" style="background:#fff;border-left:14px solid {C5[(k + n) % 5]}"><div class="ko">{a}</div><div style="font-size:{44 if len(z) < 37 else 38}px;line-height:1.3;margin-top:6px">{z}</div></div>' for n, (a, z) in enumerate(l))
        return top(L, i) + head(t, e) + f'<div class="b">{b}</div>' + use(u)
    return f
def grid(t, e, s, l, u, fs=37):
    return lambda L, i: top(L, i) + head(t, e, s) + '<div class="g">' + "".join(f'<div><div style="font-size:{fs}px;line-height:1.25">{a}</div><div class="ko" style="margin-top:6px;font-size:26px">{k}</div></div>' for a, k in l) + "</div>" + use(u)
def culture(L, i):
    rows = [("인사할 때", "“밥 먹었어요?”", "“You alright?”"), ("처음 만났을 때", "나이, 고향 이야기", "날씨 이야기"), ("건물 1층은", "1층", "ground floor"), ("고마울 때", "“감사합니다!”", "“Cheers!”")]
    b = "".join(f'<div class="c" style="background:#fff"><div class="ko" style="font-size:26px">{t}</div><div style="display:flex;gap:20px;font-size:35px;margin-top:8px"><span style="flex:1">🇰🇷 {k}</span><span style="flex:1">🇬🇧 {u}</span></div></div>' for t, k, u in rows)
    return top(L, i) + head("영국과 한국, 이렇게 달라요", "Britain × Korea") + f'<div class="b">{b}</div>' + use("영국 사람 마크 티쳐, 한국 사람 조이쌤.<br>두 나라 이야기를 같이 들려드려요.")
def talk(l):
    def f(L, i):
        b = "".join(f'<div style="align-self:flex-start;background:#fff;border-radius:8px 28px 28px 28px;padding:16px 30px;max-width:88%"><div style="font-size:23px;color:#2F7D47">마크 티쳐 Mark</div><div style="font-size:35px;line-height:1.3">{q}</div></div><div style="align-self:flex-end;background:#CFEFCB;border-radius:28px 8px 28px 28px;padding:16px 30px;max-width:88%"><div style="font-size:23px;color:#2F7D47">나 You</div><div style="font-size:35px;line-height:1.3">{a}</div></div>' for q, a in l)
        return top(L, i) + head("마크 티쳐와 이런 대화를 해요", "Chatting with Mark") + f'<div class="b" style="justify-content:space-evenly">{b}</div>' + use("구경하는 대화가 아니라<br>내가 직접 하는 대화예요.")
    return f
def me(L, i):
    return top(L, i) + head("이렇게 나를 소개하게 돼요", "Introducing yourself") + f'<div class="c" style="background:#fff"><div style="font-size:{L["fs"]}px;line-height:1.6">{L["me"]}</div></div>' + use("4주 동안 나온 말들이 모이면<br>내 이야기가 돼요.")
def end(L, i):
    return (top(L, i) + '<div style="flex:1;display:flex;flex-direction:column;justify-content:center;gap:34px"><h1 style="font-size:100px">영어로 말하는 걸<br>즐겨요!</h1><div class="e" style="font-size:36px;margin:0">Enjoy speaking English.</div>'
            '<div style="font-size:39px;line-height:1.65">외우지 않아도 괜찮아요.<br>틀려도 괜찮아요.<br>즐겁게 말하다 보면 어느새 내 말이 돼요.</div></div>' + use("1월 4일, 첫 등원에서 만나요! 🐻<br>조이쌤 · 마크 티쳐"))

BEG = dict(n="Beginner", c="#A3B88C", fs=46, topics=[("나는 이런 사람이에요", "Me, my family, things I like"), ("나의 하루는 이래요", "My day"), ("묻고, 부탁하고, 주문해요", "Asking and ordering"), ("하고 싶은 게 있어요", "What I want to do")],
  me="Hello! I’m Jenny.<br>I’m from Busan. I live in Seoul.<br>I like coffee. I have two kids.<br>I want to go to London.<br>Lovely to meet you!")
BEG["cards"] = [
 ("나를 소개할 때", "I’m …", [("저는 제니예요.", "I’m Jenny."), ("저는 엄마예요.", "I’m a mum."), ("저는 커피를 정말 좋아해요.", "I’m a coffee lover.")], "이름만 말해도<br>대화는 시작돼요."),
 ("어디 사는지 말할 때", "I’m from … / I live in …", [("저는 부산 출신이에요.", "I’m from Busan."), ("저는 서울에 살아요.", "I live in Seoul."), ("저는 아파트에 살아요.", "I live in a flat.")], "여행지에서 제일 많이<br>듣는 질문의 대답이에요."),
 ("좋아하는 걸 말할 때", "I like … / I don’t like …", [("저는 고양이를 좋아해요.", "I like cats."), ("저는 오이를 안 좋아해요.", "I don’t like cucumbers."), ("저는 월요일을 안 좋아해요.", "I don’t like Mondays.")], "좋아하는 게 같으면<br>금방 친해져요."),
 ("우리 가족을 말할 때", "I have …", [("저는 아이가 둘 있어요.", "I have two kids."), ("저는 언니가 있어요.", "I have a sister."), ("저는 강아지가 있어요.", "I have a dog.")], "사진 한 장 보여 주면서<br>하기 좋은 말이에요."),
 ("나의 하루를 말할 때", "My day", [("저는 7시에 일어나요.", "I wake up at seven."), ("저는 버스로 출근해요.", "I go to work by bus."), ("저는 11시에 자요.", "I go to bed at eleven.")], "매일 하는 일이라<br>매일 쓸 수 있어요."),
 ("안 한다고 말할 때", "I don’t …", [("잘 모르겠어요.", "I don’t know."), ("저는 아침을 안 먹어요.", "I don’t eat breakfast."), ("저는 일요일엔 일 안 해요.", "I don’t work on Sundays.")], "모른다고 말하는 것도<br>훌륭한 대화예요."),
 ("지금 뭐 하는지 말할 때", "I’m …ing", [("커피 마시는 중이에요.", "I’m having a coffee."), ("지금 가요!", "I’m coming!"), ("그냥 구경하는 중이에요.", "I’m just looking.")], "가게 직원이 다가올 때도<br>한마디면 돼요."),
 ("같이 하자고 할 때", "Let’s …", [("같이 먹어요!", "Let’s eat!"), ("사진 찍어요!", "Let’s take a photo!"), ("커피 한잔해요.", "Let’s get a coffee.")], "오늘 가족에게<br>써도 되는 말이에요."),
 ("해야 할 일이 있을 때", "I need to …", [("저 이제 가야 해요.", "I need to go now."), ("우유를 사야 해요.", "I need to buy some milk."), ("좀 쉬어야 해요.", "I need to rest.")], "자리에서 일어날 때<br>자연스럽게 나와요."),
 ("물어보고 싶을 때", "Do you …?", [("커피 좋아하세요?", "Do you like coffee?"), ("아이 있으세요?", "Do you have kids?"), ("차 드실래요?", "Do you want some tea?")], "질문 하나면<br>대화가 이어져요."),
 ("주문하고 부탁할 때", "Can I have …?", [("라떼 한 잔 주세요.", "Can I have a latte, please?"), ("물 좀 주세요.", "Can I have some water, please?"), ("이걸로 주세요.", "Can I have this one, please?")], "카페에서도 식당에서도<br>이 한마디면 돼요."),
 ("하고 싶은 게 있을 때", "I want to …", [("런던에 가고 싶어요.", "I want to go to London."), ("새 친구를 사귀고 싶어요.", "I want to make new friends."), ("일찍 자고 싶어요.", "I want to go to bed early.")], "내 마음을<br>영어로 꺼내 보는 순간!"),
 grid("영국에선 이렇게 말해요", "British English", "", [("mum", "엄마"), ("flat", "아파트"), ("toilet", "화장실"), ("chips", "감자튀김"), ("biscuits", "비스킷, 쿠키"), ("queue", "줄, 줄 서다"), ("Lovely!", "좋아요!"), ("Cheers!", "고마워요!")], "영국 사람들이 진짜 쓰는 말을<br>마크 티쳐가 들려드려요.", 44),
 culture,
 grid("말이 막혀도 괜찮아요", "When you’re stuck", "", [("Sorry?", "네? (못 들었을 때)"), ("Slowly, please.", "천천히 말해 주세요."), ("Can you say<br>that again?", "다시 말해 줄래요?"), ("I don’t understand.", "이해가 안 돼요."), ("I don’t know.", "잘 모르겠어요."), ("How do you say it<br>in English?", "영어로 뭐라고 해요?")], "막히는 순간도 대화예요.<br>천천히 말해도 괜찮아요."),
 talk([("Hello! I’m Mark. What’s your name?", "Hi, Mark! I’m Jenny."), ("Where are you from?", "I’m from Busan."), ("Do you like coffee?", "Yes, I do. I like lattes.")]), me, end]

MID = dict(n="Intermediate", c="#AECCE6", fs=39, topics=[("나를 조금 더 길게 말해요", "Saying more about me"), ("있었던 일을 들려줘요", "Telling a story"), ("내 생각을 말해요", "Sharing my opinion"), ("계획과 꿈을 나눠요", "Plans and dreams")],
  me="Hello, I’m Jenny, and I work in marketing.<br>It’s busy, but I like it.<br>I’ve been doing yoga for two years.<br>It helps me sleep.<br>I used to be shy, but now I talk a lot.<br>I’m looking forward to meeting you all!")
MID["cards"] = [
 ("하는 일을 말할 때", "I’m …, and I work …", [("저는 제니이고, 마케팅 일을 해요.", "I’m Jenny, and I work in marketing."), ("저는 미나이고, 카페를 운영해요.", "I’m Mina, and I run a café."), ("저는 전업맘이에요.", "I’m a full-time mum.")], "이름에서 멈추지 않고<br>한마디 더 하게 돼요."),
 ("꾸준히 해 온 일을 말할 때", "I’ve been …ing for …", [("서울에 산 지 10년 됐어요.", "I’ve been living in Seoul for ten years."), ("여기서 일한 지 2년 됐어요.", "I’ve been working here for two years."), ("요가를 한 지 1년 됐어요.", "I’ve been doing yoga for a year.")], "내가 지나온 시간을<br>말할 수 있어요."),
 ("제일 좋은 점을 말할 때", "What I like most about …", [("제 일에서 제일 좋은 건 사람들이에요.", "What I like most about my job is the people."), ("서울에서 제일 좋은 건 음식이에요.", "What I like most about Seoul is the food."), ("겨울에 제일 좋은 건 눈이에요.", "What I like most about winter is the snow.")], "그냥 좋다는 말보다<br>훨씬 나다운 말이에요."),
 ("나는 이런 사람이라고 할 때", "I’m the kind of person who …", [("저는 뭐든지 계획하는 사람이에요.", "I’m the kind of person who plans everything."), ("저는 커피부터 마셔야 하는 사람이에요.", "I’m the kind of person who needs coffee first."), ("저는 영화 보면서 우는 사람이에요.", "I’m the kind of person who cries at films.")], "MBTI 이야기할 때도<br>딱 좋은 말이에요."),
 ("며칠 전 일을 꺼낼 때", "The other day, I …", [("며칠 전에 옛 친구를 만났어요.", "The other day, I met an old friend."), ("며칠 전에 새 카페에 가 봤어요.", "The other day, I tried a new café."), ("며칠 전에 정말 좋은 영화를 봤어요.", "The other day, I saw a really good film.")], "수다는 보통<br>이렇게 시작돼요."),
 ("반전이 있는 이야기를 할 때", "At first, … But then …", [("처음엔 떨렸는데, 그러다 편해졌어요.", "At first, I was nervous. But then I relaxed."), ("처음엔 별로였는데, 그러다 푹 빠졌어요.", "At first, I didn’t like it. But then I loved it."), ("처음엔 길을 잃었는데, 그러다 찾았어요.", "At first, I got lost. But then I found it.")], "두 문장이면<br>이야기가 재미있어져요."),
 ("내 생각을 말할 때", "I think … because …", [("겨울이 좋아요. 아늑하니까요.", "I think winter is nice because it’s cosy."), ("걷기가 최고예요. 공짜니까요.", "I think walking is best because it’s free."), ("기차가 좋아요. 편하니까요.", "I think trains are great because they’re easy.")], "정답은 없어요.<br>내 생각이면 충분해요."),
 ("솔직하게 말할 때", "To be honest, …", [("솔직히 저 좀 피곤해요.", "To be honest, I’m a bit tired."), ("솔직히 깜빡했어요.", "To be honest, I forgot."), ("솔직히 집에 있는 게 더 좋아요.", "To be honest, I’d rather stay in.")], "솔직한 한마디에<br>사이가 가까워져요."),
 ("그때그때 다를 때", "It depends on …", [("날씨에 따라 달라요.", "It depends on the weather."), ("제 기분에 따라 달라요.", "It depends on my mood."), ("누구와 있는지에 따라 달라요.", "It depends on who I’m with.")], "네, 아니요로 답하기<br>어려울 때 꺼내요."),
 ("예전과 지금이 다를 때", "I used to …, but now …", [("예전엔 수줍음이 많았는데, 지금은 말이 많아요.", "I used to be shy, but now I talk a lot."), ("예전엔 운전했는데, 지금은 걸어요.", "I used to drive, but now I walk."), ("예전엔 커피를 싫어했는데, 지금은 좋아해요.", "I used to hate coffee, but now I love it.")], "영어가 달라진 나도<br>이 말로 자랑해요."),
 ("기대되는 일이 있을 때", "I’m looking forward to …", [("주말이 기대돼요.", "I’m looking forward to the weekend."), ("여행이 기대돼요.", "I’m looking forward to my trip."), ("첫 수업이 기대돼요.", "I’m looking forward to the first class.")], "우리도 여러분을<br>기다리고 있어요!"),
 grid("영국에선 이렇게 말해요", "British English", "", [("I’m knackered.", "저 완전 지쳤어요."), ("I’m chuffed!", "저 정말 기뻐요!"), ("I’m gutted.", "저 너무 속상해요."), ("It’s so cosy.", "정말 아늑해요."), ("Fancy a cuppa?", "차 한잔할래요?"), ("Shall we say half six?", "6시 반 어때요?"), ("Lovely!", "좋아요!"), ("Cheers!", "고마워요!")], "영국 사람들이 진짜 쓰는 말을<br>마크 티쳐가 들려드려요.", 38),
 culture,
 grid("이런 말로 대화를 이어 가요", "Keeping it going", "", [("How about you?", "당신은요?"), ("What’s it like?", "그건 어때요?"), ("What made you start?", "어떻게 시작했어요?"), ("How did it go?", "어떻게 됐어요?"), ("Really? How come?", "정말요? 어쩌다가요?"), ("Tell me more!", "더 얘기해 주세요!")], "잘 말하는 것만큼<br>잘 물어보는 것도 대화예요."),
 grid("말이 막혀도 괜찮아요", "When you need a moment", "", [("Let me think.", "잠깐 생각해 볼게요."), ("How can I put it?", "뭐라고 말하면 좋을까요?"), ("What I mean is …", "제 말은요…"), ("It’s on the tip<br>of my tongue.", "생각이 날 듯 말 듯해요."), ("Could you say<br>that again?", "다시 말씀해 주시겠어요?"), ("What does that mean?", "그게 무슨 뜻이에요?")], "막히는 순간도 대화예요.<br>천천히 말해도 괜찮아요."),
 talk([("Hello, I’m Mark. What do you do?", "I work in marketing. It’s busy, but I like it."), ("What do you like most about your city?", "What I like most is the food."), ("What’s your favourite dish?", "It depends on the weather. How about you?")]), me, end]

def shot(a):
    html, png = a
    with tempfile.TemporaryDirectory() as t:
        p = t + "/a.html"; open(p, "w", encoding="utf8").write(f'<!doctype html><meta charset="utf-8"><style>{CSS}</style><div class="pg">{html}</div>')
        subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--hide-scrollbars", "--allow-file-access-from-files", f"--user-data-dir={t}/u", "--window-size=1080,1350", f"--screenshot={png}", "file://" + p], check=True, capture_output=True, timeout=60)
jobs = []
for L in (BEG, MID):
    d = f'{OUT}/4주소개_{L["n"]}'; os.makedirs(d, exist_ok=True)
    P = [cover, why, topics, yours] + [c if callable(c) else say(c, k) for k, c in enumerate(L["cards"])]; assert len(P) == N, len(P)
    jobs += [(f(L, i), f'{d}/{L["n"]}_{i:02d}.png') for i, f in enumerate(P, 1)]
with ThreadPoolExecutor(6) as ex: list(ex.map(shot, jobs))
print(len(jobs), "cards")
