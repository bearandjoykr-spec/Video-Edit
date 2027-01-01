"""Beginner Day 4 (filmed 1 Jan 2027): which moments of Joy's and Mark's footage make the lesson, in order. Joy's file holds both classes: Beginner is 0-78.5 s.
('s', a, b) plays source seconds a-b with sound; ('p', a, b, d) is a silent pause, b-a stretched to d."""
import json, sys
s = lambda a, b: ('s', a, b)
p = lambda a, b, d=None: ('p', a, b, d or b - a)
q = lambda d: ('p', 0, d, d)
SAY = {'kids': s(46.85, 50.5), 'dog': s(56.0, 60.95), 'got': s(104.85, 106.1), 'sis': s(123.7, 126.8), 'live': s(133.8, 137.45)}
R1 = ['kids', 'dog', 'sis', 'live']; R2 = ['sis', 'got', 'live', 'kids']; LONG = {'dog': 4.5, 'kids': 4, 'sis': 4, 'live': 4}
REVIEW = [('rt', 'V', [q(4.4)]), ('r1t', 'V', [q(.6), s(102.05, 103.2), q(1.5)]),
 *[('r1' + k, 'V', [q(.4), SAY[k], q(LONG.get(k, 3.5)), SAY[k], q(LONG.get(k, 3.5))]) for k in R1],
 ('r2t', 'V', [q(1.6), s(140.5, 142.45), q(1.4)]), *[('r2' + k, 'V', [q(4 if k == 'got' else 5), SAY[k], q(1.5)]) for k in R2],
 ('r3t', 'V', [q(.5), s(153.2, 156.8), q(.8)]), ('r3', 'V', [q(.4), s(159.75, 163.1), q(5), s(165.8, 169.0), q(4), s(172.15, 174.85), q(5), s(177.55, 179.9), q(.8)]),
 ('r4t', 'V', [q(.5), s(180.75, 187.05), q(.6)]), ('r4', 'V', [q(.4), s(187.6, 189.5), q(3), s(192.05, 193.75), q(3.5), s(198.05, 199.7), q(3.5), s(204.55, 207.6), q(3.5), s(211.6, 213.25), q(4.5), s(218.65, 220.2), q(1.6)])]
TAIL = {}
SCENES = [
 ('title', None, [('t', 0, 3.4)]),
 ('j1', 'J', [s(.4, 25.5), s(25.95, 38.65)]),
 ('m1', 'M', [s(0, 6.4), p(6.4, 8.4, 3), s(8.4, 12.0), p(12.0, 13.85, 3), s(13.85, 20.95), p(20.95, 24.4), s(24.4, 31.95)]),
 ('m2', 'M', [s(32.75, 64.2)]),
 ('m3', 'M', [s(65.7, 71.6), p(71.6, 74.2, 3), s(74.2, 76.2), p(76.2, 78.8, 3), s(78.8, 80.85), p(80.85, 84.1, 3.2), s(84.1, 86.0), p(86.0, 86.37, 2.3)]),
 ('m4', 'M', [s(88.5, 106.1), p(106.1, 111.4, 3.7), s(111.4, 112.95), p(112.95, 118.1, 3.6)]),
 ('m5', 'M', [s(118.3, 126.75), p(126.75, 128.8, 3.2), s(128.8, 132.05), p(132.05, 133.8, 3.2), s(133.8, 137.4), p(137.4, 140.5, 3.2), s(140.5, 146.85), p(146.85, 151.2, 3.6), s(151.2, 153.1)]),
 ('m6', 'M', [s(153.2, 163.1), p(163.1, 165.8, 3.2), s(165.8, 169.0), p(169.0, 172.15, 3.2), s(172.15, 174.85), p(174.85, 177.55, 3.2), s(177.55, 180.1)]),
 ('m7', 'M', [s(180.35, 189.5), p(189.5, 192.05, 3.2), s(192.05, 193.75), p(193.75, 198.05, 3.6), s(198.05, 199.7), p(199.7, 204.55, 3.8), s(204.55, 207.6), p(207.6, 211.6, 3.6), s(211.6, 213.25), p(213.25, 218.65, 3.8), s(218.65, 220.2), p(220.2, 224.6, 3.4)]),
 ('m8', 'M', [s(224.8, 243.0)]),
 ('j2', 'J', [s(40.05, 78.1)]),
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
