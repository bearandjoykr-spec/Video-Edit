"""Storyboard for the Day 1 sample Mark watches before filming (Joy, 28 Dec 2026).
Joy = real stills cut out (hyperframes remove-background) on the same cream as Mark (Joy asked, 28 Dec); Mark = stand-in still with his cut number, line and pause. English notes are for Mark only.
Run: python3 storyboard.py <stills dir with m3,m40,m62.png> <out dir>"""
import os, subprocess, sys
from concurrent.futures import ThreadPoolExecutor
SRC, OUT = map(os.path.abspath, sys.argv[1:3])
PUB = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../../../remotion/public"))
INK, BUT, SKY, CREAM, PINK, GRN = "#14203A", "#F6F0BA", "#AECCE6", "#FBF7EE", "#F4B6BE", "#CDEBD3"
CSS = f"""<meta charset=utf-8><style>*{{box-sizing:border-box}}body{{margin:0;width:1920px;height:1080px;overflow:hidden;position:relative;background:{CREAM};font-family:P,'Apple Color Emoji';color:{INK};word-break:keep-all}}
@font-face{{font-family:J;src:url('file://{PUB}/fonts/Jua-Regular.ttf')}}
@font-face{{font-family:P;font-weight:600;src:url('file://{PUB}/fonts/Pretendard-SemiBold.woff2')}}
@font-face{{font-family:P;font-weight:800;src:url('file://{PUB}/fonts/Pretendard-ExtraBold.woff2')}}
@font-face{{font-family:P;font-weight:900;src:url('file://{PUB}/fonts/Pretendard-Black.woff2')}}
.bg{{position:absolute;inset:0;width:100%;height:100%;object-fit:cover}}
.mk{{position:absolute;right:-130px;top:125px;width:1150px;height:1080px;background:url('file://{PUB}/adult/lesson-mark-standin.png') right 0 top 76%/1150px auto no-repeat}}
.mk:after{{content:'';position:absolute;inset:0;background:linear-gradient(90deg,{CREAM},rgba(251,247,238,0) 34%)}}
.top{{position:absolute;left:64px;top:44px;display:flex;align-items:center;gap:18px;font:34px J}}
.day{{background:{INK};color:#fff;padding:10px 26px;border-radius:18px}}
.step{{background:#fff;padding:10px 24px;border-radius:18px;font-size:30px}}
.card{{position:absolute;left:64px;top:190px;width:660px;background:#fff;border-radius:34px;padding:62px 48px 44px;box-shadow:0 14px 40px rgba(20,32,58,.14)}}
.tab{{position:absolute;left:44px;top:-26px;font:30px J;padding:10px 26px;border-radius:16px}}
.big{{font-weight:900;font-size:66px;line-height:1.25}}.mid{{font-weight:800;font-size:36px;line-height:1.5}}.sm{{font-weight:600;font-size:28px;color:#5A6273;line-height:1.5}}
.sub{{position:absolute;left:330px;right:330px;bottom:48px;background:rgba(255,255,255,.95);border-radius:24px;padding:18px 34px;text-align:center;box-shadow:0 8px 24px rgba(20,32,58,.16)}}
.sub b{{font-weight:900;font-size:40px;display:block}}.sub span{{font-weight:600;font-size:27px;color:#5A6273}}
.hl{{background:{BUT};padding:0 8px;border-radius:8px}}
.note{{position:absolute;right:48px;top:40px;background:{INK};color:#fff;border-radius:22px;padding:18px 28px;font-weight:800;font-size:28px;line-height:1.45;max-width:760px}}.note i{{font-style:normal;color:{BUT}}}
.bar{{height:22px;border-radius:99px;background:#E8EAF0;margin-top:22px;overflow:hidden}}.bar u{{display:block;height:100%;width:60%;background:{SKY}}}
.c{{position:absolute;inset:0;display:flex;flex-direction:column;align-items:center;justify-content:center;text-align:center;gap:26px}}</style>"""
def top(s): return f'<div class=top><span class=day>Day 1</span><span class=step>{s}</span></div>'
def card(t, c, h): return f'<div class=card><span class=tab style="background:{c}">{t}</span>{h}</div>'
def sub(a, b): return f'<div class=sub><b>{a}</b><span>{b}</span></div>'
def joy(n, s, c, a, b): return f'<img class=bg src="file://{SRC}/m{n}.png">' + top(s) + c + sub(a, b)
def mark(cut, note, s, c, a, b): return '<div class=mk></div>' + top(s) + c + sub(a, b) + f'<div class=note><i>MARK · {cut}</i> · your video goes here<br>{note}</div>'
def pause(t): return f'<div class=mid style="margin-top:34px;background:{CREAM};border-radius:22px;padding:22px 26px">🎤 {t}<div class=bar><u></u></div></div>'
Q = "오늘의 질문"; ST = "② 문장"
F = [
 f'<div class=c><img src="file://{PUB}/brand/wordmark-navy.png" style="width:520px"><div class=day style="font:40px J">SAMPLE FOR MARK</div><div style="font:92px J">Beginner · Day 1</div><div class=mid>Joy’s parts are real. Your parts are placeholders,<br>so you can see what to say and where to pause.</div></div>',
 mark("Mon-01", "Smile and wave. About 5 seconds.", Q, card("Beginner Class", BUT, '<div class=big>Hello,<br>everyone! 👋</div>'), "Hello, everyone! I’m Mark.", "안녕하세요, 여러분! 마크예요."),
 joy(3, Q, card("선생님이 두 명!", SKY, '<div class=mid>🇬🇧 <b class=hl>마크 티쳐</b><br><span class=sm>진짜 영국 영어를 들려줘요</span></div><div class=mid style="margin-top:26px">🇰🇷 <b class=hl>조이쌤</b><br><span class=sm>헷갈리는 건 우리말로 쉽게!</span></div>'), "우리 반은 선생님이 두 명이에요.", "You have two teachers in this class."),
 joy(40, Q, card("오늘의 질문", BUT, '<div class=mid>수업 처음에 한 번,<br>끝날 때 한 번 더!</div><div class=sm style="margin-top:22px">대답이 얼마나 달라지는지 비교해 보세요 👀</div>'), "말이 잘 안 나와도 진짜 괜찮아요.", "It’s fine if nothing comes out yet."),
 mark("Mon-04", "Ask, then look at the camera and<br>wait 5 seconds in silence.", Q, card("⭐ 오늘의 질문", BUT, '<div class=big>What’s<br>your name?</div>' + pause("지금 할 수 있는 만큼만!")), "What’s your name?", "이름이 뭐예요?"),
 joy(62, ST, card("📘 학교에서 배운 말", PINK, '<div class=big style="font-size:56px">My name is Jenny.</div><div class=sm style="margin-top:20px">틀린 건 아닌데… 조금 딱딱해요 😐</div>'), "이게 틀린 건 아닌데, 조금 딱딱하게 들리거든요.", "It isn’t wrong, but it sounds a little stiff."),
 mark("Mon-09", "Say it twice. After each one,<br>pause so students can repeat.", ST, card("🇬🇧 진짜 이렇게 말해요", GRN, '<div class=big>Hello!<br>I’m Mark.</div>' + pause("따라 해 보세요")), "Hello! I’m Mark.", "안녕하세요! 저는 마크예요."),
 mark("Mon-10", "Say “Hello! I’m…”, wait 5 seconds,<br>then a warm “Lovely!”", ST, card("내 이름으로!", SKY, '<div class=big>Hello!<br>I’m <span class=hl>____</span>.</div>' + pause("내 이름을 넣어 말해 보세요")), "Now say your name.", "이제 여러분 이름을 말해 보세요."),
 f'<div class=c><div style="font:76px J">When you film, Mark 🎬</div><div class=mid style="text-align:left;background:#fff;border-radius:34px;padding:44px 64px;line-height:1.9">1. Film sideways (landscape), like Joy.<br>2. Sit on the right of the frame. Cards go on the left.<br>3. Keep the pauses. Students speak there.<br>4. Look at the lens and smile while you wait.</div><div class=sm>Thank you! 💛</div></div>',
]
def shot(i):
    h = f"{OUT}/{i:02}.html"; open(h, "w").write(CSS + "<body>" + F[i-1])
    subprocess.run(["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome", "--headless=new", f"--user-data-dir={OUT}/p{i}", "--allow-file-access-from-files", "--hide-scrollbars", "--window-size=1920,1080", "--virtual-time-budget=3000", f"--screenshot={OUT}/{i:02}.png", "file://" + h], capture_output=True, timeout=50)
os.makedirs(OUT, exist_ok=True)
with ThreadPoolExecutor(3) as ex: list(ex.map(shot, range(1, len(F)+1)))
