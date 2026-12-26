# 중급반 (Intermediate) Week 1 scripts, v1 (26 Dec 2026). Same item format as week1_script_data.py.
# Follows the published 20-day table: "나를 길게 말해요".
# ⏸ = 2 s repeat · ⏳ = 5 s answer · ⏱ = 10 s answer (answer + one more sentence)
STEPS_KO = [("0 인사", "0:00–0:40", "인사 + 오늘의 순서 + 어제 복습(화~목)"),
            ("① 오늘의 표현", "0:40–1:25", "뜻, 쓰는 상황, 한국인이 자주 틀리는 곳"),
            ("② 자연스럽게 말하기", "1:25–2:20", "이어 말하기·연음·강세·끊어 읽기 중 하나 + 쉐도잉 3단계"),
            ("③ 🇬🇧 한 끗", "2:20–2:55", "교과서 영어 → 마크쌤 영어, 딱 하나"),
            ("④ 바꿔 말하기", "2:55–4:15", "두 바퀴: 따라 하기 → 내가 먼저 말하기"),
            ("⑤ 한 문장 더", "4:15–5:00", "마크쌤 질문에 대답 + 한 문장 더 (10초)"),
            ("⑥ 대화", "5:00–6:10", "실제 상황 대화 → 역할극"),
            ("⑦ 영국 이야기", "6:10–7:15", "질문을 먼저 듣고, 이야기 속에서 답 찾기"),
            ("⑧ 길게 말하기 + 숙제", "7:15–9:10", "한 줄씩 → 한 번에 → 내 이야기, 숙제")]
STEPS_EN = [("0 Hello", "0:00–0:40", "Hello + today's plan + review of yesterday (Tue–Thu)"),
            ("① Expression", "0:40–1:25", "Meaning, when to use it, the mistake Koreans often make"),
            ("② Sound natural", "1:25–2:20", "One of: linking with 'and', joined sounds, stress, pausing + 3-speed shadowing"),
            ("③ 🇬🇧 Twist", "2:20–2:55", "Textbook English → what Mark really says. Just one"),
            ("④ Swap", "2:55–4:15", "Two rounds: repeat → students say it first"),
            ("⑤ One more sentence", "4:15–5:00", "Mark asks; students answer + add one more sentence (10 s)"),
            ("⑥ Dialogue", "5:00–6:10", "A real situation → role-play"),
            ("⑦ British story", "6:10–7:15", "Hear the question first, then find the answer in the story"),
            ("⑧ Long talk + homework", "7:15–9:10", "Line by line → all at once → your story, homework")]
_SHADOW = ("C", "🔁 쉐도잉: ① 천천히 ② 보통 ③ 마크쌤 속도", "🔁 Shadowing: ① slow ② normal ③ Mark's speed")
_R2 = ("C", "2바퀴 🔄 한국어 보고 내가 먼저!", "Round 2 🔄 Korean first, you speak first!")
_REVIEW = ("C", "🔙 어제 복습 · 대답 + 한 문장 더", "🔙 Review · answer + one more sentence")
_TWIST = ("C", "⭐ 오늘의 한 끗 한 번 더!", "⭐ Today's twist once more!")
_SUBS = ("C", "영어 + 한국어 자막 (한 문장씩) → 끝나면 질문과 정답", "English + Korean subtitles, then the question and answer")
def E(t): return ("J", t, t + " (in English)")

DAYS = []
# ---------------------------------------------------------------- DAY 1
DAYS.append(dict(
 ko="DAY 1 (월) · I'm ___, and I work as ___. · 🇬🇧 a bit of a ___", en="DAY 1 (Mon) · I'm ___, and I work as ___. · 🇬🇧 a bit of a ___",
 tag=("중월", "Int-Mon"), sub=("and로 이어 말하기", "a bit of a ___"),
 sections=[
  (("0 · 인사 + 오늘의 순서", "0 · Hello + today's plan"), [
   ("M", "Hello, everyone! I'm Mark. Welcome to the Intermediate Class!"),
   ("J", "안녕하세요, 조이쌤이에요! 이름 한마디로 끝나던 자기소개, 금요일엔 1분으로 늘려 볼 거예요.",
         "Hello, I'm Joy! Your self-intro used to end after your name. By Friday it'll last a minute."),
   ("C", "오늘의 순서: ① I'm ___, and I work as ___. ② and로 이어 말하기 ③ 🇬🇧 a bit of a ___ ④ 바꿔 말하기 ⑤ 한 문장 더 ⑥ 대화 ⑦ 영국 이야기 ⑧ 길게 말하기 + 숙제",
         "Today's plan: ① I'm ___, and I work as ___. ② Linking with 'and' ③ 🇬🇧 a bit of a ___ ④ Swap ⑤ One more sentence ⑥ Dialogue ⑦ British story ⑧ Long talk + homework"),
   ("J", "중급반 약속은 하나예요. 대답하고, 한 문장 더! 완벽하지 않아도 멈추지 말고 이어 가요.",
         "One rule in this class: answer, then add one more sentence! It needn't be perfect. Just keep going."),
   ("M", "Answer, then add one more. You can do this!"),
  ]),
  (("① 오늘의 표현 · I'm ___, and I work as ___.", "① Expression · I'm ___, and I work as ___."), [
   ("J", "\"I'm Jenny.\" 하고 나면 갑자기 조용해지죠? 하는 일을 붙이면 상대가 물어볼 거리가 생겨요.",
         "After 'I'm Jenny', it goes quiet, doesn't it? Add what you do, and the other person has something to ask about."),
   ("M", "I'm Mark, and I work as a teacher. ⏸"),
   ("J", "work as 뒤에는 직업 이름, work in 뒤에는 분야, work for 뒤에는 회사예요.", "'Work as' + job, 'work in' + field, 'work for' + company."),
   ("M", "I work as a nurse. ⏸ I work in marketing. ⏸ I work for a small company. ⏸"),
   ("C", "work **as** a nurse (직업) / work **in** marketing (분야) / work **for** a small company (회사)",
         "work **as** a nurse (job) / work **in** marketing (field) / work **for** a small company (employer)"),
   ("J", "회사원이라고 I work as an office worker라고 하면 어색해요. 사무실에서 일하면 work in an office. 아이를 돌보거나 은퇴하셨다면 이렇게요.",
         "'I work as an office worker' sounds odd. Say 'I work in an office'. If you're at home with children or retired, say this."),
   ("M", "I work in an office. ⏸ I'm a full-time mum. ⏸ I'm retired. ⏸"),
   ("C", "😐 ~~I work as an office worker.~~ → 😊 **I work in an office.** · 전업주부·육아 I'm a full-time mum / dad. · 은퇴 I'm retired. · 구직 중 I'm between jobs.",
         "😐 ~~I work as an office worker.~~ → 😊 **I work in an office.** · I'm a full-time mum / dad. · I'm retired. · I'm between jobs."),
  ]),
  (("② 자연스럽게 말하기 · and로 잇기", "② Sound natural · Linking with 'and'"), [
   ("J", "여기서 and는 '앤드'라고 힘주지 않아요. 힘을 빼고 뒤의 I에 붙여서 '언다이'.", "Don't stress 'and' here. Relax it and join it to 'I': 'ən-dai'."),
   ("M", "And I. ⏸ And I work. ⏸ I'm Mark, and I work as a teacher. ⏸"),
   ("J", "work as a도 한 덩어리로 '워-커저'.", "'Work as a' is one chunk too: 'wor-kə-zə'."),
   ("M", "Work as a. ⏸ I work as a teacher. ⏸"),
   ("C", "and‿I 언다이 · work‿as‿a 워-커저", "and‿I · work‿as‿a"),
   ("J", "이제 쉐도잉! 마크쌤 바로 뒤에서 그림자처럼 따라 해요. 천천히, 보통, 마크쌤 속도예요.", "Now shadowing: follow right behind Mark like a shadow. Slow, normal, Mark's speed."),
   ("M", "Slowly. I'm Mark, … and I work … as a teacher. ⏸ Normal. I'm Mark, and I work as a teacher. ⏸ My speed. I'm Mark, and I work as a teacher! ⏸"),
  ]),
  (("③ 🇬🇧 한 끗 · a bit of a ___", "③ 🇬🇧 Twist · a bit of a ___"), [
   ("J", "I really like tea도 좋아요. 그런데 마크쌤은 나를 소개할 때 이렇게 말해요.", "'I really like tea' is fine. But to describe himself, Mark says this."),
   ("M", "I'm a bit of a tea addict. ⏸"),
   ("J", "a bit of a ___, \"제가 좀 ___예요.\" 살짝 겸손하고 유머 있게 들려요. 붙여서 '어 비터버'.", "'A bit of a ___': modest and a little funny. Join it up: 'ə-bi-tə-və'."),
   ("M", "A bit of a. ⏸ I'm a bit of a bookworm. ⏸ I'm a bit of a night owl. ⏸"),
   ("C", "📘 I really like tea. → 🇬🇧 **I'm a bit of a tea addict.** 🗣 아임 어 비터버 티- 애딕트 · bookworm 책벌레 · night owl 올빼미형 · foodie 미식가",
         "📘 I really like tea. → 🇬🇧 **I'm a bit of a tea addict.** · bookworm · night owl · foodie"),
  ]),
  (("④ 바꿔 말하기 (두 바퀴)", "④ Swap (two rounds)"), [
   ("J", "첫 바퀴는 따라 하면서, 내 이야기에 가까운 문장을 하나 골라 두세요.", "Round one: repeat, and pick the sentence closest to you."),
   ("M", "I'm Jenny, and I work as a designer. ⏸ I'm Tom, and I work in sales. ⏸ I'm Mina, and I work for a bank. ⏸ I'm a full-time mum, and I'm a bit of a foodie. ⏸ I'm a student, and I'm a bit of a night owl. ⏸"),
   ("J", "두 번째 바퀴! 화면의 한국어를 보고 먼저 말해요. 그다음 마크쌤이 정답을 말해요.", "Round two! See the Korean, say it first, then Mark says the answer."),
   ("M", "Ready? ⏳ I'm Jenny, and I work as a designer. ⏳ I'm Tom, and I work in sales. ⏳ I'm a full-time mum, and I'm a bit of a foodie. ⏳ I'm a student, and I'm a bit of a night owl. Brilliant!"),
   ("C", "1바퀴: 5줄 / 2바퀴: 한국어만 먼저 → 5초 뒤 영어 정답", "Round 1: 5 lines / Round 2: Korean first → English after 5 s"),
  ]),
  (("⑤ 한 문장 더", "⑤ One more sentence"), [
   ("J", "What do you do? 는 \"지금 뭐 해요?\"가 아니라 \"무슨 일 하세요?\"예요. 대답하고 한 문장 더, 10초 드릴게요!",
         "'What do you do?' asks about your job, not what you're doing now. Answer plus one more sentence: 10 seconds!"),
   ("M", "What do you do? ⏱ … I work as a teacher. I really love it."),
   ("M", "What do you do for fun? ⏱ … I read a lot. I'm a bit of a bookworm."),
  ]),
  (("⑥ 대화 · 모임에서 처음 만났을 때", "⑥ Dialogue · Meeting at an event"), [
   ("J", "퇴근 후 모임이에요. 마크쌤이 먼저 말을 걸어요.", "An after-work event. Mark starts the conversation."),
   ("M", "Hi, I don't think we've met. I'm Mark."),
   E("Hi, Mark! I'm Joy, and I work as a teacher."),
   ("M", "Oh, me too! Can I get you a coffee?"),
   E("Yes, please! An iced coffee. I'm a bit of a coffee addict."),
   ("M", "Iced? In winter? Ha! Lovely."),
   ("J", "I don't think we've met는 \"처음 뵙는 것 같아요.\" 먼저 말 걸 때 딱 좋아요. 이제 역할극! 조이쌤 자리에 내 이야기를 넣어요.",
         "'I don't think we've met' is perfect for starting a chat. Role-play: put your story in Joy's lines."),
   ("M", "Hi, I don't think we've met. I'm Mark. ⏱ Oh, that sounds interesting! Can I get you a coffee? ⏳ Lovely. I think I'll have a tea. Well done!"),
   ("C", "대화 5줄 / 역할극: 조이 줄은 빈칸 · 커피가 싫으면 No, thank you. I'm more of a tea person.", "5 lines / role-play: Joy's lines blank · No coffee? 'No, thank you. I'm more of a tea person.'"),
  ]),
  (("⑦ 마크쌤의 영국 이야기 · A bit", "⑦ Mark's British story · A bit"), [
   ("J", "듣기 전에 질문 하나! 영국 사람은 처음 만나면 무슨 이야기부터 할까요? 답을 찾으면서 들어 보세요.",
         "One question first! What do British people talk about first when they meet? Listen for the answer."),
   ("M", "When British people meet, we don't usually ask about your job first. We talk about the weather. "
         "'Lovely day, isn't it?' 'Bit cold today, isn't it?' Then, slowly, we talk about ourselves. And we're very modest. "
         "Someone runs three marathons a year? They say, 'Oh, I'm a bit of a runner.' Someone has two thousand books? 'I'm a bit of a bookworm.' "
         "So be careful. When a British person says 'a bit', it sometimes means 'a lot'!"),
   ("M", "So, what do we talk about first? ⏳ … The weather!"),
   ("J", "마라톤을 1년에 세 번 뛰어도 a bit of a runner래요 😄", "Three marathons a year, and still 'a bit of a runner'!"), _SUBS,
  ]),
  (("⑧ 길게 말하기 + 숙제", "⑧ Long talk + homework"), [
   ("J", "이제 길게 말해 봐요. 한 줄씩 따라 하고, 한 번에, 그다음 내 이야기로!", "Now the long talk: line by line, all at once, then your own story!"),
   ("M", "Hello, I'm Mark, and I work as a teacher. ⏸ I'm from Oxford, and I live in England. ⏸ I'm a bit of a tea addict. ⏸ All together! ⏱ Now your story! ⏱⏱"),
   ("C", "내 이야기: Hello, I'm ___, and I work as/in/for ___. I'm from ___, and I live in ___. I'm a bit of a ___. (+ 한 문장 더)",
         "Your story: Hello, I'm ___, and I work as/in/for ___. I'm from ___, and I live in ___. I'm a bit of a ___. (+ one more)"),
   ("J", "숙제는 밤 9시까지 내 숙제방에! 오늘은 30초만 넘겨도 훌륭해요. 목요일까지 1분으로 늘려 가요.",
         "Homework in your homework room by 9 pm! Over 30 seconds is great today. We'll grow it to a minute by Thursday."),
   ("HW", ["입 풀기: I'm Mark, and I work as a teacher. 두 번 (언다이, 워-커저)",
           "내 이야기 말하기 (30초부터 1분까지): **I'm ___, and I work ___. I'm a bit of a ___.** + 한 문장 더",
           "막히면: 어떤 일인가요? · 쉬는 날엔 뭘 하나요? · 요즘 빠진 건요?"],
          ["Warm-up: I'm Mark, and I work as a teacher. (twice, joined up)",
           "Your story (30 s to 1 min): **I'm ___, and I work ___. I'm a bit of a ___.** + one more sentence",
           "Stuck? What's your job like? · What do you do on days off? · What are you into lately?"]),
   ("J", "오늘 녹음은 입학 녹음이에요. 졸업 날 2분 스피치와 나란히 들려 드릴게요 😊 다 보셨으면 응원방에 이모티콘 꾹! 👍",
         "Today's recording is your first-day recording. At graduation we'll play it next to your 2-minute speech. Tap an emoji in the cheer room!"),
   _TWIST,
   ("M", "I'm a bit of a … ⏳ Lovely! I'm a bit of a tea addict. ⏸"),
   ("M", "Well done, everyone. See you tomorrow!"),
  ]),
 ]))
# ---------------------------------------------------------------- DAY 2
DAYS.append(dict(
 ko="DAY 2 (화) · I've been ___ing for ___. · 🇬🇧 for ages", en="DAY 2 (Tue) · I've been ___ing for ___. · 🇬🇧 for ages",
 tag=("중화", "Int-Tue"), sub=("연음 been_ing", "for ages"),
 sections=[
  (("0 · 인사 + 오늘의 순서", "0 · Hello + today's plan"), [
   ("M", "Hello again, everyone! Lovely to see you."),
   ("J", "어제는 '지금의 나'였죠. 오늘은 '예전부터 쭉 해 온 것'을 말해요. 이 표현 하나로 내 이야기에 시간이 생겨요.",
         "Yesterday was 'me now'. Today: things you've been doing for a while. This one expression adds time to your story."),
   ("C", "① I've been ___ing for ___. ② 연음 ③ 🇬🇧 for ages ④ 바꿔 말하기 ⑤ 한 문장 더 ⑥ 대화 ⑦ 영국 이야기 ⑧ 길게 말하기 + 숙제",
         "① I've been ___ing for ___. ② Joined sounds ③ 🇬🇧 for ages ④ Swap ⑤ One more sentence ⑥ Dialogue ⑦ British story ⑧ Long talk + homework"),
   _REVIEW,
   ("M", "What do you do? ⏱ … And what do you do for fun? ⏱ … Lovely!"),
  ]),
  (("① 오늘의 표현 · I've been ___ing for ___.", "① Expression · I've been ___ing for ___."), [
   ("J", "\"영어 배운 지 3년 됐어요.\" I'm learning English for three years라고 하기 쉬워요. 예전에 시작해서 지금도 하고 있으면 이렇게 말해요.",
         "'I'm learning English for three years' is the common mistake. If it started before and is still going, say this."),
   ("M", "I've been learning English for three years. ⏸"),
   ("J", "I've been, 동사에 ing, 그리고 for. for 뒤에는 기간, since 뒤에는 시작한 때가 와요.", "'I've been' + verb-ing + 'for'. 'For' + how long; 'since' + when it started."),
   ("M", "For three years. ⏸ For six months. ⏸ Since last summer. ⏸ Since I was twenty. ⏸"),
   ("C", "😐 ~~I'm learning English for three years.~~ → 😊 **I've been learning English for three years.** / **for** + 기간 (six months) · **since** + 시작한 때 (last summer)",
         "😐 ~~I'm learning English for three years.~~ → 😊 **I've been learning English for three years.** / **for** + length · **since** + start"),
  ]),
  (("② 자연스럽게 말하기 · 연음", "② Sound natural · Joined sounds"), [
   ("J", "I've been은 힘 빼고 빠르게 '아이브빈', 힘은 뒤의 동사에. been 뒤에 모음이 오면 붙어요. been eating은 '비니-팅'!",
         "Keep 'I've been' light and quick; put the weight on the verb. Before a vowel, 'been' joins up: 'bee-neating'."),
   ("M", "I've been. ⏸ I've been learning. ⏸ Been eating. ⏸ I've been eating well. ⏸"),
   ("J", "learning English도 붙여서 '러-닝잉글리시'.", "'Learning English' joins up too."),
   ("M", "Learning English. ⏸ I've been learning English. ⏸"),
   ("C", "been‿eating 비니-팅 · learning‿English 러-닝잉글리시", "been‿eating · learning‿English"),
   _SHADOW,
   ("M", "Slowly. I've been … learning English … for three years. ⏸ Normal. I've been learning English for three years. ⏸ My speed. I've been learning English for three years! ⏸"),
  ]),
  (("③ 🇬🇧 한 끗 · for ages", "③ 🇬🇧 Twist · for ages"), [
   ("J", "'오랫동안'은 for a long time이죠. 영국 사람들은 이 말도 입에 달고 살아요.", "'For a long time' is right. But Brits say this all the time."),
   ("M", "For ages. ⏸ I've been waiting for ages! ⏸"),
   ("J", "ages는 '나이들'이 아니라 '아주 오래'예요. 10분 기다리고도 for ages라고 해요 😄", "'Ages' here means a very long time. People say it after ten minutes!"),
   ("M", "I've been learning English for ages. ⏸"),
   ("C", "📘 for a long time → 🇬🇧 **for ages** 🗣 포 에이지즈", "📘 for a long time → 🇬🇧 **for ages**"),
  ]),
  (("④ 바꿔 말하기 (두 바퀴)", "④ Swap (two rounds)"), [
   ("M", "I've been working here for two years. ⏸ I've been living in Seoul for ten years. ⏸ I've been learning to swim for six months. ⏸ I've been doing yoga since last summer. ⏸ I've been watching this drama for ages. ⏸"),
   ("J", "learning to swim은 '수영을 배우는 중'. 요즘 배우는 걸 넣어 보세요!", "'Learning to swim': put in whatever you're learning!"), _R2,
   ("M", "Ready? ⏳ I've been working here for two years. ⏳ I've been learning to swim for six months. ⏳ I've been doing yoga since last summer. ⏳ I've been watching this drama for ages. Brilliant!"),
  ]),
  (("⑤ 한 문장 더", "⑤ One more sentence"), [
   ("J", "How long have you been ___ing? \"___한 지 얼마나 됐어요?\" 기간으로 대답하고, 한 문장 더!", "'How long have you been ___ing?' Answer with a length of time, then one more!"),
   ("M", "How long have you been learning English? ⏱ … However long it is, well done for keeping going!"),
   ("M", "What have you been doing lately? ⏱ … I've been reading a lot. I'm a bit of a bookworm, remember?"),
  ]),
  (("⑥ 대화 · 런던 버스 정류장", "⑥ Dialogue · A bus stop in London"), [
   ("J", "런던 버스 정류장이에요. 버스가 안 와서 옆 사람과 이야기를 시작해요.", "A bus stop in London. The bus is late, so two strangers start talking."),
   ("M", "Excuse me, have you been waiting long?"),
   E("For ages! About twenty minutes."),
   ("M", "Oh dear. Are you here on holiday?"),
   E("No, I've been working here for six months."),
   ("M", "Lovely! How are you finding it?"),
   E("I love it, but I've been missing Korean food."),
   ("M", "Oh, look! Here's the bus."),
   ("J", "How are you finding it? 은 '찾는다'가 아니라 \"지내 보니 어때요?\"예요. 이제 역할극!", "'How are you finding it?' = 'How do you like it so far?' Role-play now!"),
   ("M", "Excuse me, have you been waiting long? ⏳ Oh dear. Are you here on holiday? ⏱ Lovely! How are you finding it? ⏱ Oh, look! Here's the bus. Well done!"),
   ("C", "대화 7줄 / 역할극: 조이 줄은 빈칸", "7 lines / role-play: Joy's lines blank"),
  ]),
  (("⑦ 마크쌤의 영국 이야기 · 줄 서기", "⑦ Mark's British story · Queuing"), [
   ("J", "오늘의 질문! 누가 새치기를 하면 영국 사람은 뭐라고 할까요?", "Today's question: what do British people say when someone jumps the queue?"),
   ("M", "British people are very good at one thing: queuing. We queue at the bus stop. We queue at the bank. "
         "For the tennis at Wimbledon, some people even sleep in a tent and queue all night! We can wait for ages, and we don't complain. Well… not out loud. "
         "But if someone jumps the queue, that's serious. Do we shout? No. We say, very quietly, 'Excuse me, there's a queue.' "
         "That's a very angry British person."),
   ("M", "So, what do we say? ⏳ … 'Excuse me, there's a queue.'"),
   ("J", "queue는 '줄'이에요. 미국에선 line, 영국에선 queue, 발음은 그냥 '큐-'!", "'Queue' is a line. Americans say 'line'. It's pronounced just like the letter Q!"), _SUBS,
  ]),
  (("⑧ 길게 말하기 + 숙제", "⑧ Long talk + homework"), [
   ("M", "Hello, I'm Mark, and I work as a teacher. ⏸ I've been teaching for ages, ⏸ and I've been drinking tea for even longer! ⏸ All together! ⏱ Now your story! ⏱⏱"),
   ("C", "내 이야기: 어제 문장 + I've been ___ing for ___. + 한 문장 더", "Your story: yesterday's lines + I've been ___ing for ___. + one more"),
   ("J", "숙제는 밤 9시까지! 어제보다 10초만 더 길게 말해 봐요.", "Homework by 9 pm! Aim for ten seconds longer than yesterday."),
   ("HW", ["입 풀기: I've been learning English for ages. 두 번 (아이브빈)",
           "내 이야기 말하기 (40초부터 1분까지): **어제 문장 + I've been ___ing for ___.** + 한 문장 더",
           "막히면: 지금 일은 얼마나 했나요? · 요즘 꾸준히 하는 건요? · 왜 시작했나요?"],
          ["Warm-up: I've been learning English for ages. (twice)",
           "Your story (40 s to 1 min): **yesterday's lines + I've been ___ing for ___.** + one more sentence",
           "Stuck? How long have you had your job? · What do you do regularly? · Why did you start?"]),
   _TWIST,
   ("M", "I've been waiting for ages! ⏸ I've been learning English for ages! ⏸"),
   ("M", "Two days done. Lovely work. See you tomorrow!"),
   ("J", "응원방에 이모티콘 꾹! 👍", "Tap an emoji in the cheer room!"),
  ]),
 ]))
# ---------------------------------------------------------------- DAY 3
DAYS.append(dict(
 ko="DAY 3 (수) · What I like most about ___ is ___. · 🇬🇧 I'm not keen on ___", en="DAY 3 (Wed) · What I like most about ___ is ___. · 🇬🇧 I'm not keen on ___",
 tag=("중수", "Int-Wed"), sub=("강세 MOST", "I'm not keen on ___"),
 sections=[
  (("0 · 인사 + 오늘의 순서", "0 · Hello + today's plan"), [
   ("M", "Hello, everyone! Day three. You're doing so well."),
   ("J", "오늘은 좋아하는 것을 '콕 집어' 말해요. I like it에서 끝나지 않고, 뭐가 제일 좋은지까지요.", "Today we pinpoint what we like. Not just 'I like it', but what we like most."),
   ("C", "① What I like most about ___ is ___. ② 강세 MOST ③ 🇬🇧 I'm not keen on ④ 바꿔 말하기 ⑤ 한 문장 더 ⑥ 대화 ⑦ 영국 이야기 ⑧ 길게 말하기 + 숙제",
         "① What I like most about ___ is ___. ② Stress on MOST ③ 🇬🇧 I'm not keen on ④ Swap ⑤ One more sentence ⑥ Dialogue ⑦ British story ⑧ Long talk + homework"),
   _REVIEW,
   ("M", "How long have you been learning English? ⏱ … What have you been doing this week? ⏱ … Brilliant!"),
  ]),
  (("① 오늘의 표현 · What I like most about ___ is ___.", "① Expression · What I like most about ___ is ___."), [
   ("J", "\"제일 좋은 건 음식이에요.\" The most thing I like… 하다가 막히셨죠? 이 덩어리를 통째로 가져가요.", "Ever got stuck on 'The most thing I like…'? Take this whole chunk instead."),
   ("M", "What I like most about Seoul is the food. ⏸"),
   ("J", "What I like most가 '제일 좋아하는 것'. about 뒤에는 주제, is 뒤에는 답이에요.", "'What I like most' = the thing I like best. After 'about': the topic. After 'is': the answer."),
   ("M", "What I like most … ⏸ about my job … ⏸ is the people. ⏸"),
   ("J", "답이 동작이면 ing를 붙여요. is staying at home처럼요.", "If the answer is an action, use -ing, like 'is staying at home'."),
   ("M", "What I like most about winter is staying at home. ⏸"),
   ("C", "😐 ~~The most thing I like~~ → 😊 **What I like most** / about + 주제 · is + 답 (the food / staying at home)",
         "😐 ~~The most thing I like~~ → 😊 **What I like most** / about + topic · is + answer (the food / staying at home)"),
  ]),
  (("② 자연스럽게 말하기 · 강세 MOST", "② Sound natural · Stress on MOST"), [
   ("J", "꾹 누를 곳은 두 군데예요. MOST, 그리고 맨 끝의 답! 나머지는 가볍게 지나가요.", "Press on two places: MOST and the answer at the end. Glide over the rest."),
   ("M", "What I like MOST ⏸ about Seoul is the FOOD. ⏸ What I like MOST about my job is the PEOPLE. ⏸"),
   ("C", "What I like **MOST** about Seoul is the **FOOD**. · most‿about 모우스터바웃", "What I like **MOST** about Seoul is the **FOOD**. · most‿about"),
   _SHADOW,
   ("M", "Slowly. What I like MOST … about Seoul … is the FOOD. ⏸ Normal. What I like MOST about Seoul is the FOOD. ⏸ My speed. What I like MOST about Seoul is the FOOD! ⏸"),
  ]),
  (("③ 🇬🇧 한 끗 · I'm not keen on ___", "③ 🇬🇧 Twist · I'm not keen on ___"), [
   ("J", "반대로 별로일 땐요? I don't like it은 때로 딱 잘라 말하는 느낌이에요. 마크쌤은 살짝 부드럽게 말해요.", "And when you don't like something? 'I don't like it' can sound blunt. Mark softens it."),
   ("M", "I'm not keen on it. ⏸"),
   ("J", "keen on은 '아주 좋아하는'. not을 붙이면 \"그건 별로 안 좋아해요.\" 음식이나 약속을 거절할 때 유용해요. 붙여서 '키-넌'.", "'Keen on' = fond of. With 'not', it's a gentle 'not really my thing'. Handy for food and invitations. Join it up."),
   ("M", "I'm not keen on spicy food. ⏸ I'm not very keen on early mornings. ⏸"),
   ("C", "📘 I don't like it. → 🇬🇧 **I'm not keen on it.** 🗣 아임 낫 키-넌 잇", "📘 I don't like it. → 🇬🇧 **I'm not keen on it.**"),
  ]),
  (("④ 바꿔 말하기 (두 바퀴)", "④ Swap (two rounds)"), [
   ("M", "What I like most about my job is the people. ⏸ What I like most about weekends is doing nothing. ⏸ What I like most about this drama is the story. ⏸ I'm not keen on spicy food. ⏸ I'm not very keen on Mondays. ⏸"),
   ("J", "주말에 제일 좋은 건 doing nothing, 아무것도 안 하기 😂", "The best thing about weekends: doing nothing!"), _R2,
   ("M", "Ready? ⏳ What I like most about my job is the people. ⏳ What I like most about weekends is doing nothing. ⏳ I'm not keen on spicy food. ⏳ I'm not very keen on Mondays. Lovely!"),
  ]),
  (("⑤ 한 문장 더", "⑤ One more sentence"), [
   ("J", "What do you like most about ___? \"___에서 뭐가 제일 좋아요?\" 답하고, 왜 좋은지 한 문장 더!", "'What do you like most about ___?' Answer, then add why!"),
   ("M", "What do you like most about your town? ⏱ … Lovely! And what I like most about Seoul is the food. It's never boring."),
   ("M", "Is there anything you're not keen on? ⏱ … I'm not very keen on Mondays. Sorry, Monday!"),
  ]),
  (("⑥ 대화 · 런던 생활 이야기", "⑥ Dialogue · Talking about life in London"), [
   ("J", "런던에 온 지 얼마 안 된 조이에게, 동료 마크가 물어봐요.", "Joy is new in London. Mark, a colleague, asks how it's going."),
   ("M", "So, Joy, how are you finding London?"),
   E("I love it! What I like most about it is the parks."),
   ("M", "Not the food?"),
   E("Well… I'm not very keen on the food."),
   ("M", "Ha! Fair enough. Have you tried fish and chips?"),
   E("Not yet. Is it good?"),
   ("M", "It's brilliant. Let's go!"),
   ("J", "Fair enough는 \"그럴 만하네요.\" 의견이 달라도 기분 좋게 넘어가는 말이에요. 역할극은 내가 사는 동네로 대답해요!",
         "'Fair enough' accepts someone's view kindly. For the role-play, answer about your own town!"),
   ("M", "So, how are you finding life in your town? ⏱ And is there anything you're not keen on? ⏱ Ha! Fair enough. Well done!"),
   ("C", "대화 7줄 / 역할극 힌트: What I like most about it is ___. · I'm not very keen on ___.", "7 lines / role-play hints: What I like most about it is ___. · I'm not very keen on ___."),
  ]),
  (("⑦ 마크쌤의 영국 이야기 · 돌려 말하기", "⑦ Mark's British story · Being polite"), [
   ("J", "오늘의 질문! 영국 사람이 not bad라고 하면 좋다는 뜻일까요, 나쁘다는 뜻일까요?", "Today's question: when a Brit says 'not bad', is it good or bad?"),
   ("M", "British people don't always say what they think. You have to listen carefully. 'It's not bad' often means 'It's really good!' "
         "'I'm not very keen on it' can mean 'Please take it away.' And 'That's interesting…' Hmm. Sometimes that means 'I don't agree at all.' "
         "So imagine: a friend makes you a cake, and it's terrible. What do you say? 'Mmm. That's interesting!' "
         "And then your friend gives you another slice. Be careful with being polite!"),
   ("M", "So, is 'not bad' good or bad? ⏳ … It's good!"),
   ("J", "\"Mmm, interesting!\" 했다가 케이크를 한 조각 더 받으면 큰일이죠 😂", "Say 'interesting' and you may get a second slice!"), _SUBS,
  ]),
  (("⑧ 길게 말하기 + 숙제", "⑧ Long talk + homework"), [
   ("M", "I've been teaching for ages. ⏸ What I like most about my job is the people. ⏸ What I like most about Seoul is the food. ⏸ I'm not keen on Mondays, though. ⏸ All together! ⏱ Now your story! ⏱⏱"),
   ("C", "내 이야기: 어제까지 문장 + What I like most about ___ is ___. + I'm not keen on ___, though. · though = '그런데' (문장 끝에)",
         "Your story: everything so far + What I like most about ___ is ___. + I'm not keen on ___, though."),
   ("J", "숙제는 밤 9시까지! 좋아하는 이유 한 문장을 꼭 붙여 주세요.", "Homework by 9 pm! Be sure to add one sentence saying why."),
   ("HW", ["입 풀기: What I like MOST about Seoul is the FOOD. 두 번 (MOST에 꾹)",
           "내 이야기 말하기 (50초부터 1분까지): **어제까지 문장 + What I like most about ___ is ___. I'm not keen on ___, though.** + 이유 한 문장",
           "막히면: 내 일에서 제일 좋은 건? · 우리 동네에서는요? · 왜 좋아요?"],
          ["Warm-up: What I like MOST about Seoul is the FOOD. (twice)",
           "Your story (50 s to 1 min): **everything so far + What I like most about ___ is ___. I'm not keen on ___, though.** + one reason",
           "Stuck? What's best about your job? · Your town? · Why?"]),
   _TWIST,
   ("M", "I'm not keen on it. ⏸ I'm not very keen on Mondays. ⏸"),
   ("M", "See you tomorrow!"),
   ("J", "응원방에 이모티콘 꾹! 👍", "Tap an emoji in the cheer room!"),
  ]),
 ]))
# ---------------------------------------------------------------- DAY 4
DAYS.append(dict(
 ko="DAY 4 (목) · I'm the kind of person who ___. · 🇬🇧 the sort of person", en="DAY 4 (Thu) · I'm the kind of person who ___. · 🇬🇧 the sort of person",
 tag=("중목", "Int-Thu"), sub=("끊어 읽기", "the sort of person"),
 sections=[
  (("0 · 인사 + 오늘의 순서", "0 · Hello + today's plan"), [
   ("M", "Hello, everyone! Day four. Tomorrow is our first Friday show!"),
   ("J", "오늘은 '나는 어떤 사람인지' 말해요. 이 문장까지 붙이면 1분 자기소개가 완성돼요!", "Today: what kind of person you are. Add this and your 1-minute intro is complete!"),
   ("C", "① I'm the kind of person who ___. ② 끊어 읽기 ③ 🇬🇧 the sort of person ④ 바꿔 말하기 ⑤ 한 문장 더 ⑥ 대화 ⑦ 영국 이야기 ⑧ 길게 말하기 + 숙제 + 금요일 예고",
         "① I'm the kind of person who ___. ② Pausing ③ 🇬🇧 the sort of person ④ Swap ⑤ One more sentence ⑥ Dialogue ⑦ British story ⑧ Long talk + homework + Friday preview"),
   _REVIEW,
   ("M", "What do you like most about weekends? ⏱ … Is there anything you're not keen on? ⏱ … Lovely!"),
  ]),
  (("① 오늘의 표현 · I'm the kind of person who ___.", "① Expression · I'm the kind of person who ___."), [
   ("J", "성격을 I'm active, I'm kind처럼 한 단어로 끝내면 금방 잊혀요. 어떤 행동을 하는 사람인지 말하면 그림이 그려져요.", "'I'm active', 'I'm kind' are soon forgotten. Say what you do, and people can picture you."),
   ("M", "I'm the kind of person who plans everything. ⏸"),
   ("J", "\"저는 뭐든 계획하는 사람이에요.\" person은 한 사람이니까 who 뒤 동사에 s! plan이 아니라 plans예요.", "'Person' is one person, so the verb after 'who' takes an -s: 'plans', not 'plan'."),
   ("M", "Who plans everything. ⏸ Who makes lists. ⏸ Who doesn't give up. ⏸"),
   ("C", "😐 ~~who plan everything~~ → 😊 who plan**s** everything / 😐 ~~who don't give up~~ → 😊 who do**esn't** give up", "😐 ~~who plan everything~~ → 😊 who plan**s** everything / 😐 ~~who don't give up~~ → 😊 who do**esn't** give up"),
  ]),
  (("② 자연스럽게 말하기 · 끊어 읽기", "② Sound natural · Pausing"), [
   ("J", "문장이 길어지면 숨 쉴 자리가 필요해요. 끊는 곳은 딱 한 곳, who 바로 앞이에요.", "Long sentences need a place to breathe. Just one: right before 'who'."),
   ("M", "I'm the kind of person … ⏸ who makes lists. ⏸ I'm the kind of person … who makes lists. ⏸"),
   ("J", "앞부분은 한 덩어리로 빠르게, kind of는 '카인더브'.", "Say the first part as one quick chunk; 'kind of' is 'kin-dəv'."),
   ("C", "I'm the kind‿of person **✂️** who makes lists.", "I'm the kind‿of person **✂️** who makes lists."),
   _SHADOW,
   ("M", "Slowly. I'm the kind of person … who plans … everything. ⏸ Normal. I'm the kind of person … who plans everything. ⏸ My speed. I'm the kind of person who plans everything! ⏸"),
  ]),
  (("③ 🇬🇧 한 끗 · the sort of person", "③ 🇬🇧 Twist · the sort of person"), [
   ("J", "kind of 자리에 영국 사람들이 정말 많이 쓰는 말이 있어요. 뜻은 똑같아요.", "There's a word Brits very often use instead of 'kind'. Same meaning."),
   ("M", "I'm the sort of person who needs tea first. ⏸"),
   ("J", "sort of, 붙여서 '소-터브'. kind of도 맞지만, sort of를 쓰면 영국 느낌이 확 나요 🇬🇧", "'Sort of', joined up: 'sor-təv'. 'Kind of' is right too, but 'sort of' sounds very British."),
   ("M", "The sort of person. ⏸ I'm the sort of person who talks to dogs. ⏸"),
   ("C", "📘 the kind of person → 🇬🇧 **the sort of person** 🗣 더 소-터브 퍼-슨", "📘 the kind of person → 🇬🇧 **the sort of person**"),
  ]),
  (("④ 바꿔 말하기 (두 바퀴)", "④ Swap (two rounds)"), [
   ("M", "I'm the kind of person who's always early. ⏸ I'm the kind of person who doesn't give up. ⏸ I'm the sort of person who needs coffee first. ⏸ I'm the sort of person who cries at films. ⏸ I'm the sort of person who tries everything once. ⏸"),
   ("J", "who's는 who is예요. 나랑 똑같은 문장 있으셨어요? 😄", "'Who's' = 'who is'. Was one of those you?"), _R2,
   ("M", "Ready? ⏳ I'm the kind of person who's always early. ⏳ I'm the kind of person who doesn't give up. ⏳ I'm the sort of person who cries at films. ⏳ I'm the sort of person who tries everything once. Brilliant!"),
  ]),
  (("⑤ 한 문장 더", "⑤ One more sentence"), [
   ("J", "오늘의 한 문장 더는 '예를 들면'이에요. 나는 이런 사람, 그래서 실제로 이렇게 해요!", "Today's extra sentence is an example: I'm this kind of person, so this is what I do!"),
   ("M", "Are you a planner, or do you go with the flow? ⏱ … I'm the sort of person who goes with the flow. I never make lists."),
   ("M", "What are you like in the morning? ⏱ … I'm the sort of person who needs tea first. Then I can talk!"),
   ("C", "planner 계획형 · go with the flow 흐름대로 · What are you like? = 어떤 사람이에요?", "planner · go with the flow · What are you like? = describe yourself"),
  ]),
  (("⑥ 대화 · 주말여행 계획", "⑥ Dialogue · Planning a weekend trip"), [
   ("J", "친구 둘이 주말여행을 가요. 계획형과 즉흥형이 만났어요!", "Two friends plan a trip: a planner meets a go-with-the-flow type!"),
   ("M", "Shall we go to Busan this weekend?"),
   E("Yes! I'll make a list tonight."),
   ("M", "A list? For one weekend?"),
   E("I'm the kind of person who plans everything."),
   ("M", "And I'm the sort of person who just turns up."),
   E("Then we're a good team!"),
   ("J", "just turn up은 \"그냥 나타나다\", 계획 없이 간다는 말이에요. 역할극! 나는 계획형인가요, 즉흥형인가요?", "'Just turn up' = go without a plan. Role-play! Planner or not?"),
   ("M", "Shall we go to Busan this weekend? ⏳ Lovely! Are you a planner? ⏱ I'm the sort of person who just turns up. ⏳ Ha! We're a good team. Well done!"),
   ("C", "대화 6줄 / 역할극: 조이 줄은 빈칸", "6 lines / role-play: Joy's lines blank"),
  ]),
  (("⑦ 마크쌤의 영국 이야기 · 우유 먼저, 차 먼저?", "⑦ Mark's British story · Milk first or tea first?"), [
   ("J", "오늘의 질문! 마크쌤은 우유를 먼저 넣을까요, 나중에 넣을까요?", "Today's question: does Mark put the milk in first or last?"),
   ("M", "In Britain, there are two sorts of people. The sort of person who puts the milk in first, and the sort of person who puts the milk in last. "
         "It sounds small. It isn't. Families argue about it! Me? I'm the sort of person who puts the milk in last. Tea first, wait, then milk. "
         "Then there's the biscuit question. Do you dip your biscuit in your tea? I do. But count to three, no more. One, two, three… or your biscuit falls in. And that's a very sad cup of tea."),
   ("M", "So, do I put the milk in first or last? ⏳ … Last!"),
   ("J", "우리 탕수육 부먹 찍먹이랑 똑같죠? 😂 영국엔 우유 먼저냐, 차 먼저냐가 있어요.", "Just like Korea's great debate: pour the sauce on sweet-and-sour pork, or dip it?"), _SUBS,
  ]),
  (("⑧ 길게 말하기 + 숙제 + 금요일 예고", "⑧ Long talk + homework + Friday preview"), [
   ("M", "Listen. This is my whole week. Hello, I'm Mark, and I work as a teacher. I'm a bit of a tea addict. I'm from Oxford, and I live in England. "
         "I've been teaching for ages, and I've been drinking tea for even longer! What I like most about my job is the people. Every class is different. "
         "What I like most about Seoul is the food. I'm not keen on Mondays, though. I'm the sort of person who needs tea first. So if I look sleepy, just bring me a cup! Lovely to meet you!"),
   ("J", "이게 내일 할 1분 자기소개예요! 월요일부터 한 문장씩 모은 게 이만큼 됐어요.", "That's tomorrow's 1-minute intro! Look how much you've collected since Monday."),
   ("M", "Now you. I'm …, and I work … ⏳ I've been … ⏳ What I like most … ⏳ I'm not keen on … ⏳ I'm the sort of person … who … ⏳ Lovely to meet you! ⏸"),
   ("J", "숙제는 밤 9시까지! 오늘은 1분에 도전해요.", "Homework by 9 pm! Go for one full minute today."),
   ("HW", ["입 풀기: I'm the sort of person ✂️ who needs tea first. 두 번 (who 앞에서 쉬기)",
           "내 이야기 말하기 (1분): **어제까지 문장 + I'm the kind (sort) of person who ___.** + 예를 드는 한 문장",
           "막히면: 아침에 나는? · 여행 갈 때 나는? · 친구들이 뭐라고 해요?"],
          ["Warm-up: I'm the sort of person ✂️ who needs tea first. (twice, pause before 'who')",
           "Your story (1 min): **everything so far + I'm the kind (sort) of person who ___.** + one example",
           "Stuck? In the morning? · On a trip? · What do your friends say?"]),
   ("J", "내일 아침 응원방에 마크쌤 시범 영상과 대본 틀이 올라가요. 녹음이나 영상으로 자정 전까지 보내 주세요. 응원방에 이모티콘도 꾹! 👍",
         "Tomorrow morning: Mark's model and a script frame in the cheer room. Send yours before midnight. And tap an emoji!"),
   ("M", "I can't wait to hear you. See you tomorrow!"),
  ]),
 ]))
# ---------------------------------------------------------------- DAY 5
_FRAME = "Hello, I'm ___, and I work as/in/for ___. I'm a bit of a ___. / I'm from ___, and I live in ___. / I've been ___ing for ___. (+ 왜, 어떻게) / What I like most about ___ is ___. (+ 이유) / I'm not keen on ___, though. / I'm the kind (sort) of person who ___. (+ 예) / Lovely to meet you!"
DAYS.append(dict(
 ko="DAY 5 (금) · 첫 발표회 · 1분 자기소개", en="DAY 5 (Fri) · First Friday show · 1-minute self-intro",
 tag=("중금", "Int-Fri"), times={"0": "0:00–0:35", "①": "0:35–1:30", "②": "1:30–1:50", "③": "1:50–2:50", "④": "2:50–3:10"},
 sub=("이번 주 말하기 4가지 복습", "새 표현 없음 · nothing new"),
 sections=[
  (("0 · 인사 + 입 풀기", "0 · Hello + warm-up"), [
   ("M", "Good morning, everyone! It's Friday. It's show day!"),
   ("J", "첫 발표회예요 🎉 새로 배우는 건 없어요. 이번 주 표현 네 개로 1분을 채워 봐요.", "Our first show! Nothing new. Fill one minute with this week's four expressions."),
   ("M", "Warm up with me. And I work as a … ⏸ I've been learning … ⏸ What I like MOST … ⏸ The kind of person … who … ⏸ Lovely!"),
   ("C", "이번 주 말하기: 언다이 (잇기) · 아이브빈 (연음) · MOST (강세) · who 앞 ✂️ (끊기)", "This week: linking · joined sounds · stress on MOST · pause before 'who'"),
  ]),
  (("① 마크쌤 시범", "① Mark's model talk"), [
   ("M", "Listen to me first. Hello, I'm Mark, and I work as a teacher. I'm a bit of a tea addict. I'm from Oxford, and I live in England. "
         "I've been teaching for ages, and I've been drinking tea for even longer! What I like most about my job is the people. Every class is different. "
         "What I like most about Seoul is the food. I'm not keen on Mondays, though. I'm the sort of person who needs tea first. So if I look sleepy, just bring me a cup! Lovely to meet you!"),
   ("C", "영어 + 한국어 자막 · 이번 주 표현이 나오면 하늘색으로", "English + Korean subtitles · this week's expressions in sky blue"),
  ]),
  (("② 내 대본 만들기", "② Make your own script"), [
   ("J", "대본 틀이에요. 빈칸만 채우면 30초쯤 돼요. 1분을 만드는 비결은 '한 문장 더'예요.", "Here's the frame. Filling the blanks gives about 30 seconds. 'One more sentence' makes it a minute."),
   ("C", "대본 틀: " + _FRAME, "Script frame: " + _FRAME.replace("왜, 어떻게", "why, how").replace("이유", "reason").replace("(+ 예)", "(+ example)")),
   ("J", "예를 들면 이렇게요. I've been doing yoga for two years. 여기에 한 문장 더, It helps me sleep.", "For example: 'I've been doing yoga for two years.' One more: 'It helps me sleep.'"),
   ("J", "전체를 외우지 말고, 단어 몇 개만 적어 두고 말해 보세요. 그래야 읽는 느낌이 안 나요.", "Don't memorise it all. Note a few key words and talk from them, so it doesn't sound read."),
  ]),
  (("③ 연습", "③ Practise"), [
   ("M", "Ready? Hello, I'm …, and … ⏱ I've been … ⏱ What I like most … ⏱ I'm not keen on … ⏳ I'm the sort of person … who … ⏱ Lovely to meet you! ⏸ Brilliant!"),
  ]),
  (("④ 발표 보내기", "④ Send your show"), [
   ("J", "녹음이든 영상이든, 오늘 자정 전까지 내 숙제방에 보내 주세요. 50초여도, 중간에 막혀도 괜찮아요. 멈추지 않고 끝까지 가면 성공!",
         "Voice or video, in your homework room before midnight. 50 seconds is fine, and so is getting stuck. Keep going to the end and you've done it!"),
   ("J", "내일은 마크쌤이 한 분 한 분 듣고, 발음까지 음성으로 피드백해 드려요 🎧", "Tomorrow Mark listens to each one and sends voice feedback, pronunciation included."),
   ("M", "Take a breath, smile, and tell me about you. I can't wait!"),
  ]),
 ]))
_ns = {'os': os, 'HERE': HERE}
exec(open(os.path.join(HERE, "week1_script_data.py"), encoding="utf8").read(), _ns)   # same reaction cuts as the beginner class
REACT_J, REACT_M = _ns["REACT_J"], _ns["REACT_M"]
exec(open(os.path.join(HERE, "week1_subtitles.py"), encoding="utf8").read())
add_ko(DAYS, I_SWAP, I_STORY, I_MODEL)
exec(open(os.path.join(HERE, "week1_trim.py"), encoding="utf8").read())
trim(DAYS, I_TRIM, False)
exec(open(os.path.join(HERE, "week1_spoken.py"), encoding="utf8").read())
spoken(DAYS, I_SPOKEN)
