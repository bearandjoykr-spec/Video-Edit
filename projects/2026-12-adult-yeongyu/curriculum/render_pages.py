"""Joy's curriculum canvas (claude.ai/artifact/9Evro54fRhYj6MsAtarZVb, '성인 영유 1기 왕초보반 커리큘럼', 수강생용 page, 4 Dec 2026)
-> one PNG per artboard for the reel. The .dc.html artboards are static markup: unwrap <x-dc>/<helmet>, point /_blob/ images at the
downloaded uploads, and screenshot each at 1080x1350 with Remotion's headless Chrome. Run (repo root): .venv/bin/python projects/2026-12-adult-yeongyu/curriculum/render_pages.py"""
import os, re, subprocess, glob
H = os.path.dirname(os.path.abspath(__file__)); OUT = f"{H}/../../../remotion/public/adult/pages"; os.makedirs(OUT, exist_ok=True)
for f in sorted(glob.glob(f"{H}/*.dc.html")):
    s = open(f, encoding="utf8").read()
    s = s.replace('<script src="./support.js"></script>', "")
    s = re.sub(r"<script type=\"text/x-dc\".*?</script>", "", s, flags=re.S)
    heads = "".join(re.findall(r"<helmet>(.*?)</helmet>", s, flags=re.S)); s = re.sub(r"<helmet>.*?</helmet>", "", s, flags=re.S)
    s = s.replace("</head>", heads + "</head>").replace("<x-dc>", "<div>").replace("</x-dc>", "</div>")
    s = re.sub(r"/_blob/([0-9a-f]{32})", r"\1.jpg", s)
    # no network: the Google Fonts links become local files (Jua; Noto Sans KR -> Pretendard, same weights)
    s = re.sub(r"<link[^>]*fonts\.(googleapis|gstatic)\.com[^>]*>", "", s)
    F = "../../fonts"
    local = (f"<style>@font-face{{font-family:'Jua';src:url('{F}/Jua-Regular.ttf')}}"
             + "".join(f"@font-face{{font-family:'Noto Sans KR';font-weight:{w};src:url('{F}/Pretendard-{n}.woff2')}}" for w, n in ((400, 'Bold'), (500, 'Bold'), (700, 'ExtraBold'), (900, 'Black')))
             + f"@font-face{{font-family:'Lora';src:local('Georgia')}}</style>")
    s = s.replace("</head>", local + "</head>")
    name = os.path.basename(f).replace(".dc.html", "")
    hp = f"{H}/../../../remotion/public/adult/html/{name}.html"; open(hp, "w", encoding="utf8").write(s)
    # screenshots: Remotion composition CurriculumPage (remotion/src/CurriculumPage.tsx) renders public/adult/html/<name>.html
    print(name)
