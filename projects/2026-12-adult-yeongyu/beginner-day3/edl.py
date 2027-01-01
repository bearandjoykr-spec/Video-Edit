"""Beginner Day 3 (filmed 1 Jan 2027): which moments of Joy's and Mark's footage make the lesson, in order. Mark's file holds both classes: Beginner is 0-250 s.
('s', a, b) plays source seconds a-b with sound; ('p', a, b, d) is a silent pause, b-a stretched to d."""
import json, sys
s = lambda a, b: ('s', a, b)
p = lambda a, b, d=None: ('p', a, b, d or b - a)
q = lambda d: ('p', 0, d, d)
SAY = {'tea': s(80.5, 85.0), 'food': s(110.7, 114.35), 'kd': s(144.0, 150.55), 'wk': s(152.55, 158.1)}
R1 = ['tea', 'food', 'kd', 'wk']; R2 = ['food', 'tea', 'wk', 'kd']; LONG = {'tea': 4.5, 'kd': 5.5, 'wk': 5.5}
REVIEW = [('rt', 'V', [q(4.4)]), ('r1t', 'V', [q(.6), s(102.5, 103.85), q(1.5)]),
 *[('r1' + k, 'V', [q(.4), SAY[k], q(LONG.get(k, 3.5)), SAY[k], q(LONG.get(k, 3.5))]) for k in R1],
 ('r2t', 'V', [q(1.6), s(159.5, 160.95), q(1.4)]), *[('r2' + k, 'V', [q(5.5 if k in LONG else 4), SAY[k], q(1.5)]) for k in R2],
 ('r3t', 'V', [q(.5), s(173.05, 176.7), q(.8)]), ('r3', 'V', [q(.4), s(208.8, 210.5), q(4.5), s(213.05, 219.5), q(5), s(222.95, 228.0), q(5), s(192.6, 196.7), q(.8)]),
 ('r4t', 'V', [q(.5), s(117.2, 119.75), q(1)]), ('r4', 'V', [q(.5), s(119.95, 121.35), q(3.5), s(122.95, 125.4), q(.7), s(128.3, 130.9), q(3.5), s(132.35, 133.95), q(4.5), s(230.05, 237.8), q(1)])]
TAIL = {}
SCENES = [
 ('title', None, [('t', 0, 3.4)]),
 ('j1', 'J', [s(.15, 31.95)]),
 ('m1', 'M', [s(0, 6.35), p(6.35, 8.45, 3), s(8.45, 11.5), p(11.5, 13.55, 3), s(13.55, 19.4), p(19.4, 22.4), s(22.4, 24.95), p(24.95, 26.85, 3), s(26.85, 35.4)]),
 ('m2', 'M', [s(36.95, 62.95)]),
 ('m3', 'M', [s(65.25, 71.95), p(71.95, 75.05), s(75.05, 78.1), p(78.1, 80.5, 3), s(80.5, 85.0), p(85.0, 85.77, 2.6)]),
 ('m4', 'M', [s(86.85, 107.95), p(107.95, 110.7, 3.2), s(110.7, 114.35), p(114.35, 117.2, 3.2), s(117.2, 125.4), p(125.4, 128.3, 3), s(128.3, 133.95), p(133.95, 136.55, 3.05)]),
 ('m5', 'M', [s(137.45, 150.55), p(150.55, 152.55, 4), s(152.55, 158.1), p(158.1, 159.2, 2.7), p(159.2, 159.5), s(159.5, 163.25), p(163.25, 165.3, 3.2), s(165.3, 168.05), p(168.05, 171.2, 3.3), s(171.2, 172.5)]),
 ('m6', 'M', [s(173.05, 181.35), p(181.35, 183.4, 3.2), s(183.4, 185.4), p(185.4, 187.1, 3.2), s(187.1, 190.7), p(190.7, 192.6, 3.5), s(192.6, 196.7)]),
 ('m7', 'M', [s(197.3, 210.5), p(210.5, 213.05, 3.2), s(213.05, 219.5), p(219.5, 222.95, 3.6), s(222.95, 228.0), p(228.0, 230.05, 3.6), s(230.05, 237.8)]),
 ('m8', 'M', [s(239.1, 250.05)]),
 ('j2', 'J', [s(34.3, 103.2)]),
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
