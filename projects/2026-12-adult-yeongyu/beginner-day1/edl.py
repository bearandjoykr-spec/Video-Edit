"""Beginner Day 1: which moments of Mark's and Joy's footage make the lesson, in order.
Each scene = (id, 'M'|'J', pieces). ('s', a, b) plays source seconds a-b with sound; ('p', a, b, d) is a silent pause, b-a stretched to d.
Pieces that don't touch in the source are joined with a short dissolve. Title = no footage."""
import json, sys
MARK_SHIFT = 17.357   # Joy's retouched copy of Mark's file starts this much later; Mark's times below stay on the original's clock
s = lambda a, b: ('s', a, b)
p = lambda a, b, d=None: ('p', a, b, d or b - a)
Q = [s(30.2, 34.1), p(34.1, 42.9, 8.8)]
TALK = [s(425.9, 429.5), p(429.5, 432.65, 5), s(432.65, 434.1), p(434.1, 440.9, 5), s(440.9, 443.9), p(443.9, 452.3, 5.4), s(452.3, 457.95)]
SCENES = [
 ('title', None, [('t', 0, 3.6)]),
 ('01', 'M', [s(17.5, 23.4)]),
 ('02', 'J', [s(.55, 21.8)]),
 ('03', 'J', [s(30.95, 49.2)]),
 ('04', 'M', Q),
 ('05', 'M', [s(46.4, 54.2), p(54.2, 57.7, 3.3), s(57.7, 58.65), p(58.65, 61.9, 3.2), s(61.9, 63.1), p(63.1, 66.3, 3.2)]),
 ('06', 'M', [s(80.05, 86.6), p(86.6, 89.45), s(89.45, 90.5), p(90.5, 94.2, 3.3), s(94.2, 95.65), p(95.65, 98.6), s(109.95, 112.1)]),
 ('07', 'M', [s(125.9, 133.95), p(133.95, 139.25, 5), s(139.25, 145.85), p(145.85, 150.85, 5), s(150.85, 157.85), p(157.85, 162.05, 5), s(162.05, 167.6)]),
 ('08', 'J', [s(56.65, 75.45)]),
 ('09', 'M', [s(176.4, 182.4), p(182.4, 186.15, 3.5), s(186.15, 188.6), p(188.6, 192, 3.4)]),
 ('10', 'M', [s(205.5, 210.6), p(210.6, 214.6, 5), s(214.6, 216.1)]),
 ('11', 'J', [s(79.35, 98.6)]),
 ('12', 'M', [s(223.35, 229.2), p(229.2, 234.1, 3.8), s(234.1, 239.5), p(239.5, 244.5, 3.6), s(246.4, 251), p(251, 255.2, 3.4), s(256.4, 257.65)]),
 ('13', 'M', [s(271.4, 275.1), p(275.1, 279.3, 3.6), s(279.3, 281.25), p(281.25, 285, 3.4)]),
 ('14', 'J', [s(101.7, 116.7)]),
 ('15', 'M', [s(296.3, 300.35), p(300.35, 303.35, 3.2), s(303.35, 305.9), p(305.9, 309.2, 3.4)]),
 ('16', 'M', [s(323.5, 325.6), p(325.6, 330, 3.5), s(330, 332.25), p(332.25, 335.6, 3.3), s(344.45, 347.05), p(347.05, 347.95), p(333.2, 335.6), s(351.05, 353.7), p(353.7, 357, 3.4)]),
 ('17', 'J', [s(121, 143.45)]),
 ('18', 'J', [s(146.7, 162.4)]),
 ('19', 'M', [s(370.9, 371.8), p(371.8, 377.85, 5), s(377.85, 379.8), p(379.8, 384, 5), s(389.1, 391.05), p(391.05, 396.55, 5), s(396.55, 399), p(399, 405.9, 5), s(406.65, 412.1)]),
 ('20', 'J', [s(166.45, 188.1)]),
 ('21', 'M', TALK),
 ('21b', 'M', TALK),
 ('22', 'M', [s(481.1, 503)]),
 ('23', 'J', [s(192.1, 218.45)]),
 ('24', 'M', [s(506.8, 511.4), p(511.4, 514.5, 3.4), s(514.5, 516.4), p(516.4, 520.85, 3.5), s(520.85, 522.8), p(522.8, 526.3, 3.5)]),
 ('25', 'J', [s(221.7, 235.85)]),
 ('04b', 'M', Q),
 ('26', 'J', [s(237.8, 248.2)]),
 ('27', 'J', [s(251.25, 275.7)]),
 ('28', 'M', [s(535.9, 544.0)]),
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
    """source ranges to cut out, merged"""
    r = {'M': [], 'J': []}
    for _, w, ps in SCENES:
        for q in ps:
            if w: r[w].append((max(q[1] - .25, MARK_SHIFT if w == 'M' else 0), min(q[2] + .25, 544.03 if w == 'M' else 999)))
    for w in r:
        m = []
        for a, b in sorted(set(r[w])):
            if m and a <= m[-1][1]: m[-1][1] = max(b, m[-1][1])
            else: m.append([a, b])
        r[w] = m
    return r
if __name__ == '__main__':
    L, n = layout(); print(n / 30, 's'); r = ranges()
    for w in r: print(w, len(r[w]), round(sum(b - a for a, b in r[w]), 1))
    json.dump(dict(total=n, scenes=L), open(sys.argv[1], 'w'))
