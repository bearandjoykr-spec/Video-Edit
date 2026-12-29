"""Beginner Day 1 in the Mark-leads format (filmed 29 Dec 2026): which moments of Mark's and Joy's footage make the lesson, in order.
('s', a, b) plays source seconds a-b with sound; ('p', a, b, d) is a silent pause, b-a stretched to d.
Mark's beauty filter drops out whenever a hand passes his face: 0-0.6 (clap), 5.9-7.7 (clap, cut), 55.5-57.2 and 314.85-316 (both hidden under the
sweep between teachers, PANELS in remotion/src/BeginnerDay1v2.tsx). He said "Not bad" in the listening scene, so that one answer comes from his later "Not too bad, thanks"."""
import json, sys
s = lambda a, b: ('s', a, b)
p = lambda a, b, d=None: ('p', a, b, d or b - a)
q = lambda d: ('p', 0, d, d)   # silence for the student, no footage
# Review after the lesson (Joy, 30 Dec 2026): no faces, only Mark's voice from the lesson ('V') and big cards. Hear and repeat twice -> say it from the
# Korean first -> a chat -> the student starts the chat. Scene names: r1x repeat, r2x Korean first, r3 / r4 chat, *t = short intro.
SAY = {'name': s(133.2, 135.4), 'too': s(138.5, 140.4), 'how': s(143.65, 145.4), 'bad': s(149.15, 151.05), 'you': s(154.3, 155.85), 'good': s(202.0, 203.6), 'busy': s(207.45, 209.5), 'tired': s(212.45, 215.85)}
R1 = ['name', 'too', 'how', 'bad', 'you', 'good', 'busy', 'tired']; R2 = ['how', 'bad', 'you', 'busy', 'too']
REVIEW = [('rt', 'V', [q(1.2), s(262.3, 264.47), q(1.3)]), ('r1t', 'V', [q(.5), s(198.95, 200.8), q(1.2)]),
 *[('r1' + k, 'V', [q(.4), SAY[k], q(3), SAY[k], q(3)]) for k in R1],
 ('r2t', 'V', [q(1.6), s(272.45, 273.45), q(1.2)]), *[('r2' + k, 'V', [q(4), SAY[k], q(1.5)]) for k in R2],
 ('r3t', 'V', [q(.4), s(235.95, 239.2), q(.8)]), ('r3', 'V', [q(.4), s(274.45, 277.95), q(4.5), s(280.55, 282.2), q(5), s(285.75, 291), q(.6)]),
 ('r4t', 'V', [q(3.2)]), ('r4', 'V', [q(4), s(149.15, 151.05), s(118.7, 120.2), q(5), s(227.85, 229), q(.7), s(255.5, 256.6), q(1)])]
# seconds of sound that run on after the picture has moved on: the s of "Class" is still sounding when his hands reach his mouth
TAIL = {('m1', .3): .14}
SCENES = [
 ('title', None, [('t', 0, 3.4)]),
 ('m1', 'M', [s(.3, 5.87), p(8.48, 8.72, .47), s(8.72, 14.95)]),
 ('m1t', 'M', [s(16.0, 35.5)]),
 ('m1c', 'M', [s(37.55, 56.7)]),
 ('j1', 'J', [s(.2, 40.25)]),
 ('m2', 'M', [s(63.45, 71.2), p(71.2, 74.0, 3.2), s(74.0, 80.35)]),
 ('m3', 'M', [s(98.95, 104.3), s(104.85, 116.45), s(251.9, 253.6), s(118.7, 123.1)]),
 ('m4', 'M', [s(126.75, 135.4), p(135.4, 138.45, 3.2), s(138.45, 140.4), p(140.4, 143.6), s(143.6, 145.4), p(145.4, 149.1, 3.4), s(149.1, 151.05), p(151.05, 154.25), s(154.25, 155.85), p(155.85, 159.05)]),
 ('m5', 'M', [s(171.1, 183.25)]),
 ('m6', 'M', [s(192.75, 200.8), s(201.95, 203.6), p(203.6, 207.4, 3.4), s(207.4, 209.5), p(209.5, 212.4, 3.1), s(212.4, 215.85), p(215.85, 219.65, 3.4), s(219.65, 223.75), p(223.75, 227.8, 3.5), s(227.8, 229.1)]),
 ('m7', 'M', [s(235.95, 245.0), p(245.0, 247.6, 3.1), s(247.6, 249.25), p(249.25, 251.9, 3.1), s(251.9, 253.75), s(255.45, 256.7)]),
 ('m8', 'M', [s(262.2, 277.95), p(277.95, 280.55, 3.1), s(280.55, 282.2), p(282.2, 285.75, 3.5), s(285.75, 291.0)]),
 ('m9', 'M', [s(303.65, 315.5)]),
 ('j2', 'J', [s(42.2, 70.4)]),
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
