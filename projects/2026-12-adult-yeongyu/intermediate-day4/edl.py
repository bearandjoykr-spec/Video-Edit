"""Intermediate Day 4 (filmed 1 Jan 2027): which moments of Joy's and Mark's footage make the lesson, in order. Joy's file holds both classes: Intermediate is 78.5-153 s.
('s', a, b) plays source seconds a-b with sound; ('p', a, b, d) is a silent pause, b-a stretched to d."""
import json, sys
s = lambda a, b: ('s', a, b)
p = lambda a, b, d=None: ('p', a, b, d or b - a)
q = lambda d: ('p', 0, d, d)
SAY = {'early': s(93.0, 96.6), 'give': s(98.8, 101.9), 'cries': s(133.65, 137.85), 'dogs': s(140.4, 143.55), 'plan': s(162.6, 168.8), 'party': s(180.5, 187.1)}
R1 = ['early', 'give', 'dogs', 'plan']; R2 = ['give', 'dogs', 'party']; LONG = {'give': 4, 'dogs': 4, 'plan': 6, 'party': 6}
REVIEW = [('rt', 'V', [q(4.4)]), ('r1t', 'V', [q(.6), s(130.6, 132.95), q(1.2)]),
 *[('r1' + k, 'V', [q(.4), SAY[k], q(LONG.get(k, 3.5)), SAY[k], q(LONG.get(k, 3.5))]) for k in R1],
 ('r2t', 'V', [q(1.6), s(191.15, 193.3), q(1.4)]), *[('r2' + k, 'V', [q(5.5 if k == 'party' else 4.5), SAY[k], q(1.5)]) for k in R2],
 ('r3t', 'V', [q(.5), s(210.8, 213.85), q(.8)]), ('r3', 'V', [q(.4), s(216.8, 219.25), q(5), s(221.9, 226.7), q(6), s(230.9, 233.5), q(5), s(238.55, 242.0), q(.8)]),
 ('r4t', 'V', [q(.5), s(245.4, 251.1), q(.6)]), ('r4', 'V', [q(.4), s(251.35, 254.75), q(4.5), s(259.15, 261.15), q(4), s(265.1, 268.0), q(4.5), s(271.65, 275.0), q(4.5), s(279.6, 282.5), q(5), s(285.8, 288.3), q(1.6)])]
TAIL = {}
SCENES = [
 ('title', None, [('t', 0, 3.4)]),
 ('j1', 'J', [s(78.9, 110.5)]),
 ('m1', 'M', [s(0, 8.15), p(8.15, 12.0, 5), s(12.0, 15.45), p(15.45, 18.5, 5), s(18.5, 24.75), p(24.75, 28.05, 5), s(28.05, 37.5)]),
 ('m2', 'M', [s(38.15, 66.95)]),
 ('m3', 'M', [s(68.7, 79.95), p(79.95, 82.0, 3), s(82.0, 83.8), p(83.8, 86.4, 3.2), s(86.4, 89.6), p(89.6, 93.0, 5), s(93.0, 96.6), p(96.6, 98.8, 5), s(98.8, 101.9), p(101.9, 104.3, 5)]),
 ('m4', 'M', [s(104.9, 137.85), p(137.85, 140.4, 5), s(140.4, 143.55), p(143.55, 144.68, 3.4)]),
 ('m5', 'M', [s(150.0, 168.8), p(168.8, 173.3, 5), s(180.5, 187.15), p(187.15, 191.1, 5), s(191.1, 196.2), p(196.2, 199.6, 5), s(199.6, 202.95), p(202.95, 206.65, 5), s(206.65, 209.4)]),
 ('m6', 'M', [s(210.8, 219.25), p(219.25, 221.9, 5), s(221.9, 226.7), p(226.7, 230.9, 5), s(230.9, 233.5), p(233.5, 238.1, 5), s(238.1, 244.2)]),
 ('m7', 'M', [s(245.4, 254.75), p(254.75, 259.15, 5), s(259.15, 261.15), p(261.15, 265.1, 5), s(265.1, 268.0), p(268.0, 271.65, 5), s(271.65, 275.0), p(275.0, 279.6, 5), s(279.6, 282.5), p(282.5, 285.8, 5), s(285.8, 288.3), p(288.3, 291.95, 3.6)]),
 ('m8', 'M', [s(291.95, 307.7)]),
 ('j2', 'J', [s(111.6, 138.45), s(138.75, 152.5)]),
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
