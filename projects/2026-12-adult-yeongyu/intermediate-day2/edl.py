"""Intermediate Day 2 (filmed 30 Dec 2026): which moments of Joy's and Mark's footage make the lesson, in order. Same format as beginner-day2.
('s', a, b) plays source seconds a-b with sound; ('p', a, b, d) is a silent pause, b-a stretched to d (3 s to repeat, 5 s to answer).
Left out: 282.4-284.1 (a first "Okay"), 344.3-347.7 ("I can't wait to listen to your voice notes": the video is reused for years)."""
import json, sys
s = lambda a, b: ('s', a, b)
p = lambda a, b, d=None: ('p', a, b, d or b - a)
q = lambda d: ('p', 0, d, d)
SAY = {'three': s(96.47, 99.65), 'yoga': s(120.71, 123.95), 'ages': s(157.58, 160.2), 'drama': s(162.78, 165.85), 'seoul': s(191.8, 196.85), 'long': s(49.6, 51.3), 'how': s(18.82, 22.0)}
R1 = ['three', 'yoga', 'ages', 'drama', 'seoul']; R2 = ['ages', 'how', 'three', 'long']; LONG = {'seoul': 5}
REVIEW = [('rt', 'V', [q(1.2), s(284.13, 286.0), q(1.5)]), ('r1t', 'V', [q(.5), s(155.75, 156.8), q(1.4)]),
 *[('r1' + k, 'V', [q(.4), SAY[k], q(LONG.get(k, 3)), SAY[k], q(LONG.get(k, 3))]) for k in R1],
 ('r2t', 'V', [q(1), s(216.95, 219.0), q(1.2)]), *[('r2' + k, 'V', [q(4), SAY[k], q(1.5)]) for k in R2],
 ('r3t', 'V', [q(.4), s(235.5, 238.6), q(1)]), ('r3', 'V', [q(.4), s(244.2, 247.6), q(5), s(251.05, 255.25), q(5), s(259.1, 263.3), q(5), s(267.6, 269.95), q(.8)]),
 ('r4t', 'V', [q(3.2)]), ('r4', 'V', [q(5), s(318.3, 324.2), q(.5), s(219.95, 222.95), q(5), s(8.28, 11.35), q(5), s(275.55, 278.45), q(1)])]
TAIL = {}
SCENES = [
 ('title', None, [('t', 0, 3.4)]),
 ('j1', 'J', [s(.45, 32.2)]),
 ('m1', 'M', [s(.9, 5.45), p(5.45, 8.25, 5), s(8.25, 11.35), p(11.35, 15.7, 5), s(15.7, 22.05), p(22.05, 24.75, 5), s(24.75, 32.95)]),
 ('m2', 'M', [s(36.6, 73.95)]),
 ('m3', 'M', [s(78.8, 93.55), p(93.55, 96.45, 3), s(96.45, 99.65), p(99.65, 102.1, 3), s(102.1, 106.85), p(106.85, 110.95, 3.5), s(110.95, 117.25), p(117.25, 120.7, 3.2), s(120.7, 123.95), p(123.95, 126.95)]),
 ('m4', 'M', [s(135.65, 160.05), p(160.05, 162.78, 3), s(162.78, 165.85), p(165.85, 168.95)]),
 ('m5', 'M', [s(181.3, 196.85), p(196.85, 200.15, 5), s(200.15, 204.8), p(204.8, 208.65, 5), s(208.65, 214.1), p(214.1, 216.9, 5), s(216.9, 222.95), p(222.95, 228.25), s(228.25, 229.1)]),
 ('m6', 'M', [s(235.5, 247.6), p(247.6, 251.0, 5), s(251.0, 255.3), p(255.3, 259.05, 5), s(259.05, 263.3), p(263.3, 267.55, 5), s(267.55, 278.5)]),
 ('m7', 'M', [s(284.1, 297.2), p(297.2, 300.7, 5), s(300.7, 304.75), p(304.75, 308.6, 5), s(308.6, 313.85), p(313.85, 317.6, 5), s(317.6, 327.3)]),
 ('m8', 'M', [s(333.2, 344.3), s(347.7, 350.1)]),
 ('j2', 'J', [s(34.45, 46.4), s(50.1, 64.9)]),
 *REVIEW,
 ('end', None, [('t', 0, 4)]),
]
F = lambda t: round(t * 30)
def layout():
    out = []; at = 0
    for id_, who, ps in SCENES:
        fs = []; o = 0
        for q in ps:
            n = F(q[3]) if q[0] == 'p' else F(q[2] - q[1]); fs.append(dict(k=q[0], a=q[1], b=q[2], at=o, n=n)); o += n
        out.append(dict(id=id_, who=who, at=at, n=o, pieces=fs)); at += o
    return out, at
def ranges():
    r = {'M': [], 'J': []}
    for _, w, ps in SCENES:
        for q in ps:
            if w in r: r[w].append((max(q[1] - .25, 0), q[2] + .3))
    for w in r:
        m = []
        for a, b in sorted(set(r[w])):
            if m and a <= m[-1][1]: m[-1][1] = max(b, m[-1][1])
            else: m.append([a, b])
        r[w] = m
    return r
if __name__ == '__main__':
    L, n = layout(); print(round(n / 30, 1), 's'); r = ranges()
    for w in r: print(w, len(r[w]), round(sum(b - a for a, b in r[w]), 1))
    json.dump(dict(total=n, scenes=L), open(sys.argv[1], 'w'))
