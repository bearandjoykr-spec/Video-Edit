"""여행 단어 카드, one image (Joy, 23 Dec 2026): Konglish that does not work abroad, to DM to Instagram commenters.
Joy: "기존 스타일과 다르게. 여행처럼", then "이미지 한장으로" -> a boarding pass, phone-screen size 1080x1920.
Run (repo root): .venv/bin/python projects/2026-12-travel-words/make_cards.py -> exports/instagram/travel-words-cards/여행단어_탑승권.png"""
import base64, os, random, subprocess, tempfile
R = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), "../.."))
HT, OUT = f"{R}/remotion/public/adult/html", f"{R}/exports/instagram/travel-words-cards"; os.makedirs(OUT, exist_ok=True)
NAVY, CORAL, SUB = "#1E2D4D", "#D9604F", "#5B6478"
t = os.path.join(tempfile.mkdtemp(), "a.png")
subprocess.run(["sips", "-Z", "700", f"{R}/brand/assets/wordmark-cream.png", "--out", t], check=True, capture_output=True)
WORD = "data:image/png;base64," + base64.b64encode(open(t, "rb").read()).decode()
CSS = f"""body{{margin:0}}
@font-face{{font-family:Jua;src:url('../../fonts/Jua-Regular.ttf')}}
@font-face{{font-family:P;font-weight:500;src:url('../../fonts/Pretendard-Bold.woff2')}}
@font-face{{font-family:P;font-weight:700;src:url('../../fonts/Pretendard-ExtraBold.woff2')}}
@font-face{{font-family:P;font-weight:900;src:url('../../fonts/Pretendard-Black.woff2')}}
.pg{{width:1080px;height:1920px;position:relative;overflow:hidden;font-family:P,sans-serif;font-weight:500;color:{NAVY};word-break:keep-all;background:linear-gradient(#8FBDE4,#D9EBF7 75%,#F6DCCB)}}
.e{{font-family:'Apple Color Emoji','Noto Color Emoji'}} .a{{position:absolute}} .n{{white-space:nowrap}} .lab{{font-size:20px;font-weight:700;letter-spacing:3px;color:#7F8CA3}}"""
e = lambda x, s="1em": f'<span class="e" style="font-size:{s}">{x}</span>'
UK, US = e("🇬🇧", ".72em"), e("🇺🇸", ".72em")
cloud = lambda x, y, s: f'<svg class="a" style="left:{x}px;top:{y}px;opacity:.92" width="{300*s}" height="{140*s}" viewBox="0 0 300 140" fill="#fff"><circle cx="70" cy="95" r="42"/><circle cx="130" cy="66" r="60"/><circle cx="196" cy="84" r="48"/><circle cx="246" cy="104" r="33"/><rect x="60" y="90" width="190" height="47" rx="23"/></svg>'
def bars(w, h):
    rnd = random.Random(7); x, q = 0, ""
    while x < w - 8:
        b = rnd.choice([3, 3, 5, 8]); q += f'<rect x="{x}" width="{b}" height="{h}"/>'; x += b + rnd.choice([3, 4, 6])
    return f'<svg width="{w}" height="{h}" fill="{NAVY}" style="display:block">{q}</svg>'

W = [("콘센트", f"socket {UK} / outlet {US}", "Is there a socket near the bed?", "이즈 데어 어 소킷 니어 더 베드?", "침대 근처에 콘센트 있나요?"),
     ("모닝콜", "wake-up call", "Could I get a wake-up call at seven, please?", "쿠드 아이 겟 어 웨이크업 콜 앳 세븐, 플리즈?", "7시에 모닝콜 해 주시겠어요?"),
     ("린스", "conditioner", "Could I have some conditioner, please?", "쿠드 아이 해브 썸 컨디셔너, 플리즈?", "린스 좀 주시겠어요?"),
     ("캐리어", "suitcase", "Can I leave my suitcase here?", "캔 아이 리브 마이 수트케이스 히어?", "캐리어 여기 맡겨도 돼요?"),
     ("원 플러스 원", "buy one, get one free", "Is this buy one, get one free?", "이즈 디스 바이 원, 겟 원 프리?", "이거 원 플러스 원이에요?"),
     ("서비스", "on the house", "Is this on the house?", "이즈 디스 온 더 하우스?", "이거 서비스예요?"),
     ("더치페이", "split the bill", "Can we split the bill, please?", "캔 위 스플릿 더 빌, 플리즈?", "따로 계산할 수 있을까요?")]
rows = "".join(f'<div style="height:172px;box-sizing:border-box;padding-top:15px;border-top:{"none" if i == 0 else "3px dashed #DDE4EE"}"><div class="n" style="display:flex;align-items:center;gap:15px">'
               f'<span style="font-family:Jua;font-size:32px;color:#B4535B;background:#FBE7E4;border-radius:13px;padding:3px 16px">{e("❌", "24px")} {k}</span>{e("✈️", "28px")}<span style="font-size:41px;font-weight:900;letter-spacing:-.6px;color:#2A6BC2">{en}</span></div>'
               f'<div class="n" style="font-size:36px;font-weight:900;letter-spacing:-.6px;margin-top:8px">{s}</div>'
               f'<div class="n" style="display:flex;gap:18px;align-items:baseline;margin-top:5px"><span style="font-size:27px;color:{SUB}">{o}</span><span style="font-size:22px;font-weight:700;color:#4F86C6;letter-spacing:-.5px">{p}</span></div></div>' for i, (k, en, s, p, o) in enumerate(W))
notch = "".join(f'<div class="a" style="{s}:-28px;top:374px;width:56px;height:56px;border-radius:50%;background:#A9CDEB"></div>' for s in ("left", "right"))
line = '<div style="flex:1;border-top:6px dotted #AECCE6"></div>'
html = (f'<!doctype html><html lang="ko"><head><meta charset="utf-8"><style>{CSS}</style></head><body><div class="pg">' + cloud(-60, -20, 1.1) + cloud(800, -10, 1.2) + cloud(-90, 1770, 1.4) + cloud(760, 1740, 1.5) +
    f'<div class="a" style="left:50px;top:56px;width:980px;height:1786px;background:#fff;border-radius:46px;box-shadow:0 28px 64px rgba(30,60,110,.26);overflow:hidden">'
    f'<div style="background:{NAVY};height:108px;display:flex;align-items:center;justify-content:space-between;padding:0 48px"><img src="{WORD}" style="height:44px"><span style="color:#fff;font-size:28px;font-weight:900;letter-spacing:4px">BOARDING PASS</span></div>'
    f'<div style="padding:22px 48px 0"><div style="display:flex;align-items:center;gap:26px"><div><div class="lab">FROM</div><div style="font-size:76px;font-weight:900;line-height:1.05">KON</div><div style="font-size:26px;color:{SUB}">콩글리시</div></div>{line}{e("🛫", "64px")}{line}'
    f'<div style="text-align:right"><div class="lab">TO</div><div style="font-size:76px;font-weight:900;line-height:1.05">ENG</div><div style="font-size:26px;color:{SUB}">통하는 영어</div></div></div>'
    f'<div class="n" style="font-family:Jua;font-size:58px;line-height:1.1;color:{CORAL};margin-top:20px;text-align:center">해외에서 잘 안 통하는 단어 7개</div></div>'
    f'<div class="a" style="left:48px;right:48px;top:400px;border-top:4px dashed #C9D3E0"></div>{notch}'
    f'<div class="a" style="left:48px;right:48px;top:416px">{rows}</div>'
    f'<div class="a" style="left:48px;right:48px;bottom:30px;display:flex;justify-content:space-between;align-items:center;border-top:4px dashed #C9D3E0;padding-top:22px">{bars(430, 84)}<div style="font-size:27px;line-height:1.45;text-align:right">{e("📸")} 저장해 두고 여행 갈 때 꺼내 보세요<br><b style="font-weight:900">@thebearandjoy</b></div></div></div></div></body></html>')
open(f"{HT}/TravelPass.html", "w", encoding="utf-8").write(html)
subprocess.run(["npx", "remotion", "still", "src/index.ts", "HtmlShot", f"{OUT}/여행단어_탑승권.png", '--props={"name":"TravelPass","w":1080,"h":1920}', "--log=error"], cwd=f"{R}/remotion", check=True, stdin=subprocess.DEVNULL)
print("done")
