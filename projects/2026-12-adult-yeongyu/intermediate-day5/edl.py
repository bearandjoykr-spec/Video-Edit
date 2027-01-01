"""Intermediate Day 5, show day (filmed 1 Jan 2027): which moments of Joy's and Mark's footage make the lesson, in order. Both files hold both classes: Joy's 45.5-106 s, Mark's 183.3-399 s.
('s', a, b) plays source seconds a-b with sound; ('p', a, b, d) is a silent pause, b-a stretched to d."""
import json, sys
s = lambda a, b: ('s', a, b)
p = lambda a, b, d=None: ('p', a, b, d or b - a)
q = lambda d: ('p', 0, d, d)
SAY = {'work': s(232.6, 236.75), 'been': s(240.3, 243.6), 'most': s(246.95, 249.95), 'kind': s(252.65, 256.85)}
R1 = ['work', 'been', 'most', 'kind']; R2 = ['been', 'most', 'work', 'kind']; LONG = {'work': 5, 'been': 4, 'most': 4, 'kind': 4.5}
REVIEW = [('rt', 'V', [q(4.4)]), ('r1t', 'V', [q(.6), s(231.1, 232.5), q(1.5)]),
 *[('r1' + k, 'V', [q(.4), SAY[k], q(LONG.get(k, 3.5)), SAY[k], q(LONG.get(k, 3.5))]) for k in R1],
 ('r2t', 'V', [q(1.6), s(303.8, 305.95), q(1.4)]), *[('r2' + k, 'V', [q(5.5), SAY[k], q(1.5)]) for k in R2],
 ('r3t', 'V', [q(.5), s(306.15, 311.55), q(.8)]), ('r3', 'V', [q(.4), s(312.35, 315.85), q(5), s(318.5, 324.5), q(5), s(329.3, 332.0), q(5), s(336.65, 339.5), q(5), s(342.65, 346.05), q(5), s(350.95, 353.75), q(5.5), s(359.4, 362.2), q(6), s(367.4, 369.7), q(3)]),
 ('r4t', 'V', [q(.5), s(379.4, 381.3), q(.8)]), ('r4', 'V', [q(.5), s(381.7, 387.55), q(60), s(374.45, 375.35), q(1.8)])]
TAIL = {}
SCENES = [
 ('title', None, [('t', 0, 3.4)]),
 ('m1', 'M', [s(183.85, 224.2)]),
 ('j1', 'J', [s(45.65, 63.45), s(63.85, 65.75)]),
 ('m2', 'M', [s(225.7, 236.75), p(236.75, 240.3, 5), s(240.3, 243.6), p(243.6, 246.95, 3.5), s(246.95, 249.95), p(249.95, 252.65, 3.2), s(252.65, 256.85), p(256.85, 259.5, 5)]),
 ('m3', 'M', [s(259.5, 303.1)]),
 ('m4', 'M', [s(303.8, 315.85), p(315.85, 318.5, 5), s(318.5, 324.5), p(324.5, 329.3, 5), s(329.3, 332.0), p(332.0, 336.65, 5), s(336.65, 339.5), p(339.5, 342.65, 5), s(342.65, 346.05), p(346.05, 350.95, 5), s(350.95, 353.75), p(353.75, 359.4, 5.6), s(359.4, 362.2), p(362.2, 367.4, 5.2), s(367.4, 369.7), p(369.7, 374.2, 3.6)]),
 ('m5', 'M', [s(374.35, 397.7)]),
 ('j2', 'J', [s(67.45, 70.95), s(71.15, 79.45), s(80.05, 94.7), s(95.15, 105.8)]),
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
