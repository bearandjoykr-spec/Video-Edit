# Joy, 26 Dec 2026: "설명은 정말 필요한 데만." Joy speaks only for a real Korean trap (sound, grammar, meaning),
# the first time an activity appears, dialogue lines and homework. Everything else is a card or gone.
# trim(DAYS, rules, keep): rules[day] = {start of Joy's line: card (ko, en) or None}.
# keep=True leaves the removed cut's number unused ("X"), so filmed cuts keep their numbers.
def trim(DAYS, rules, keep):
    for d, rs in enumerate(rules):
        for start, card in rs.items():
            hits = [(s[1], i) for s in DAYS[d]["sections"] for i, it in enumerate(s[1]) if it[0] == "J" and it[1].startswith(start)]
            assert len(hits) == 1, (d, start, len(hits))
            lst, i = hits[0]
            lst[i:i + 1] = ([("X", "")] if keep else []) + ([("C",) + card] if card else [])
    for day in DAYS[:4]:                       # more speaking time: the role-play plays twice (same footage)
        items = day["sections"][6][1]
        i = max(k for k, it in enumerate(items) if it[0] == "M")
        items.insert(i + 1, ("C", "🔁 역할극 한 번 더! (편집: 바로 위 마크쌤 컷을 한 번 더 재생)", "🔁 Role-play once more! (editor: replay Mark's cut above)"))
_HW = ("✏️ 숙제는 밤 9시까지 내 숙제방에 · 바쁜 날은 다음 날까지", "✏️ Homework by 9 pm in your homework room (next day is OK)")
_BYE = ("👍 다 봤으면 응원방에 이모티콘 꾹!", "👍 Tap an emoji in the cheer room!")
_LINE = ("🗣 한 줄씩 → 한 번에 → 내 이야기", "🗣 Line by line → all at once → your story")
_R1 = ("1바퀴 🔄 마크쌤 따라 하기", "Round 1 🔄 Repeat after Mark")
B_TRIM = [
 {"오늘의 영국식 한 끗!": None, "빈칸만 바꿔": _R1, "영어 모임에 처음 간 날": ("📍 영어 모임에 처음 간 날", "📍 Your first day at an English meetup"),
  "마크쌤의 1분 영국 이야기!": ("🇬🇧 다 못 알아들어도 괜찮아요. 자막 보면서 편하게!", "🇬🇧 You don't need every word. Relax and read the subtitles."),
  "오늘의 이어 말하기!": _LINE, "숙제는 밤 9시까지": _HW},
 {"영국 드라마에서 flat": None, "in이 두 번!": ("I live **in** a flat **in** Seoul.", "I live **in** a flat **in** Seoul."),
  "Where are you from? 은": ("Where are you from? 어디 출신이에요? · Where do you live? 어디 살아요?", "Meaning of the two questions"),
  "마크쌤의 영국 이야기!": None, "어제 문장 + 오늘 문장!": _LINE, "숙제는 밤 9시까지": _HW, "응원방에 이모티콘": _BYE},
 {"ship은 배": ("ship 배 🚢 · sheep 양 🐑", "ship 🚢 · sheep 🐑"), "\"I like it very much\"": None, "월요일 싫은 건": None,
  "Do you like ___? 는": ("Do you like ___? ___ 좋아해요? → I love ___. / I don't like ___.", "Do you like ___? → I love ___. / I don't like ___."),
  "영국 하면 역시": None, "좋은 일에도": None, "숙제는 밤 9시까지": _HW, "응원방에 이모티콘": _BYE},
 {"I have도 맞는": ("I have도 맞아요 ⭕ 뜻은 똑같아요", "'I have' is right too ⭕ Same meaning"), "I've got a question!": ("I've got a question! 질문 있어요!", "I've got a question!"),
  "영국 사람들은 I've got을": None, "영국은 카페에도": None, "응원방에 이모티콘": _BYE}]
I_TRIM = [
 {"\"I'm Jenny.\" 하고": None, "work as a도": None, "I really like tea도": None, "첫 바퀴는 따라": _R1,
  "퇴근 후 모임": ("📍 퇴근 후 모임, 처음 만난 두 사람", "📍 An after-work event: two people meet for the first time"),
  "듣기 전에 질문": ("❓ 영국 사람은 처음 만나면 무슨 이야기부터 할까요?", "❓ What do British people talk about first?"),
  "마라톤을": None, "이제 길게 말해": _LINE, "숙제는 밤 9시까지": _HW},
 {"learning English도": None, "'오랫동안'은": None, "learning to swim은": None,
  "How long have you been": ("How long have you been ___ing? ___한 지 얼마나 됐어요? · 대답 + 한 문장 더", "How long have you been ___ing? · Answer + one more sentence"),
  "런던 버스 정류장": ("📍 런던 버스 정류장, 버스가 안 와요", "📍 A bus stop in London. The bus is late."),
  "오늘의 질문!": ("❓ 누가 새치기를 하면 영국 사람은 뭐라고 할까요?", "❓ What do Brits say when someone jumps the queue?"),
  "queue는": ("queue 줄 🗣 큐- (미국: line)", "queue (US: line)"), "숙제는 밤 9시까지": _HW, "응원방에 이모티콘": _BYE},
 {"답이 동작이면": ("답이 동작이면 -ing: is stay**ing** at home", "Action → -ing: is stay**ing** at home"), "반대로 별로일": None, "주말에 제일": None,
  "What do you like most": ("What do you like most about ___? ___에서 뭐가 제일 좋아요? · 대답 + 왜 좋은지", "What do you like most about ___? · Answer + why"),
  "런던에 온 지": ("📍 런던에 온 지 얼마 안 된 조이, 동료 마크", "📍 Joy is new in London; Mark is a colleague"),
  "오늘의 질문!": ("❓ 영국 사람의 not bad, 좋다는 뜻? 나쁘다는 뜻?", "❓ British 'not bad': good or bad?"),
  "\"Mmm": None, "숙제는 밤 9시까지": _HW, "응원방에 이모티콘": _BYE},
 {"성격을": None, "앞부분은": None, "kind of 자리에": None, "who's는": ("who's = who is", "who's = who is"),
  "오늘의 한 문장 더": ("💡 한 문장 더 = 예를 들어 주기", "💡 One more sentence = give an example"),
  "친구 둘이": ("📍 주말여행, 계획형 vs 즉흥형", "📍 A weekend trip: planner vs go-with-the-flow"),
  "오늘의 질문!": ("❓ 마크쌤은 우유를 먼저 넣을까요, 나중에 넣을까요?", "❓ Does Mark put the milk in first or last?"),
  "우리 탕수육": ("🫖 우유 먼저 vs 차 먼저 = 🇰🇷 부먹 vs 찍먹", "🫖 Milk first vs tea first = Korea's sauce debate"), "숙제는 밤 9시까지": _HW}]
