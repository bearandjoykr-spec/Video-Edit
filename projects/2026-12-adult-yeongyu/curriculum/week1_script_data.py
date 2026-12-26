# Week 1 lesson scripts, v4 (about 8 min, Joy and Mark film separately).
# One source for: full KO script, full EN script, Joy's shot list (KO), Mark's shot list (EN).
# Items:
#   ("M", english)                     Mark line
#   ("J", korean, english)             Joy line (Korean on camera; English for Mark)
#   ("C", card_ko, card_en)            on-screen card cue (editor)
#   ("Q", text)                        quoted block (same in both languages)
#   ("HW", [ko lines], [en lines])     homework list (Joy says it; card shows it)
# ⏸ = 2-second pause to repeat · ⏳ = 5-second pause to answer

STEPS_KO = [("0 인사", "0:00–0:35", "인사 + 오늘의 순서 + 어제 복습(화~목)"),
            ("① 소리", "0:35–1:40", "소리 하나, 단어 3개, 짝 단어 + 소리 퀴즈"),
            ("② 문장", "1:40–2:40", "오늘의 문장 + 쉐도잉 3단계"),
            ("③ 🇬🇧 한 끗", "2:40–3:05", "교과서 영어 → 마크쌤 영어, 딱 하나"),
            ("④ 바꿔 말하기", "3:05–4:15", "두 바퀴: 따라 하기 → 내가 먼저 말하기"),
            ("⑤ 대답해 보기", "4:15–4:45", "마크쌤 질문에 오늘 문장으로 대답 (5초)"),
            ("⑥ 대화", "4:45–5:35", "미니 대화 → 역할극 (조이쌤 자리에 내가)"),
            ("⑦ 영국 이야기", "5:35–6:30", "마크쌤의 1분 영국 이야기 (자막)"),
            ("⑧ 이어 말하기 + 숙제", "6:30–8:05", "한 줄씩 → 한 번에, 숙제, 오늘의 한 끗 한 번 더")]
STEPS_EN = [("0 Hello", "0:00–0:35", "Hello + today's plan + review of yesterday (Tue–Thu)"),
            ("① Sound", "0:35–1:40", "One sound, 3 words, word pairs + sound quiz"),
            ("② Sentence", "1:40–2:40", "Today's sentence + 3-speed shadowing"),
            ("③ 🇬🇧 Twist", "2:40–3:05", "Textbook English → what Mark really says. Just one"),
            ("④ Swap", "3:05–4:15", "Two rounds: repeat → students say it first"),
            ("⑤ Answer me", "4:15–4:45", "Mark asks; students answer with today's sentence (5 s)"),
            ("⑥ Dialogue", "4:45–5:35", "Short dialogue → role-play (students take Joy's part)"),
            ("⑦ British story", "5:35–6:30", "Mark's 1-minute story about Britain (subtitled)"),
            ("⑧ Build-up + homework", "6:30–8:05", "Line by line → all at once, homework, today's twist once more")]

DAYS = []

# ---------------------------------------------------------------- DAY 1
DAYS.append(dict(
 ko="DAY 1 (월) · Hello! I'm ___. · 🇬🇧 Lovely to meet you!",
 en="DAY 1 (Mon) · Hello! I'm ___. · 🇬🇧 Lovely to meet you!",
 tag=("월", "Mon"),
 sections=[
  (("0 · 인사 + 오늘의 순서", "0 · Hello + today's plan"), [
   ("M", "Hello, everyone! I'm Mark. Welcome to Cub Class!"),
   ("J", "안녕하세요, 여러분! 조이쌤이에요. 드디어 첫날이에요 🎉 오늘은 영어로 나를 소개하는 첫 문장을 배워요. 영국 사람이 진짜 쓰는 말로요.",
         "Hello, everyone! I'm Joy. It's finally day one. Today we learn your first self-intro line, the way British people really say it."),
   ("C", "오늘의 순서: ① /æ/ ② Hello! I'm ___. ③ 🇬🇧 Lovely to meet you! ④ 바꿔 말하기 ⑤ 대답해 보기 ⑥ 모임 대화 ⑦ 영국 이야기 ⑧ 이어 말하기 + 숙제",
         "Today's plan: ① /æ/ ② Hello! I'm ___. ③ 🇬🇧 Lovely to meet you! ④ Swap ⑤ Answer me ⑥ Meetup dialogue ⑦ British story ⑧ Build-up + homework"),
  ]),
  (("① 소리 /æ/", "① Sound /æ/"), [
   ("M", "Today's sound is /æ/. Listen. Apple. ⏸ Cat. ⏸ Bag. ⏸"),
   ("J", "한국어 '애'보다 입을 양옆으로 크게 벌리고, 턱을 아래로 툭. 작게 '에' 하면 egg처럼 들려요.",
         "Open wider than Korean '애' and drop your jaw. Small, it sounds like 'egg'."),
   ("M", "Watch my mouth. Aaa-pple. ⏸ Caaat. ⏸ Baaag. ⏸ Faster: bag, cat, apple. ⏸ Lovely!"),
   ("C", "/æ/ · apple 애플 · cat 캣 · bag 백 · 👄 입은 양옆으로 크게", "/æ/ · apple · cat · bag · 👄 mouth wide"),
  ]),
  (("② 문장 Hello! I'm ___.", "② Sentence · Hello! I'm ___."), [
   ("J", "학교에서 \"My name is ___\" 배우셨죠? 틀린 건 아닌데, 처음 만난 사람한테 쓰면 면접처럼 딱딱해요.",
         "At school you learnt 'My name is ___'. Not wrong, but with someone new it sounds like a job interview."),
   ("M", "In real life, I just say: Hello! I'm Mark. ⏸"),
   ("J", "I'm은 I am을 붙인 말이에요. 붙여서 '아임'.", "'I'm' is 'I am' joined. Say it as one: 'I'm'."),
   ("M", "I'm. ⏸ I'm Mark. ⏸ Hello! I'm Mark. ⏸"),
   ("C", "😐 ~~My name is Jenny.~~ → 😊 **Hello! I'm Jenny.**", "😐 ~~My name is Jenny.~~ → 😊 **Hello! I'm Jenny.**"),
   ("J", "이제 쉐도잉! 마크쌤 바로 뒤에서 그림자처럼 따라 해요. 천천히, 보통, 마크쌤 속도, 세 번이에요.",
         "Now shadowing: follow right behind Mark like a shadow. Slow, normal, then Mark's speed."),
   ("M", "Slowly. Hello! … I'm … Mark. ⏸ Normal. Hello! I'm Mark. ⏸ My speed. Hello! I'm Mark! ⏸"),
   ("M", "Now you. Hello! I'm … ⏸ Your name! Lovely."),
  ]),
  (("③ 🇬🇧 한 끗 · Lovely to meet you!", "③ 🇬🇧 Twist · Lovely to meet you!"), [
   ("J", "오늘의 영국식 한 끗! 우리가 아는 Nice to meet you, 마크쌤은 이렇게 말해요.",
         "Today's British twist! We know 'Nice to meet you'. Mark says this."),
   ("M", "Lovely to meet you! ⏸"),
   ("J", "lovely는 영국 사람들이 정말 자주 써요. '좋은, 반가운, 멋진'을 다 lovely로 해요. 마크쌤이 \"Lovely!\" 하면 잘했다는 뜻이에요 😊",
         "Brits use 'lovely' for nice, kind, great, everything. When Mark says 'Lovely!', you did well."),
   ("M", "Lovely to meet you. ⏸ Lovely to meet you! ⏸"),
   ("C", "📘 Nice to meet you. → 🇬🇧 **Lovely to meet you!** 🗣 러블리 투 미-츄", "📘 Nice to meet you. → 🇬🇧 **Lovely to meet you!**"),
  ]),
  (("④ 바꿔 말하기 (두 바퀴)", "④ Swap (two rounds)"), [
   ("J", "빈칸만 바꿔 볼게요. 이름 말고 나에 대한 것도 넣을 수 있어요. 첫 바퀴는 따라 하세요!",
         "Just change the blank. You can say things about yourself too. Round one: repeat after Mark!"),
   ("M", "I'm Jenny. ⏸ I'm a teacher. ⏸ I'm a student. ⏸"),
   ("J", "직업 앞에는 a를 붙여요. a teacher, a student.", "Put 'a' before a job: a teacher, a student."),
   ("M", "I'm a coffee lover. ⏸"),
   ("J", "coffee lover는 \"커피를 정말 좋아하는 사람\". 좋아하는 것 + lover로 나를 소개할 수 있어요. a dog lover, a book lover!",
         "'Coffee lover' = someone who loves coffee. Anything + 'lover' describes you: a dog lover, a book lover!"),
   ("M", "I'm new here. ⏸"),
   ("J", "두 번째 바퀴! 이번엔 화면의 한국어를 보고 여러분이 먼저 말해요. 그다음 마크쌤이 정답을 말해요.",
         "Round two! Look at the Korean on screen and say it first. Then Mark says the answer."),
   ("M", "Ready? ⏳ I'm a teacher. ⏳ I'm a student. ⏳ I'm a coffee lover. ⏳ I'm new here. Brilliant!"),
   ("C", "1바퀴: 5줄 (지금 줄에 하늘색) / 2바퀴: 한국어만 먼저 → 5초 뒤 영어 정답",
         "Round 1: 5 lines (current line in sky blue) / Round 2: Korean first → English answer after 5 s"),
  ]),
  (("⑤ 대답해 보기", "⑤ Answer me"), [
   ("J", "이제 마크쌤이 여러분한테 물어봐요. What's your name? 은 \"이름이 뭐예요?\" 오늘 배운 문장으로 대답하면 돼요. 5초 드릴게요!",
         "Now Mark asks you. 'What's your name?' means 이름이 뭐예요. Answer with today's sentence. You've got 5 seconds!"),
   ("M", "What's your name? ⏳ … Hello! I'm Mark. Lovely to meet you!"),
   ("M", "Are you new here? ⏳ … Yes! I'm new here."),
  ]),
  (("⑥ 대화 · 영어 모임에서 처음 만났을 때", "⑥ Dialogue · Meeting at an English meetup"), [
   ("J", "영어 모임에 처음 간 날이에요. 마크쌤이 먼저 인사해요.", "It's your first day at an English meetup. Mark says hello first."),
   ("M", "Hello! I'm Mark."),
   ("J", "Hello! I'm Joy. I'm new here.", "Hello! I'm Joy. I'm new here. (in English)"),
   ("M", "Oh, lovely to meet you, Joy!"),
   ("J", "Lovely to meet you, too!", "Lovely to meet you, too! (in English)"),
   ("J", "아까 배운 I'm new here, 이럴 때 써요. \"저 처음 왔어요.\" 이제 역할극! 여러분이 조이예요. 조이쌤 자리가 비어 있어요.",
         "'I'm new here' from the swap: this is when you use it. Now role-play! You're Joy; Joy's lines are blank."),
   ("M", "Hello! I'm Mark. ⏳ Oh, lovely to meet you! ⏳ Well done!"),
   ("C", "대화 4줄 + ⭐ Lovely to meet you! → 금요일 발표 마지막 문장 / 역할극: 조이 줄은 빈칸",
         "4 dialogue lines + ⭐ 'Lovely to meet you!' = last line of Friday's show / role-play: Joy's lines blank"),
  ]),
  (("⑦ 마크쌤의 영국 이야기 · Lovely!", "⑦ Mark's British story · Lovely!"), [
   ("J", "마크쌤의 1분 영국 이야기! 다 못 알아들어도 괜찮아요. 자막 보면서 편하게 들어요.",
         "Mark's one-minute British story! You don't need every word. Relax and read the subtitles."),
   ("M", "In England, we say 'lovely' all the time. A cup of tea? Lovely. A sunny day? Lovely. "
         "A rainy day? Hmm… still lovely! At the shop, I say: 'Lovely, thank you!' "
         "On the bus, the driver says: 'Thanks, love!' It's a warm, friendly word. "
         "So when you meet someone new, smile and say: 'Lovely to meet you!'"),
   ("J", "버스 기사님도 \"Thanks, love!\" 한대요 😊 영국은 lovely의 나라예요.", "Even bus drivers say 'Thanks, love!' Britain is the land of 'lovely'."),
   ("C", "영어 + 한국어 자막 (한 문장씩)", "English + Korean subtitles, one sentence at a time"),
  ]),
  (("⑧ 이어 말하기 + 숙제", "⑧ Build-up + homework"), [
   ("J", "오늘의 이어 말하기! 두 문장을 and로 붙여요. 한 줄씩 따라 하고, 그다음 한 번에!",
         "Today's build-up: join two sentences with 'and'. Line by line, then all at once!"),
   ("M", "Hello! I'm Mark, ⏸ and I'm a teacher. ⏸ All together: Hello! I'm Mark, and I'm a teacher. ⏸"),
   ("M", "Your turn: Hello! I'm ___, and I'm ___. ⏳"),
   ("J", "숙제는 밤 9시까지 내 숙제방에!", "Homework in your homework room by 9 pm!"),
   ("HW", ["소리: apple, cat, bag",
           "따라 말하기: Hello! I'm Mark. Lovely to meet you! 두 번",
           "이어 말하기: **Hello! I'm ___, and I'm ___.** (예: Hello! I'm Jenny, and I'm a coffee lover.)"],
          ["Sound: apple, cat, bag",
           "Repeat: Hello! I'm Mark. Lovely to meet you! (twice)",
           "Build-up: **Hello! I'm ___, and I'm ___.** (e.g. Hello! I'm Jenny, and I'm a coffee lover.)"]),
   ("J", "오늘 녹음은 입학 녹음이에요. 졸업 날 다시 들려 드릴게요 😊 다 보셨으면 응원방에 이모티콘 꾹! 👍",
         "Today's recording is your first-day recording; we'll play it back at graduation. Tap an emoji in the cheer room!"),
   ("M", "Well done, everyone. See you tomorrow!"),
  ]),
 ]))

# ---------------------------------------------------------------- DAY 2
DAYS.append(dict(
 ko="DAY 2 (화) · I'm from ___. I live in ___. · 🇬🇧 flat",
 en="DAY 2 (Tue) · I'm from ___. I live in ___. · 🇬🇧 flat",
 tag=("화", "Tue"),
 sections=[
  (("0 · 인사 + 오늘의 순서", "0 · Hello + today's plan"), [
   ("M", "Hello again, everyone! Lovely to see you."),
   ("J", "오늘은 어디서 왔는지, 어디 사는지. 어제 문장에 붙이면 벌써 자기소개 세 줄이에요!",
         "Today: where you're from and where you live. Add it to yesterday's and you have three lines!"),
   ("C", "① /e/ ② I'm from / I live in ③ 🇬🇧 flat ④ 바꿔 말하기 ⑤ 대답해 보기 ⑥ 대화 ⑦ 영국 이야기 ⑧ 이어 말하기 + 숙제",
         "① /e/ ② I'm from / I live in ③ 🇬🇧 flat ④ Swap ⑤ Answer me ⑥ Dialogue ⑦ British story ⑧ Build-up + homework"),
  ]),
  (("① 소리 /e/", "① Sound /e/"), [
   ("M", "Today's sound is /e/. Egg. ⏸ Bed. ⏸ Pen. ⏸"),
   ("J", "어제 /æ/보다 입을 조금만 벌려요. 한국어 '에'와 거의 같아요.", "Open less than yesterday's /æ/. Almost the same as Korean '에'."),
   ("M", "Bag ⏸ bed. ⏸ Pan ⏸ pen. ⏸ Egg, bed, pen. ⏸ Brilliant!"),
   ("C", "/e/ · egg 에그 · bed 베드 · pen 펜 · 짝 단어 bag–bed · pan–pen", "/e/ · egg · bed · pen · pairs bag–bed · pan–pen"),
  ]),
  (("② 문장", "② Sentence"), [
   ("M", "I'm from Oxford. ⏸ I live in England. ⏸"),
   ("J", "I'm from = 고향, 자란 곳. I live in = 지금 사는 곳. 부산에서 자라서 서울에 살면 둘 다 쓰면 돼요.",
         "'I'm from' = where you grew up. 'I live in' = where you live now. Use both."),
   ("J", "live는 짧게 '리브'예요. '라이브'가 아니에요.", "'Live' is short, 'liv', not 'laiv'."),
   ("M", "Live. ⏸ I live in England. ⏸"),
   ("C", "🏡 I'm from ___ = 고향 / 📍 I live in ___ = 지금 사는 곳", "🏡 I'm from ___ = hometown / 📍 I live in ___ = now"),
   ("J", "쉐도잉 세 번! 천천히, 보통, 마크쌤 속도.", "Shadowing three times: slow, normal, Mark's speed."),
   ("M", "Slowly. I'm from … Oxford. ⏸ I live in … England. ⏸ Normal. I'm from Oxford. I live in England. ⏸ My speed. I'm from Oxford. I live in England. ⏸"),
  ]),
  (("③ 🇬🇧 한 끗 · flat", "③ 🇬🇧 Twist · flat"), [
   ("J", "아파트, 영어로 apartment라고 배우셨죠? 영국에서는 이렇게 말해요.", "You learnt 'apartment'. In Britain they say this."),
   ("M", "Flat. ⏸ I live in a flat. ⏸"),
   ("J", "영국 드라마에서 flat이 나오면 '아파트'예요. 마크쌤 고향 말이에요 🇬🇧", "In British dramas, 'flat' means apartment. Mark's home English."),
   ("C", "📘 apartment → 🇬🇧 **flat** 🗣 플랫", "📘 apartment → 🇬🇧 **flat**"),
  ]),
  (("④ 바꿔 말하기 (두 바퀴)", "④ Swap (two rounds)"), [
   ("M", "I'm from Busan. ⏸ I'm from Korea. ⏸ I live in Seoul. ⏸ I live in a flat. ⏸ I live in a flat in Seoul. ⏸"),
   ("J", "in이 두 번! \"서울에 있는 플랫에 살아요.\" 두 번째 바퀴는 한국어 보고 먼저 말해요!",
         "'In' twice! Round two: look at the Korean and say it first!"),
   ("M", "Ready? ⏳ I'm from Busan. ⏳ I live in Seoul. ⏳ I live in a flat. ⏳ I live in a flat in Seoul. Lovely!"),
  ]),
  (("⑤ 대답해 보기", "⑤ Answer me"), [
   ("J", "Where are you from? 은 \"어디 출신이에요?\", Where do you live? 는 \"어디 살아요?\" 5초 안에 대답!",
         "'Where are you from?' and 'Where do you live?' Answer in 5 seconds!"),
   ("M", "Where are you from? ⏳ … I'm from Oxford."),
   ("M", "Where do you live? ⏳ … I live in England."),
  ]),
  (("⑥ 대화", "⑥ Dialogue"), [
   ("J", "I'm from Seoul, and I live in Seoul.", "I'm from Seoul, and I live in Seoul. (in English)"),
   ("M", "Lovely! I'm from Oxford. I live in England."),
   ("J", "Oh! I live in a flat.", "Oh! I live in a flat. (in English)"),
   ("M", "A flat? Lovely!"),
   ("J", "맞장구는 Lovely! 하나면 충분해요. 이제 역할극! 조이쌤 자리에 여러분 이야기를 넣어요.",
         "'Lovely!' is all you need to react. Role-play now: put your own story in Joy's lines."),
   ("M", "⏳ I'm from England. I live in Seoul, too! ⏳ Me too! I live in a small flat. Well done!"),
  ]),
  (("⑦ 마크쌤의 영국 이야기 · flat", "⑦ Mark's British story · flat"), [
   ("J", "마크쌤의 영국 이야기! 영국 사람들은 어떤 집에 살까요?", "Mark's British story: what homes do British people live in?"),
   ("M", "In Britain, many young people live in a flat. A flat is often small. "
         "Sometimes it's above a shop, or in an old house. Many old flats have no lift, so you walk up the stairs. "
         "And British people love to say 'my flat'. 'Come to my flat for tea!' "
         "In Seoul, flats are very different. They are tall and new, with a lift. Lovely!"),
   ("J", "영국 플랫은 엘리베이터 없는 곳이 많대요 😮 마크쌤이 말한 lift가 바로 영국식 '엘리베이터'예요. 미국에선 elevator, 영국에선 lift!", "Many British flats have no lift! 'Lift' is the British word; Americans say 'elevator'."),
   ("C", "영어 + 한국어 자막 (한 문장씩)", "English + Korean subtitles"),
  ]),
  (("⑧ 이어 말하기 + 숙제", "⑧ Build-up + homework"), [
   ("J", "어제 문장 + 오늘 문장! 한 줄씩, 그다음 한 번에.", "Yesterday's + today's! Line by line, then all at once."),
   ("M", "Hello! I'm Mark, and I'm a teacher. ⏸ I'm from Oxford. ⏸ I live in England. ⏸ All together! ⏸⏸"),
   ("J", "숙제는 밤 9시까지!", "Homework by 9 pm!"),
   ("HW", ["소리: egg, bed, pen", "따라 말하기: I'm from Oxford. I live in a flat. 두 번",
           "이어 말하기: **어제 문장 + I'm from ___. I live in ___.**"],
          ["Sound: egg, bed, pen", "Repeat: I'm from Oxford. I live in a flat. (twice)",
           "Build-up: **yesterday's sentence + I'm from ___. I live in ___.**"]),
   ("M", "Two days done. Lovely work!"),
   ("J", "응원방에 이모티콘 꾹! 👍", "Tap an emoji in the cheer room!"),
  ]),
 ]))

# ---------------------------------------------------------------- DAY 3
DAYS.append(dict(
 ko="DAY 3 (수) · I like ___. / I don't like ___. · 🇬🇧 I LOVE ___",
 en="DAY 3 (Wed) · I like ___. / I don't like ___. · 🇬🇧 I LOVE ___",
 tag=("수", "Wed"),
 sections=[
  (("0 · 인사 + 오늘의 순서", "0 · Hello + today's plan"), [
   ("M", "Hello, everyone! Day three. You're doing so well."),
   ("J", "오늘은 좋아하는 것, 싫어하는 것. 처음 만난 사람과 이야기 이어 가기 제일 좋은 문장이에요.",
         "Today: likes and dislikes, the best sentences for keeping a chat going."),
   ("C", "① /ɪ/ ② I like / I don't like ③ 🇬🇧 I LOVE ④ 바꿔 말하기 ⑤ 대답해 보기 ⑥ 대화 ⑦ 영국 이야기 ⑧ 이어 말하기 + 숙제",
         "① /ɪ/ ② I like / I don't like ③ 🇬🇧 I LOVE ④ Swap ⑤ Answer me ⑥ Dialogue ⑦ British story ⑧ Build-up + homework"),
  ]),
  (("① 소리 /ɪ/", "① Sound /ɪ/"), [
   ("M", "Today's sound is /ɪ/. Sit. ⏸ Big. ⏸ Fish. ⏸"),
   ("J", "'이'를 짧게, 힘 빼고. 길게 '이-' 하면 다른 단어가 돼요.", "Short, relaxed '이'. Long '이-' is a different word."),
   ("M", "Sit ⏸ seat. ⏸ Ship ⏸ sheep. ⏸ Sit, big, fish. ⏸"),
   ("J", "ship은 배, sheep은 양 🐑", "Ship = boat, sheep = the animal."),
  ]),
  (("② 문장", "② Sentence"), [
   ("M", "I like tea. ⏸ I like coffee, too. ⏸ I don't like Mondays! ⏸"),
   ("J", "don't = do not, '돈트'. 끝의 t는 아주 살짝. 고양이처럼 셀 수 있는 건 끝에 s: I like cats. 커피처럼 셀 수 없으면 그대로: I like coffee.",
         "'Don't' = do not; light 't'. Countable things take 's' (I like cats); coffee stays the same."),
   ("M", "I like cats. ⏸ I like tea. ⏸"),
   ("C", "I like cat**s**. (셀 수 있음) / I like coffee. (셀 수 없음)", "I like cat**s**. (countable) / I like coffee. (uncountable)"),
   ("J", "쉐도잉 세 번!", "Shadowing three times!"),
   ("M", "Slowly. I like … tea. ⏸ I don't like … Mondays. ⏸ Normal. I like tea. I don't like Mondays. ⏸ My speed. I like tea. I don't like Mondays! ⏸"),
  ]),
  (("③ 🇬🇧 한 끗 · I LOVE ___", "③ 🇬🇧 Twist · I LOVE ___"), [
   ("J", "\"I like it very much\" 배우셨죠? 진짜 좋아하면 그냥 이렇게 말해요.", "You learnt 'I like it very much'. If you really like it, just say this."),
   ("M", "I love tea. ⏸"),
   ("J", "강세는 LOVE에 꾹! 마음을 담아서.", "Stress LOVE! Mean it."),
   ("M", "I LOVE tea. ⏸ I LOVE cats. ⏸"),
   ("C", "📘 I like it very much. → 🇬🇧 **I LOVE it!** 🗣 아이 러브 잇", "📘 I like it very much. → 🇬🇧 **I LOVE it!**"),
  ]),
  (("④ 바꿔 말하기 (두 바퀴)", "④ Swap (two rounds)"), [
   ("M", "I love K-dramas. ⏸ I love cats. ⏸ I like coffee. ⏸ I don't like cucumbers. ⏸ I don't like Mondays! ⏸"),
   ("J", "월요일 싫은 건 전 세계 공통이죠 😂 두 번째 바퀴, 한국어 보고 먼저!", "Nobody likes Mondays! Round two: Korean first!"),
   ("M", "Ready? ⏳ I love K-dramas. ⏳ I like coffee. ⏳ I don't like cucumbers. ⏳ I don't like Mondays! Brilliant!"),
  ]),
  (("⑤ 대답해 보기", "⑤ Answer me"), [
   ("J", "Do you like ___? 는 \"___ 좋아해요?\" 좋으면 I love, 싫으면 I don't like로 대답해요!",
         "'Do you like ___?' Answer with 'I love…' or 'I don't like…'!"),
   ("M", "Do you like coffee? ⏳ … Yes! I love coffee. And I love tea!"),
   ("M", "Do you like Mondays? ⏳ … I don't like Mondays!"),
  ]),
  (("⑥ 대화", "⑥ Dialogue"), [
   ("M", "I love tea."),
   ("J", "Me too! And I love iced coffee!", "Me too! And I love iced coffee! (in English)"),
   ("M", "Iced coffee? In winter?"),
   ("C", "Me too! 나도요! · iced coffee 🧊 아이스커피 (ice coffee ❌) · In winter? 겨울에도요?", "Me too! · iced coffee (not 'ice coffee') · In winter?"),
   ("J", "Yes! And I love dogs.", "Yes! And I love dogs. (in English)"),
   ("M", "Me too!"),
   ("J", "이제 역할극! 조이쌤 자리에 내가 좋아하는 걸 넣어 봐요.", "Role-play: put what you like into Joy's lines."),
   ("M", "I love tea. ⏳ Coffee? Oh no! ⏳ Me too! Lovely!"),
  ]),
  (("⑦ 마크쌤의 영국 이야기 · tea", "⑦ Mark's British story · tea"), [
   ("J", "영국 하면 역시 홍차! 마크쌤의 차 이야기예요.", "Britain means tea! Mark's tea story."),
   ("M", "British people love tea. We drink it in the morning, at work, and after dinner. "
         "We drink it with milk. Bad day? 'Let's have a cup of tea.' Good news? 'Let's have a cup of tea!' "
         "When a friend comes to see me, the first thing I say is: 'Tea?' "
         "I love tea. And I'm not sorry!"),
   ("J", "좋은 일에도 나쁜 일에도 \"차 한잔하자\" 😄", "Good day or bad day: 'Let's have a cup of tea.'"),
   ("C", "영어 + 한국어 자막 (한 문장씩)", "English + Korean subtitles"),
  ]),
  (("⑧ 이어 말하기 + 숙제", "⑧ Build-up + homework"), [
   ("M", "Hello! I'm Mark, and I'm a teacher. ⏸ I'm from Oxford. ⏸ I live in England. ⏸ I love tea and coffee. I don't like Mondays! ⏸ All together! ⏸⏸"),
   ("J", "숙제는 밤 9시까지!", "Homework by 9 pm!"),
   ("HW", ["소리: sit, big, fish", "따라 말하기: I love tea. I don't like Mondays. 두 번",
           "이어 말하기: **어제까지 문장 + I love ___. I don't like ___.**"],
          ["Sound: sit, big, fish", "Repeat: I love tea. I don't like Mondays. (twice)",
           "Build-up: **everything so far + I love ___. I don't like ___.**"]),
   ("M", "See you tomorrow!"),
   ("J", "응원방에 이모티콘 꾹! 👍", "Tap an emoji in the cheer room!"),
  ]),
 ]))

# ---------------------------------------------------------------- DAY 4
DAYS.append(dict(
 ko="DAY 4 (목) · I have ___. · 🇬🇧 I've got",
 en="DAY 4 (Thu) · I have ___. · 🇬🇧 I've got",
 tag=("목", "Thu"),
 sections=[
  (("0 · 인사 + 오늘의 순서", "0 · Hello + today's plan"), [
   ("M", "Hello, everyone! Day four. Tomorrow is our first Friday show!"),
   ("J", "오늘은 가족, 반려동물, 가진 것. 오늘 문장까지 하면 금요일 자기소개 준비 끝!",
         "Today: family, pets, things you have. Then you're ready for Friday's self-intro!"),
   ("C", "① /ʌ/ ② I have ___. ③ 🇬🇧 I've got ④ 바꿔 말하기 ⑤ 대답해 보기 ⑥ 대화 ⑦ 영국 이야기 ⑧ 이어 말하기 + 숙제 + 금요일 예고",
         "① /ʌ/ ② I have ___. ③ 🇬🇧 I've got ④ Swap ⑤ Answer me ⑥ Dialogue ⑦ British story ⑧ Build-up + homework + Friday preview"),
  ]),
  (("① 소리 /ʌ/", "① Sound /ʌ/"), [
   ("M", "Today's sound is /ʌ/. Cup. ⏸ Bus. ⏸ Sun. ⏸"),
   ("J", "힘 빼고 짧게 '어'. 한국어 '컵', '버스'랑 거의 같아서 쉬워요.", "A short, relaxed '어', like Korean '컵', '버스'. Easy!"),
   ("M", "Cup ⏸ cap. ⏸ Bug ⏸ bag. ⏸ Cup, bus, sun. ⏸ Lovely!"),
  ]),
  (("② 문장", "② Sentence"), [
   ("M", "I have a cup. ⏸ I have a bag. ⏸"),
   ("J", "가족 소개는 I have ___로 시작하면 쉬워요. 하나면 a, 둘 이상이면 숫자 + s.", "Start with 'I have ___'. One: 'a'. Two or more: number + 's'."),
   ("M", "I have a cat. ⏸ I have two cats. ⏸"),
   ("C", "I have **a** cat. / I have **two** cat**s**.", "I have **a** cat. / I have **two** cat**s**."),
   ("J", "쉐도잉 세 번!", "Shadowing three times!"),
   ("M", "Slowly. I have … a bag. ⏸ Normal. I have a bag. ⏸ My speed. I have a bag! ⏸"),
  ]),
  (("③ 🇬🇧 한 끗 · I've got", "③ 🇬🇧 Twist · I've got"), [
   ("J", "영국에서는 I have보다 I've got을 훨씬 많이 써요. 뜻은 똑같아요.", "In Britain, 'I've got' is far more common than 'I have'. Same meaning."),
   ("M", "I've got a cup. ⏸ I've got a bag. ⏸"),
   ("J", "미국 드라마에선 I have, 영국 드라마에선 I've got! 둘 다 알아 두면 들려요.", "American dramas: 'I have'. British dramas: 'I've got'!"),
   ("C", "📘 I have a dog. → 🇬🇧 **I've got a dog.** 🗣 아이브 갓 어 독", "📘 I have a dog. → 🇬🇧 **I've got a dog.**"),
  ]),
  (("④ 바꿔 말하기 (두 바퀴)", "④ Swap (two rounds)"), [
   ("M", "I've got a dog. ⏸ I've got a cat. ⏸ I've got two kids. ⏸ I've got a sister. ⏸ I've got a question! ⏸"),
   ("J", "I've got a question! \"질문 있어요!\" 수업에서도, 회사에서도 바로 써요. 두 번째 바퀴, 한국어 보고 먼저!",
         "'I've got a question!' Use it in class or at work. Round two: Korean first!"),
   ("M", "Ready? ⏳ I've got a dog. ⏳ I've got two kids. ⏳ I've got a sister. ⏳ I've got a question! Brilliant!"),
  ]),
  (("⑤ 대답해 보기", "⑤ Answer me"), [
   ("J", "Have you got ___? 는 \"___ 있어요?\" I've got으로 대답해요!", "'Have you got ___?' Answer with 'I've got…'!"),
   ("M", "Have you got a pet? ⏳ … Lovely! I love dogs."),
   ("M", "Have you got brothers or sisters? ⏳ … Lovely!"),
  ]),
  (("⑥ 대화", "⑥ Dialogue"), [
   ("J", "I've got a dog. My dog's name is Sarang. It means 'love'!", "I've got a dog. My dog's name is Sarang. It means 'love'! (in English)"),
   ("M", "Aww! I love dogs!"),
   ("J", "I've got a brother and a sister.", "I've got a brother and a sister. (in English)"),
   ("C", "오빠 · 형 · 남동생 = brother / 언니 · 누나 · 여동생 = sister", "Korean has separate words for older and younger; English just says brother / sister"),
   ("M", "I've got twelve students!"),
   ("J", "마크쌤 학생이 바로 여러분이에요 😊 이제 역할극! 조이쌤 자리에 내 이야기를.", "Mark's students are you! Role-play: your story in Joy's lines."),
   ("M", "⏳ Aww! I love dogs! ⏳ I've got twelve students! Lovely!"),
  ]),
  (("⑦ 마크쌤의 영국 이야기 · I've got", "⑦ Mark's British story · I've got"), [
   ("J", "영국 사람들은 I've got을 하루에 몇 번이나 쓸까요?", "How many times a day do Brits say 'I've got'?"),
   ("M", "In Britain, you hear 'I've got' everywhere. "
         "In the morning: 'I've got a meeting at nine.' At lunch: 'I've got ten minutes.' "
         "Feeling ill? 'I've got a cold.' And with friends: 'I've got a new dog!' "
         "British people love dogs. You can see dogs in shops, on trains, even in cafés. "
         "Have you got a dog? Tell me tomorrow!"),
   ("J", "영국은 카페에도 강아지가 같이 들어간대요 🐶", "In Britain, dogs even go into cafés!"),
   ("C", "영어 + 한국어 자막 (한 문장씩)", "English + Korean subtitles"),
  ]),
  (("⑧ 이어 말하기 + 숙제 + 금요일 예고", "⑧ Build-up + homework + Friday preview"), [
   ("M", "Listen. This is my whole week. ⏸"),
   ("Q", "Hello! I'm Mark, and I'm a teacher. I'm from Oxford. I live in England. I love tea, coffee and dogs. I don't like Mondays! I've got lots of lovely students. Lovely to meet you!"),
   ("J", "이게 바로 내일 발표예요! 이번 주에 배운 걸 다 이으면 30초 자기소개가 돼요. 숙제는 밤 9시까지!",
         "This is tomorrow's show! This week's lines together make a 30-second self-intro. Homework by 9 pm!"),
   ("HW", ["소리: cup, bus, sun", "따라 말하기: I've got a cup. I've got a bag. 두 번",
           "이어 말하기: **어제까지 문장 + I've got ___.**"],
          ["Sound: cup, bus, sun", "Repeat: I've got a cup. I've got a bag. (twice)",
           "Build-up: **everything so far + I've got ___.**"]),
   ("J", "내일 아침 응원방에 마크쌤 시범 영상이랑 빈칸 대본이 올라가요. 녹음이나 영상으로 자정 전까지 보내 주세요.",
         "Tomorrow morning: Mark's model video and a fill-in script in the cheer room. Send yours before midnight."),
   ("M", "I can't wait to hear you. See you tomorrow!"),
   ("J", "응원방에 이모티콘 꾹! 👍", "Tap an emoji in the cheer room!"),
   ("C", "금요일 대본 틀: Hello! I'm ___, and I'm ___. / I'm from ___. I live in ___. / I love ___. I don't like ___. / I've got ___. / Lovely to meet you!",
         "Friday script frame: Hello! I'm ___, and I'm ___. / I'm from ___. I live in ___. / I love ___. I don't like ___. / I've got ___. / Lovely to meet you!"),
  ]),
 ]))

# ---------------------------------------------------------------- v4 extras: review, sound quiz, closing recap
REVIEW = {  # days 2–4: quick review of yesterday, inserted after the plan card
 1: [("J", "시작 전에 어제 복습! 마크쌤이 물어보면 어제 문장으로 대답해요.", "Quick review first! Answer Mark with yesterday's sentence."),
     ("M", "Hello! I'm Mark. And you? ⏳ … Lovely to meet you! ⏸")],
 2: [("J", "어제 복습부터! 어디서 왔는지, 어디 사는지.", "Review first: where you're from, where you live."),
     ("M", "Where are you from? ⏳ … Where do you live? ⏳ … Lovely!")],
 3: [("J", "어제 복습! 좋아하는 거, 싫어하는 거.", "Review: likes and dislikes."),
     ("M", "What do you love? ⏳ … What don't you like? ⏳ … Brilliant!")],
}
QUIZ = [  # sound quiz, appended to ① for every day
 [("J", "소리 퀴즈! 마크쌤이 둘 중 하나만 말해요. 1번일까, 2번일까?", "Sound quiz! Mark says one word of each pair. Is it 1 or 2?"),
  ("M", "Number one or two? … Bag. ⏳ It's bag! … Pen. ⏳ It's pen! … Cat. ⏳ Cat! Lovely."),
  ("C", "퀴즈: ① bag ② beg / ① pan ② pen / ① cat ② cut", "Quiz: ① bag ② beg / ① pan ② pen / ① cat ② cut")],
 [("J", "소리 퀴즈! 1번일까, 2번일까?", "Sound quiz! 1 or 2?"),
  ("M", "Number one or two? … Bed. ⏳ It's bed! … Man. ⏳ It's man! … Pen. ⏳ Pen! Brilliant."),
  ("C", "퀴즈: ① bad ② bed / ① man ② men / ① pan ② pen", "Quiz: ① bad ② bed / ① man ② men / ① pan ② pen")],
 [("J", "소리 퀴즈! 짧은 '이'일까, 긴 '이-'일까?", "Sound quiz! Short or long?"),
  ("M", "Number one or two? … Ship. ⏳ It's ship! … Seat. ⏳ It's seat! … Fill. ⏳ Fill! Lovely."),
  ("C", "퀴즈: ① ship ② sheep / ① sit ② seat / ① fill ② feel", "Quiz: ① ship ② sheep / ① sit ② seat / ① fill ② feel")],
 [("J", "소리 퀴즈! 1번일까, 2번일까?", "Sound quiz! 1 or 2?"),
  ("M", "Number one or two? … Cup. ⏳ It's cup! … Bag. ⏳ It's bag! … Bus. ⏳ Bus! Brilliant."),
  ("C", "퀴즈: ① cup ② cap / ① bug ② bag / ① bus ② boss", "Quiz: ① cup ② cap / ① bug ② bag / ① bus ② boss")],
]
RECAP = [  # closing recap, appended to ⑧ just before Mark's goodbye
 ("Hello! I'm ___.", "Lovely to meet you!"), ("I live in ___.", "I live in a flat."),
 ("I like ___.", "I LOVE ___!"), ("I have ___.", "I've got ___."),
]
for i, day in enumerate(DAYS):
    secs = day["sections"]
    secs[1][1].extend(QUIZ[i])
    if i in REVIEW:
        secs[0][1].extend(REVIEW[i])
    a, b = RECAP[i]
    last = secs[-1][1]
    pos = max(k for k, it in enumerate(last) if it[0] == "M")
    last.insert(pos, ("J", f"마지막으로 오늘의 한 끗 한 번 더! 마크쌤 따라 크게.", "Last: today's twist once more, loud!"))
    last.insert(pos + 1, ("M", f"{a} ⏸ {b} ⏸ One more time: {b} ⏸"))

# ---------------------------------------------------------------- Day 1: Joy explains why we start easy (Joy, 17 Dec)
DAYS[0]["sections"][0][1].extend([
 ("J", "시작 전에 하나만 말씀드릴게요. 처음 며칠은 \"이 정도는 아는데?\" 싶으실 수 있어요. "
       "영유에서도 아이가 알파벳을 이미 알아도 파닉스부터 다시 해요. 부모님들이 \"우리 아이는 다 아는데 더 어려운 걸로 해 주세요\" 하셔도요. "
       "기초가 탄탄하지 않으면 나중에 어려워져서 결국 포기하게 되거든요.",
       "Before we start: the first days may feel easy. In English kindergartens, children redo phonics even if they know the alphabet, "
       "even when parents ask for something harder. Without strong basics, it gets hard later and people give up."),
 ("J", "대신 하루하루 말하는 양이 조금씩 늘어나요. 오늘은 한 문장, 금요일엔 30초 자기소개! "
       "쉬운 문장을 자신 있게 말하는 것부터, 같이 탄탄하게 시작해요 💪",
       "But you'll speak a little more every day: one sentence today, a 30-second self-intro on Friday. "
       "Let's start by saying easy sentences with confidence, and build strong basics together."),
 ("M", "Easy first, then step by step. You can do this!"),
])

# ---------------------------------------------------------------- v4.1 (Joy, 17 Dec): drop repeated "how to" cues
# Day 1 keeps one spoken explanation of each activity; Days 2–4 show it as an on-screen label instead.
_LABEL = {
 "shadow": ("C", "🔁 쉐도잉: ① 천천히 ② 보통 ③ 마크쌤 속도", "🔁 Shadowing: ① slow ② normal ③ Mark's speed"),
 "round2": ("C", "2바퀴 🔄 한국어 보고 내가 먼저!", "Round 2 🔄 Korean first, you speak first!"),
 "quiz":   None,  # the quiz card is already there
 "review": ("C", "🔙 어제 복습", "🔙 Review of yesterday"),
 "recap":  ("C", "⭐ 오늘의 한 끗 한 번 더!", "⭐ Today's twist once more!"),
}
_TRIM = {  # Joy lines that keep their first part, without the round-two instruction
 "in이 두 번! \"서울에 있는 플랫에 살아요.\" 두 번째 바퀴는 한국어 보고 먼저 말해요!":
   ("in이 두 번! \"서울에 있는 플랫에 살아요.\"", "'In' twice! 'A flat in Seoul.'"),
 "월요일 싫은 건 전 세계 공통이죠 😂 두 번째 바퀴, 한국어 보고 먼저!":
   ("월요일 싫은 건 전 세계 공통이죠 😂", "Nobody likes Mondays!"),
 "I've got a question! \"질문 있어요!\" 수업에서도, 회사에서도 바로 써요. 두 번째 바퀴, 한국어 보고 먼저!":
   ("I've got a question! \"질문 있어요!\" 수업에서도, 회사에서도 바로 써요.", "'I've got a question!' Use it in class or at work."),
}
def _kind(ko):
    if ko.startswith("쉐도잉 세 번") : return "shadow"
    if ko.startswith("소리 퀴즈"): return "quiz"
    if ko.startswith("시작 전에 어제 복습") or ko.startswith("어제 복습"): return "review"
    if ko.startswith("마지막으로 오늘의 한 끗"): return "recap"
    return None
for _i, _day in enumerate(DAYS):
    for _sec in _day["sections"]:
        _new = []
        for _it in _sec[1]:
            if _it[0] == "J":
                k = _kind(_it[1])
                if k == "recap" or (k and _i > 0):
                    if _LABEL[k]:
                        _new.append(_LABEL[k])
                    continue
                if _it[1] in _TRIM:
                    ko, en = _TRIM[_it[1]]
                    _new.append(("J", ko, en)); _new.append(_LABEL["round2"]); continue
            _new.append(_it)
        _sec[1][:] = _new

# ---------------------------------------------------------------- v4.2 (Joy, 17 Dec): shorter Day 1 opening
_open = DAYS[0]["sections"][0][1]
_k = [i for i, it in enumerate(_open) if it[0] == "J" and (it[1].startswith("시작 전에 하나만") or it[1].startswith("대신 하루하루"))]
assert len(_k) == 2
_open[_k[0]] = ("J", "처음 며칠은 \"아는 건데?\" 싶으실 수 있어요. 영유에서도 알파벳을 알아도 파닉스부터 해요. "
                     "기초가 탄탄해야 나중에 포기하지 않거든요. 대신 매일 말하는 양이 늘어서, 금요일엔 30초 자기소개! 💪",
                "The first days may feel easy. In English kindergartens, kids start with phonics even if they know the alphabet: "
                "strong basics stop you giving up later. You'll speak more every day; by Friday, a 30-second self-intro!")
del _open[_k[1]]

# ---------------------------------------------------------------- reaction cuts (Mark films in the UK, Joy in Korea; the editor mixes them in)
REACT_J = [("R-01", "소리 내어 웃기 (3초)", "Laugh out loud (3 s)"),
           ("R-02", "고개 끄덕이며 미소 (3초)", "Nod and smile (3 s)"),
           ("R-03", "듣는 표정: 마크쌤 말을 듣는 것처럼 살짝 끄덕끄덕 (5초)", "Listening face, small nods, as if Mark is talking (5 s)"),
           ("R-04", "놀람: \"와~!\" / \"오!\"", "Surprised: \"Wow!\" / \"Oh!\""),
           ("R-05", "박수 👏 + \"잘했어요!\"", "Clap + \"Well done!\" (in Korean)"),
           ("R-06", "엄지 척 👍 + \"Lovely!\"", "Thumbs up + \"Lovely!\""),
           ("R-07", "\"맞아요, 맞아요!\" 맞장구", "\"That's right!\" (in Korean)"),
           ("R-08", "손 흔들며 \"안녕~\" (시작용, 끝용 각각)", "Wave + \"Hi!\" and \"Bye!\" (one each)"),
           ("R-09", "아이스커피 들고 웃기 🧊 (수요일 대화용)", "Hold up an iced coffee and smile (for Wednesday's dialogue)")]
REACT_M = [("R-01", "Laugh out loud (3 s)"),
           ("R-02", "Nod and smile (3 s)"),
           ("R-03", "Listening face, small nods, as if Joy is talking (5 s)"),
           ("R-04", "Surprised: \"Oh!\" / \"Really?\""),
           ("R-05", "Clap + \"Well done!\""),
           ("R-06", "Thumbs up + \"Lovely!\" / \"Brilliant!\""),
           ("R-07", "\"Aww!\" (warm, for pets and stories)"),
           ("R-08", "Wave + \"Hello!\" and \"Bye!\" (one each)"),
           ("R-09", "Hold up a mug of tea and smile 🫖 (for Wednesday)")]

# ================================================================ v5 (Joy, 26 Dec 2026)
# Class names are 초급반 (Beginner) and 중급반 (Intermediate), not Cub Class / Bear Class.
# Cut numbers from v4.2 do not move: new cuts are "M+" / "J+" and take the previous number + a letter (목-41a).
def _sub(d, kind, start, new):
    hits = [(s[1], i) for s in DAYS[d]["sections"] for i, it in enumerate(s[1]) if it[0] == kind and it[1].startswith(start)]
    assert len(hits) == 1, (d, start, len(hits))
    lst, i = hits[0]
    lst[i:i + 1] = new if isinstance(new, list) else [new]

_sub(0, "M", "Hello, everyone! I'm Mark. Welcome", ("M", "Hello, everyone! I'm Mark. Welcome to the Beginner Class!"))
_sub(0, "J", "직업 앞에는 a를", [
 ("J", "직업 앞에는 a를 붙여요. a teacher, a student. 화면에서 내 직업도 찾아보세요!",
       "Put 'a' before a job: a teacher, a student. Find your own job on the screen!"),
 ("C", "내 직업 넣기: an office worker 회사원 · a nurse 간호사 · a designer 디자이너 · a mum 엄마 · a dad 아빠 (a·e·i·o·u 소리 앞에는 an)",
       "Your job: an office worker · a nurse · a designer · a mum · a dad ('an' before a vowel sound)")])
_sub(0, "J", "버스 기사님도", ("J", "버스 기사님도 \"Thanks, love!\" 한대요 😊 여기서 love는 '사랑'이 아니라 손님을 다정하게 부르는 말이에요.",
       "Even bus drivers say 'Thanks, love!' Here 'love' isn't romance; it's a warm way to address someone."))

_sub(1, "J", "아파트, 영어로", ("J", "아파트, 영어로 apartment라고 배우셨죠? 맞아요. 그런데 영국에서는 이렇게 말해요.",
       "You learnt 'apartment'. That's right, but in Britain they say this."))
_sub(1, "J", "I'm from Seoul, and", [("M+", "Where are you from?"), ("J", "I'm from Seoul, and I live in Seoul.", "I'm from Seoul, and I live in Seoul. (in English)")])
_sub(1, "M", "⏳ I'm from England. I live in Seoul, too!", ("M", "Where are you from? ⏳ Lovely! I'm from Oxford. Where do you live? ⏳ Lovely! Well done!"))
_sub(1, "M", "Hello! I'm Mark, and I'm a teacher. ⏸ I'm from", [
 ("M", "Hello! I'm Mark, and I'm a teacher. ⏸ I'm from Oxford. ⏸ I live in England. ⏸ All together! ⏱ Now your story! ⏱"),
 ("C", "① 마크쌤 문장 한 번에 → ② 내 이야기로: Hello! I'm ___, and I'm ___. I'm from ___. I live in ___.",
       "① Mark's lines all at once → ② your story: Hello! I'm ___, and I'm ___. I'm from ___. I live in ___.")])

_sub(2, "M", "I love tea. ⏳ Coffee?", ("M", "I love tea. What do you love? ⏳ Oh, lovely! And what don't you like? ⏳ Ha! I don't like Mondays. Brilliant!"))
_sub(2, "J", "이제 역할극!", ("J", "이제 역할극! 마크쌤이 물어보면 좋아하는 것 하나, 싫어하는 것 하나를 말해요.",
       "Role-play: Mark asks; say one thing you love and one thing you don't like."))
_sub(2, "M", "Hello! I'm Mark, and I'm a teacher. ⏸ I'm from", [
 ("M", "Hello! I'm Mark, and I'm a teacher. ⏸ I'm from Oxford. ⏸ I live in England. ⏸ I love tea and coffee. I don't like Mondays! ⏸ All together! ⏱ Now your story! ⏱"),
 ("C", "① 마크쌤 문장 한 번에 → ② 내 이야기로: Hello! I'm ___, and I'm ___. I'm from ___. I live in ___. I love ___. I don't like ___.",
       "① Mark's lines all at once → ② your story: Hello! I'm ___, and I'm ___. I'm from ___. I live in ___. I love ___. I don't like ___.")])

_sub(3, "J", "영국에서는 I have보다", ("J", "영국 사람들은 일상 대화에서 I have 대신 I've got을 정말 많이 써요. 뜻은 똑같아요.",
       "In everyday British conversation, people very often say 'I've got' for 'I have'. Same meaning."))
_sub(3, "J", "미국 드라마에선", ("J", "I have도 맞는 말이에요. 둘 다 알아 두면 영국 드라마가 더 잘 들려요!",
       "'I have' is right too. Know both and British dramas get easier to follow!"))
_sub(3, "J", "Have you got ___?", [
 ("J", "Have you got ___? 는 \"___ 있어요?\" 있으면 I've got, 없으면 No, I haven't 한마디면 돼요!",
       "'Have you got ___?' If yes, 'I've got…'. If not, just 'No, I haven't.'"),
 ("C", "⭕ I've got a dog. / ❌ No, I haven't. 🗣 노우, 아이 해븐트", "⭕ I've got a dog. / ❌ No, I haven't.")])
_sub(3, "J", "I've got a dog. My dog's name", [("M+", "Have you got a pet?"), ("J", "I've got a dog. My dog's name is Sarang. It means 'love'!", "I've got a dog. My dog's name is Sarang. It means 'love'! (in English)")])
_sub(3, "M", "I've got twelve students!", ("M", "I've got lots of lovely students!"))
_sub(3, "M", "⏳ Aww!", ("M", "Have you got a pet? ⏳ Oh, lovely! Have you got brothers or sisters? ⏳ I've got lots of lovely students! Well done!"))
# The 30-second model had no cut number, so it was missing from Mark's shot list. It is now part of his cut.
_sub(3, "M", "Listen. This is my whole week.", [
 ("M", "Listen. This is my whole week. Hello! I'm Mark, and I'm a teacher. I'm from Oxford. I live in England. I love tea, coffee and dogs. I don't like Mondays! I've got lots of lovely students. Lovely to meet you!"),
 ("M+", "Now you, line by line. Hello! I'm … ⏳ I'm from … ⏳ I live in … ⏳ I love … ⏳ I don't like … ⏳ I've got … ⏳ Lovely to meet you! ⏸")])
for _s in DAYS[3]["sections"]:
    _s[1][:] = [it for it in _s[1] if it[0] != "Q"]

DAYS.append(dict(
 ko="DAY 5 (금) · 첫 발표회 · 30초 자기소개", en="DAY 5 (Fri) · First Friday show · 30-second self-intro",
 tag=("금", "Fri"), times={"0": "0:00–0:30", "①": "0:30–1:00", "②": "1:00–1:25", "③": "1:25–2:15", "④": "2:15–2:40"},
 sub=("이번 주 소리 4개 복습", "새 문장 없음 · no new sentences"),
 sections=[
  (("0 · 인사 + 입 풀기", "0 · Hello + warm-up"), [
   ("M", "Good morning, everyone! It's Friday. It's show day!"),
   ("J", "첫 발표회 날이에요 🎉 오늘은 새로 배우는 문장이 없어요. 이번 주에 말한 문장을 이으면 끝!", "It's our first show day! Nothing new today. Just join this week's sentences."),
   ("M", "Let's warm up. Apple. ⏸ Egg. ⏸ Fish. ⏸ Cup. ⏸ Lovely!"),
   ("C", "이번 주 소리: /æ/ apple · /e/ egg · /ɪ/ fish · /ʌ/ cup", "This week's sounds: /æ/ apple · /e/ egg · /ɪ/ fish · /ʌ/ cup"),
  ]),
  (("① 마크쌤 시범", "① Mark's model talk"), [
   ("M", "Listen to me first. Hello! I'm Mark, and I'm a teacher. I'm from Oxford. I live in England. I love tea, coffee and dogs. I don't like Mondays! I've got lots of lovely students. Lovely to meet you!"),
   ("C", "영어 + 한국어 자막 (한 문장씩)", "English + Korean subtitles, one sentence at a time"),
  ]),
  (("② 내 대본 만들기", "② Make your own script"), [
   ("J", "이번엔 조이쌤이 해 볼게요. 빈칸에 뭘 넣는지 봐 주세요.", "Now I'll do it. Watch what goes in the blanks."),
   ("J", "Hello! I'm Joy, and I'm a teacher. I'm from Seoul, and I live in Seoul. I love iced coffee. I don't like Mondays! I've got a dog. Lovely to meet you!", "Joy's own example (in English)"),
   ("C", "빈칸 대본: Hello! I'm ___, and I'm ___. / I'm from ___. I live in ___. / I love ___. I don't like ___. / I've got ___. / Lovely to meet you!",
         "Fill-in script: Hello! I'm ___, and I'm ___. / I'm from ___. I live in ___. / I love ___. I don't like ___. / I've got ___. / Lovely to meet you!"),
   ("J", "여기서 영상을 잠깐 멈추고, 빈칸에 내 이야기를 적어 보세요. 한글로 발음을 적어도 괜찮아요.", "Pause here and fill in your own story. Writing the sounds in Korean is fine."),
  ]),
  (("③ 한 줄씩 연습", "③ Practise line by line"), [
   ("M", "Ready? Hello! I'm … ⏳ I'm from … ⏳ I live in … ⏳ I love … ⏳ I don't like … ⏳ I've got … ⏳ Lovely to meet you! ⏸ Brilliant!"),
  ]),
  (("④ 발표 보내기", "④ Send your show"), [
   ("J", "녹음이든 영상이든 편한 걸로, 오늘 자정 전까지 내 숙제방에 보내 주세요. 얼굴이 안 나와도, 종이를 보고 읽어도 괜찮아요. 끝까지 말하면 성공이에요!",
         "Voice or video, in your homework room before midnight. No face needed, reading is fine. Getting to the end is success!"),
   ("J", "내일은 마크쌤이 한 분 한 분 듣고 음성으로 피드백을 보내 드려요 🎧", "Tomorrow Mark listens to each one and sends voice feedback."),
   ("M", "Take a breath, smile, and go. I can't wait to hear you!"),
  ]),
 ]))
exec(open(os.path.join(HERE, "week1_subtitles.py"), encoding="utf8").read())
add_ko(DAYS, B_SWAP, B_STORY, B_MODEL)
exec(open(os.path.join(HERE, "week1_trim.py"), encoding="utf8").read())
trim(DAYS, B_TRIM, True)
exec(open(os.path.join(HERE, "week1_spoken.py"), encoding="utf8").read())
spoken(DAYS, B_SPOKEN)
