# 틈틈이 영어 노트 · 중급 (Joy, 12 Dec 2026: "중급버전도 만들어줘"). Content only; make_note_kit_intermediate.py swaps it into
# make_note_kit.py's layout. British, Mark's way: full forms (going to, should have), no gonna. 🗣 = Korean pronunciation.
PR = {
"I called.": "아이 콜-드", "I should have called.": "아이 슈드 해브 콜-드", "I could have called.": "아이 쿠드 해브 콜-드",
"I might have called.": "아이 마잇 해브 콜-드", "I must have called.": "아이 머스트 해브 콜-드", "I shouldn’t have called.": "아이 슈든트 해브 콜-드",
"Could you": "쿠드 유", "Would you mind": "우드 유 마인드", "Do you know": "두 유 노우", "Is it OK if": "이즈 잇 오우케이 이프", "I was wondering": "아이 워즈 원더링", "Have you ever": "해브 유 에버",
"Could you say that again?": "쿠드 유 세이 댓 어겐?", "Would you mind waiting a moment?": "우드 유 마인드 웨이팅 어 모우먼트?",
"Do you know where the lift is?": "두 유 노우 웨어 더 리프트 이즈?", "Is it OK if I sit here?": "이즈 잇 오우케이 이프 아이 싯 히어?",
"I was wondering if you’re free.": "아이 워즈 원더링 이프 유어 프리-", "Have you ever been to London?": "해브 유 에버 빈 투 런던?",
"thrilled": "쓰릴드", "delighted": "딜라이티드", "chuffed": "처프트", "over the moon": "오우버 더 문-", "content": "컨텐트",
"overwhelmed": "오우버웰름드", "burnt out": "번-트 아웃", "fed up": "페드 업", "knackered": "내커드", "gutted": "거티드",
"made my day": "메이드 마이 데이", "in a good mood": "인 어 굿 무-드", "can’t complain": "칸-트 컴플레인", "all good": "올- 굿", "relieved": "릴리-브드",
"not in the mood": "낫 인 더 무-드", "on edge": "온 엣지", "under the weather": "언더 더 웨더", "a bit off": "어 빗 오프", "can’t be bothered": "칸-트 비 바더드",
"Shall we say half six?": "샬 위 세이 하-프 식스?", "I’m running a bit late.": "아임 러닝 어 빗 레잇", "Could we push it back?": "쿠드 위 푸시 잇 백?", "I’m free after five.": "아임 프리- 아-프터 파이브",
"I’ve been meaning to call you.": "아이브 빈 미-닝 투 콜- 유", "I’ve been meaning to start running.": "아이브 빈 미-닝 투 스타-트 러닝",
"I’ve been meaning to ask you something.": "아이브 빈 미-닝 투 아-스크 유 섬띵", "I’ve been meaning to tidy my room.": "아이브 빈 미-닝 투 타이디 마이 룸-",
"It’s not that I’m busy, it’s just that I’m tired.": "잇츠 낫 댓 아임 비지, 잇츠 저스트 댓 아임 타이어드",
"It’s not that I don’t like it, it’s just that it’s expensive.": "잇츠 낫 댓 아이 돈트 라익 잇, 잇츠 저스트 댓 잇츠 익스펜시브",
"It’s not that it’s hard, it’s just that it takes time.": "잇츠 낫 댓 잇츠 하-드, 잇츠 저스트 댓 잇 테익스 타임",
"It’s not that I forgot, it’s just that I was late.": "잇츠 낫 댓 아이 퍼갓, 잇츠 저스트 댓 아이 워즈 레잇",
"The thing is, I’ve never done this before.": "더 띵 이즈, 아이브 네버 던 디스 비포-", "The thing is, I can’t make it on Friday.": "더 띵 이즈, 아이 칸-트 메익 잇 온 프라이데이",
"The thing is, it’s not my decision.": "더 띵 이즈, 잇츠 낫 마이 디시젼", "The thing is, I really want to try.": "더 띵 이즈, 아이 리-얼리 원트 투 트라이",
"I used to drink coffee every day.": "아이 유-스트 투 드링크 커피 에브리 데이", "I used to be shy.": "아이 유-스트 투 비 샤이",
"I’m used to getting up early.": "아임 유-스트 투 게팅 업 어-리", "I’m getting used to speaking English.": "아임 게팅 유-스트 투 스피-킹 잉글리시"}
TAG = "틈틈이 영어 노트 · 중급"
P = []
P.append((0, '<div class="cover"><div class="kick">한 단계 더, 시간 날 때 한 장씩 ✏️</div><h1>틈틈이<br><em>영어 노트</em> 중급</h1>'
             '<div class="big">a little longer, a little more natural.</div><div class="list">'
             + "".join(f"<div><span>{i:02d}</span>{t}</div>" for i, t in [(2, "했어야 했는데… should have · must have"), (3, "부드럽게 묻는 6가지 시작"),
                 (4, "기분 단어 ① 진짜 기쁠 때 · 지칠 때"), (5, "기분 표현 ② 기분 좋을 때 · 별로일 때"), (6, "약속 잡기, 영국식으로"),
                 (7, "I’ve been meaning to ___"), (8, "It’s not that ___, it’s just that ___"), (9, "The thing is, ___"), (10, "I used to ___ · I’m used to ___ing")])
             + "</div></div>", None))
LAD = [("전화했어.", "I", "", "called."), ("전화했어야 했는데.", "I", "should have", "called."), ("전화할 수도 있었는데.", "I", "could have", "called."),
       ("전화했을지도 몰라.", "I", "might have", "called."), ("전화했던 게 분명해.", "I", "must have", "called."), ("전화하지 말 걸 그랬어.", "I", "shouldn’t have", "called.")]
COL = ["", "#CFE2FA", "#CDEFD9", "#E2D9FB", "#FFE3A8", "#FAD3DA"]
Q = [("Could you", "~해 주실래요?", "Could you say that again?", "다시 한번 말해 주실래요?"), ("Would you mind", "~해도 괜찮을까요?", "Would you mind waiting a moment?", "잠깐 기다려 주실 수 있을까요?"),
     ("Do you know", "혹시 아세요?", "Do you know where the lift is?", "엘리베이터가 어디 있는지 아세요?"), ("Is it OK if", "~해도 돼요?", "Is it OK if I sit here?", "여기 앉아도 될까요?"),
     ("I was wondering", "혹시 ~일까 해서요", "I was wondering if you’re free.", "혹시 시간 되시나 해서요."), ("Have you ever", "~해 본 적 있어요?", "Have you ever been to London?", "런던 가 본 적 있어요?")]
FEEL1 = ("진짜 기쁠 때 🎉", "#FFF4E3", [("thrilled", "너무 신난"), ("delighted", "정말 기쁜"), ("chuffed", "뿌듯하고 기쁜"), ("over the moon", "날아갈 듯한"), ("content", "만족스러운")],
         "지칠 때 🫠", "#EAF2FB", [("overwhelmed", "벅찬, 버거운"), ("burnt out", "번아웃 된"), ("fed up", "지긋지긋한"), ("knackered", "완전 녹초"), ("gutted", "너무 속상한")])
FEEL2 = ("기분 좋을 때 🌤", "#EAF6EF", [("made my day", "덕분에 최고의 하루"), ("in a good mood", "기분 좋은"), ("can’t complain", "그럭저럭 좋아"), ("all good", "다 괜찮아"), ("relieved", "한시름 놓은")],
         "별로일 때 🌧", "#FDECEE", [("not in the mood", "내킬 기분 아닌"), ("on edge", "예민한"), ("under the weather", "몸이 좀 안 좋은"), ("a bit off", "좀 이상한"), ("can’t be bothered", "귀찮은")])
SCHED = [("Shall we say <b>half six</b>?", "6시 반 어때요? (half six = 6:30)"), ("I’m running <b>a bit late</b>.", "조금 늦을 것 같아요."),
         ("Could we <b>push it back</b>?", "조금 미룰 수 있을까요?"), ("I’m free <b>after five</b>.", "다섯 시 이후엔 괜찮아요.")]
PATTERNS = [
 (3, "계속 하려고 했는데… 아직 못 했어요", "I’ve been meaning<br>to <em>___</em>", "마음은 있었는데 미루고 있던 일", [
    ("I’ve been meaning to <b>call you</b>.", "계속 전화하려고 했어요."), ("I’ve been meaning to <b>start running</b>.", "달리기 시작하려고 계속 마음먹고 있었어."),
    ("I’ve been meaning to <b>ask you something</b>.", "뭐 하나 물어보려고 했어요."), ("I’ve been meaning to <b>tidy my room</b>.", "방 정리하려고 계속 생각만 했어.")], "새해 다짐할 때 딱! 🐑"),
 (4, "~라서가 아니라, 그냥 ~라서", "It’s not that ___,<br>it’s just that <em>___</em>", "거절하거나 이유를 부드럽게 말할 때", [
    ("It’s not that <b>I’m busy</b>, it’s just that <b>I’m tired</b>.", "바빠서가 아니라, 그냥 피곤해서요."),
    ("It’s not that <b>I don’t like it</b>, it’s just that <b>it’s expensive</b>.", "싫어서가 아니라, 그냥 비싸서요."),
    ("It’s not that <b>it’s hard</b>, it’s just that <b>it takes time</b>.", "어려워서가 아니라, 그냥 시간이 걸려서요.")], "말이 길어도 리듬은 ‘낫 댓 ~ 저스트 댓’!"),
 (1, "사실은요… 본론 꺼낼 때", "The thing is, <em>___</em>", "말하기 어려운 이야기를 시작하는 한마디", [
    ("The thing is, <b>I’ve never done this before</b>.", "사실은, 이거 처음 해 봐요."), ("The thing is, <b>I can’t make it on Friday</b>.", "사실은, 금요일에 못 갈 것 같아요."),
    ("The thing is, <b>it’s not my decision</b>.", "사실은, 제가 정할 수 있는 게 아니에요."), ("The thing is, <b>I really want to try</b>.", "사실은, 정말 해 보고 싶어요.")], "The thing is, 다음에 살짝 쉬고 말해요 ⏸"),
 (2, "예전엔 ~했어 · ~에 익숙해", "I <em>used to</em> ___<br>I’m <em>used to</em> ___ing", "똑같이 생겼지만 뜻이 달라요", [
    ("I <b>used to</b> drink coffee every day.", "예전엔 매일 커피를 마셨어요."), ("I <b>used to</b> be shy.", "예전엔 수줍음이 많았어요."),
    ("I’m <b>used to</b> getting up early.", "일찍 일어나는 데 익숙해요."), ("I’m <b>getting used to</b> speaking English.", "영어로 말하는 데 익숙해지고 있어요.")], "Yes! I’m getting used to it 🐻 Keep going!"),
]
TIPS = {"ladder": "마크쌤은 should’ve 대신 should have, 또박또박 🇬🇧",
        "q": None, "f1": None, "f2": None,
        "sched": "half six = 6시 반 (영국식) · six thirty도 OK"}
