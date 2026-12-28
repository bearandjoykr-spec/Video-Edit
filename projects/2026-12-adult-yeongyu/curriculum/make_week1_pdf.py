# Readable combined Week 1 script (Mark + Joy) as a designed PDF.
# Each day starts on a new page; each step is a block; rows are colour-coded by speaker.
# Usage: python3 make_week1_pdf.py <out.pdf>
import os, re, sys, html, subprocess
HERE = os.path.dirname(os.path.abspath(__file__))
MID = os.environ.get("WEEK1_LEVEL") == "intermediate"   # 중급반
ns = {"__file__": os.path.join(HERE, "make_week1_scripts.py")}
src = open(ns["__file__"], encoding="utf8").read()
exec(src[:src.index("files = {")], ns)          # data + cuts() + cid() + STEPS
DAYS, STEPS_KO, STEPS_EN, cuts, cid = ns["DAYS"], ns["STEPS_KO"], ns["STEPS_EN"], ns["cuts"], ns["cid"]
FONTS = os.path.relpath(os.path.join(HERE, "../../../remotion/public/fonts"), HERE)

def fmt(t):
    t = html.escape(t, quote=False)
    t = re.sub(r"~~(.+?)~~", r"<s>\1</s>", t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", t)
    t = t.replace("⏸", '<span class="p">⏸ 2초</span>').replace("⏳", '<span class="a">⏳ 5초</span>').replace("⏱⏱", '<span class="a">@ 20초</span>').replace("⏱", '<span class="a">⏱ 10초</span>').replace(">@ 20초", ">⏱ 20초")
    return t

SUB = {"DAY 1": ("/æ/ apple · cat · bag", "Lovely to meet you!"), "DAY 2": ("/e/ egg · bed · pen", "flat"),
       "DAY 3": ("/ɪ/ sit · big · fish", "I LOVE ___"), "DAY 4": ("/ʌ/ cup · bus · sun", "I've got")}

CSS = f"""
@font-face{{font-family:P;src:url({FONTS}/Pretendard-SemiBold.woff2);font-weight:600}}
@font-face{{font-family:P;src:url({FONTS}/Pretendard-ExtraBold.woff2);font-weight:800}}
@font-face{{font-family:Jua;src:url({FONTS}/Jua-Regular.ttf)}}
@page{{size:A4;margin:14mm 13mm 14mm 13mm}}
*{{box-sizing:border-box}}
body{{font-family:'Apple SD Gothic Neo',sans-serif;font-size:10.5pt;color:#1d2a44;line-height:1.5;margin:0}}
h1{{font-family:Jua;font-size:26pt;margin:0 0 2mm;color:#1d3557}}
.sub{{color:#6b7a90;font-size:11pt;margin-bottom:6mm}}
.legend{{display:flex;gap:3mm;flex-wrap:wrap;margin:3mm 0 6mm}}
.chip{{border-radius:6px;padding:2mm 3mm;font-size:9.5pt}}
table.steps{{width:100%;border-collapse:collapse;font-size:9.5pt}}
table.steps td{{border-bottom:1px solid #e6e9ef;padding:1.6mm 2mm;vertical-align:top}}
table.steps td:first-child{{font-weight:800;white-space:nowrap;color:#1d3557}}
table.steps td:nth-child(2){{white-space:nowrap;color:#6b7a90}}
.en{{color:#6b7a90;font-size:9pt}}
.build{{background:#fff7d6;border-radius:8px;padding:3mm 4mm;margin-top:5mm;font-size:10pt}}
.day{{page-break-before:always}}
.dayhead{{background:#1d3557;color:#fff;border-radius:10px;padding:4mm 5mm;margin-bottom:4mm}}
.dayhead .t{{font-family:Jua;font-size:20pt;line-height:1.2}}
.dayhead .m{{font-size:9.5pt;opacity:.85;margin-top:1mm}}
.dayhead .tw{{display:inline-block;background:#ffd6e0;color:#1d3557;border-radius:6px;padding:.5mm 2.5mm;font-weight:800;margin-right:2mm}}
.dayhead .so{{display:inline-block;background:#d7ecff;color:#1d3557;border-radius:6px;padding:.5mm 2.5mm;font-weight:800}}
.step{{break-inside:auto;margin:0 0 4mm}}
.sh{{display:flex;align-items:baseline;gap:3mm;border-bottom:2px solid #1d3557;padding-bottom:1mm;margin-bottom:1.5mm;break-after:avoid}}
.sh .n{{font-family:Jua;font-size:14pt;color:#1d3557}}
.sh .e{{color:#6b7a90;font-size:9.5pt}}
.sh .tm{{margin-left:auto;color:#6b7a90;font-size:9pt}}
.row{{display:grid;grid-template-columns:19mm 15mm 1fr;gap:2mm;padding:1.6mm 2mm;border-radius:6px;margin:1mm 0;break-inside:avoid}}
.cut{{white-space:nowrap;font-size:8.5pt;color:#6b7a90;font-weight:600;padding-top:.6mm}}
.who{{font-weight:800;font-size:9pt;border-radius:5px;text-align:center;height:6mm;line-height:6mm}}
.M{{background:#eaf4ff}} .M .who{{background:#a9d3ff;color:#123}}
.J{{background:#fff0f4}} .J .who{{background:#ffc2d1;color:#123}}
.M .txt{{font-family:P;font-weight:600;font-size:11pt}} b,.who,.cut{{font-family:P}}
.J .ko{{font-size:10.5pt}}
.J .tr{{color:#5b6b85;font-size:9pt;font-style:italic;margin-top:.8mm;border-left:2px solid #ffc2d1;padding-left:2mm}}
.C{{grid-template-columns:19mm 1fr;background:#f4f5f7;border:1px dashed #c9cfd8;font-size:9pt;color:#4a5568}}
.Q{{grid-template-columns:19mm 1fr;background:#fff7d6;font-weight:600}}
.p{{display:inline-block;background:#e3f6e8;color:#2f7d4a;border-radius:4px;padding:0 1.2mm;font-size:8pt;font-weight:600;font-style:normal}}
.a{{display:inline-block;background:#fff1c9;color:#9a6a00;border-radius:4px;padding:0 1.2mm;font-size:8pt;font-weight:600;font-style:normal}}
ol{{margin:1mm 0 0 4mm;padding:0}} li{{margin:.4mm 0}}
.film{{page-break-before:always}}
.film ul{{padding-left:5mm}} .film li{{margin:1.5mm 0}}
"""

def row(day, it, n):
    k = it[0]
    c = f'<div class="cut">{cid(day, n)}<br>{cid(day, n, True)}</div>' if n else '<div class="cut"></div>'
    if k == "M":
        return f'<div class="row M">{c}<div class="who">Mark</div><div class="txt">{fmt(it[1])}</div></div>'
    if k == "J":
        tr = "" if it[2].endswith("(in English)") else f'<div class="tr">{fmt(it[2])}</div>'
        return f'<div class="row J">{c}<div class="who">Joy</div><div><div class="ko">{fmt(it[1])}</div>{tr}</div></div>'
    if k == "HW":
        li = "".join(f'<li>{fmt(a)}' + ("" if a == b else f'<div class="tr">{fmt(b)}</div>') + "</li>" for a, b in zip(it[1], it[2]))
        return f'<div class="row J">{c}<div class="who">Joy</div><div><div class="ko">숙제 읽어 주기 <span class="en">(reads the homework)</span></div><ol>{li}</ol></div></div>'
    if k == "C":
        en = "" if it[1] == it[2] else f'<div class="en">{fmt(it[2])}</div>'
        return f'<div class="row C"><div class="cut">🖥 화면</div><div>{fmt(it[1])}{en}</div></div>'
    if k == "Q":
        return f'<div class="row Q"><div class="cut">💬</div><div>{fmt(it[1])}</div></div>'

def build():
    o = [f"<!DOCTYPE html><html><head><meta charset='utf-8'><style>{CSS}</style></head><body>"]
    o.append("<h1>🐻 성인 영유 " + ns['LV_KO'] + " · 1주차 수업영상 대본</h1>")
    o.append(f"<div class='sub'>마크 티쳐 + 조이쌤 합본 · Mark + Joy combined script · {ns['LV_EN']}<br>월~목 수업 4편 (각 약 {ns['LEN']}분) + 금요일 발표회 시범 1편 · {ns['VER_KO']}</div>")
    o.append("<div class='legend'>"
             "<div class='chip M'><b>Mark</b> 영어 대사 · English</div>"
             "<div class='chip J'><b>Joy</b> 한국어 대사 + <i>영어 뜻 (for Mark)</i></div>"
             "<div class='chip C' style='border:1px dashed #c9cfd8'>🖥 화면 카드 · on-screen card</div>"
             "<div class='chip'><span class='p'>⏸ 2초</span> 따라 말하기 · repeat</div>"
             "<div class='chip'><span class='a'>⏳ 5초</span> 대답하기 · answer</div><div class='chip'><span class='a'>⏱ 10초</span> 길게 말하기 · speak longer</div></div>")
    o.append("<p class='en' style='margin:0 0 3mm'>왼쪽 번호(월-05 / Mon-05)는 촬영 컷 번호예요. 각자 촬영대본과 같아요. "
             "The numbers on the left are cut numbers, the same as in each shot list.</p>")
    o.append("<table class='steps'>")
    for a, b in zip(STEPS_KO, STEPS_EN):
        o.append(f"<tr><td>{a[0]}</td><td>{a[1]}</td><td>{a[2]}<div class='en'>{b[2]}</div></td></tr>")
    o.append("</table>")
    goal = ("한 문장씩 길게 → 금요일 1분 자기소개 · Build-up → Friday's 1-minute self-intro" if MID else
            "이어 말하기 → 금요일 30초 자기소개 · Build-up → Friday's 30-second self-intro")
    o.append(f"<div class='build'><b>{goal}</b><br>" + "<br>".join(html.escape(b) for b in ns["BUILD"]) + "</div>")
    times = {a[0].split()[0]: a[1] for a in STEPS_KO}
    for day in DAYS:
        key = day["ko"][:5]
        so, tw = day.get("sub") or SUB[key]
        title = day["ko"].split(" · ", 1)
        o.append(f"<div class='day'><div class='dayhead'><div class='t'>{html.escape(title[0])} · {html.escape(title[1] if 'DAY 5' in key else title[1].rsplit(' · ', 1)[0])}</div>"
                 f"<div class='m'><span class='tw'>🇬🇧 {html.escape(tw)}</span><span class='so'>🔊 {html.escape(so)}</span>"
                 f" &nbsp; {html.escape(day['en'].split(' · ')[0])}</div></div>")
        last = None
        for (sk, se), it, n in cuts(day):
            if sk != last:
                if last is not None:
                    o.append("</div>")
                num = sk.split()[0]
                eng = se[2:] if se[0] in "①②③④⑤⑥⑦⑧" else se.split(" · ", 1)[-1]
                o.append(f"<div class='step'><div class='sh'><span class='n'>{html.escape(sk)}</span>"
                         f"<span class='e'>{html.escape(eng)}</span><span class='tm'>{day.get('times', times).get(num, '')}</span></div>")
                last = sk
            o.append(row(day, it, n))
        o.append("</div></div>")
    film = lambda t: "".join(f"<li>{fmt(l[2:])}</li>" for l in t.strip().split("\n") if l.startswith("- "))
    RJ, RM = ns["REACT_J"], ns["REACT_M"]
    o.append("<div class='film'><h1 style='font-size:18pt'>🎭 리액션 컷 · Reaction cuts</h1>"
             "<p>마크 티쳐는 영국, 조이쌤은 한국에서 따로 찍어요. 이 짧은 컷들을 대화 사이사이에 넣어 같이 있는 것처럼 이어 붙여요. 한 번 찍으면 일주일 내내 써요."
             "<div class='en'>Mark films in the UK, Joy in Korea. These short clips go between dialogue lines so you look together. Film once, use all week.</div></p>"
             "<table class='steps'><tr><td>Joy</td><td></td><td>Mark</td></tr>"
             + "".join(f"<tr><td>{j[0]}</td><td>{fmt(j[1])}<div class='en'>{fmt(j[2])}</div></td><td>{m[0]} {fmt(m[1])}</td></tr>" for j, m in zip(RJ, RM))
             + "</table></div>")
    o.append(f"<div class='film'><h1 style='font-size:18pt'>🎬 따로 찍을 때 규칙 · Filming separately</h1>"
             f"<ul>{film(ns['FILM_KO'])}</ul><ul class='en'>{film(ns['FILM_EN'])}</ul></div>")
    o.append("</body></html>")
    return "\n".join(o)

out = sys.argv[1]
page = os.path.join(HERE, "_week1_combined_mid.html" if MID else "_week1_combined.html")
open(page, "w", encoding="utf8").write(build())
subprocess.run(["/Applications/Google Chrome.app/Contents/MacOS/Google Chrome", "--headless=new", "--disable-gpu",
                "--no-pdf-header-footer", "--allow-file-access-from-files", f"--print-to-pdf={out}", "file://" + page],
               check=True, capture_output=True)
os.remove(page)
print(out)
