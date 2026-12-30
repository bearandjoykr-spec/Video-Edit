"""Beginner Day 2 (filmed 30 Dec 2026): which moments of Joy's and Mark's footage make the lesson, in order. Same format as beginner-day1-v2, but Joy opens.
('s', a, b) plays source seconds a-b with sound; ('p', a, b, d) is a silent pause, b-a stretched to d. Joy said one sentence twice (23.4 and 31.6): the first, more fluent one is used."""
import json, sys
s = lambda a, b: ('s', a, b)
p = lambda a, b, d=None: ('p', a, b, d or b - a)
q = lambda d: ('p', 0, d, d)
SAY = {'from': s(72.95, 74.4), 'busan': s(90.35, 94.15), 'still': s(172.3, 175.0), 'where': s(191.75, 193.0), 'river': s(129.0, 130.75), 'station': s(135.55, 137.35)}
R1 = ['from', 'busan', 'still', 'where', 'river', 'station']; R2 = ['from', 'busan', 'where', 'river', 'still']; LONG = {'busan': 4.5, 'still': 4}
REVIEW = [('rt', 'V', [q(1.2), s(246.3, 248.95), q(1.2)]), ('r1t', 'V', [q(.6), s(125.7, 126.85), q(1.5)]),
 *[('r1' + k, 'V', [q(.4), SAY[k], q(LONG.get(k, 3)), SAY[k], q(LONG.get(k, 3))]) for k in R1],
 ('r2t', 'V', [q(1.6), s(258.05, 258.95), q(1.4)]), *[('r2' + k, 'V', [q(5 if k in LONG else 4), SAY[k], q(1.5)]) for k in R2],
 ('r3t', 'V', [q(.5), s(210.05, 213.7), q(.8)]), ('r3', 'V', [q(.4), s(262.1, 264.8), q(4.5), s(267.45, 271.6), q(5), s(273.85, 277.8), q(5), s(230.95, 232.65), q(.8)]),
 ('r4t', 'V', [q(3.2)]), ('r4', 'V', [q(4), s(287.3, 290.15), q(.5), s(220.7, 222.05), q(5), s(223.85, 226.65), q(5), s(198.7, 201.5), q(1)])]
TAIL = {}
SCENES = [
 ('title', None, [('t', 0, 3.4)]),
 ('j1', 'J', [s(.5, 28.95), s(38.8, 40.35)]),
 ('m1', 'M', [s(0, 3.5), p(3.5, 6.0, 3), s(6.0, 14.4), p(14.4, 17.6, 3.2), s(17.6, 19.0), s(21.8, 29.0)]),
 ('m2', 'M', [s(39.1, 62.6)]),
 ('m3', 'M', [s(67.4, 74.45), p(74.45, 78.3, 3.4), s(78.3, 80.25), p(80.25, 83.25), s(83.25, 86.3), p(86.3, 90.3, 3.6), s(90.3, 94.2), p(94.2, 98.4)]),
 ('m4', 'M', [s(103.0, 130.8), p(130.8, 134.0), s(135.5, 137.4), p(137.4, 140.6)]),
 ('m5', 'M', [s(150.3, 163.45), p(163.45, 167.15), s(167.15, 175.0), p(175.0, 178.75), s(178.75, 183.6), p(183.6, 188.2), s(188.2, 193.0), p(193.0, 197.0), s(198.7, 201.5)]),
 ('m6', 'M', [s(208.9, 222.0), p(222.0, 223.85, 3.4), s(223.85, 226.65), p(226.65, 230.9), s(230.9, 239.4)]),
 ('m7', 'M', [s(246.3, 264.8), p(264.8, 267.45, 3), s(267.45, 271.6), p(271.6, 273.85, 3.6), s(273.85, 277.8), p(277.8, 281.8), s(284.2, 285.0), s(287.3, 292.3)]),
 ('m8', 'M', [s(310.7, 323.0)]),
 ('j2', 'J', [s(44.45, 72.0)]),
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
