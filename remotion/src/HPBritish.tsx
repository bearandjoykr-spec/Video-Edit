// "Real British English in the new Harry Potter" (owner, 29 Nov 2026). Different from the usual reels: max hook.
// Mark (AI matte, white sticker edge + sky glow) is composited over full 9:16 trailer scenes. Cold open "Oi!", hook text over
// the Great Hall chant, then 4 rounds: trailer line → quiz freeze ("무슨 뜻일까요?" 3-2-1) → Mark's example with the answer card
// and a 🇬🇧 n/4 score. Ending: Mark's pen fires a lightning zap at the lens → white flash → "FOLLOW NOW (or else…)".
// Plan: projects/2026-11-hp-british/build_plan.py → src/hpbritish.json. Audio: projects/2026-11-hp-british/mix.py.
import React, {useEffect, useState} from 'react';
import {
  AbsoluteFill, Img, OffthreadVideo, Sequence, continueRender, delayRender, interpolate, spring, random,
  staticFile, useCurrentFrame, useVideoConfig, Easing,
} from 'remotion';

type Seg = {
  kind: 'film' | 'mark' | 'quiz' | 'end'; start: number; frames: number; src?: string; a?: number; b?: number;
  cxk?: number[][]; ko?: string; en?: string; hook?: number; cold?: boolean; phrase?: number; n?: number;
  card?: {n: number; en: string; ko: string; sub: string}; score?: number; stamp?: boolean; bg?: string;
  lines?: number[][]; zap?: boolean; laugh?: number[]; live?: [string, number, number];
};
export type HPPlan = {fps: number; frames: number; dn: number; segs: Seg[]; tip: number[][]};

const GOLD = '#F3D27A', BUTTER = '#F6F0BA', SKY = '#AECCE6', NIGHT = '#1E2D4D', CREAM = '#F5F0E6';
const FONTS: [string, string, string][] = [
  ['HarryP', '400', 'HarryP.ttf'], ['Gowun Batang', '700', 'GowunBatang-Bold.ttf'],
  ['IM Fell English', '400', 'Ktk1ALSLW8zDe0rthJysWrnLsAz3Fw.ttf'], ['Pretendard', '900', 'Pretendard-Black.woff2'],
  ['Pretendard', '800', 'Pretendard-ExtraBold.woff2'],
];
const useFonts = () => {
  const [h] = useState(() => delayRender('fonts'));
  useEffect(() => {
    Promise.all(FONTS.map(([f, w, file]) => new FontFace(f, `url(${staticFile('fonts/' + file)})`, {weight: w}).load().then((x) => document.fonts.add(x))))
      .then(() => continueRender(h)).catch((e) => { console.error(e); continueRender(h); });
  }, [h]);
};
const clamp = {extrapolateLeft: 'clamp' as const, extrapolateRight: 'clamp' as const};
const KO = 'Gowun Batang', EN = 'IM Fell English';
const shadow = '0 4px 18px rgba(0,0,0,.85), 0 0 4px rgba(0,0,0,.9)';
const glow = (c = GOLD) => `0 0 16px ${c}, 0 0 40px rgba(255,200,90,.5), 0 6px 20px rgba(0,0,0,.85)`;

// Mark's 1080x1920 frame is drawn at scale K, centred, standing on the bottom edge
const K = 0.8, MX = (1080 - 1080 * K) / 2, MY = 1920 - 1920 * K + 150;
const lerpKeys = (keys: number[][], t: number, i: number) => {
  if (t <= keys[0][0]) return keys[0][i];
  for (let k = 0; k < keys.length - 1; k++) {
    const [a] = keys[k], [b] = keys[k + 1];
    if (t <= b) return keys[k][i] + (keys[k + 1][i] - keys[k][i]) * (t - a) / Math.max(b - a, 1e-6);
  }
  return keys[keys.length - 1][i];
};

// ── sparkles: deterministic little four-point stars ──
const Star: React.FC<{x: number; y: number; s: number; c: string; o: number; r?: number}> = ({x, y, s, c, o, r = 0}) => (
  <svg style={{position: 'absolute', left: x - s, top: y - s, width: s * 2, height: s * 2, opacity: o, transform: `rotate(${r}deg)`, overflow: 'visible'}} viewBox="-10 -10 20 20">
    <path d="M0,-10 L2.2,-2.2 L10,0 L2.2,2.2 L0,10 L-2.2,2.2 L-10,0 L-2.2,-2.2 Z" fill={c} style={{filter: `drop-shadow(0 0 4px ${c})`}} />
  </svg>
);
const Dust: React.FC<{f: number; n?: number; seed: string}> = ({f, n = 18, seed}) => (
  <>{Array.from({length: n}).map((_, i) => {
    const x = random(seed + 'x' + i) * 1080, y0 = random(seed + 'y' + i) * 1920, sp = 0.6 + random(seed + 's' + i) * 1.6;
    const y = (y0 - f * sp * 2 + 1920 * 4) % 1920, tw = 0.35 + 0.65 * Math.abs(Math.sin(f / 9 + i));
    return <Star key={i} x={x} y={y} s={5 + random(seed + 'z' + i) * 9} c={i % 3 ? BUTTER : SKY} o={tw * 0.8} r={f * 2 + i * 30} />;
  })}</>
);
const Burst: React.FC<{f: number; x: number; y: number; seed: string; n?: number; r?: number}> = ({f, x, y, seed, n = 26, r = 520}) => {
  if (f < 0 || f > 26) return null;
  const p = f / 26;
  return <>{Array.from({length: n}).map((_, i) => {
    const a = random(seed + i) * Math.PI * 2, d = r * (0.3 + random(seed + 'd' + i) * 0.7) * Easing.out(Easing.cubic)(p);
    return <Star key={i} x={x + Math.cos(a) * d} y={y + Math.sin(a) * d + p * p * 120} s={8 + random(seed + 's' + i) * 16} c={[GOLD, SKY, '#fff'][i % 3]} o={1 - p} r={i * 40 + f * 12} />;
  })}</>;
};

// ── trailer scene, cropped to 9:16 out of the 2.39:1 picture, panning with the speaker ──
const Film: React.FC<{s: Seg}> = ({s}) => {
  const f = useCurrentFrame(), {fps} = useVideoConfig(), t = f / fps;
  const sc = 1920 / 872, W = 1920 * sc, H = 1080 * sc;
  const cx = lerpKeys(s.cxk!, t, 1);
  const left = Math.min(0, Math.max(1080 - W, 540 - cx * W));
  const z = interpolate(f, [0, s.frames], [1.0, 1.07]);
  return (
    <AbsoluteFill style={{overflow: 'hidden', background: '#000'}}>
      <div style={{position: 'absolute', inset: 0, transform: `scale(${z})`}}>
        <OffthreadVideo src={staticFile('hpbritish/' + s.src + '.mp4')} muted startFrom={Math.round(s.a! * fps)}
          style={{position: 'absolute', width: W, height: H, left, top: -104 * sc, filter: 'contrast(1.06) saturate(1.08)'}} />
      </div>
      <AbsoluteFill style={{background: 'linear-gradient(180deg, rgba(0,0,0,.5), transparent 20%, transparent 60%, rgba(0,0,0,.8) 80%, #000 86%)'}} />
      <div style={{position: 'absolute', left: 36, top: 216, font: `700 24px ${EN}`, color: 'rgba(255,255,255,.75)', textShadow: shadow}}>© HBO · official trailer</div>
    </AbsoluteFill>
  );
};

// ── Mark over a still of the scene, with a white sticker edge and a sky-blue glow ──
const Mark: React.FC<{s: Seg; plan: HPPlan}> = ({s, plan}) => {
  const f = useCurrentFrame(), {fps} = useVideoConfig();
  const z = interpolate(f, [0, s.frames], [1.04, 1.12]);
  let pz = 1, sx = 0, sy = 0;
  if (s.cold) { pz = interpolate(f, [0, 6], [1.35, 1.12], {...clamp, easing: Easing.out(Easing.cubic)}); sx = Math.sin(f * 2.1) * Math.max(0, 14 - f) ; sy = Math.cos(f * 1.7) * Math.max(0, 14 - f); }
  if (s.zap) {   // camera shake while the spell charges and fires
    const st = s.a! + f / fps, k = interpolate(st, [82.3, 83.2, 83.55], [0, 1, 1.6], clamp);
    sx = Math.sin(f * 2.3) * 10 * k; sy = Math.cos(f * 1.9) * 10 * k; pz = 1 + 0.06 * k;
  }
  return (
    <AbsoluteFill style={{overflow: 'hidden', background: '#000'}}>
      {s.live ? <LiveBg live={s.live} z={z} /> :
        <Img src={staticFile(s.bg!)} style={{position: 'absolute', inset: 0, width: 1080, height: 1920, transform: `scale(${z})`, transformOrigin: '50% 30%', filter: 'blur(3px) brightness(.62) saturate(1.1)', WebkitMaskImage: 'linear-gradient(180deg, #000 70%, transparent 84%)'}} />}
      <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 60%, rgba(255,210,120,.18), transparent 60%)'}} />
      <Dust f={f + s.start} seed={'d' + s.start} n={14} />
      <div style={{position: 'absolute', inset: 0, transform: `translate(${sx}px, ${sy}px) scale(${pz})`, transformOrigin: '50% 45%'}}>
        <OffthreadVideo src={staticFile('hpbritish/mark-matte.webm')} transparent muted startFrom={Math.round(s.a! * fps)}
          style={{position: 'absolute', left: MX, top: MY, width: 1080 * K, height: 1920 * K,
            filter: 'drop-shadow(5px 0 0 #fff) drop-shadow(-5px 0 0 #fff) drop-shadow(0 5px 0 #fff) drop-shadow(0 -5px 0 #fff) drop-shadow(0 0 26px rgba(174,204,230,.95))'}} />
        {s.zap && <Zap s={s} plan={plan} />}
      </div>
      <AbsoluteFill style={{background: 'linear-gradient(180deg, rgba(0,0,0,.45), transparent 18%, transparent 66%, rgba(0,0,0,.55))'}} />
    </AbsoluteFill>
  );
};

const LiveBg: React.FC<{live: [string, number, number]; z: number}> = ({live, z}) => {
  const {fps} = useVideoConfig(); const sc = 1920 / 872, W = 1920 * sc, H = 1080 * sc;
  const left = Math.min(0, Math.max(1080 - W, 540 - live[2] * W));
  return (
    <div style={{position: 'absolute', inset: 0, transform: `scale(${z})`, transformOrigin: '50% 30%', WebkitMaskImage: 'linear-gradient(180deg, #000 70%, transparent 84%)'}}>
      <OffthreadVideo src={staticFile('hpbritish/' + live[0] + '.mp4')} muted startFrom={Math.round(live[1] * fps)}
        style={{position: 'absolute', width: W, height: H, left, top: -104 * sc, filter: 'blur(2px) brightness(.6) saturate(1.1)'}} />
    </div>
  );
};

// ── lightning: midpoint-displaced polyline, re-rolled every 2 frames so it crackles ──
const bolt = (x0: number, y0: number, x1: number, y1: number, seed: string, jag = 0.22, depth = 6) => {
  let pts = [[x0, y0], [x1, y1]];
  for (let d = 0; d < depth; d++) {
    const nx: number[][] = [];
    for (let i = 0; i < pts.length - 1; i++) {
      const [ax, ay] = pts[i], [bx, by] = pts[i + 1], L = Math.hypot(bx - ax, by - ay);
      const off = (random(`${seed}-${d}-${i}`) - 0.5) * L * jag, nxp = -(by - ay) / (L || 1), nyp = (bx - ax) / (L || 1);
      nx.push([ax, ay], [(ax + bx) / 2 + nxp * off, (ay + by) / 2 + nyp * off]);
    }
    nx.push(pts[pts.length - 1]); pts = nx;
  }
  return 'M' + pts.map((p) => p[0].toFixed(1) + ',' + p[1].toFixed(1)).join(' L');
};
const Zap: React.FC<{s: Seg; plan: HPPlan}> = ({s, plan}) => {
  const f = useCurrentFrame(), {fps} = useVideoConfig(), st = s.a! + f / fps;
  if (st < 82.35) return null;
  const tx = MX + K * lerpKeys(plan.tip, st, 1), ty = MY + K * lerpKeys(plan.tip, st, 2);
  const roll = Math.floor(f / 2);
  const charge = interpolate(st, [82.35, 83.05], [0, 1], clamp), fire = interpolate(st, [83.1, 83.3], [0, 1], clamp);
  const arcs = charge > 0 ? Array.from({length: 4 + Math.round(charge * 4)}).map((_, i) => {
    const a = random(`a${roll}-${i}`) * Math.PI * 2, r = 40 + 90 * charge * random(`r${roll}-${i}`);
    return bolt(tx, ty, tx + Math.cos(a) * r, ty + Math.sin(a) * r, `c${roll}-${i}`, 0.5, 4);
  }) : [];
  // fired bolts: from the tip out past the edges of the frame, toward the viewer
  const targets = [[-120, -80], [1200, -60], [-150, 1100], [1230, 1300], [540, -200], [300, 2100], [900, 2050]];
  const shots = fire > 0 ? targets.map(([x, y], i) => {
    const ex = tx + (x - tx) * fire, ey = ty + (y - ty) * fire;
    return bolt(tx, ty, ex, ey, `s${roll}-${i}`, 0.28, 6);
  }) : [];
  const core = 30 + charge * 60 + fire * 140;
  return (
    <AbsoluteFill style={{pointerEvents: 'none'}}>
      <div style={{position: 'absolute', left: tx - core * 2, top: ty - core * 2, width: core * 4, height: core * 4, borderRadius: '50%',
        background: `radial-gradient(circle, rgba(255,255,255,${0.95}) 0%, rgba(246,240,186,.85) 18%, rgba(174,204,230,.45) 42%, transparent 70%)`, opacity: Math.max(charge, fire)}} />
      <svg width={1080} height={1920} style={{position: 'absolute', inset: 0, overflow: 'visible'}}>
        <defs><filter id="zg" x="-50%" y="-50%" width="200%" height="200%"><feGaussianBlur stdDeviation="9" /></filter></defs>
        {[...arcs, ...shots].map((d, i) => (
          <g key={i}>
            <path d={d} stroke={SKY} strokeWidth={i >= arcs.length ? 30 : 14} fill="none" filter="url(#zg)" opacity={0.9} />
            <path d={d} stroke={BUTTER} strokeWidth={i >= arcs.length ? 9 : 4} fill="none" strokeLinejoin="round" />
            <path d={d} stroke="#fff" strokeWidth={i >= arcs.length ? 3.5 : 1.6} fill="none" strokeLinejoin="round" />
          </g>
        ))}
      </svg>
      {Array.from({length: 16}).map((_, i) => {   // sparks thrown off the tip
        const a = random(`sp${i}`) * Math.PI * 2, life = ((f + i * 3) % 14) / 14, d = 30 + life * (120 + 260 * fire);
        return <Star key={i} x={tx + Math.cos(a) * d} y={ty + Math.sin(a) * d} s={6 + 8 * (1 - life)} c={i % 2 ? GOLD : '#fff'} o={(1 - life) * Math.max(charge, fire)} r={f * 20} />;
      })}
    </AbsoluteFill>
  );
};

// ── the spell lands: cracks across the "glass" of the screen + white flash ──
const Impact: React.FC<{f: number}> = ({f}) => {
  const cr = interpolate(f, [0, 4], [0, 1], clamp), fl = interpolate(f, [2, 5, 11], [0, 1, 0], clamp);
  const cx = 470, cy = 700;
  return (
    <AbsoluteFill style={{pointerEvents: 'none'}}>
      <svg width={1080} height={1920} style={{position: 'absolute', inset: 0}}>
        {Array.from({length: 11}).map((_, i) => {
          const a = (i / 11) * Math.PI * 2 + random('ca' + i) * 0.4; let x = cx, y = cy, d = `M${x},${y}`;
          for (let k = 0; k < 7; k++) { const L = (70 + random(`cl${i}${k}`) * 120) * cr; x += Math.cos(a + (random(`cj${i}${k}`) - 0.5) * 0.7) * L; y += Math.sin(a + (random(`ck${i}${k}`) - 0.5) * 0.7) * L; d += ` L${x.toFixed(1)},${y.toFixed(1)}`; }
          return <path key={i} d={d} stroke="rgba(255,255,255,.9)" strokeWidth={3} fill="none" style={{filter: 'drop-shadow(0 0 6px #AECCE6)'}} />;
        })}
      </svg>
      <AbsoluteFill style={{background: '#fffdf2', opacity: fl}} />
    </AbsoluteFill>
  );
};

// ── captions: Korean on top (Gowun Batang), English under it (IM Fell) ──
const Caption: React.FC<{ko: string; en: string; y?: number; big?: boolean}> = ({ko, en, y = 1330, big}) => {
  const f = useCurrentFrame(), sp = spring({frame: f, fps: 30, config: {damping: 14, stiffness: 180}});
  return (
    <div style={{position: 'absolute', left: 60, right: 60, top: y, textAlign: 'center', transform: `scale(${0.9 + 0.1 * sp})`, opacity: sp}}>
      {ko && <div style={{font: `700 ${big ? 92 : 54}px ${KO}`, color: CREAM, textShadow: shadow, lineHeight: 1.25, wordBreak: 'keep-all', textWrap: 'balance'} as React.CSSProperties}>{ko}</div>}
      {en && <div style={{font: `400 ${big ? 54 : 40}px ${EN}`, color: GOLD, textShadow: shadow, marginTop: 10, lineHeight: 1.2, textWrap: 'balance'} as React.CSSProperties}>{en}</div>}
    </div>
  );
};
const Lines: React.FC<{s: Seg}> = ({s}) => {   // ' / ' separated lines, spread over the segment (or timed by s.lines)
  const {fps} = useVideoConfig(); const ko = (s.ko || '').split(' / '), en = (s.en || '').split(' / ');
  const spans = s.lines ? s.lines.map(([a, b]) => [Math.round((a - s.a!) * fps), Math.round((b - s.a!) * fps)])
    : ko.map((_, i) => [Math.round(i * s.frames / ko.length), Math.round((i + 1) * s.frames / ko.length)]);
  return <>{ko.map((k, i) => (
    <Sequence key={i} from={spans[i][0]} durationInFrames={Math.max(1, spans[i][1] - spans[i][0])} layout="none">
      <Caption ko={k} en={en[i] || ''} big={s.cold} y={s.kind === 'mark' ? (s.hook === 1 ? 760 : s.hook === 2 ? 560 : s.card ? 690 : 560) : 1300} />
    </Sequence>
  ))}</>;
};

// ── answer card: pops in at the top while Mark gives his example ──
const Card: React.FC<{c: NonNullable<Seg['card']>}> = ({c}) => {
  const f = useCurrentFrame(), sp = spring({frame: f - 3, fps: 30, config: {damping: 11, stiffness: 160}});
  const long = c.en.length > 16;
  return (
    <div style={{position: 'absolute', left: 70, right: 70, top: 300, transform: `translateY(${(1 - sp) * -60}px) scale(${0.6 + 0.4 * sp}) rotate(${(1 - sp) * -6}deg)`, opacity: Math.min(1, sp * 1.4)}}>
      <div style={{background: 'linear-gradient(160deg, rgba(30,45,77,.94), rgba(18,26,48,.94))', border: `3px solid ${GOLD}`, borderRadius: 34, padding: '34px 30px 30px', textAlign: 'center',
        boxShadow: `0 0 30px rgba(243,210,122,.45), 0 20px 50px rgba(0,0,0,.6)`}}>
        <div style={{position: 'absolute', left: -20, top: -34, width: 92, height: 92, borderRadius: 46, background: GOLD, color: NIGHT, font: `900 54px Pretendard`, display: 'flex', alignItems: 'center', justifyContent: 'center', boxShadow: '0 6px 16px rgba(0,0,0,.5)'}}>{c.n}</div>
        <div style={{font: `400 ${long ? 74 : 104}px HarryP`, color: GOLD, textShadow: glow(), lineHeight: 1}}>{c.en}</div>
        <div style={{font: `700 ${66}px ${KO}`, color: BUTTER, marginTop: 14, textShadow: shadow}}>{c.ko}</div>
        <div style={{font: `800 34px Pretendard`, color: SKY, marginTop: 8}}>{c.sub}</div>
      </div>
      <Burst f={f - 3} x={470} y={130} seed={'card' + c.n} n={20} r={460} />
    </div>
  );
};

// ── quiz freeze: "무슨 뜻일까요?" with a 3-2-1 tick ──
const Quiz: React.FC<{s: Seg}> = ({s}) => {
  const f = useCurrentFrame(), n = 3 - Math.min(2, Math.floor(f / (s.frames / 3)));
  const sp = spring({frame: f, fps: 30, config: {damping: 10, stiffness: 220}});
  return (
    <AbsoluteFill style={{background: '#000'}}>
      <Img src={staticFile(s.bg!)} style={{position: 'absolute', inset: 0, width: 1080, height: 1920, filter: 'grayscale(.85) brightness(.45) blur(2px)', transform: `scale(${1.08 + f * 0.002})`, transformOrigin: '50% 30%', WebkitMaskImage: 'linear-gradient(180deg, #000 70%, transparent 84%)'}} />
      <AbsoluteFill style={{background: 'radial-gradient(circle at 50% 45%, transparent 30%, rgba(0,0,0,.7))'}} />
      <div style={{position: 'absolute', top: 470, left: 0, right: 0, textAlign: 'center', transform: `scale(${0.5 + 0.5 * sp})`}}>
        <div style={{font: `900 64px Pretendard`, color: '#fff', textShadow: shadow}}>무슨 뜻일까요? 🤔</div>
        <div style={{font: `400 ${s.phrase!.length > 16 ? 96 : 130}px HarryP`, color: GOLD, textShadow: glow(), marginTop: 40, lineHeight: 1}}>{s.phrase}</div>
        <div style={{font: `900 230px Pretendard`, color: BUTTER, textShadow: glow(BUTTER), marginTop: 60, transform: `scale(${1.3 - ((f % (s.frames / 3)) / (s.frames / 3)) * 0.3})`}}>{n}</div>
      </div>
    </AbsoluteFill>
  );
};

// ── hook text over the Great Hall chant ──
const Hook: React.FC<{part: number}> = ({part}) => {
  const f = useCurrentFrame(), a = spring({frame: f + 6, fps: 30, config: {damping: 12, stiffness: 200}}), b = spring({frame: f + 3, fps: 30, config: {damping: 9, stiffness: 180}});
  const c = spring({frame: f - 2, fps: 30, config: {damping: 12}});
  return (
    <div style={{position: 'absolute', top: 300, left: 40, right: 40, textAlign: 'center'}}>
      {part === 1 ? <>
      <div style={{font: `900 46px Pretendard`, color: '#fff', textShadow: shadow, opacity: a, transform: `translateY(${(1 - a) * 30}px)`}}>12월 25일 공개 · 새 해리포터 드라마</div>
      <div style={{font: `700 104px ${KO}`, color: BUTTER, textShadow: glow(), marginTop: 26, lineHeight: 1.15, transform: `scale(${0.4 + 0.6 * b})`, opacity: Math.min(1, b * 1.5), wordBreak: 'keep-all'}}>
        이 영국 영어 4개<br /><span style={{color: '#fff'}}>모르면 못 알아들어요</span>
      </div></> :
      <div style={{display: 'inline-block', marginTop: 60, padding: '14px 30px', borderRadius: 40, background: 'rgba(30,45,77,.85)', border: `2px solid ${GOLD}`, font: `900 44px Pretendard`, color: GOLD, opacity: c, transform: `scale(${0.6 + 0.4 * c})`}}>
        몇 개 알아요? 끝까지 맞혀보세요 👀
      </div>}
    </div>
  );
};

// ── top chrome: Christmas Countdown badge + 🇬🇧 score ──
const Chrome: React.FC<{plan: HPPlan; f: number}> = ({plan, f}) => {
  const score = plan.segs.filter((s) => s.score && f >= s.start + 4).reduce((m, s) => Math.max(m, s.score!), 0);
  const lastUp = plan.segs.find((s) => s.score === score);
  const pop = lastUp ? spring({frame: f - lastUp.start - 4, fps: 30, config: {damping: 8, stiffness: 240}}) : 1;
  return (
    <>
      <div style={{position: 'absolute', right: 30, top: 140, padding: '10px 22px', borderRadius: 30, background: 'rgba(120,20,30,.82)', border: `2px solid ${GOLD}`, font: `800 30px Pretendard`, color: CREAM}}>
        🎄 크리스마스 카운트다운 · D-{plan.dn}
      </div>
      <div style={{position: 'absolute', left: 30, top: 140, padding: '10px 22px', borderRadius: 30, background: 'rgba(30,45,77,.88)', border: `2px solid ${SKY}`, font: `900 34px Pretendard`, color: '#fff', transform: `scale(${score ? 0.8 + 0.2 * pop + (1 - pop) * 0.4 : 1})`, transformOrigin: 'left center'}}>
        🇬🇧 <span style={{color: score ? BUTTER : '#fff'}}>{score}</span>/4
      </div>
    </>
  );
};

const Stamp: React.FC = () => {
  const f = useCurrentFrame() - 18, sp = spring({frame: f, fps: 30, config: {damping: 9, stiffness: 260}});
  if (f < 0) return null;
  return <div style={{position: 'absolute', left: 0, right: 0, top: 960, textAlign: 'center', transform: `scale(${2.2 - 1.2 * sp}) rotate(-8deg)`, opacity: Math.min(1, sp * 2)}}>
    <span style={{display: 'inline-block', padding: '16px 34px', border: `6px solid ${GOLD}`, borderRadius: 18, font: `900 64px Pretendard`, color: GOLD, background: 'rgba(30,45,77,.75)', textShadow: glow()}}>4/4 영국인 인증 🇬🇧</span>
  </div>;
};

// ── ending: FOLLOW NOW (or else…) ──
const End: React.FC<{s: Seg}> = ({s}) => {
  const f = useCurrentFrame(), {fps} = useVideoConfig();
  const a = spring({frame: f - 2, fps, config: {damping: 9, stiffness: 160}}), b = spring({frame: f - 12, fps, config: {damping: 12}});
  const tap = 48, tapped = f >= tap, press = interpolate(f, [tap - 4, tap, tap + 4], [1, 0.9, 1], clamp);
  const fin = interpolate(f, [tap - 22, tap - 2], [0, 1], {...clamp, easing: Easing.out(Easing.cubic)});
  const bub = spring({frame: f - 22, fps, config: {damping: 12}});
  return (
    <AbsoluteFill style={{background: `radial-gradient(circle at 50% 38%, #2f4a7a 0%, ${NIGHT} 55%, #0d1426 100%)`, overflow: 'hidden'}}>
      <Dust f={f} seed="end" n={30} />
      <Burst f={f} x={540} y={640} seed="endb" n={40} r={900} />
      <div style={{position: 'absolute', top: 300, left: 0, right: 0, textAlign: 'center'}}>
        <div style={{font: `900 50px Pretendard`, color: '#fff', textShadow: shadow, opacity: a}}>✨ 마법에 걸렸습니다 ✨</div>
        <div style={{font: `400 250px HarryP`, color: GOLD, textShadow: glow(), lineHeight: 0.9, marginTop: 30, transform: `scale(${0.3 + 0.7 * a}) rotate(${(1 - a) * -10}deg)`}}>Follow<br />now</div>
        <div style={{font: `400 78px ${EN}`, color: SKY, fontStyle: 'italic', marginTop: 10, opacity: b, textShadow: shadow}}>(or else…)</div>
        <div style={{display: 'inline-block', marginTop: 50, padding: '22px 70px', borderRadius: 60, background: tapped ? 'rgba(255,255,255,.14)' : BUTTER, border: `3px solid ${tapped ? SKY : BUTTER}`,
          font: `900 58px Pretendard`, color: tapped ? '#fff' : NIGHT, transform: `scale(${press * (0.7 + 0.3 * b)})`, opacity: b}}>{tapped ? '팔로잉 ✓' : '＋ 팔로우'}</div>
        <div style={{position: 'absolute', left: 640, top: 760 + (1 - fin) * 260, font: `100px Pretendard`, opacity: fin * (f < tap + 14 ? 1 : 0)}}>👆</div>
        <div style={{font: `800 38px Pretendard`, color: CREAM, marginTop: 40, opacity: b}}>몇 개 알았어요? 댓글로 <span style={{color: BUTTER}}>n/4</span> 남겨주세요 👇</div>
      </div>
      <div style={{position: 'absolute', left: 0, right: 0, top: 1300, textAlign: 'center', opacity: bub, transform: `scale(${0.8 + 0.2 * bub})`}}>
        <div style={{font: `700 54px ${KO}`, color: '#fff', textShadow: shadow}}>농담이에요 ㅋㅋ</div>
        <div style={{font: `400 44px ${EN}`, color: GOLD, textShadow: shadow}}>“Just joking!”</div>
      </div>
      <Img src={staticFile('hpbritish/logo.png')} style={{position: 'absolute', left: 390, top: 1470, width: 300, opacity: b}} />
    </AbsoluteFill>
  );
};

// magic flash on every cut (gold for film↔Mark)
const CutFlash: React.FC = () => {
  const f = useCurrentFrame(), o = interpolate(f, [0, 1, 6], [0.85, 0.6, 0], clamp);
  return <AbsoluteFill style={{background: 'radial-gradient(circle at 50% 50%, #fff8dc, rgba(243,210,122,.6) 45%, transparent 80%)', opacity: o, pointerEvents: 'none'}} />;
};

export const HPBritish: React.FC<{plan: HPPlan}> = ({plan}) => {
  useFonts();
  const f = useCurrentFrame();
  const zapSeg = plan.segs.find((s) => s.zap)!, endSeg = plan.segs.find((s) => s.kind === 'end')!;
  return (
    <AbsoluteFill style={{background: '#000'}}>
      {plan.segs.map((s, i) => (
        <Sequence key={i} from={s.start} durationInFrames={s.frames}>
          {s.kind === 'film' && <><Film s={s} /><Lines s={s} /></>}
          {s.kind === 'mark' && <><Mark s={s} plan={plan} />{s.hook ? <Hook part={s.hook} /> : null}{s.card && <Card c={s.card} />}<Lines s={s} />{s.stamp && <Stamp />}</>}
          {s.kind === 'quiz' && <Quiz s={s} />}
          {s.kind === 'end' && <End s={s} />}
          {i > 0 && s.kind !== 'end' && <CutFlash />}
        </Sequence>
      ))}
      {f < endSeg.start && <Chrome plan={plan} f={f} />}
      {zapSeg && <Sequence from={endSeg.start - 7} durationInFrames={16}><ImpactWrap /></Sequence>}
    </AbsoluteFill>
  );
};
const ImpactWrap: React.FC = () => <Impact f={useCurrentFrame()} />;
