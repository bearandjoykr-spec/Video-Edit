"""Intermediate Day 3 (filmed 1 Jan 2027): which moments of Joy's and Mark's footage make the lesson, in order. Mark's file holds both classes: Intermediate is 250-553 s.
('s', a, b) plays source seconds a-b with sound; ('p', a, b, d) is a silent pause, b-a stretched to d."""
import json, sys
s = lambda a, b: ('s', a, b)
p = lambda a, b, d=None: ('p', a, b, d or b - a)
q = lambda d: ('p', 0, d, d)
SAY = {'flat': s(369.2, 372.3), 'job': s(342.3, 346.4), 'food': s(399.6, 402.45), 'early': s(404.65, 408.35), 'town': s(423.95, 430.35), 'wk': s(435.15, 441.85)}
R1 = ['flat', 'job', 'food', 'wk']; R2 = ['food', 'job', 'town']; LONG = {'job': 4.5, 'town': 6, 'wk': 6}
REVIEW = [('rt', 'V', [q(4.4)]), ('r1t', 'V', [q(.6), s(398.0, 399.55), q(1.5)]),
 *[('r1' + k, 'V', [q(.4), SAY[k], q(LONG.get(k, 3.5)), SAY[k], q(LONG.get(k, 3.5))]) for k in R1],
 ('r2t', 'V', [q(1.6), s(446.5, 448.15), q(1.4)]), *[('r2' + k, 'V', [q(5.5 if k in LONG else 4.5), SAY[k], q(1.5)]) for k in R2],
 ('r3t', 'V', [q(.5), s(465.55, 468.5), q(.8)]), ('r3', 'V', [q(.4), s(510.95, 513.6), q(5), s(517.05, 520.65), q(6), s(524.45, 527.4), q(5), s(496.1, 498.7), q(.8)]),
 ('r4t', 'V', [q(3.2)]), ('r4', 'V', [q(4.5), s(299.9, 304.6), q(4.5), s(309.7, 316.3), q(6), s(385.0, 386.55), q(1)])]
TAIL = {}
SCENES = [
 ('title', None, [('t', 0, 3.4)]),
 ('j1', 'J', [s(.2, 30.0)]),
 ('m1', 'M', [s(250.6, 259.35), p(259.35, 263.25, 5), s(263.25, 269.85), p(269.85, 273.85, 5), s(273.85, 275.2), p(275.2, 279.3, 5), s(279.3, 287.85)]),
 ('m2', 'M', [s(289.6, 324.55)]),
 ('m3', 'M', [s(326.1, 334.75), p(334.75, 336.9, 3), s(336.9, 339.9), p(339.9, 342.3, 3.2), s(342.3, 346.4), p(346.4, 350.6, 5), s(350.6, 361.35), p(361.35, 366.5, 5.25)]),
 ('m4', 'M', [s(366.8, 382.5), p(382.5, 385.0, 5), s(385.0, 402.45), p(402.45, 404.65, 3.6), s(404.65, 408.35), p(408.35, 412.0, 3.8)]),
 ('m5', 'M', [s(413.8, 430.35), p(430.35, 435.15, 5), s(435.15, 441.85), p(441.85, 446.5, 5), s(446.5, 451.65), p(451.65, 454.85, 5), s(454.85, 457.75), p(457.75, 460.95, 5), s(460.95, 462.15)]),
 ('m6', 'M', [s(465.55, 475.45), p(475.45, 479.95, 5), s(479.95, 484.0), p(484.0, 488.0, 5), s(488.0, 491.05), p(491.05, 495.2, 5), s(495.2, 498.7)]),
 ('m7', 'M', [s(500.65, 513.6), p(513.6, 517.05, 5), s(517.05, 520.65), p(520.65, 524.45, 5), s(524.45, 527.4), p(527.4, 531.4, 5), s(531.4, 539.55)]),
 ('m8', 'M', [s(542.05, 553.1)]),
 ('j2', 'J', [s(31.85, 96.4)]),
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
