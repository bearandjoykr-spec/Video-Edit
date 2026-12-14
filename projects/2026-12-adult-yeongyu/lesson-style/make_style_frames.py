"""Cub Class Mon–Thu lesson video · style frames (Joy, 14 Dec 2026: "like the taling.me class pages, images 2–4, but don't copy").
What we take from the reference: one teacher on a plain wall, a side card that labels what it is (소리 / 비교 / 바꿔 말하기),
a lesson tag at the top, a subtitle bar under the speaker. What is ours: cream notebook card with a book-tab label, a 5-step
progress strip (the lesson always runs ① 소리 ② 문장 ③ 바꿔 말하기 ④ 대화 ⑤ 숙제), Korean pronunciation under all English,
Pretendard + Jua, the class palette (Butter Yellow / Sky Blue / Ink) from docs/class-video-style.md.
Footage here is a stand-in still of Mark (promo clip), only to show the layout. 1920×1080.
Writes remotion/public/adult/html/LessonStyle1..4.html and projects/2026-12-adult-yeongyu/lesson-style/frame_N.png.
Run (repo root): .venv/bin/python projects/2026-12-adult-yeongyu/lesson-style/make_style_frames.py"""
import os, subprocess
R = os.path.abspath(os.path.join(os.path.dirname(__file__), "../../.."))
HT = f"{R}/remotion/public/adult/html"; OUT = os.path.dirname(os.path.abspath(__file__))
INK, BUT, SKY, CREAM, PINK, GRN = "#14203A", "#F6F0BA", "#AECCE6", "#FBF7EE", "#F4B6BE", "#CDEBD3"
CSS = f"""<style>body{{margin:0}}
@font-face{{font-family:J;src:url('../../fonts/Jua-Regular.ttf')}}
@font-face{{font-family:P;font-weight:600;src:url('../../fonts/Pretendard-SemiBold.woff2')}}
@font-face{{font-family:P;font-weight:800;src:url('../../fonts/Pretendard-ExtraBold.woff2')}}
@font-face{{font-family:P;font-weight:900;src:url('../../fonts/Pretendard-Black.woff2')}}
.f{{width:1920px;height:1080px;position:relative;overflow:hidden;background:{CREAM};font-family:P,sans-serif;color:{INK};word-break:keep-all}}
.shot{{position:absolute;right:0;top:0;width:1150px;height:1080px;background:url(../lesson-mark-standin.png) right 0 top 76%/1150px auto no-repeat}}
.shot:after{{content:'';position:absolute;inset:0;background:linear-gradient(90deg,{CREAM} 0%,rgba(251,247,238,.0) 34%)}}
.top{{position:absolute;left:64px;top:44px;display:flex;align-items:center;gap:18px}}
.day{{background:{INK};color:#fff;font-family:J;font-size:34px;padding:10px 26px;border-radius:18px}}
.ttl{{font-family:J;font-size:34px}}
.steps{{position:absolute;right:56px;top:48px;display:flex;gap:10px}}
.steps span{{font-weight:800;font-size:23px;padding:8px 18px;border-radius:999px;background:rgba(255,255,255,.85);color:#7C8496}}
.steps span.on{{background:{INK};color:#fff}}
.card{{position:absolute;left:64px;top:170px;width:780px;background:#fff;border-radius:34px;padding:64px 52px 44px;box-shadow:0 14px 40px rgba(20,32,58,.10);box-sizing:border-box}}
.tab{{position:absolute;left:44px;top:-26px;font-family:J;font-size:30px;padding:8px 26px;border-radius:16px;color:{INK}}}
.sub{{position:absolute;left:880px;right:110px;bottom:58px;background:rgba(255,255,255,.95);border-radius:24px;padding:18px 30px;text-align:center;box-shadow:0 8px 24px rgba(20,32,58,.12)}}
.sub .en{{font-weight:900;font-size:40px}} .sub .ko{{font-weight:600;font-size:26px;color:#5A6273;margin-top:4px}}
.brand{{position:absolute;left:64px;bottom:40px;font-weight:800;font-size:22px;color:#9097A6}}
.pr{{display:block;font-weight:800;font-size:24px;color:#4F7FB8;margin-top:6px}}
</style>"""
STEPS = ["① 소리", "② 문장", "③ 🇬🇧 한 끗", "④ 바꿔 말하기", "⑤ 대화", "⑥ 숙제"]
def frame(step, tab, tabc, card, en, ko):
    st = "".join(f'<span class="{"on" if i == step else ""}">{s}</span>' for i, s in enumerate(STEPS))
    return (f'<!doctype html><html><head><meta charset="utf-8">{CSS}</head><body><div class="f"><div class="shot"></div>'
            f'<div class="top"><span class="day">Day 1</span><span class="ttl">Hello! I’m ___.</span></div><div class="steps">{st}</div>'
            f'<div class="card"><span class="tab" style="background:{tabc}">{tab}</span>{card}</div>'
            f'<div class="sub"><div class="en">{en}</div><div class="ko">{ko}</div></div>'
            f'<div class="brand">🐻 어른이 영유 · Cub Class</div></div></body></html>')

F = {}
# 1 · sound
w = "".join(f'<div style="text-align:center"><div style="font-weight:900;font-size:62px">{e}</div><div style="font-weight:800;font-size:28px;color:#4F7FB8">{k}</div></div>'
            for e, k in [("<u style='text-decoration-color:#F2B935;text-decoration-thickness:8px'>a</u>pple", "애플"), ("c<u style='text-decoration-color:#F2B935;text-decoration-thickness:8px'>a</u>t", "캣"), ("b<u style='text-decoration-color:#F2B935;text-decoration-thickness:8px'>a</u>g", "백")])
F[1] = frame(0, "오늘의 소리", BUT,
    f'<div style="font-family:J;font-size:120px;line-height:1">/æ/</div><div style="font-weight:800;font-size:30px;color:#5A6273;margin-top:8px">‘애’보다 크게 벌리는 소리</div>'
    f'<div style="display:flex;justify-content:space-between;margin:44px 10px 40px">{w}</div>'
    f'<div style="background:{CREAM};border-radius:22px;padding:22px 26px;font-weight:800;font-size:29px;line-height:1.5">👄 입은 <b style="background:{BUT}">양옆으로 크게</b>, 턱은 아래로 툭!<br><span style="font-weight:600;font-size:25px;color:#5A6273">작게 ‘에’ 하면 egg처럼 들려요</span></div>',
    "Apple. Cat. Bag.", "애플. 캣. 백.")
# 2 · compare
F[2] = frame(1, "비교", PINK,
    f'<div style="font-weight:800;font-size:28px;color:#5A6273">처음 만난 사람에게 내 이름 말하기</div>'
    f'<div style="margin-top:30px;border:3px dashed #D5D9E2;border-radius:24px;padding:24px 28px;opacity:.75"><div style="font-weight:800;font-size:24px;color:#8A90A0">😐 면접 같아요</div>'
    f'<div style="font-weight:900;font-size:46px;margin-top:6px;text-decoration:line-through;text-decoration-color:#E0707D">My name is Jenny.</div></div>'
    f'<div style="text-align:center;font-size:40px;margin:14px 0">⬇</div>'
    f'<div style="background:{GRN};border-radius:24px;padding:26px 30px"><div style="font-weight:800;font-size:24px;color:#2F7D47">😊 진짜 이렇게 말해요</div>'
    f'<div style="font-weight:900;font-size:58px;margin-top:6px">Hello! I’m Jenny.</div><span class="pr" style="color:#2F7D47">🗣 헬로우! 아임 제니</span></div>',
    "Most people just say, “Hello! I’m Jenny.”", "보통은 그냥 “Hello! I’m Jenny.”라고 해요.")
# 3 · swap the blank
L = [("Jenny", "제니", "영어 이름"), ("a teacher", "어 티-처", "직업"), ("a student", "어 스튜-던트", "직업"), ("a coffee lover", "어 커피 러버", "좋아하는 것"), ("new here", "뉴- 히어", "처음 왔어요")]
rows = "".join(f'<div style="display:flex;align-items:center;justify-content:space-between;padding:18px 22px;border-radius:20px;{"background:" + SKY + ";" if i == 3 else ""}">'
               f'<div><div style="font-weight:900;font-size:40px">Hello! I’m <span style="border-bottom:5px solid #F2B935">{e}</span>.</div><span class="pr" style="margin-top:2px">🗣 헬로우! 아임 {k}</span></div>'
               f'<div style="font-weight:800;font-size:24px;color:#5A6273">{t}</div></div>' for i, (e, k, t) in enumerate(L))
F[3] = frame(3, "바꿔 말하기", SKY,
    f'<div style="font-weight:800;font-size:28px;color:#5A6273;margin-bottom:18px">빈칸만 바꾸면 내 문장이 돼요 ✏️</div>{rows}',
    "Hello! I’m a coffee lover.", "안녕하세요! 저는 커피를 정말 좋아해요.")
# 4 · dialogue
D = [("Mark", SKY, "Hello! I’m Mark.", "헬로우! 아임 마크"), ("Joy", PINK, "Hello! I’m Joy. I’m a coffee lover!", "헬로우! 아임 조이. 아임 어 커피 러버!"), ("Mark", SKY, "Ha! Lovely to meet you, Joy.", "하! 러블리 투 미-츄, 조이"), ("Joy", PINK, "Lovely to meet you, too!", "러블리 투 미-츄, 투-!")]
dl = "".join(f'<div style="display:flex;gap:18px;align-items:flex-start;margin-top:{0 if i == 0 else 26}px"><span style="flex:none;font-family:J;font-size:28px;background:{c};border-radius:14px;padding:6px 16px">{n}</span>'
             f'<div><div style="font-weight:900;font-size:38px;line-height:1.25">{e}</div><span class="pr">🗣 {k}</span></div></div>' for i, (n, c, e, k) in enumerate(D))
F[4] = frame(4, "대화 · 카페에서", GRN,
    dl + f'<div style="margin-top:34px;background:{BUT};border-radius:20px;padding:18px 24px;font-weight:800;font-size:26px">⭐ 🇬🇧 Lovely to meet you! → 금요일 발표 마지막 문장</div>',
    "Lovely to meet you, too!", "저도 만나서 반가워요!")

for n, html in F.items():
    name = f"LessonStyle{n}"; open(f"{HT}/{name}.html", "w", encoding="utf8").write(html)
    subprocess.run(["npx", "remotion", "still", "src/index.ts", "HtmlShot", f"{OUT}/frame_{n}.png", f'--props={{"name":"{name}","w":1920,"h":1080}}', "--log=error"],
                   cwd=f"{R}/remotion", check=True, stdin=subprocess.DEVNULL)
    print(name)
