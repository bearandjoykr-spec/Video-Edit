// Mark's 2027 성인 영유 reel (Joy, 30 Dec 2026) in the ★ proven style of AdultYeongyu.tsx: Do Hyeon captions, mint keywords, label chips.
// Mark's room never shows: he is cut out on sky blue all the way through. The 어른이영유 blocks are a small programme logo top-right.
// Opens on the class scene as the hook (Joy); plan.src re-orders the footage.
// When he talks about the class he moves down and a real class scene sits on top, with the caption between.
import React, {useEffect, useState} from 'react';
import {AbsoluteFill, Easing, Img, OffthreadVideo, Sequence, continueRender, delayRender, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
import plan from './data/yeongyuMark.json';

export const YM_FRAMES = plan.frames;
const EMO = "'Apple Color Emoji', sans-serif", CAP = `'Do Hyeon', ${EMO}`, HEAD = `'Black Han Sans', 'Do Hyeon', ${EMO}`;
const MINT = '#C8F5C4', PINK = '#F8C8E6', SKY = '#AECCE6', PAL = ['#F28B82', '#FBBC04', '#81C995', '#78A9FF', '#C58AF9'];
const SHADOW = '0 0 3px rgba(0,0,0,.95), 0 2px 6px rgba(0,0,0,.85), 0 4px 16px rgba(0,0,0,.45)';
const OX = '#002147', FLAT = '0 0 4px rgba(0,33,71,.95), 0 2px 5px rgba(0,33,71,.9), 0 4px 14px rgba(0,33,71,.4)';
const clamp = {extrapolateLeft: 'clamp' as const, extrapolateRight: 'clamp' as const}, ease = Easing.inOut(Easing.cubic);
type Cap = {s: number; e: number; l2: number; t: string; chip?: string[]; cam?: string; big?: number; tag?: number; blocks?: number; shots?: string[]; two?: number};
const caps = plan.caps as Cap[];
const clamp01 = (x: number) => Math.max(0, Math.min(1, x));
const useFonts = () => {
  const [h] = useState(() => delayRender('fonts'));
  useEffect(() => { Promise.all(([['Do Hyeon', 'DoHyeon-Regular.ttf', '400'], ['Black Han Sans', 'BlackHanSans-Regular.ttf', '400'], ['Pretendard', 'Pretendard-Black.woff2', '900']] as const).map(([n, f, w]) => new FontFace(n, `url(${staticFile('fonts/' + f)})`, {weight: w}).load()))
    .then((fs) => { fs.forEach((x) => document.fonts.add(x)); continueRender(h); }); }, [h]);
};
const Line: React.FC<{text: string; size: number; flat?: boolean}> = ({text, size, flat}) => <div style={{whiteSpace: 'nowrap'}}>{text.split(/(\[[^\]]+\])/).filter(Boolean).map((p, i) =>
  p.startsWith('[') ? <span key={i} style={{color: flat ? '#fff' : MINT, textShadow: flat ? FLAT : undefined, fontSize: size * 1.38}}>{p.slice(1, -1)}</span> : <span key={i} style={{color: flat ? OX : '#fff'}}>{p}</span>)}</div>;
const units = (l: string) => l.split(/(\[[^\]]+\])/).filter(Boolean).reduce((u, p) => u + Array.from(p.replace(/[[\]]/g, '')).reduce((n, c) => n + (/[\u3131-\uD79D]/.test(c) ? 1 : .55), 0) * (p[0] === '[' ? 1.38 : 1), 0);
const Shot: React.FC<{src: string; w: number; style: React.CSSProperties; label?: string; bg?: string}> = ({src, w, style, label, bg}) =>
  <div style={{position: 'absolute', width: w, height: w * 9 / 16, borderRadius: 18, border: '6px solid #fff', boxSizing: 'border-box', boxShadow: '0 16px 34px rgba(0,20,45,.3)', ...style}}>
    <Img src={staticFile(`ym/${src}.jpg`)} style={{width: '100%', height: '100%', objectFit: 'cover', borderRadius: 12}} />
    {label && <div style={{position: 'absolute', left: 24, bottom: -26, fontFamily: CAP, fontSize: 48, lineHeight: '58px', padding: '0 20px', background: bg, color: '#1E2A22'}}>{label}</div>}</div>;

export const YeongyuMark: React.FC = () => {
  useFonts(); const f = useCurrentFrame(), {fps} = useVideoConfig(), t = f / fps;
  const sp = (s: number, d = 12, st = 200) => spring({frame: Math.round((t - s) * fps), fps, config: {damping: d, stiffness: st, mass: .6}});
  const ci = caps.findIndex((c) => t >= c.s && t < c.e), cap = caps[ci];
  // runs of captions that show class scenes -> split screen
  let split = 0; caps.forEach((c, i) => { if (c.shots && !caps[i - 1]?.shots) { let j = i; while (caps[j + 1]?.shots) j++; const e = caps[j].e;
    split = Math.max(split, interpolate(t, [c.s, c.s + .4, e - .4, e], [c.s === 0 ? 1 : 0, 1, 1, 0], {...clamp, easing: ease})); } });
  let zoom = 1;
  caps.forEach((c) => { if (c.cam !== 'in') return; const a = Math.min(.45, (c.e - c.s) / 3), k = interpolate(t, [c.s, c.s + a, c.e - a, c.e], [c.s === 0 ? 1 : 0, 1, 1, 0], {...clamp, easing: ease}); zoom = Math.max(zoom, 1 + .06 * k); });
  // class scenes: Mark moves down first, then the text and the scene come in, so his hair never crosses the caption
  const first = ci === 0;
  const mv = interpolate(split, [0, .96], [0, 1], clamp), soft = interpolate(split, [.96, 1], [0, 1], clamp);
  const shot = cap?.shots, k = shot && !cap.two ? Math.min(shot.length - 1, Math.floor((t - cap.s) / ((cap.e - cap.s) / shot.length))) : 0, same = shot && caps[ci - 1]?.shots?.slice(-1)[0] === shot[0];
  const st = shot ? cap.s + k * (cap.e - cap.s) / shot.length : 0, pop = shot ? ((same || first) && k === 0 ? 1 : sp(st, 15, 220)) : 0;
  const lines = cap ? cap.t.split('\n') : [], size = cap ? Math.min(cap.big ? 88 : shot ? (first ? 55 : 60) : 64, 900 / (Math.max(...lines.map(units)) * .86)) : 0, ck = cap ? sp(cap.s, 16, 260) : 0;
  return <AbsoluteFill style={{background: SKY, overflow: 'hidden'}}>
    <AbsoluteFill style={{backgroundImage: `url(${staticFile('paper/tex-mulberry.png')})`, backgroundSize: '700px', mixBlendMode: 'soft-light', opacity: .9}} />
    {plan.src.map(([at, from, len]) => <Sequence key={at} from={at} durationInFrames={len} layout="none"><OffthreadVideo src={staticFile('ym/mark.webm')} startFrom={from} transparent muted style={{position: 'absolute', width: 1080, height: 1920, left: 0, top: 0, transformOrigin: '50% 60%', transform: `translateY(${10 + 660 * mv}px) scale(${zoom})`, filter: 'drop-shadow(0 10px 22px rgba(0,20,45,.22))'}} /></Sequence>)}
    <div style={{position: 'absolute', right: 80, top: 206, display: 'flex', gap: 5, filter: 'drop-shadow(0 4px 8px rgba(0,20,45,.25))'}}>
      {Array.from('어른이영유').map((ch, i) => { const j = t < plan.blocks - .4 ? 0 : Math.sin(Math.PI * clamp01((t - plan.blocks + .4 - .08 * i) / .4)); return <div key={i} style={{width: 54, height: 54, borderRadius: 10, background: PAL[i], display: 'flex', alignItems: 'center', justifyContent: 'center', fontFamily: HEAD, fontSize: 38, color: '#fff',
        marginLeft: i === 3 ? 9 : 0, transform: `translateY(${-16 * j}px) rotate(${[-5, 4, -3, 5, -4][i]}deg)`}}>{ch}</div>; })}</div>

    {shot && cap.two && <div style={{opacity: soft}}>
      <Shot src={shot[0]} w={560} label="초급" bg={MINT} style={{left: 110, top: 282, transform: `rotate(-3deg) scale(${.6 + .4 * sp(cap.s + .1, 13, 200)})`}} />
      {t >= cap.l2 + .5 && <Shot src={shot[1]} w={560} label="중급" bg={PINK} style={{left: 410, top: 384, transform: `rotate(2.5deg) scale(${.6 + .4 * sp(cap.l2 + .5, 13, 200)})`}} />}</div>}
    {shot && !cap.two && <div style={{opacity: soft}}><Shot src={shot[k]} w={760} style={{left: 160, top: 290, transform: `scale(${.92 + .08 * pop}) scale(${1 + .012 * (t - st)})`}} /></div>}

    {cap?.tag && <div style={{position: 'absolute', left: 768, top: 500, textAlign: 'center', transform: `scale(${first ? 1 : ck})`}}>
      <div style={{fontFamily: EMO, fontSize: 116, lineHeight: '120px'}}>🇬🇧</div>
      <div style={{fontFamily: 'Pretendard', fontWeight: 900, fontSize: 64, lineHeight: '66px', letterSpacing: '-.02em', color: '#fff', transform: 'skewX(-12deg)', whiteSpace: 'nowrap', textShadow: '0 0 4px rgba(70,45,10,.6), 0 3px 12px rgba(70,45,10,.6)'}}>MARK T</div></div>}

    {cap && <div style={{position: 'absolute', left: 60, right: 60, bottom: shot ? 1920 - 985 : 1920 - 1448, textAlign: 'center', fontFamily: CAP, letterSpacing: -1.5, textShadow: shot ? 'none' : SHADOW, opacity: (first ? 1 : Math.min(1, ck * 1.6)) * (shot ? soft : 1), transform: `translateY(${first ? 0 : (1 - ck) * 8}px)`}}>
      {cap.chip && <div style={{marginBottom: 8}}><span style={{display: 'inline-block', fontSize: 46, lineHeight: '58px', color: '#1E2A22', background: cap.chip[1] === 'm' ? MINT : PINK, padding: '0 16px', textShadow: 'none', transform: `scale(${first ? 1 : sp(cap.s, 10, 240)})`}}>{cap.chip[0]}</span></div>}
      {lines.map((l, i) => { const lk = i && cap.l2 ? sp(cap.l2, 14, 260) : 1; return <div key={i} style={{fontSize: size, lineHeight: 1.2, visibility: i && cap.l2 && t < cap.l2 ? 'hidden' : 'visible', opacity: Math.min(1, lk * 1.6), transform: `translateY(${(1 - lk) * 10}px)`}}><Line text={l} size={size} flat={!!shot} /></div>; })}</div>}
  </AbsoluteFill>;
};
