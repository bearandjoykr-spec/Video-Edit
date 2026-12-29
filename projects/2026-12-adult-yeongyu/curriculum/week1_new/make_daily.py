"""Daily extras in the new format: Mark's 7am voice note (new), snack card (new), goodnight story (v6/v2 stories, Beginner ones patched to
use this week's sentences). Writes beginner_daily.txt and intermediate_daily.txt, which are the files to edit from now on."""
import re
def stories(f):
    t = open(f).read(); out = []
    for d in re.split(r'(?m)^## DAY ', t)[1:]:
        h = re.search(r'### 🌙 굿나잇 스토리 \d · (.+)\n((?:>.*\n)+)\n(.+)\n', d); di = re.search(r'한 줄 일기.*\n> (.+)|세 줄 일기.*\n> (.+)', d)
        out.append([h[1], '\n'.join(l[2:].replace('**', '') for l in h[2].strip().split('\n')), h[3], di[1] or di[2]])
    return out
B = stories('../Week1_매일콘텐츠.md'); I = stories('../Week1_중급_매일콘텐츠.md')
def p(d, k, a, b): assert B[d][k].count(a) == 1, (d, a); B[d][k] = B[d][k].replace(a, b)
p(0, 1, '"Hello, Pat! I\'m Mark. I\'m a teacher."', '"Lovely to meet you, Pat! How\'s your day going?"\n"Not too bad, thanks. How about you?"\n"Busy, but good!"')
p(0, 2, '"안녕, 팻! 난 마크야. 선생님이야."', '"만나서 정말 반가워, 팻! 오늘 하루 어때?" "나쁘지 않아, 고마워. 너는?" "바쁘지만 좋아!"')
p(1, 1, '"Meow. I\'m from Paris."\n"Paris! Wow. I\'m from Oxford. I live in England."\n"Meow. I live in your bag."', '"Meow. I\'m from Paris, but I live in England now."\n"Oh, lovely! Whereabouts?"\n"In your bag."')
p(1, 1, '"Pat, this is your home now. You live in England, too."', '"Pat, this is your home now."')
p(1, 2, '"야옹. 난 파리에서 왔어." "파리! 와. 난 옥스퍼드에서 왔어. 영국에 살아." "야옹. 난 네 가방에 살아."', '"야옹. 난 파리에서 왔는데, 지금은 영국에 살아." "오, 좋다! 어디쯤?" "네 가방 속."')
p(1, 2, '"팻, 이제 여기가 네 집이야. 너도 영국에 사는 거야."', '"팻, 이제 여기가 네 집이야."')
p(2, 1, "I don't like eggs.", "I'm not a big fan of eggs."); p(2, 1, "I don't like tea.", "I'm not a big fan of tea.")
p(2, 1, '"MEOW! I like fish! I like big fish!"', '"MEOW! I love fish! I love big fish!"')
p(2, 2, "달걀 안 좋아해.", "달걀은 좀 별로야."); p(2, 2, "차 안 좋아해.", "차도 좀 별로야."); p(2, 2, "생선 좋아! 큰 생선이 좋아!", "생선 정말 좋아! 큰 생선이 정말 좋아!")
p(3, 1, '"I have a dog!"', '"I have a dog. He keeps me busy!"'); p(3, 2, '"난 강아지가 있어요!"', '"난 강아지가 있어요. 덕분에 아주 바쁘죠!"')
a = B[4][1]; i = a.index('"Hello! I\'m Pat.'); j = a.index('\n', i)
B[4][1] = a[:i] + '"Hi, I\'m Pat. Lovely to meet you! I\'m from Paris, but I live in England now… in Mark\'s bag. I love fish, but I\'m not a big fan of tea. I have a friend. His name is Mark. He keeps me busy!"' + a[j:]
a = B[4][2]; i = a.index('"안녕! 난 팻이야.'); j = a.index('나는 손뼉')
B[4][2] = a[:i] + '"안녕, 난 팻이야. 만나서 정말 반가워! 난 파리에서 왔는데 지금은 영국에 살아… 마크 가방 속에. 난 생선을 정말 좋아하는데, 차는 좀 별로야. 친구가 한 명 있어. 이름은 마크야. 마크 때문에 아주 바빠!" ' + a[j:]
BD = ["Hi, I'm Jenny. My day is busy, but good!", "I'm from Busan, but I live in Seoul now.", "I love coffee, but I'm not a big fan of Mondays!", "I have two kids. They keep me busy!", "I did my first English show today!"]
BM = ["Good morning, class! Welcome to your first day. I'm Mark, your English teacher. So, how's your day going? Here's a lovely answer. Say it with me.\nNot too bad, thanks.\nPAUSE 3\nLovely! Have a great day, and see you in class!",
"Good morning, class! How's your day going?\nPAUSE 3\nBrilliant! Here's today's sentence. Say it with me.\nI'm from Busan, but I live in Seoul now.\nPAUSE 3\nHow about you? See you in class!",
"Good morning, class! It's day three, and you're doing so well. Here's today's sentence. Say it with me.\nI love coffee, but I'm not a big fan of Mondays.\nPAUSE 3\nWhat do you love? Tell me in class!",
"Good morning, class! It's day four. Today, we're talking about family. Here's today's sentence. Say it with me.\nI have two kids. They keep me busy!\nPAUSE 3\nTomorrow is our first Friday show. You're nearly ready! See you in class!",
"Good morning, class! It's Friday. It's show day! First, listen to your recording from Monday. Then, tell me about you. You'll hear how far you've come! I can't wait to hear you. Have fun!"]
BS = [("오늘 하루 어때요?", "Not too bad, thanks. / Busy, but good!", "점심 먹으면서 오늘 내 기분에 맞는 걸로 한마디 해 보세요."), ("고향은 어디고, 지금은 어디 살아요?", "I'm from ___, but I live in ___ now.", "점심 먹으면서 내 이야기로 한마디 해 보세요."),
("오늘 점심 메뉴는 어때요?", "I love ___, but I'm not a big fan of ___.", "오늘 메뉴로 한마디 해 보세요."), ("휴대폰에서 제일 좋아하는 사진을 꺼내 보세요", "I have ___. They keep me busy!", "사진 속 가족이나 강아지를 소개해 보세요."), ("오늘은 발표하는 날!", "Hi, I'm ___. Lovely to meet you!", "점심 먹고 가볍게 한번 말해 보세요.")]
IM = ["Good morning, class! Welcome to your first day. I'm Mark, your English teacher. Today, don't stop at your name. Say what you do, too. Say it with me.\nI'm Mark, and I work as a teacher.\nPAUSE 5\nNow, you. What do you do?\nPAUSE 5\nLovely! Remember our rule: answer, then add one more sentence. See you in class!",
"Good morning, class! Are you drinking coffee? I've been drinking tea since six o'clock! Here's today's sentence. Say it with me.\nI've been learning English for three years.\nPAUSE 5\nHow about you? How long have you been learning English?\nPAUSE 5\nBrilliant! And if it's a very long time, just say \"for ages\". See you in class!",
"Good morning, class! It's Wednesday, the middle of the week. Here's today's sentence. Say it with me.\nWhat I like most about my job is the people.\nPAUSE 5\nHow about you? What do you like most about Wednesdays?\nPAUSE 5\nFor me, it's my second cup of tea! See you in class!",
"Good morning, class! What kind of person are you? I'm the kind of person who needs tea before talking. This is cup number two! Say it with me.\nI'm the kind of person who needs tea.\nPAUSE 5\nNow, you. I'm the kind of person who ...\nPAUSE 5\nBrilliant! Tomorrow is our first Friday show. You're nearly ready. See you in class!",
"Good morning, class! It's Friday. It's show day! First, listen to your recording from Monday. Then, tell me about you, for one whole minute. You'll hear how far you've come! Don't worry about mistakes. If you stop, breathe, and add one more sentence. I can't wait to hear you!"]
IS = [("나는 좀 어떤 사람인가요?", "I'm a bit of a ___.", "foodie 미식가 · coffee addict 커피 중독 · bookworm 책벌레"), ("요즘 꾸준히 하는 게 있나요?", "I've been ___ing for ___.", "예: I've been watching this drama for ages."), ("오늘 점심에서 제일 좋았던 건?", "What I like most about ___ is ___.", "예: What I like most about lunch is the coffee after it."),
("나는 어떤 사람인가요?", "I'm the sort of person who ___.", "예: I'm the sort of person who eats dessert first."), ("오늘은 발표하는 날!", "Hi, I'm ___, and I work ___.", "점심 먹고 가볍게 한번 말해 보세요. 짧으면 한 문장 더!")]
for d in range(5): B[d][3] = BD[d]
N = ['MONDAY', 'TUESDAY', 'WEDNESDAY', 'THURSDAY', 'FRIDAY']
for n, S, M, K in (('beginner', B, BM, BS), ('intermediate', I, IM, IS)):
    open(f'{n}_daily.txt', 'w').write('\n\n=====\n\n'.join(f"{n.upper()} · DAY {d+1} ({N[d]})\n\nMORNING VOICE NOTE\n{M[d]}\n\n간식 카드\n{K[d][0]}\n{K[d][1]}\n{K[d][2]}\n\nGOODNIGHT STORY: {S[d][0]}\n{S[d][1]}\n\n스토리 우리말\n{S[d][2]}\n\n한 줄 일기 예시 (선택)\n{S[d][3]}" for d in range(5)) + '\n')
