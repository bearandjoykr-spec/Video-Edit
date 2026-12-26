# Builds every Week 1 document (초급반 + 중급반) as PDF and Word into <out>/초급반, <out>/중급반.
# Usage: python3 export_week1.py "/Users/gimminju/Desktop/성인영유/1_대본/1주차"
import os, re, sys, html, subprocess, tempfile
HERE = os.path.dirname(os.path.abspath(__file__)); OUT = sys.argv[1]
CHROME = "/Applications/Google Chrome.app/Contents/MacOS/Google Chrome"
CSS = """@page{size:A4;margin:15mm 14mm}body{font-family:'Apple SD Gothic Neo',sans-serif;font-size:10.5pt;line-height:1.5;color:#1d2a44;margin:0}
h1{font-size:20pt;color:#1d3557;margin:0 0 3mm;line-height:1.3}h2{font-size:15pt;color:#fff;background:#1d3557;border-radius:8px;padding:2.5mm 4mm;margin:8mm 0 3mm;break-after:avoid}
h3{font-size:12.5pt;color:#1d3557;border-bottom:1.5px solid #a9d3ff;margin:5mm 0 2mm;padding-bottom:1mm;break-after:avoid}p{margin:1.6mm 0;break-inside:avoid}
blockquote{margin:1.6mm 0;padding:1.5mm 4mm;background:#f2f6fb;border-left:3px solid #a9d3ff;break-inside:avoid}ul,ol{margin:1.5mm 0;padding-left:6mm}
table{border-collapse:collapse;width:100%;font-size:10pt;margin:2mm 0}td,th{border:1px solid #d5dce6;padding:1.5mm 2mm;text-align:left;vertical-align:top}th{background:#eaf4ff}tr{break-inside:avoid}.pb{break-before:page}"""
def inl(t):
    t = html.escape(t, quote=False)
    t = re.sub(r"`(.+?)`", r"\1", t); t = re.sub(r"~~(.+?)~~", r"<s>\1</s>", t)
    t = re.sub(r"\*\*(.+?)\*\*", r"<b>\1</b>", t)
    return re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"<i>\1</i>", t)
def md(text):
    o, L, i, days = [], text.split("\n"), 0, 0
    while i < len(L):
        l = L[i]
        def run(pat):
            nonlocal i
            b = []
            while i < len(L) and re.match(pat, L[i]): b.append(L[i]); i += 1
            return b
        if l.startswith("|"):
            rows = [[c.strip() for c in r.strip().strip("|").split("|")] for r in run(r"\|")]
            o.append("<table>" + "".join("<tr>" + "".join(f"<{'th' if n == 0 else 'td'}>{inl(c)}</{'th' if n == 0 else 'td'}>" for c in r) + "</tr>"
                     for n, r in enumerate(rows) if not all(re.fullmatch(r"-+", c) for c in r)) + "</table>"); continue
        if l.startswith(">"):
            o.append("<blockquote>" + "<br>".join(inl(x[1:].strip()) for x in run(">")) + "</blockquote>"); continue
        if l.startswith("- "):
            o.append("<ul>" + "".join(f"<li>{inl(x[2:])}</li>" for x in run("- ")) + "</ul>"); continue
        if re.match(r"\d+\. ", l):
            o.append("<ol>" + "".join("<li>" + inl(re.sub(r"^\d+\. ", "", x)) + "</li>" for x in run(r"\d+\. ")) + "</ol>"); continue
        m = re.match(r"(#{1,3}) (.*)", l)
        if m:
            n = len(m[1]); c = ""
            if n == 2 and m[2].startswith("DAY"): days += 1; c = " class='pb'" if days > 1 else ""
            o.append(f"<h{n}{c}>{inl(m[2])}</h{n}>")
        elif l.strip() and l.strip() != "---": o.append(f"<p>{inl(l)}</p>")
        i += 1
    return f"<!DOCTYPE html><html><head><meta charset='utf-8'><style>{CSS}</style></head><body>" + "\n".join(o) + "</body></html>"
def pdf(src, dst):
    subprocess.run([CHROME, "--headless=new", "--disable-gpu", "--no-pdf-header-footer", f"--print-to-pdf={dst}", "file://" + src], check=True, capture_output=True)
LV = os.environ.get("ONLY")
for lv, pre, ko, en in (("beginner", "Week1_", "초급반", "Beginner"), ("intermediate", "Week1_중급_", "중급반", "Intermediate")):
    if LV and lv != LV: continue
    env = dict(os.environ, WEEK1_LEVEL=lv)
    subprocess.run([sys.executable, os.path.join(HERE, "make_week1_scripts.py")], env=env, check=True)
    d = os.path.join(OUT, ko); w = os.path.join(d, "워드_수정용"); os.makedirs(w, exist_ok=True)
    docs = [("대본_합본_KO-EN", f"{ko}_1주차_수업영상대본_합본", False), ("촬영대본_조이", f"{ko}_1주차_촬영대본_조이쌤", True),
            ("Shot_list_Mark", f"{en}_Week1_Shot_list_Mark", True), ("매일콘텐츠", f"{ko}_1주차_매일콘텐츠", True),
            ("for_Mark_EN" if lv == "intermediate" else "Beginner_for_Mark_EN", f"{en}_Week1_Plan_for_Mark", True),
            ("수업영상대본_KO", f"{ko}_1주차_수업영상대본_한국어", False), ("lesson_scripts_EN", f"{en}_Week1_Lesson_Scripts_English", False)]
    for src, name, want_pdf in docs:
        with tempfile.TemporaryDirectory() as t:
            h = os.path.join(t, "a.html"); open(h, "w", encoding="utf8").write(md(open(os.path.join(HERE, pre + src + ".md"), encoding="utf8").read()))
            subprocess.run(["textutil", "-convert", "docx", "-inputencoding", "UTF-8", "-output", os.path.join(w, name + ".docx"), h], check=True)
            if want_pdf: pdf(h, os.path.join(d, name + ".pdf"))
    subprocess.run([sys.executable, os.path.join(HERE, "make_week1_pdf.py"), os.path.join(d, f"{ko}_1주차_수업영상대본_합본.pdf")], env=env, check=True)
