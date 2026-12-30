"""Intermediate Day 1 (filmed 29-30 Dec 2026): which moments of Mark's and Joy's footage make the lesson, in order. Same format as beginner-day1-v2.
('s', a, b) plays source seconds a-b with sound; ('p', a, b, d) is a silent pause, b-a stretched to d (Intermediate: 3 s to repeat, 5 s to answer).
Left out: 141.45-146.7 ("There are three little words here", said twice, then "as... um"), 54.5-61 ("Sorry for the sound effects"), 317-331.9 and 418-421 (false starts)."""
import json, sys
s = lambda a, b: ('s', a, b)
p = lambda a, b, d=None: ('p', a, b, d or b - a)
q = lambda d: ('p', 0, d, d)
w = lambda a, b: ('w', a, b)   # Mark's voice from the Beginner Day 1 recording (w.mp4): "Are you ready?"
SAY = {'met': s(339.92, 341.4), 'do': s(68.9, 70.1), 'office': s(185.42, 186.6), 'busy': s(120.03, 121.67), 'work': s(117.92, 121.67), 'foodie': s(232.95, 234.8), 'owl': s(243.05, 244.95), 'mum': s(306.2, 310.3), 'worm': s(238.13, 240.02)}
R1 = ['met', 'do', 'office', 'foodie', 'mum']; R2 = ['do', 'office', 'busy', 'owl']; LONG = {'mum': 4.5}
REVIEW = [('rt', 'V', [q(1.2), s(374.35, 376.1), q(1.5)]), ('r1t', 'V', [q(.5), s(152.55, 153.62), q(1.4)]),
 *[('r1' + k, 'V', [q(.4), SAY[k], q(LONG.get(k, 3)), SAY[k], q(LONG.get(k, 3))]) for k in R1],
 ('r2t', 'V', [q(1.6), w(272.45, 273.45), q(1.2)]), *[('r2' + k, 'V', [q(4), SAY[k], q(1.5)]) for k in R2],
 ('r3t', 'V', [q(.4), s(332.42, 334.75), q(1)]), ('r3', 'V', [q(.4), s(338.83, 342.68), q(5), s(346.65, 348.52), q(5), s(352.35, 355.72), q(5), s(406.55, 413.95), q(.6)]),
 ('r4t', 'V', [q(3.2)]), ('r4', 'V', [q(4), s(117.92, 124.0), q(5), s(368.28, 369.65), s(370.7, 371.75), q(1)])]
TAIL = {}
SCENES = [
 ('title', None, [('t', 0, 3.4)]),
 ('m1', 'M', [s(.3, 14.28)]),
 ('m1t', 'M', [s(15.6, 36.4)]),
 ('m1c', 'M', [s(37.8, 54.6)]),
 ('j1', 'J', [s(.05, 33.2)]),
 ('m2', 'M', [s(61.38, 70.05), p(70.05, 73.95, 5), s(73.95, 77.35), p(77.35, 81.4, 5), s(81.4, 88.7)]),
 ('m3', 'M', [s(93.4, 100.35), s(103.1, 130.3)]),
 ('m4', 'M', [s(139.05, 141.45), s(146.7, 158.8), p(158.8, 161.95, 3.2), s(161.95, 167.8), p(167.8, 169.95, 3), s(169.95, 175.85), p(175.85, 178.6, 3.1), s(178.6, 186.6), p(186.6, 189.15, 3.1), s(189.15, 194.3), p(194.3, 197.5), s(197.5, 203.05), p(203.05, 206.05)]),
 ('m5', 'M', [s(211.85, 234.8), p(234.8, 238.13, 3.2), s(238.13, 240.02), p(240.02, 243.05, 3.1), s(243.05, 244.95), p(244.95, 248.15, 3.2), s(248.15, 253.2), p(253.2, 257.65, 5), s(257.65, 260.4)]),
 ('m6', 'M', [s(277.0, 292.05), p(292.05, 296.15, 5), s(296.15, 301.6), p(301.6, 306.2, 5), s(306.2, 310.3), p(310.3, 315.3)]),
 ('m7', 'M', [s(331.9, 342.68), p(342.68, 346.65, 5), s(346.65, 348.52), p(348.52, 352.35, 5), s(352.35, 355.72), p(355.72, 360.72, 5), s(361.55, 363.75), p(363.75, 368.28, 5), s(368.28, 373.5)]),
 ('m8', 'M', [s(374.35, 391.0), p(391.0, 394.05, 5), s(394.05, 395.78), p(395.78, 399.2, 5), s(399.2, 402.75), p(402.75, 406.55, 5), s(406.55, 413.95)]),
 ('m9', 'M', [s(421.08, 434.45)]),
 ('j2', 'J', [s(37.08, 69.2)]),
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
