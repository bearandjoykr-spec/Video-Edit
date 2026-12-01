# Mark's Preply tutor intro (owner, 30 Nov 2026): premium look, landscape 1920x1080, under 2 minutes.
# Not Bear & Joy branded (owner): Oxford blue / cream / muted gold, Playfair Display + Poppins, slow, smooth motion.
# Reads work/segments.json (cut.py) and work/words_cut.json (whisper -ml 1 on the cut audio).
# Writes remotion/src/preplyintro.json: scenes timed to the spoken words, subtitles, jump-cut zooms.
# usage (repo root): python3 projects/2026-11-preply-intro/build_plan.py
import json, re

P = 'projects/2026-11-preply-intro'
FPS = 30
seg = json.load(open(P + '/work/segments.json'))
words = json.load(open(P + '/work/words_cut.json'))
DUR = seg['duration']

# whisper slips: "ready to make take the plunge" (only "take" was said) and a phantom "Thank you." after "Until then."
clean = []
for i, (a, b, t) in enumerate(words):
    if t == 'make' and i + 1 < len(words) and words[i + 1][2] == 'take':
        continue
    if a > 102.3:
        continue
    clean.append([a, b, t])
words = clean
fix = {'exams.': 'exams,', 'then,': 'then.', 'grammar': 'grammar,'}
words = [[a, b, fix.get(t, t)] for a, b, t in words]


def at(word, after=0.0):
    """time of the first spoken word (case-insensitive, punctuation stripped) at or after `after`"""
    for a, b, t in words:
        if a >= after and re.sub(r'[^\w\']', '', t).lower() == word.lower():
            return round(a, 2)
    raise KeyError(word)


# ── subtitles: phrases split at punctuation, at most 7 words / 3 s ──
# phrase breaks set by hand (subtitles.txt, Mark's exact words); timings from whisper, matched word by word
lines = [l.split() for l in open(P + '/subtitles.txt').read().splitlines() if l.strip()]
assert sum(map(len, lines)) == len(words), (sum(map(len, lines)), len(words), [w[2] for w in words])
subs, k = [], 0
for l in lines:
    subs.append([[words[k + i][0], words[k + i][1], tok] for i, tok in enumerate(l)]); k += len(l)
subtitles = []
for i, ph in enumerate(subs):
    a = ph[0][0] - 0.08
    b = min(ph[-1][1] + 0.35, subs[i + 1][0][0] - 0.1) if i + 1 < len(subs) else DUR
    subtitles.append({'a': round(a, 2), 'b': round(b, 2), 'w': [[round(x, 2), round(y, 2), t] for x, y, t in ph]})

# ── scenes ──  bg: 'porch' (the real footage) | photo (Mark cut out over it) | 'navy' (cut out over Oxford blue + globe)
S = []
def scene(kind, a, b, **kw):
    S.append(dict(kind=kind, a=round(a, 2), b=round(b, 2), **kw))

t_oxf = at('originally')
t_teach = at('Teaching')
t_journey = at('journey')
t_japan, t_korea, t_thai = at('Japan'), at('South'), at('Thailand')
t_hold = at('hold')
t_these = at('These')
t_work = at('work', 37)
t_want = at('want', 46)
t_that = at("That's")
t_outside = at('Outside')
t_believe = at('believe')
t_if = at('If')
t_tackle = at("We'll")
t_looking = at('looking')
t_ready = at('ready')
t_thank = at('thank', 98)

scene('title', 0, t_oxf - 0.15, bg='porch')
scene('place', t_oxf - 0.15, t_teach - 0.1, bg='photos/oxford2.jpg', title='Oxford', sub='United Kingdom', coord='51.7520° N · 1.2577° W',
      cue=at('Oxford'), cue2=at('Kingdom'))
scene('years', t_teach - 0.1, t_journey - 0.4, bg='porch', cue=at('15'))
scene('globe', t_journey - 0.4, t_japan - 0.1, bg='navy')
# owner, 1 Dec 2026: show every country Mark has taught in (he names Japan, Korea and Thailand; the other four follow
# as a quick montage while he moves on to his degree), with his video in a corner card so each place shows in full
COUNTRIES = [('Japan', 'japan', '\U0001F1EF\U0001F1F5', ''), ('South Korea', 'korea', '\U0001F1F0\U0001F1F7', ''),
             ('Thailand', 'thailand', '\U0001F1F9\U0001F1ED', ''), ('Costa Rica', 'costarica', '\U0001F1E8\U0001F1F7', ''),
             ('India', 'india', '\U0001F1EE\U0001F1F3', ''), ('Nepal', 'nepal', '\U0001F1F3\U0001F1F5', ''),
             ('Bali', 'bali', '\U0001F1EE\U0001F1E9', 'Indonesia')]
starts = [t_japan - 0.1, t_korea - 0.05, t_thai - 0.05]
STEP = 0.78
for i in range(3, len(COUNTRIES)):
    starts.append(starts[-1] + (STEP + 0.15 if i == 3 else STEP))
starts.append(starts[-1] + STEP + 0.15)
for i, (name, img, flag, sub) in enumerate(COUNTRIES):
    scene('country', starts[i], starts[i + 1], bg=f'photos/{img}.jpg', title=name, sub=sub, flag=flag, n=i + 1, of=len(COUNTRIES))
t_creds = starts[-1]
scene('creds', t_creds, t_these - 0.1, bg='porch', cue=at('bachelor\'s') - 0.3, cue2=at('teaching', 23))
scene('approach', t_these - 0.1, t_work - 0.2, bg='porch', cues=[at('dynamic'), at('interactive'), at('tailored')])
scene('levels', t_work - 0.2, t_want - 0.3, bg='porch', cue=at('beginners'), cue2=at('advanced'), cue3=at('goals'))
scene('pair', t_want - 0.3, t_that - 0.2, bg='porch', cues=[at('enjoyable'), at('effective')])
scene('method', t_that - 0.2, t_outside - 0.3, bg='porch', cues=[at('practical'), at('cultural')])
scene('life', t_outside - 0.3, t_believe - 0.3, bg='porch', cues=[at('sports'), at('dogs'), at('golden')])
scene('plain', t_believe - 0.3, t_if - 0.3, bg='porch', caps='My belief', line='Learning through|what you love.', cue=at('interests'))
scene('checklist', t_if - 0.3, t_tackle - 0.3, bg='porch', cues=[at('pronunciation'), at('grammar'), at('preparing')], cue4=at('covered'))
scene('steps', t_tackle - 0.3, t_looking - 0.3, bg='porch', cue=at('step'), cue2=at('tools'))
# owner, 30 Nov 2026: the last 7 s are a CTA end card ("book a 25 min trial, let's see if I can help you") with IELTS,
# Business English and accent coaching; the earlier "Book a trial lesson" panel became a journey line so it isn't said twice
END = DUR - 7.0
scene('plain', t_looking - 0.3, END, bg='porch', caps='Your English journey', line='Let\'s take it|together.', cue=at('journey'))
scene('endcard', END, DUR, bg='porch', cue=at('button'), cue2=at('meet'))

# ── jump cuts: framing alternates 100% / 105% (only where Mark is on the plain footage) ──
cuts, t = [], 0.0
for a, b in seg['segments']:
    cuts.append(round(t, 3)); t += b - a
plan = dict(fps=FPS, frames=int(round(DUR * FPS)), duration=round(DUR, 3), cuts=cuts, scenes=S, subtitles=subtitles)
json.dump(plan, open('remotion/src/preplyintro.json', 'w'), indent=1)
print(f'{len(S)} scenes, {len(subtitles)} subtitles, {plan["frames"]} frames ({DUR:.1f} s)')
for s in S:
    print(f"  {s['a']:6.2f}-{s['b']:6.2f}  {s['kind']:10s} {s.get('title', '')}")
fast = [(s['a'], ' '.join(w[2] for w in s['w'])) for s in subtitles if len(' '.join(w[2] for w in s['w'])) / max(s['b'] - s['a'], .1) > 20]
print('subtitles faster than 20 chars/s:', fast or 'none')
