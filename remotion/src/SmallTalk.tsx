// Small-talk reel for 성인 영유 1기 (owner, 13 Dec 2026). "Small talk. Three lines, 30 seconds."
// Mark is cut out (AI matte, white sticker edge) on a lively sunburst background whose colour changes per section and pulses
// on the owner's music beat. "스몰토크" bursts out of his mouth on his first words. Each line: giant number slam on the beat →
// white learning card (Patrick Hand English lighting up word by word, Gowun Dodum pronunciation, Do Hyeon meaning; the lines
// are the book's own Week 3 lines). Recap card "저장각" → yellow 성인 영유 bus with 11 students drives in (빵빵!) and the one
// empty seat flashes → comment / link-in-bio CTA → end card. All text inside y 300–1450, 90 px side margins.
// Plan: projects/2026-12-smalltalk/build_plan.py → src/smalltalk.json. Audio: projects/2026-12-smalltalk/mix.py.
import React, {useEffect, useState} from 'react';
import {AbsoluteFill, Freeze, Img, OffthreadVideo, Sequence, continueRender, delayRender, interpolate, spring, random, staticFile, useCurrentFrame, useVideoConfig, Easing} from 'remotion';

type Wd = {w: string; t: number};
type Cap = {s: number; e: number; ko: string; hi: string; words: Wd[]};
type Sec = {n: number; chip: string; en: string; pron: string; ko: string; emoji: string; s: number; say: number; sayEnd: number; e: number; words: Wd[]};
export type TalkPlan = {
  fps: number; frames: number; speechEnd: number; day: string; beats: number[];
  cuts: {start: number; frames: number; src: number; freeze?: boolean}[]; captions: Cap[]; sections: Sec[]; ev: Record<string, any>;
};

const MINT = '#C8F5C4', MINTD = '#2E9E6A', PINK = '#F8C8E6', PINKD = '#D9568A', SKY = '#AECCE6', NAVY = '#13234F', CARD = '#FFFDF7', BUS = '#F7C948', RED = '#E5484D', GREY = '#5B6B86';
const DOH = "'Do Hyeon', 'Noto Color Emoji', sans-serif", HAND = "'Patrick Hand', 'Noto Color Emoji', cursive", DODUM = "'Gowun Dodum', sans-serif", PRE = "'Pretendard', 'Noto Color Emoji', sans-serif";
const FONTS: [string, string, string][] = [
  ['Do Hyeon', '400', 'DoHyeon-Regular.ttf'], ['Patrick Hand', '400', 'PatrickHand.ttf'], ['Gowun Dodum', '400', 'GowunDodum-Regular.ttf'],
  ['Pretendard', '700', 'Pretendard-Bold.woff2'], ['Pretendard', '900', 'Pretendard-Black.woff2'], ['Noto Color Emoji', '400', 'Yq6P-KqIXTD0t4D9z1ESnKM3-HpFab4.ttf'],
];
const useFonts = () => {
  const [h] = useState(() => delayRender('fonts'));
  useEffect(() => {
    Promise.all(FONTS.map(([f, w, file]) => new FontFace(f, `url(${staticFile('fonts/' + file)})`, {weight: w}).load().then((x) => document.fonts.add(x))))
      .then(() => continueRender(h)).catch((e) => { console.error(e); continueRender(h); });
  }, [h]);
};
const clamp = {extrapolateLeft: 'clamp' as const, extrapolateRight: 'clamp' as const};
const pop = (t: number, s: number, fps: number, d = 9) => spring({frame: Math.round((t - s) * fps), fps, config: {damping: d, stiffness: 200, mass: 0.6}});
const out = (t: number, e: number, d = 0.2) => interpolate(t, [e - d, e], [1, 0], clamp);
const src = (f: string) => staticFile('smalltalk/' + f);
const stroke = (c = NAVY, w = 6) => `${w}px 0 0 ${c}, -${w}px 0 0 ${c}, 0 ${w}px 0 ${c}, 0 -${w}px 0 ${c}, ${w * .7}px ${w * .7}px 0 ${c}, -${w * .7}px ${w * .7}px 0 ${c}, ${w * .7}px -${w * .7}px 0 ${c}, -${w * .7}px -${w * .7}px 0 ${c}`;
const capShadow = '0 3px 0 rgba(19,35,79,.9), 0 6px 18px rgba(10,16,30,.55)';
const pill = (bg: string, fg: string, size = 44): React.CSSProperties => ({display: 'inline-block', padding: '10px 28px', borderRadius: 60, background: bg, color: fg, font: `400 ${size}px ${DOH}`, boxShadow: '0 8px 20px rgba(19,35,79,.35)', textShadow: 'none'});

// Mark's footage is drawn at scale K, standing on the bottom edge
const K = 1.02, MW = 1080 * K, MH = 1920 * K, MX = (1080 - MW) / 2, MY = 150;   // owner: no cut edges at his arms → clip a little wider than the frame (its edges and their white outline stay off-screen)
const MOUTH_Y = MY + K * 880;   // his mouth sits ~880 px down the source frame
// teaching (owner, 13 Dec: "make me small in the corner", no circle): a small cut-out bottom-left, bottom of the clip off-screen,
// its inner (right) edge faded out so his arm never ends in a straight cut
const SB = 0.56, SX = -40, SY = 1920 - 1920 * SB + 40;
const beatPulse = (beats: number[], t: number) => { let last = -9; for (const b of beats) { if (b <= t) last = b; else break; } return Math.exp(-(t - last) * 7); };

// ── background (owner, 13 Dec: the sunburst was garish): soft pastel gradient per section, slow light blobs, a few faint doodles ──
const THEMES: {at: (p: TalkPlan) => number; top: string; bot: string; blob: string; doodle: string[]}[] = [
  {at: () => 0, top: '#FFF6D8', bot: '#FFE7A8', blob: '#FFFFFF', doodle: ['💬', '🇬🇧', '✨']},
  {at: (p) => p.sections[0].s, top: '#EEF6FD', bot: '#CFE3F6', blob: '#FFFFFF', doodle: ['☀️', '☔', '🌤️']},
  {at: (p) => p.sections[1].s, top: '#F0FAEE', bot: '#D3F0D2', blob: '#FFFFFF', doodle: ['💬', '☕', '🙂']},
  {at: (p) => p.sections[2].s, top: '#FDF0F6', bot: '#F6D7E7', blob: '#FFFFFF', doodle: ['👋', '😊', '💛']},
  {at: (p) => p.ev.recap.s, top: '#FFF6D8', bot: '#FFE7A8', blob: '#FFFFFF', doodle: ['📌', '✅', '✨']},
  {at: (p) => p.ev.live.s, top: '#EEF6FD', bot: '#CFE3F6', blob: '#FFFFFF', doodle: ['🚌', '🇬🇧', '🇰🇷']},
];
const Soft: React.FC<{th: typeof THEMES[0]; t: number; pulse: number}> = ({th, t, pulse}) => (
  <AbsoluteFill style={{background: `linear-gradient(180deg, ${th.top} 0%, ${th.bot} 100%)`, overflow: 'hidden'}}>
    {[[220, 420, 520], [880, 760, 460], [300, 1500, 600], [900, 1650, 420]].map(([x, y, r], i) => (
      <div key={i} style={{position: 'absolute', left: x - r + Math.sin(t * 0.35 + i * 2) * 60, top: y - r + Math.cos(t * 0.3 + i) * 50, width: r * 2, height: r * 2, borderRadius: '50%',
        background: `radial-gradient(circle, ${th.blob} 0%, rgba(255,255,255,0) 68%)`, opacity: 0.55, transform: `scale(${1 + pulse * 0.015})`}} />
    ))}
    {Array.from({length: 26}).map((_, i) => <div key={'d' + i} style={{position: 'absolute', left: random('px' + i) * 1080, top: (random('py' + i) * 1920 - t * (8 + random('ps' + i) * 10) + 1920 * 3) % 1920,
      width: 8 + random('pr' + i) * 8, height: 8 + random('pr' + i) * 8, borderRadius: '50%', background: '#fff', opacity: 0.55}} />)}
  </AbsoluteFill>
);
const Background: React.FC<{plan: TalkPlan; t: number; fps: number}> = ({plan, t, fps}) => {
  let i = 0; THEMES.forEach((th, k) => { if (t >= th.at(plan)) i = k; });
  const cur = THEMES[i], prev = THEMES[Math.max(0, i - 1)], k = interpolate(t, [cur.at(plan), cur.at(plan) + 0.6], [0, 1], {...clamp, easing: Easing.inOut(Easing.cubic)});
  const pulse = beatPulse(plan.beats, t);
  return (
    <AbsoluteFill>
      <Soft th={prev} t={t} pulse={pulse} />
      {i > 0 && <AbsoluteFill style={{opacity: k}}><Soft th={cur} t={t} pulse={pulse} /></AbsoluteFill>}
      {Array.from({length: 6}).map((_, n) => {
        const x = 70 + random('dx' + n) * 940, sp = 18 + random('ds' + n) * 18, y = 1500 - ((t * sp + random('dy' + n) * 1300) % 1300), em = cur.doodle[n % 3];
        return <div key={n} style={{position: 'absolute', left: x, top: y, font: `${60 + (n % 3) * 18}px ${PRE}`, opacity: 0.28 * Math.min(1, (1500 - y) / 200) * Math.min(1, (y - 200) / 200), transform: `rotate(${Math.sin(t * 0.6 + n) * 10}deg)`}}>{em}</div>;
      })}
    </AbsoluteFill>
  );
};

// ── Mark: cleaned matte on the plan's cuts. Full size with a white sticker edge for the hook and the CTA; a round bubble in the
// bottom-right corner while he teaches (from "One." to "comment below") ──
const bubbleK = (plan: TalkPlan, t: number) => {
  const a = plan.sections[0].s, b = plan.ev.cta.s;
  return Math.min(interpolate(t, [a - 0.3, a + 0.15], [0, 1], {...clamp, easing: Easing.inOut(Easing.cubic)}), interpolate(t, [b - 0.4, b + 0.05], [1, 0], {...clamp, easing: Easing.inOut(Easing.cubic)}));
};
const XF = 5;   // crossfade length (frames) at every cut, so jump cuts dissolve instead of snapping
const XClip: React.FC<{n: number; xf: number; children: React.ReactNode}> = ({n, xf, children}) => {
  const f = useCurrentFrame();
  const o = xf ? interpolate(f, [n - 1, n + xf], [1, 0], {...clamp, easing: Easing.inOut(Easing.sin)}) : 1;
  return <AbsoluteFill style={{opacity: o}}>{children}</AbsoluteFill>;
};
const Mark: React.FC<{plan: TalkPlan; t: number}> = ({plan, t}) => {
  const {fps} = useVideoConfig();
  const hook = plan.ev.hook, shake = t >= hook.s && t < hook.s + 0.35 ? (1 - (t - hook.s) / 0.35) : 0;
  const k = bubbleK(plan, t);
  const tx = interpolate(k, [0, 1], [MX, SX]), ty = interpolate(k, [0, 1], [MY, SY]), sc = interpolate(k, [0, 1], [K, SB]);
  const vid = (c: TalkPlan['cuts'][0]) => <OffthreadVideo src={src('mark-matte-clean.webm')} transparent muted startFrom={Math.round(c.src * fps)} style={{position: 'absolute', left: 0, top: 0, width: 1080, height: 1920}} />;
  const outline = k < 0.02 ? 'drop-shadow(6px 0 0 #fff) drop-shadow(-6px 0 0 #fff) drop-shadow(0 6px 0 #fff) drop-shadow(0 -6px 0 #fff) drop-shadow(0 14px 22px rgba(19,35,79,.35))'
    : 'drop-shadow(5px 0 0 #fff) drop-shadow(-5px 0 0 #fff) drop-shadow(0 -5px 0 #fff) drop-shadow(0 12px 20px rgba(19,35,79,.3))';
  // fade the clip's right edge (in clip pixels) as he shrinks, so the cut never shows as a straight line
  const fadeFrom = interpolate(k, [0, 1], [100, 74]);
  const mask = k > 0 ? `linear-gradient(90deg, #000 0%, #000 ${fadeFrom}%, transparent 96%)` : undefined;
  return (
    <AbsoluteFill style={{transform: `translate(${Math.sin(t * 90) * 14 * shake}px, ${Math.cos(t * 70) * 10 * shake}px)`}}>
      <div style={{position: 'absolute', left: 0, top: 0, width: 1080, height: 1920, transformOrigin: '0 0', transform: `translate(${tx}px, ${ty}px) scale(${sc})`, filter: outline}}>
        <div style={{position: 'absolute', inset: 0, WebkitMaskImage: mask, maskImage: mask}}>
          {plan.cuts.map((c, i) => ({c, i})).reverse().map(({c, i}) => {
            const nx = plan.cuts[i + 1], xf = nx && !nx.freeze ? XF : 0;   // a freeze continues the same picture: nothing to fade
            return <Sequence key={i} from={c.start} durationInFrames={c.frames + xf}><XClip n={c.frames} xf={xf}>{c.freeze ? <Freeze frame={0}>{vid(c)}</Freeze> : vid(c)}</XClip></Sequence>;
          })}
        </div>
      </div>
      {k > 0.6 && <div style={{position: 'absolute', left: 300, top: 1000, opacity: (k - 0.6) / 0.4, transform: 'rotate(-4deg)'}}><span style={{...pill(NAVY, '#fff', 30), padding: '6px 18px'}}>Mark T 🇬🇧</span></div>}
    </AbsoluteFill>
  );
};

// ── hook: "스몰토크" bursts out of his mouth ──
const BBW = 1000, BBH = 520;   // burst box (local coords, centre at BBW/2, BBH/2)
const Burst: React.FC<{r: number; n: number; fill: string; rot: number}> = ({r, n, fill, rot}) => {
  const cx = BBW / 2, cy = BBH / 2;
  const pts = Array.from({length: n * 2}).map((_, i) => { const a = (i / (n * 2)) * Math.PI * 2, rr = i % 2 ? r * 0.72 : r; return `${cx + Math.cos(a) * rr * 1.35},${cy + Math.sin(a) * rr * 0.62}`; }).join(' ');
  return <svg width={BBW} height={BBH} style={{position: 'absolute', left: 0, top: 0, overflow: 'visible'}}><polygon points={pts} fill={fill} stroke={NAVY} strokeWidth={8} strokeLinejoin="round" transform={`rotate(${rot} ${cx} ${cy})`} /></svg>;
};
const Hook: React.FC<{plan: TalkPlan; t: number; fps: number}> = ({plan, t, fps}) => {
  const ev = plan.ev.hook, p = pop(t, ev.s, fps, 6), o = out(t, ev.e, 0.25), sub = pop(t, ev.sub, fps, 8), go = pop(t, ev.go, fps, 6);
  const fly = interpolate(p, [0, 1], [0, 1]), cx = 540, cy = interpolate(fly, [0, 1], [MOUTH_Y, 470]);
  const k = t - ev.s;
  return (
    <AbsoluteFill style={{opacity: t < ev.s ? 0 : o}}>
      {k > 0 && k < 0.7 && [0, 1, 2].map((i) => { const q = Math.max(0, k - i * 0.08) / 0.5; return <div key={i} style={{position: 'absolute', left: 540 - 700 * q, top: 470 - 700 * q, width: 1400 * q, height: 1400 * q, borderRadius: '50%', border: `${14 * (1 - q)}px solid #fff`, opacity: Math.max(0, 1 - q)}} />; })}
      <div style={{position: 'absolute', left: cx - BBW / 2, top: cy - BBH / 2, width: BBW, height: BBH, transform: `scale(${Math.min(1.12, Math.max(0.02, p))})`, transformOrigin: '50% 50%'}}>
        <Burst r={330} n={14} fill={PINKD} rot={-6 + Math.sin(t * 5) * 1.5} />
        <Burst r={296} n={14} fill="#fff" rot={-6 + Math.sin(t * 5) * 1.5} />
        <div style={{position: 'absolute', left: 0, right: 0, top: BBH / 2 - 150, textAlign: 'center', font: `400 236px ${DOH}`, color: NAVY, letterSpacing: -6, transform: `rotate(-6deg)`, lineHeight: 1.25}}>스몰토크</div>
        <div style={{position: 'absolute', left: 0, right: 0, top: BBH / 2 - 210, textAlign: 'center', transform: 'rotate(-6deg)'}}><span style={pill(NAVY, '#fff', 40)}>🇬🇧 SMALL TALK</span></div>
      </div>
      {Array.from({length: 26}).map((_, i) => { if (k < 0 || k > 1.1) return null; const a = random('h' + i) * Math.PI * 2, v = 500 + random('hv' + i) * 800;
        return <div key={i} style={{position: 'absolute', left: 540 + Math.cos(a) * v * k, top: 470 + Math.sin(a) * v * k + 700 * k * k, width: 20, height: 34, borderRadius: 5, background: [PINKD, NAVY, '#fff', MINTD, BUS][i % 5], transform: `rotate(${k * 600 + i * 30}deg)`, opacity: 1 - k / 1.1}} />; })}
      <div style={{position: 'absolute', left: 90, right: 90, top: 640, textAlign: 'center', transform: `scale(${sub})`, opacity: t >= ev.go ? out(t, ev.go + 0.15, 0.15) : 1}}><span style={pill('#fff', NAVY, 54)}>영국 원어민의 <span style={{color: PINKD}}>딱 3문장</span> · 30초</span></div>
      {t >= ev.go && <div style={{position: 'absolute', left: 0, right: 0, top: 625, textAlign: 'center', transform: `scale(${2 - go}) rotate(-8deg)`, opacity: Math.min(1, go * 2)}}><span style={{...pill(RED, '#fff', 84), border: '6px solid #fff'}}>LET’S GO! 🚀</span></div>}
    </AbsoluteFill>
  );
};

// ── number slam + learning card ──
const Section: React.FC<{sec: Sec; t: number; fps: number}> = ({sec, t, fps}) => {
  const slam = interpolate(t, [sec.s, sec.s + 0.3], [0, 1], {...clamp, easing: Easing.out(Easing.cubic)}), p = pop(t, sec.s + 0.18, fps, 10), o = out(t, sec.e);
  const said = pop(t, sec.sayEnd, fps, 9), long = sec.en.length > 26;
  return (
    <AbsoluteFill style={{opacity: o}}>
      {slam < 1 && <div style={{position: 'absolute', left: 0, right: 0, top: 560, textAlign: 'center', font: `400 900px ${DOH}`, lineHeight: 1, color: '#fff', textShadow: stroke(NAVY, 14), transform: `scale(${3 - 2.2 * slam})`, opacity: 1 - slam * slam}}>{sec.n}</div>}
      <div style={{position: 'absolute', left: 90, right: 90, top: 318, minHeight: 360, background: CARD, borderRadius: 44, border: `6px solid ${NAVY}`, boxShadow: `12px 14px 0 ${NAVY}`, padding: '56px 34px 26px', textAlign: 'center',
        transform: `translateY(${(1 - p) * -500}px) rotate(${-1.5 + (1 - p) * 6}deg)`}}>
        <div style={{position: 'absolute', left: 30, top: -34, ...pill(NAVY, '#fff', 44), transform: 'rotate(-3deg)'}}><span style={{color: BUS}}>{sec.n}</span> · {sec.chip} {sec.emoji}</div>
        <div style={{position: 'absolute', right: 26, top: -30, ...pill(MINT, NAVY, 30)}}>📖 100일 영어</div>
        <div style={{font: `400 ${long ? 82 : 96}px ${HAND}`, color: NAVY, lineHeight: 1.12}}>
          {sec.words.map((w, i) => { const on = t >= w.t, q = pop(t, w.t, fps, 8);
            return <span key={i} style={{display: 'inline-block', marginRight: 16, opacity: t < sec.say - 0.05 ? 0.14 : on ? 1 : 0.22, transform: `translateY(${on ? (1 - q) * -16 : 0}px)`,
              backgroundImage: on ? `linear-gradient(transparent 58%, ${MINT} 58%)` : 'none'}}>{w.w}</span>; })}
        </div>
        <div style={{font: `400 38px ${DODUM}`, color: GREY, marginTop: 14, opacity: said}}>{sec.pron}</div>
        <div style={{font: `400 58px ${DOH}`, color: NAVY, marginTop: 6, opacity: said, transform: `scale(${0.8 + 0.2 * said})`}}>{sec.ko}</div>
      </div>
    </AbsoluteFill>
  );
};

// side stickers next to Mark's shoulders
const Sticker: React.FC<{x: number; y: number; em: string; t: number; s: number; e: number; fps: number; size?: number}> = ({x, y, em, t, s, e, fps, size = 150}) => {
  const p = pop(t, s, fps, 7), o = out(t, e);
  return <div style={{position: 'absolute', left: x - size / 2, top: y - size / 2, font: `${size}px ${PRE}`, lineHeight: 1, opacity: o, transform: `scale(${p}) rotate(${Math.sin(t * 4 + x) * 8}deg)`, filter: 'drop-shadow(0 8px 12px rgba(19,35,79,.35))'}}>{em}</div>;
};
const Swap: React.FC<{ev: any; t: number; fps: number}> = ({ev, t, fps}) => {
  const p = pop(t, ev.s, fps, 8), o = out(t, ev.e), bar = interpolate(t, [ev.strike, ev.strike + 0.25], [0, 1], clamp);
  return <div style={{position: 'absolute', left: 520, right: 40, top: 990, textAlign: 'center', opacity: o, transform: `scale(${p}) rotate(4deg)`}}>
    <span style={{...pill('#fff', GREY, 60), position: 'relative', border: `5px solid ${NAVY}`, fontFamily: HAND}}>How are you?
      <span style={{position: 'absolute', left: 18, top: '52%', height: 10, width: `calc(${bar * 100}% - 36px)`, background: RED, borderRadius: 5}} /></span>
  </div>;
};

// ── recap: the three lines on one card ("저장각") ──
const Recap: React.FC<{plan: TalkPlan; t: number; fps: number}> = ({plan, t, fps}) => {
  const ev = plan.ev.recap, p = pop(t, ev.s, fps, 10), o = out(t, ev.e), done = pop(t, ev.done, fps, 6);
  return (
    <AbsoluteFill style={{opacity: o}}>
      <div style={{position: 'absolute', left: 90, right: 90, top: 318, background: CARD, borderRadius: 44, border: `6px solid ${NAVY}`, boxShadow: `12px 14px 0 ${NAVY}`, padding: '52px 30px 24px', transform: `translateY(${(1 - p) * -520}px) rotate(1deg)`}}>
        <div style={{position: 'absolute', left: 30, top: -34, ...pill(NAVY, '#fff', 44), transform: 'rotate(-3deg)'}}>📌 저장각! <span style={{color: BUS}}>스몰토크 3문장</span></div>
        {plan.sections.map((s, i) => { const on = t >= ev.at[i], q = pop(t, ev.at[i], fps, 7);
          return <div key={i} style={{display: 'flex', alignItems: 'center', gap: 18, marginTop: i ? 14 : 0, opacity: on ? 1 : 0.16, transform: `scale(${on ? 0.92 + 0.08 * q : 0.92})`, transformOrigin: 'left center'}}>
            <div style={{width: 74, height: 74, borderRadius: 37, background: on ? [SKY, MINT, PINK][i] : '#e6e6e6', border: `4px solid ${NAVY}`, font: `400 48px ${DOH}`, color: NAVY, display: 'flex', alignItems: 'center', justifyContent: 'center', flexShrink: 0}}>{s.n}</div>
            <div style={{textAlign: 'left'}}><div style={{font: `400 34px ${DOH}`, color: GREY, lineHeight: 1.1}}>{s.chip} {s.emoji}</div>
              <div style={{font: `400 ${s.en.length > 26 ? 50 : 58}px ${HAND}`, color: NAVY, lineHeight: 1.05}}>{s.en}</div></div>
          </div>; })}
      </div>
      {t >= ev.done && <div style={{position: 'absolute', left: 420, right: 0, top: 930, textAlign: 'center', transform: `scale(${2.2 - 1.2 * done}) rotate(-7deg)`, opacity: Math.min(1, done * 2)}}>
        <span style={{...pill(MINTD, '#fff', 96), border: '7px solid #fff'}}>스몰토크 끝! ✅</span></div>}
      {Array.from({length: 40}).map((_, i) => { const k = t - ev.done; if (k < 0 || k > 1.5) return null; const a = random('c' + i) * Math.PI * 2, v = 500 + random('cv' + i) * 800;
        return <div key={i} style={{position: 'absolute', left: 540 + Math.cos(a) * v * k, top: 1000 + Math.sin(a) * v * k + 900 * k * k, width: 18, height: 30, borderRadius: 4, background: [PINKD, NAVY, '#fff', MINTD, SKY][i % 5], transform: `rotate(${k * 700 + i * 40}deg)`, opacity: 1 - k / 1.5}} />; })}
    </AbsoluteFill>
  );
};

// ── 30-second ring (top-left), mapped over the lesson ──
const Clock: React.FC<{ev: any; t: number; fps: number}> = ({ev, t, fps}) => {
  const p = pop(t, ev.s, fps, 9), left = Math.max(0, 30 * (1 - (t - ev.s) / (ev.e - ev.s))), done = t >= ev.e, o = out(t, ev.e + 1.2, 0.3);
  const R = 52, C2 = 2 * Math.PI * R;
  return (
    <div style={{position: 'absolute', left: 840, top: 1120, width: 150, height: 150, opacity: o, transform: `scale(${p})`}}>
      <svg viewBox="0 0 150 150" width={150} height={150} style={{position: 'absolute', inset: 0, filter: 'drop-shadow(0 6px 10px rgba(19,35,79,.4))'}}>
        <circle cx={75} cy={75} r={70} fill={NAVY} stroke="#fff" strokeWidth={6} />
        <circle cx={75} cy={75} r={R} fill="none" stroke="rgba(255,255,255,.18)" strokeWidth={11} />
        <circle cx={75} cy={75} r={R} fill="none" stroke={left <= 5 ? '#ff8a8a' : BUS} strokeWidth={11} strokeLinecap="round" strokeDasharray={C2} strokeDashoffset={C2 * (1 - left / 30)} transform="rotate(-90 75 75)" />
      </svg>
      <div style={{position: 'absolute', inset: 0, display: 'flex', alignItems: 'center', justifyContent: 'center', font: `400 ${done ? 40 : 64}px ${DOH}`, color: '#fff'}}>{done ? '끝!' : Math.ceil(left)}</div>
    </div>
  );
};

// ── the yellow 성인 영유 bus: 11 students on board, one empty seat ──
const BW = 940, BS = BW / 1661, BH = 807 * BS;
const Bus: React.FC<{plan: TalkPlan; t: number; fps: number}> = ({plan, t, fps}) => {
  const ev = plan.ev.bus, inn = interpolate(t, [ev.s, ev.s + 0.9], [0, 1], {...clamp, easing: Easing.out(Easing.back(1.2))}), off = interpolate(t, [ev.leave, ev.leave + 0.9], [0, 1], {...clamp, easing: Easing.in(Easing.cubic)});
  if (t < ev.s) return null;
  const x = -1000 + inn * 1070 + off * 1300, bob = Math.sin(t * 16) * (inn < 1 || off > 0 ? 5 : 2), beep = t - ev.beep, seat = pop(t, ev.seat, fps, 6), gone = pop(t, ev.gone, fps, 6);
  const sx = x + 1035 * BS, sy = 330 + 312 * BS, flash = 0.5 + 0.5 * Math.sin(t * 14);
  return (
    <AbsoluteFill>
      <div style={{position: 'absolute', left: 0, right: 0, top: 330 + BH - 30, height: 16, background: NAVY, opacity: 0.25 * inn * (1 - off), borderRadius: 8}} />
      {[0, 1, 2].map((i) => inn < 1 || off > 0 ? <div key={i} style={{position: 'absolute', left: x - 60 - i * 70, top: 330 + BH - 110 - i * 16, width: 60 + i * 24, height: 60 + i * 24, borderRadius: '50%', background: '#fff', opacity: 0.5 - i * 0.14}} /> : null)}
      <Img src={src('bus11.png')} style={{position: 'absolute', left: x, top: 330 + bob, width: BW}} />
      {inn > 0.9 && off === 0 && <>
        <div style={{position: 'absolute', left: sx - 62, top: sy - 62 + bob, width: 124, height: 124, borderRadius: 24, border: `9px solid ${RED}`, opacity: 0.4 + 0.6 * flash, boxShadow: `0 0 ${20 + flash * 30}px ${RED}`}} />
        <div style={{position: 'absolute', left: 90, top: 330 + BH - 128, transform: `scale(${t >= ev.seat ? 1 + 0.12 * seat : 1}) rotate(-3deg)`}}><span style={{...pill(RED, '#fff', 58), border: '5px solid #fff'}}>☝️ 딱 1자리 남음!</span></div>
        <div style={{position: 'absolute', left: 90, top: 300, transform: 'rotate(-4deg)'}}><span style={pill(NAVY, '#fff', 40)}>성인 영유 1기 · <span style={{color: BUS}}>11명 탑승 완료</span></span></div>
      </>}
      {beep > 0 && beep < 1.1 && <div style={{position: 'absolute', left: x + BW - 150, top: 230, font: `400 96px ${DOH}`, color: RED, textShadow: stroke('#fff', 6), transform: `scale(${pop(t, ev.beep, fps, 5)}) rotate(${10 + Math.sin(t * 40) * 6}deg)`, opacity: out(t, ev.beep + 1.1)}}>빵빵!</div>}
      {t >= ev.gone && off === 0 && <div style={{position: 'absolute', right: 70, top: 560, transform: `scale(${2 - gone}) rotate(8deg)`, opacity: Math.min(1, gone * 2) * out(t, plan.ev.cta.s + 0.1)}}>
        <span style={{...pill('#fff', RED, 80), border: `7px solid ${RED}`}}>🚨 마감 임박</span></div>}
    </AbsoluteFill>
  );
};
const Live: React.FC<{ev: any; t: number; fps: number}> = ({ev, t, fps}) => {
  const p = pop(t, ev.s, fps, 8), o = out(t, ev.e), dot = 0.5 + 0.5 * Math.sin(t * 9);
  return <div style={{position: 'absolute', left: 90, right: 90, top: 380, textAlign: 'center', opacity: o, transform: `scale(${p})`}}>
    <div><span style={{...pill(RED, '#fff', 70), border: '6px solid #fff'}}><span style={{opacity: 0.4 + 0.6 * dot}}>●</span> LIVE</span></div>
    <div style={{marginTop: 22}}><span style={pill('#fff', NAVY, 64)}>마크쌤과 <span style={{color: PINKD}}>실시간</span> 연습!</span></div>
  </div>;
};
// ── CTA on the chest while he says it ──
const Cta: React.FC<{plan: TalkPlan; t: number; fps: number}> = ({plan, t, fps}) => {
  const ev = plan.ev.cta, a = pop(t, ev.s, fps, 6), b = pop(t, ev.bio, fps, 6), o = out(t, plan.speechEnd + 0.25), w = Math.sin(t * 10) * 3;
  return <div style={{position: 'absolute', left: 60, right: 60, top: 1235, textAlign: 'center', opacity: o}}>
    <div style={{transform: `scale(${a}) rotate(${-3 + w * 0.4}deg)`}}><span style={{...pill(BUS, NAVY, 80), border: `7px solid ${NAVY}`, boxShadow: `8px 10px 0 ${NAVY}`}}>💬 댓글에 <span style={{color: RED}}>“저요”</span> ✋</span></div>
    <div style={{marginTop: 18, transform: `scale(${b}) rotate(2deg)`}}><span style={{...pill('#fff', NAVY, 52), border: `5px solid ${NAVY}`}}>🔗 프로필 링크 클릭 ☝️</span></div>
  </div>;
};

const Caption: React.FC<{c: Cap; t: number; fps: number; top: number}> = ({c, t, fps, top}) => {
  const p = pop(t, c.s, fps, 11), o = out(t, c.e), i = c.hi ? c.ko.indexOf(c.hi) : -1;
  return (
    <div style={{position: 'absolute', left: 90, right: 90, top, textAlign: 'center', opacity: Math.min(1, p * 1.5) * o, transform: `scale(${0.85 + 0.15 * p})`}}>
      <div style={{font: `400 62px ${DOH}`, color: '#fff', textShadow: `${stroke(NAVY, 5)}, 0 10px 18px rgba(19,35,79,.4)`, lineHeight: 1.2, wordBreak: 'keep-all', textWrap: 'balance'} as React.CSSProperties}>
        {i < 0 ? c.ko : <>{c.ko.slice(0, i)}<span style={{color: MINT, fontSize: '1.18em'}}>{c.hi}</span>{c.ko.slice(i + c.hi.length)}</>}
      </div>
      <div style={{marginTop: 12, lineHeight: 1.5, textWrap: 'balance'} as React.CSSProperties}>
        <span style={{font: `700 40px ${PRE}`, color: '#fff', background: 'rgba(19,35,79,.88)', borderRadius: 16, padding: '4px 18px', boxDecorationBreak: 'clone', WebkitBoxDecorationBreak: 'clone', boxShadow: '0 6px 14px rgba(19,35,79,.25)'} as React.CSSProperties}>
          {c.words.map((w, k) => <span key={k} style={{color: t >= w.t ? BUS : '#fff'}}>{w.w}{k < c.words.length - 1 ? ' ' : ''}</span>)}
        </span>
      </div>
    </div>
  );
};

// ── end card: last seat, comment "저요", link in bio; the bus drives off ──
const End: React.FC<{plan: TalkPlan; t: number; fps: number}> = ({plan, t, fps}) => {
  const s = plan.speechEnd - 0.05, a = pop(t, s, fps, 9), b = pop(t, s + 0.35, fps, 6), c = pop(t, s + 0.9, fps, 7), d = pop(t, s + 1.4, fps, 8), tap = s + 1.9;
  const fin = interpolate(t, [s + 1.3, tap], [0, 1], clamp), pulse = beatPulse(plan.beats, t);
  return (
    <AbsoluteFill style={{opacity: interpolate(t, [s - 0.15, s + 0.1], [0, 1], clamp)}}>
      <AbsoluteFill style={{background: `radial-gradient(circle at 50% 42%, #2A447E 0%, ${NAVY} 62%, #0C1838 100%)`}} />
      <div style={{position: 'absolute', left: 0, right: 0, top: 300, textAlign: 'center', opacity: a}}><Img src={src('wordmark-cream.png')} style={{width: 360}} /></div>
      <div style={{position: 'absolute', left: 60, right: 60, top: 820, textAlign: 'center'}}>
        <div style={{font: `400 150px ${DOH}`, color: BUS, lineHeight: 1.05, textShadow: `8px 9px 0 rgba(0,0,0,.35)`, transform: `scale(${b * (1 + pulse * 0.04)}) rotate(-3deg)`}}>마지막 1자리!</div>
        <div style={{font: `400 54px ${DOH}`, color: '#fff', marginTop: 10, opacity: b}}>성인 영유 1기 · 어른을 위한 영어 유치원 🇬🇧🇰🇷</div>
        <div style={{marginTop: 40, transform: `scale(${c * interpolate(t, [tap - 0.1, tap, tap + 0.12], [1, 0.9, 1], clamp)})`}}><span style={{...pill(BUS, NAVY, 96), border: '8px solid #fff', boxShadow: '8px 10px 0 rgba(0,0,0,.35)'}}>💬 댓글에 <span style={{color: RED}}>“저요”</span> ✋</span></div>
        <div style={{position: 'absolute', left: 760, top: 420 + (1 - fin) * 220, font: `110px ${PRE}`, opacity: fin}}>👆</div>
        <div style={{marginTop: 34, transform: `scale(${d})`}}><span style={pill('#fff', NAVY, 60)}>🔗 프로필 링크 · 📌 저장 · ＋ 팔로우</span></div>
      </div>
    </AbsoluteFill>
  );
};

export const SmallTalk: React.FC<{plan: TalkPlan}> = ({plan}) => {
  useFonts();
  const f = useCurrentFrame(), {fps} = useVideoConfig(), t = f / fps, ev = plan.ev;
  const sec = plan.sections.find((s) => t >= s.s - 0.02 && t < s.e);
  const cap = plan.captions.find((c) => t >= c.s && t < c.e);
  const ended = t >= plan.speechEnd - 0.05;
  return (
    <AbsoluteFill style={{background: NAVY}}>
      <Background plan={plan} t={t} fps={fps} />
      {!ended && <Mark plan={plan} t={t} />}
      {t < ev.hook.e && <Hook plan={plan} t={t} fps={fps} />}
      {sec && <Section sec={sec} t={t} fps={fps} />}
      {t >= ev.rain.s && t < ev.rain.e && <><Sticker x={690} y={1030} em="☔" t={t} s={ev.rain.s} e={ev.rain.e} fps={fps} /><Sticker x={930} y={960} em="☀️" t={t} s={ev.rain.s + 0.45} e={ev.rain.e} fps={fps} /></>}
      {t >= ev.swap.s && t < ev.swap.e && <Swap ev={ev.swap} t={t} fps={fps} />}
      {t >= ev.smile.s && t < ev.smile.e && <><Sticker x={700} y={1010} em="😊" t={t} s={ev.smile.s} e={ev.smile.e} fps={fps} /><Sticker x={930} y={960} em="💛" t={t} s={ev.smile.s + 1.2} e={ev.smile.e} fps={fps} /></>}
      {t >= ev.recap.s && t < ev.recap.e && <Recap plan={plan} t={t} fps={fps} />}
      {t >= ev.live.s && t < ev.live.e && <Live ev={ev.live} t={t} fps={fps} />}
      <Bus plan={plan} t={t} fps={fps} />
      {t >= ev.clock.s && t < ev.clock.e + 1.2 && <Clock ev={ev.clock} t={t} fps={fps} />}
      {t >= ev.cta.s && !ended && <Cta plan={plan} t={t} fps={fps} />}
      {cap && !ended && t < ev.cta.s && <Caption key={cap.s} c={cap} t={t} fps={fps} top={t >= plan.sections[0].s - 0.1 ? 800 : 1272} />}
      {ended && <End plan={plan} t={t} fps={fps} />}
      {ended && <Bus plan={plan} t={t} fps={fps} />}
    </AbsoluteFill>
  );
};
