"""Beginner Day 5, show day (filmed 1 Jan 2027): which moments of Joy's and Mark's footage make the lesson, in order. Both files hold both classes: Joy's 0-45 s, Mark's 0-183 s.
('s', a, b) plays source seconds a-b with sound; ('p', a, b, d) is a silent pause, b-a stretched to d."""
import json, sys
s = lambda a, b: ('s', a, b)
p = lambda a, b, d=None: ('p', a, b, d or b - a)
q = lambda d: ('p', 0, d, d)
SAY = {'hi': s(43.5, 45.9), 'from': s(47.95, 51.15), 'love': s(54.65, 59.85), 'kids': s(64.3, 67.85)}
R1 = ['hi', 'from', 'love', 'kids']; R2 = ['from', 'love', 'kids']; LONG = {'from': 4.5, 'love': 5.5, 'kids': 4}
REVIEW = [('rt', 'V', [q(4.4)]), ('r1t', 'V', [q(.6), s(42.0, 43.4), q(1.5)]),
 *[('r1' + k, 'V', [q(.4), SAY[k], q(LONG.get(k, 3.5)), SAY[k], q(LONG.get(k, 3.5))]) for k in R1],
 ('r2t', 'V', [q(1.6), s(97.25, 99.5), q(1.4)]), *[('r2' + k, 'V', [q(6.5 if k == 'love' else 5.5), SAY[k], q(1.5)]) for k in R2],
 ('r3t', 'V', [q(.5), s(100.3, 105.95), q(.8)]), ('r3', 'V', [q(.4), s(106.8, 109.3), q(3.5), s(111.9, 113.5), q(4), s(116.4, 118.35), q(4), s(123.05, 126.35), q(4), s(130.05, 132.0), q(4.5), s(136.85, 140.2), q(4.5), s(144.0, 145.95), q(6), s(150.15, 152.5), q(3)]),
 ('r4t', 'V', [q(.5), s(163.8, 166.9), q(.8)]), ('r4', 'V', [q(.5), s(167.1, 172.55), q(45), s(158.2, 158.95), q(1.6)])]
TAIL = {}
SCENES = [
 ('title', None, [('t', 0, 3.4)]),
 ('m1', 'M', [s(.0, 36.0)]),
 ('j1', 'J', [s(.15, 15.25), s(15.5, 17.75)]),
 ('m2', 'M', [s(36.9, 45.95), p(45.95, 47.95, 3), s(47.95, 51.15), p(51.15, 54.65, 3.2), s(54.65, 59.85), p(59.85, 64.3, 3.8), s(64.3, 67.85), p(67.85, 71.0, 3.2)]),
 ('m3', 'M', [s(72.75, 96.4)]),
 ('m4', 'M', [s(97.2, 109.3), p(109.3, 111.9, 3), s(111.9, 113.5), p(113.5, 116.4, 3.2), s(116.4, 118.35), p(118.35, 123.05, 4), s(123.05, 126.35), p(126.35, 130.05, 3.6), s(130.05, 132.0), p(132.0, 136.85, 4), s(136.85, 140.2), p(140.2, 144.0, 3.6), s(144.0, 145.95), p(145.95, 150.15, 4), s(150.15, 152.5), p(152.5, 156.9, 3.4)]),
 ('m5', 'M', [s(157.55, 182.0)]),
 ('j2', 'J', [s(18.35, 44.9)]),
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
