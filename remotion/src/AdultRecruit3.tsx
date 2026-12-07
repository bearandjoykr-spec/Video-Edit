// 성인 영유 모집 3 — "새해 목표 1번, 영어" (Joy, 7 Dec 2026). v2 (Joy: "스타일이 비슷해서 아쉬워, 예능 프로그램처럼"): 어른이영유 blocks
// as a variety-show logo at the top-left the whole time, outlined 예능 captions (Jua, thick navy stroke), name tags instead of flags,
// tilted reaction stickers (효과 자막), punchy zoom-ins with a little shake. Original v1 notes: Joy asked for the editing of the first 성인 영유 reel (her best: ~40 comments)
// in a version that beats it. Kept from reel 1 (projects/2026-12-adult-yeongyu, BRAND.md "★ Proven style"): caption-led Do Hyeon
// captions with bigger keywords, line 2 appearing when she says it, (aside) lines, label chips, push-ins on emphasis, ONE pull-back onto
// sky-blue paper, ONE spin (here the hand-over from Mark's hook to Joy), ONE wiggling keyword (어른이), the 어른이영유 toy blocks, her real
// material popping up as a card, a comment CTA with a reward, the goodbye wave. Colours from reel 2 (Joy: no lime green): white text,
// pastel yellow [..] and sky-blue {..} points, Gaegu handwriting for asides. New: Mark's own hook ("Welcome to 영유!"), a 2027 goal
// sticky note on the pull-back, the 1/4 date with the yellow bus, 저요 bubbles on the CTA, a share icon on "친구에게 공유". Text in y 300–1450.
import React, {useEffect, useState} from 'react';
import {BusStop, Classroom} from './KinderBG';
import {AbsoluteFill, Audio, Easing, Img, OffthreadVideo, continueRender, delayRender, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
import plan from './adult3.json';

const CAP = "'Do Hyeon', 'Apple Color Emoji', 'Noto Color Emoji', sans-serif";
const HEAD = "'Black Han Sans', 'Do Hyeon', 'Apple Color Emoji', 'Noto Color Emoji', sans-serif";
const YEL = '#FFEBA6', SKYT = '#BFE4FF', PINKT = '#FFD3E2', WHITE = '#FFFFFF', SKY = '#AECCE6', NAVY = '#173B5C', INK = '#1E2A3A';
const PAL = ['#F7B7B2', '#F9D98A', '#A9DDF3', '#B3C4F5', '#D5BFF2'];
const clamp = {extrapolateLeft: 'clamp' as const, extrapolateRight: 'clamp' as const};
const EMO = "'Apple Color Emoji', 'Noto Color Emoji', sans-serif";
const HAND = "'Gaegu', 'Apple Color Emoji', sans-serif";
const JUA = "'Jua', 'Apple Color Emoji', 'Noto Color Emoji', sans-serif";
const STROKE = (w: number): React.CSSProperties => ({WebkitTextStroke: `${w}px ${INK}`, paintOrder: 'stroke fill', textShadow: `0 ${w * .6}px 0 rgba(20,30,50,.35)`});
const SHADOW = '0 0 3px rgba(0,0,0,.95), 0 2px 6px rgba(0,0,0,.85), 0 4px 16px rgba(0,0,0,.45)';
const useFonts = () => {
  const [h] = useState(() => delayRender('fonts'));
  useEffect(() => {
    Promise.all([new FontFace('Do Hyeon', `url(${staticFile('fonts/DoHyeon-Regular.ttf')})`).load(), new FontFace('Gaegu', `url(${staticFile('fonts/Gaegu-Bold.ttf')})`).load(), new FontFace('Jua', `url(${staticFile('fonts/Jua-Regular.ttf')})`).load(), new FontFace('Black Han Sans', `url(${staticFile('fonts/BlackHanSans-Regular.ttf')})`).load(),
      new FontFace('Noto Color Emoji', `url(${staticFile('fonts/Yq6P-KqIXTD0t4D9z1ESnKM3-HpFab4.ttf')})`).load()])
      .then((fs) => { fs.forEach((x) => document.fonts.add(x)); continueRender(h); }).catch(() => continueRender(h));
  }, [h]);
};
type Cap = {s: number; e: number; text: string; l2?: number; hook?: boolean};
type Card = {src: string; crop?: [number, number, number, number]};
const PH = (n: number): Card => ({src: `adult2/kakao${n}.png`, crop: [232, 182, 616, 1076]});
const K6L: Card = {src: 'adult2/kakao6.png', crop: [62, 182, 456, 940]}, K6R: Card = {src: 'adult2/kakao6.png', crop: [552, 182, 456, 940]};
const PG = (n: string): Card => ({src: `adult/pages/${n}.png`});
type Sty = {aside?: string; chip?: [string, string]; cam?: 'in' | 'out'; card?: Card[]; mark?: boolean; react?: [string, string]};
// one per caption in adult3.json (0 = Mark's hook)
const S: Sty[] = [
  {},
  {cam: 'out'},                                                              // 새해 목표 1번, 영어 — the one pull-back, goal note
  {cam: 'in'},                           // 2027년엔 꼭 함께
  {chip: ['🚌 첫 등원', YEL]},                                                // 새해 첫 월요일 … 성인 영유 1기 — date + bus
  {aside: '(1월 4일 ~ 1월 29일)'},                                            // 4주 동안 … 어른이들 — blocks, wiggle
  {chip: ['⏱️ 평일 30분', YEL], cam: 'in'},
  {chip: ['☀️ 07:00 등원', YEL], card: [PH(1)], mark: true},
  {chip: ['🌙 저녁 숙제', SKYT], card: [PH(4)]},
  {chip: ['🎤 금요일 발표회', YEL], card: [K6L]},
  {chip: ['🎧 토요일 · 주 1회', SKYT], aside: '(매일 X · 한 주 배운 걸 모아서!)', card: [K6R], cam: 'in'},
  {chip: ['💬 댓글', YEL], card: [PG('Guide01')], cam: 'in'},
  {chip: ['🚌 1기 모집 중', PINKT], cam: 'in'},
  {chip: ['📤 공유', SKYT]},
  {},
];

const Line: React.FC<{text: string; size: number; t: number}> = ({text, size, t}) => {
  const parts = text.split(/(\[[^\]]+\]|\{[^}]+\}|<[^>]+>)/).filter(Boolean);
  return <div style={{whiteSpace: 'nowrap', ...STROKE(Math.max(8, size * .17))}}>{parts.map((p, i) => p.startsWith('<')   // wiggles like a worm (reel 1's 영어만)
    ? <span key={i} style={{color: YEL, fontSize: size * 1.3, display: 'inline-block'}}>{Array.from(p.slice(1, -1)).map((ch, j) =>
        <span key={j} style={{display: 'inline-block', transform: `translateY(${Math.sin(t * 9 - j * 1.1) * 10}px) rotate(${Math.cos(t * 9 - j * 1.1) * 8}deg)`}}>{ch}</span>)}</span>
    : p.startsWith('[') || p.startsWith('{')
      ? <span key={i} style={{color: p.startsWith('[') ? YEL : SKYT, fontSize: size * 1.3}}>{p.slice(1, -1)}</span>
      : <span key={i} style={{color: WHITE}}>{p}</span>)}</div>;
};
const Flag: React.FC<{flag: string; name: string; x: number; y: number; k: number; t: number; ph: number}> = ({flag, name, x, y, k, t, ph}) =>
  <div style={{position: 'absolute', left: x, top: y, width: 220, marginLeft: -110, textAlign: 'center', opacity: Math.min(1, k * 1.6),
    transform: `translateY(${(1 - k) * 30 + Math.sin(t * 2.4 + ph) * 5}px) scale(${.7 + .3 * k})`}}>
    <div style={{fontFamily: EMO, fontSize: 110, lineHeight: 1}}>{flag}</div>
    <div style={{fontFamily: HEAD, fontStyle: 'italic', fontSize: 50, color: WHITE, textShadow: SHADOW, marginTop: 4}}>{name}</div></div>;

const NameTag: React.FC<{flag: string; name: string; role: string; k: number}> = ({flag, name, role, k}) =>
  <div style={{position: 'absolute', left: 70, top: 420, display: 'flex', alignItems: 'stretch', borderRadius: 18, overflow: 'hidden', boxShadow: '0 10px 22px rgba(0,0,0,.3)',
    transform: `translateX(${(1 - k) * -520}px)`}}>
    <div style={{background: NAVY, color: '#fff', fontFamily: JUA, fontSize: 44, padding: '10px 22px', display: 'flex', alignItems: 'center', gap: 10}}><span style={{fontFamily: EMO}}>{flag}</span>{name}</div>
    <div style={{background: '#fff', color: NAVY, fontFamily: JUA, fontSize: 34, padding: '10px 22px', display: 'flex', alignItems: 'center'}}>{role}</div></div>;
// 예능 logo: the 어른이영유 blocks at the top-left
// Joy, 7 Dec: the bunting and the logo blurred together → the logo sits on a white TV-show badge (ink border, hard shadow)
const LOGO_COL = ['#F06A7A', '#F5B21E', '#4FB565', '#3F86E0', '#9C6BE0'];
const Logo: React.FC<{t: number; sp: (s: number, d?: number, st?: number) => number; bounce: number}> = ({t, sp, bounce}) => { const kp = sp(.05, 12, 220);
  return <div style={{position: 'absolute', left: 54, top: 290, display: 'flex', gap: 6, alignItems: 'center', background: '#fff', border: `5px solid ${INK}`, borderRadius: 24,
    padding: '10px 16px 10px 12px', boxShadow: `0 7px 0 ${INK}, 0 14px 24px rgba(0,0,0,.25)`, transform: `scale(${kp}) rotate(-2deg)`, transformOrigin: '0 50%'}}>
    {Array.from('어른이영유').map((ch, i) => { const k = sp(.15 + .07 * i, 9, 220); const b = Math.max(0, Math.sin((t - bounce) * 14 - i * .7)) * (t > bounce && t < bounce + 1.2 ? 26 : 0);
      return <div key={i} style={{width: 66, height: 66, borderRadius: 14, background: LOGO_COL[i], display: 'flex', alignItems: 'center', justifyContent: 'center', fontFamily: HEAD, fontSize: 44,
        color: '#fff', WebkitTextStroke: `2px ${INK}`, paintOrder: 'stroke fill', border: `3px solid ${INK}`, marginLeft: i === 3 ? 10 : 0,
        transform: `translateY(${(1 - k) * -160 - b}px) rotate(${[-6, 4, -3, 5, -4][i] * k}deg)`}}>{ch}</div>; })}</div>; };
const CardView: React.FC<{c: Card; k: number}> = ({c, k}) => {
  const W = 300; const style: React.CSSProperties = {position: 'absolute', right: 80, bottom: 800, width: W, borderRadius: 26, overflow: 'hidden', border: '5px solid #fff',
    boxShadow: '0 18px 36px rgba(0,0,0,.4)', background: '#fff', transform: `translateY(${(1 - k) * 140}px) rotate(${3 * k}deg) scale(${.85 + .15 * k})`, opacity: Math.min(1, k * 1.5),
    transformOrigin: '50% 100%'};
  if (!c.crop) return <Img src={staticFile(c.src)} style={{...style, height: W * 1350 / 1080, borderRadius: 14}} />;
  const [x, y, w, h] = c.crop; const sc = W / w; const Hh = Math.min(h * sc, 500);
  return <div style={{...style, height: Hh}}><Img src={staticFile(c.src)} style={{position: 'absolute', left: -x * sc, top: -y * sc, width: 1080 * sc}} /></div>;
};
const Bus: React.FC<{x: number; y: number; t: number; size?: number}> = ({x, y, t, size = 125}) =>
  <div style={{position: 'absolute', top: y, left: x, fontFamily: EMO, fontSize: size, lineHeight: 1, transform: `scaleX(-1) translateY(${Math.abs(Math.sin(t * 10)) * -8}px)`,
    filter: 'drop-shadow(0 12px 18px rgba(0,0,0,.35))'}}>🚌</div>;

const MATTE = true; // remotion/public/adult3/matte.webm (hyperframes remove-background --device coreml); audio stays in the mix
export const AdultRecruit3: React.FC = () => {
  useFonts();
  const frame = useCurrentFrame(); const {fps} = useVideoConfig(); const t = frame / fps;
  const sp = (s: number, d = 12, st = 200) => spring({frame: Math.round((t - s) * fps), fps, config: {damping: d, stiffness: st, mass: .6}});
  const caps = plan.caps as Cap[]; const ci = caps.findIndex((c) => t >= c.s && t < c.e); const cap = ci >= 0 ? caps[ci] : null; const sty = ci >= 0 ? S[ci] : null;
  const ease = Easing.inOut(Easing.cubic); const HK = plan.hook;
  const C = (i: number) => caps[i];
  // camera: push-ins, the one pull-back (line 1), the one spin (Mark → Joy)
  let zoom = 1, pull = 0, shakeX = 0;
  caps.forEach((c, i) => { const cm = S[i]?.cam; if (!cm) return; const a = Math.min(.45, (c.e - c.s) / 3);
    const k = interpolate(t, [c.s, c.s + a, c.e - a, c.e], [0, 1, 1, 0], {...clamp, easing: ease});
    if (cm === 'in') { const punch = interpolate(t, [c.s, c.s + .12], [0, 1], {...clamp, easing: Easing.out(Easing.back(2))});
      const hold = interpolate(t, [c.e - .25, c.e], [1, 0], clamp); const shake = t > c.s && t < c.s + .35 ? Math.sin(t * 90) * 6 * (1 - (t - c.s) / .35) : 0;
      zoom = Math.max(zoom, 1 + .14 * punch * hold); shakeX = shake || shakeX; } else pull = Math.max(pull, k); });
  const spinP = interpolate(t, [HK - .32, HK + .32], [0, 1], {...clamp, easing: ease}); const spinning = spinP > 0 && spinP < 1;
  pull = Math.max(pull, spinning ? Math.sin(spinP * Math.PI) * .9 : 0);
  const scaleOut = 1 - .2 * pull;

  const cards = sty?.card; const card = cards && cap ? cards[Math.min(cards.length - 1, Math.floor((t - cap.s) / Math.max(.1, (cap.e - cap.s) / cards.length)))] : null;
  const cardStart = card && cap ? cap.s + (cards!.indexOf(card)) * (cap.e - cap.s) / cards!.length : 0;
  const prevSame = ci > 0 && cards && cards.indexOf(card!) === 0 && S[ci - 1]?.card?.[S[ci - 1]!.card!.length - 1] === card;
  const ck = card ? (prevSame ? 1 : sp(cardStart, 13, 200)) : 0;
  const on = (i: number) => t >= C(i).s && t < C(i).e;

  return (
    <AbsoluteFill style={{background: SKY, overflow: 'hidden'}}>
      <AbsoluteFill style={{backgroundImage: `url(${staticFile('paper/tex-mulberry.png')})`, backgroundSize: '700px', mixBlendMode: 'soft-light', opacity: .9}} />
      <AbsoluteFill style={{transform: `translateX(${shakeX}px) scale(${scaleOut * zoom}) rotate(${spinP * 360}deg)`, transformOrigin: '50% 42%', borderRadius: 34 * pull, overflow: 'hidden',
        boxShadow: pull > .01 ? `0 30px 60px rgba(0,0,0,${.3 * pull})` : undefined}}>
        {/* Joy, 7 Dec: 진짜 유치원 느낌 — drawn classroom behind the cut-out, the yellow bus from '노란 버스' on (a soft blur keeps her in front) */}
        <AbsoluteFill style={{filter: 'blur(2px)', transform: 'scale(1.03)'}}><Classroom /></AbsoluteFill>
        <AbsoluteFill style={{filter: 'blur(2px)', transform: `scale(1.03) translateX(${interpolate(t, [C(11).s - .3, C(11).s + .15], [1100, 0], {...clamp, easing: Easing.out(Easing.cubic)})}px)`}}><BusStop t={t} /></AbsoluteFill>
        {MATTE && <Audio src={staticFile('adult3/main.mp4')} />}
        <AbsoluteFill>{MATTE ? <OffthreadVideo src={staticFile('adult3/matte_filled.webm')} transparent muted style={{width: '100%', height: '100%', objectFit: 'cover'}} />
          : <OffthreadVideo src={staticFile('adult3/main.mp4')} style={{width: '100%', height: '100%', objectFit: 'cover'}} />}</AbsoluteFill>
      </AbsoluteFill>

      {/* hook: Mark says "Welcome to 영유!" */}
      {t < HK && (() => { const k = sp(.1, 11, 200), kc = sp(.05, 10, 220), kb = interpolate(t, [.5, 1.7], [0, 1], {...clamp, easing: Easing.out(Easing.cubic)});
        return <>
          <NameTag flag="🇬🇧" name="Mark쌤" role="영국인 선생님" k={sp(.3, 14, 200)} />
          <div style={{position: 'absolute', left: 90, right: 90, top: 1060, textAlign: 'center'}}>
            <span style={{display: 'inline-block', fontFamily: CAP, fontSize: 46, color: INK, background: PINKT, padding: '2px 18px', transform: `scale(${kc})`}}>2027 성인 영유 1기 모집</span>
            <div style={{fontFamily: JUA, fontSize: 104, lineHeight: 1.1, whiteSpace: 'nowrap', color: WHITE, ...STROKE(16), marginTop: 18, transform: `scale(${.8 + .2 * k})`, opacity: Math.min(1, k * 1.6)}}>
              Welcome to <span style={{color: YEL}}>영유!</span></div>
          </div>
          <Bus x={-220 + kb * 640} y={1330} t={t} size={110} /></>; })()}

      {/* the 2027 goal sticky note on the pull-back */}
      {on(1) && (() => { const k = sp(C(1).s + .35, 11, 200), kc = sp((C(1).l2 ?? C(1).s + 1) + .1, 9, 260);
        return <div style={{position: 'absolute', right: 70, top: 330, width: 360, background: '#FFF6C7', borderRadius: 10, padding: '22px 26px', boxShadow: '0 16px 30px rgba(0,0,0,.28)',
          transform: `rotate(${4 * k}deg) scale(${.6 + .4 * k})`, opacity: Math.min(1, k * 1.5), fontFamily: HAND, color: INK}}>
          <div style={{fontSize: 44, lineHeight: 1.1}}>2027 새해 목표 ✍️</div>
          <div style={{display: 'flex', alignItems: 'center', gap: 14, marginTop: 14, fontSize: 54}}>
            <div style={{width: 46, height: 46, border: `5px solid ${INK}`, borderRadius: 8, position: 'relative'}}>
              <div style={{position: 'absolute', left: -4, top: -22, fontSize: 64, color: '#E5484D', transform: `scale(${kc})`}}>✔</div></div>
            <span>1. 영어</span></div>
          <div style={{fontSize: 38, color: '#8A8F98', marginTop: 8}}>2. 운동… 3. 저축…</div></div>; })()}

      {/* 1/4 date + the yellow bus on "새해 첫 월요일" */}
      {on(3) && (() => { const k = sp(C(3).s + .35, 11, 200), kb = interpolate(t, [C(3).s, C(3).s + 1.1], [0, 1], {...clamp, easing: Easing.out(Easing.cubic)});
        return <>
          <div style={{position: 'absolute', left: 0, right: 0, top: 380, textAlign: 'center', transform: `scale(${k})`}}>
            <span style={{display: 'inline-block', background: '#fff', borderRadius: 28, padding: '14px 40px', fontFamily: HEAD, fontSize: 76, color: NAVY, boxShadow: '0 14px 30px rgba(0,0,0,.3)'}}>
              2027. 1. 4 <span style={{color: '#7FB8E6'}}>(월)</span></span></div>
          <Bus x={-220 + kb * 680} y={1000} t={t} /></>; })()}

      {/* Mark where his voice / feedback is mentioned */}
      {sty?.mark && cap && <NameTag flag="🇬🇧" name="Mark쌤" role="원어민 발음" k={sp(cap.s + .1, 14, 200)} />}
      {t >= HK + .35 && t < C(2).e && <NameTag flag="🇰🇷" name="Joy쌤" role="영유 강사 출신 담임" k={sp(HK + .35, 14, 200) * interpolate(t, [C(2).e - .3, C(2).e], [1, 0], clamp)} />}

      {/* 예능 reaction sticker (효과 자막) */}
      {sty?.react && cap && (() => { const k = sp(cap.s + .45, 8, 240);
        return <div style={{position: 'absolute', right: 70, top: 430, transform: `rotate(${6 * k}deg) scale(${k})`, transformOrigin: '100% 0'}}>
          <span style={{display: 'inline-block', background: sty.react[1], borderRadius: 22, padding: '10px 24px', fontFamily: JUA, fontSize: 46, color: INK, border: `4px solid ${INK}`,
            boxShadow: `0 6px 0 ${INK}`}}>{sty.react[0]}</span></div>; })()}

      {/* the 예능 logo */}
      {t > .1 && <Logo t={t} sp={sp} bounce={C(4).l2 ?? C(4).s} />}

      {/* 저요 bubbles on the comment CTA */}
      {on(10) && ['저요 🙋', '저요!! 🙌', '저요 ❤️', '저요🔥'].map((c, i) => { const at = C(10).s + .3 + i * .3; if (t < at) return null; const k = sp(at, 13, 220);
        return <div key={i} style={{position: 'absolute', left: [110, 120, 300, 150][i], top: [400, 520, 640, 760][i], fontFamily: CAP, fontSize: 50, background: '#fff', color: NAVY,
          borderRadius: 30, padding: '8px 28px', boxShadow: '0 8px 18px rgba(0,0,0,.25)', opacity: Math.min(1, k * 1.5), transform: `translateY(${(1 - k) * 40}px) scale(${.8 + .2 * k})`}}>{c}</div>; })}

      {/* the bus with seats on "노란 버스 자리가 얼마 남지 않았어요" */}
      {on(11) && (() => { const kb = interpolate(t, [C(11).s, C(11).s + 1], [0, 1], {...clamp, easing: Easing.out(Easing.cubic)});
        return <Bus x={-300 + kb * 660} y={880} t={t} size={190} />; })()}

      {/* share icon on "친구에게 공유" */}
      {on(12) && (() => { const k = sp((C(12).l2 ?? C(12).s) - .1, 9, 220);
        return <div style={{position: 'absolute', right: 120, top: 520, width: 170, height: 170, borderRadius: 85, background: '#fff', display: 'flex', alignItems: 'center', justifyContent: 'center',
          boxShadow: '0 16px 30px rgba(0,0,0,.3)', transform: `scale(${k}) rotate(${(1 - k) * -40}deg) translateY(${Math.sin(t * 5) * 6}px)`}}>
          <svg width="96" height="96" viewBox="0 0 24 24"><path d="M22 3 9.2 10.1M22 3l-7.4 18-3.6-8.6L2 9.6Z" fill="none" stroke={NAVY} strokeWidth="2" strokeLinejoin="round" strokeLinecap="round" /></svg>
        </div>; })()}

      {/* the bus leaves on the goodbye */}
      {on(13) && (() => { const k = interpolate(t, [C(13).s, C(13).s + 1], [0, 1], {...clamp, easing: Easing.out(Easing.cubic)});
        const out = interpolate(t, [C(13).e - 1.1, C(13).e], [0, 1], {...clamp, easing: Easing.in(Easing.cubic)});
        return <Bus x={-220 + k * 680 + out * 900} y={1000} t={t} />; })()}

      {card && <CardView c={card} k={ck} />}

      {/* captions */}
      {cap && sty && ci > 0 && !spinning && (() => { const lines = cap.text.split('\n');
        const avail = 1080 - 180;
        const units = (l: string) => { let u = 0; l.split(/(\[[^\]]+\]|\{[^}]+\}|<[^>]+>)/).filter(Boolean).forEach((p) => { const w = Array.from(p.replace(/[[\]{}<>]/g, '')).reduce((n, ch) => n + (/[ㄱ-힝]/.test(ch) ? 1 : .55), 0); u += /^[[{<]/.test(p) ? w * 1.3 : w; }); return u; };
        const fit = avail / (Math.max(...lines.map(units)) * .86);
        const size = Math.min(ci === 1 ? 76 : 64, fit * .95); const k = sp(cap.s, 16, 260);
        const h = lines.length * size * 1.5 + (sty.aside ? 52 : 0) + (sty.chip ? 74 : 0);
        return <div key={cap.s} style={{position: 'absolute', left: 90, right: 90, top: Math.max(1110, 1450 - h), textAlign: 'center', fontFamily: JUA,
          letterSpacing: -1, opacity: Math.min(1, k * 1.6), transform: `translateY(${(1 - k) * 8}px)`}}>
          {sty.chip && <div style={{marginBottom: 16}}><span style={{display: 'inline-block', fontFamily: JUA, fontSize: 42, color: INK, background: sty.chip[1], padding: '4px 20px', borderRadius: 999, border: `4px solid ${INK}`,
            textShadow: 'none', whiteSpace: 'nowrap', transform: `scale(${sp(cap.s, 10, 240)})`}}>{sty.chip[0]}</span></div>}
          {sty.aside && <div style={{fontFamily: HAND, fontSize: Math.min(50, size * .9), letterSpacing: -3, color: SKYT, marginBottom: 4, whiteSpace: 'nowrap', ...STROKE(8)}}>{sty.aside}</div>}
          {lines.map((l, i) => { const show = i === 0 || !cap.l2 || t >= cap.l2; const lk = i > 0 && cap.l2 ? sp(cap.l2, 14, 260) : 1;
            return <div key={i} style={{fontSize: size, lineHeight: 1.22, visibility: show ? 'visible' : 'hidden', opacity: Math.min(1, lk * 1.6), transform: `translateY(${(1 - lk) * 10}px)`}}>
              <Line text={l} size={size} t={t} /></div>; })}
        </div>; })()}
    </AbsoluteFill>
  );
};
