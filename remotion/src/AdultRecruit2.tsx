// 성인 영유 모집 2 — "어른이 영유의 하루" (Joy, 6 Dec 2026). Same caption-led style as the first 성인 영유 reel (Do Hyeon, push-ins,
// cards popping up bottom-right), but Joy's colours this time: white text with yellow and sky-blue points (no mint/lime green).
// [..] = yellow keyword, {..} = sky-blue keyword. Hook: thumbnail look of her 15.9K reel (🇬🇧 Mark T / 🇰🇷 JOY T, "1기 모집" chip,
// big title, 🚌), then her comment flood (IDs blurred) with a comment counter. The day is shown with the KakaoTalk mock-ups
// (projects/2026-12-adult-yeongyu/kakao-examples). Saturday is marked as the only voice-feedback day. Text kept in y 300–1450.
import React, {useEffect, useState} from 'react';
import {AbsoluteFill, Easing, Img, OffthreadVideo, Sequence, continueRender, delayRender, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
import plan from './adult2.json';

const CAP = "'Do Hyeon', 'Apple Color Emoji', 'Noto Color Emoji', sans-serif";
const HEAD = "'Black Han Sans', 'Do Hyeon', 'Apple Color Emoji', 'Noto Color Emoji', sans-serif";
const YEL = '#FFEBA6', SKYT = '#BFE4FF', PINKT = '#FFD3E2', WHITE = '#FFFFFF', SKY = '#AECCE6', NAVY = '#173B5C', INK = '#1E2A3A';
const PAL = ['#F7B7B2', '#F9D98A', '#A9DDF3', '#B3C4F5', '#D5BFF2'];  // pastel (Joy, 6 Dec)
const clamp = {extrapolateLeft: 'clamp' as const, extrapolateRight: 'clamp' as const};
const EMO = "'Apple Color Emoji', 'Noto Color Emoji', sans-serif";  // iOS emoji like Instagram: the yellow 🚌, flags
const HAND = "'Gaegu', 'Apple Color Emoji', sans-serif";  // (aside) lines in handwriting (Joy, 6 Dec)
const SHADOW = '0 0 3px rgba(0,0,0,.95), 0 2px 6px rgba(0,0,0,.85), 0 4px 16px rgba(0,0,0,.45)';
const useFonts = () => {
  const [h] = useState(() => delayRender('fonts'));
  useEffect(() => {
    Promise.all([new FontFace('Do Hyeon', `url(${staticFile('fonts/DoHyeon-Regular.ttf')})`).load(), new FontFace('Gaegu', `url(${staticFile('fonts/Gaegu-Bold.ttf')})`).load(), new FontFace('Black Han Sans', `url(${staticFile('fonts/BlackHanSans-Regular.ttf')})`).load(),
      new FontFace('Noto Color Emoji', `url(${staticFile('fonts/Yq6P-KqIXTD0t4D9z1ESnKM3-HpFab4.ttf')})`).load()])
      .then((fs) => { fs.forEach((x) => document.fonts.add(x)); continueRender(h); }).catch(() => continueRender(h));
  }, [h]);
};
type Cap = {s: number; e: number; text: string; l2?: number};
// card shown bottom-right: a KakaoTalk phone (cropped out of the 1080×1350 mock-up) or one of her curriculum pages
type Card = {src: string; crop?: [number, number, number, number]};
const PH = (n: number): Card => ({src: `adult2/kakao${n}.png`, crop: [232, 182, 616, 1076]});
const K6L: Card = {src: 'adult2/kakao6.png', crop: [62, 182, 456, 940]}, K6R: Card = {src: 'adult2/kakao6.png', crop: [552, 182, 456, 940]};
const PG = (n: string): Card => ({src: `adult/pages/${n}.png`});
type Sty = {aside?: string; chip?: [string, string]; cam?: 'in'; card?: Card[]; mark?: boolean};
const S: Sty[] = [
  {cam: 'in'},
  {},
  {chip: ['어른이 영유의 하루 🎒', YEL]},
  {chip: ['☀️ 07:00 등원', YEL], card: [PH(1)], mark: true},
  {chip: ['🚌 출근길', YEL], card: [PH(2)]},
  {chip: ['🌙 저녁 숙제', SKYT], card: [PH(4)]},
  {chip: ['🎤 금요일 발표회', YEL], card: [K6L]},
  {aside: '(얼굴은 안 나와도 OK!)', card: [K6L]},
  {chip: ['🎧 토요일 · 주 1회', SKYT], aside: '(매일 X · 한 주 배운 걸 모아서!)', card: [K6R], mark: true, cam: 'in'},
  {chip: ['🚌 첫 등원', YEL], cam: 'in'},
  {chip: ['📚 12/21 예습방 오픈', SKYT], card: [PG('Prep01'), PG('Prep04'), PG('Prep21')]},
  {card: [PG('Prep22')]},
  {chip: ['💬 댓글', YEL], card: [PG('Guide01')], cam: 'in'},
  {},
];

const Line: React.FC<{text: string; size: number}> = ({text, size}) => {
  const parts = text.split(/(\[[^\]]+\]|\{[^}]+\})/).filter(Boolean);
  return <div style={{whiteSpace: 'nowrap'}}>{parts.map((p, i) => p.startsWith('[') || p.startsWith('{')
    ? <span key={i} style={{color: p.startsWith('[') ? YEL : SKYT, fontSize: size * 1.3}}>{p.slice(1, -1)}</span>
    : <span key={i} style={{color: WHITE}}>{p}</span>)}</div>;
};
const Flag: React.FC<{flag: string; name: string; x: number; y: number; k: number; t: number; ph: number}> = ({flag, name, x, y, k, t, ph}) =>
  <div style={{position: 'absolute', left: x, top: y, width: 220, marginLeft: -110, textAlign: 'center', opacity: Math.min(1, k * 1.6),
    transform: `translateY(${(1 - k) * 30 + Math.sin(t * 2.4 + ph) * 5}px) scale(${.7 + .3 * k})`}}>
    <div style={{fontFamily: EMO, fontSize: 110, lineHeight: 1}}>{flag}</div>
    <div style={{fontFamily: HEAD, fontStyle: 'italic', fontSize: 50, color: WHITE, textShadow: SHADOW, marginTop: 4}}>{name}</div></div>;

const CardView: React.FC<{c: Card; k: number}> = ({c, k}) => {
  const W = 300; const style: React.CSSProperties = {position: 'absolute', right: 80, bottom: 800, width: W, borderRadius: 26, overflow: 'hidden', border: '5px solid #fff',
    boxShadow: '0 18px 36px rgba(0,0,0,.4)', background: '#fff', transform: `translateY(${(1 - k) * 140}px) rotate(${3 * k}deg) scale(${.85 + .15 * k})`, opacity: Math.min(1, k * 1.5),
    transformOrigin: '50% 100%'};
  if (!c.crop) return <Img src={staticFile(c.src)} style={{...style, height: W * 1350 / 1080, borderRadius: 14}} />;
  const [x, y, w, h] = c.crop; const sc = W / w; const Hh = Math.min(h * sc, 500);
  return <div style={{...style, height: Hh}}><Img src={staticFile(c.src)} style={{position: 'absolute', left: -x * sc, top: -y * sc, width: 1080 * sc}} /></div>;
};

export const AdultRecruit2: React.FC = () => {
  useFonts();
  const frame = useCurrentFrame(); const {fps} = useVideoConfig(); const t = frame / fps;
  const sp = (s: number, d = 12, st = 200) => spring({frame: Math.round((t - s) * fps), fps, config: {damping: d, stiffness: st, mass: .6}});
  const caps = plan.caps as Cap[]; const ci = caps.findIndex((c) => t >= c.s && t < c.e); const cap = ci >= 0 ? caps[ci] : null; const sty = ci >= 0 ? S[ci] : null;
  const ease = Easing.inOut(Easing.cubic);
  let zoom = 1;
  caps.forEach((c, i) => { if (S[i]?.cam !== 'in') return; const a = Math.min(.45, (c.e - c.s) / 3);
    zoom = Math.max(zoom, 1 + .12 * interpolate(t, [c.s, c.s + a, c.e - a, c.e], [0, 1, 1, 0], {...clamp, easing: ease})); });
  const C1 = caps[1], C2 = caps[2], C9 = caps[9], C13 = caps[13];
  const inComments = t >= C1.s && t < C1.e;

  // card for this line
  const cards = sty?.card; const card = cards && cap ? cards[Math.min(cards.length - 1, Math.floor((t - cap.s) / Math.max(.1, (cap.e - cap.s) / cards.length)))] : null;
  const cardStart = card && cap ? cap.s + (cards!.indexOf(card)) * (cap.e - cap.s) / cards!.length : 0;
  const prevSame = ci > 0 && cards && cards.indexOf(card!) === 0 && S[ci - 1]?.card?.[S[ci - 1]!.card!.length - 1] === card;
  const ck = card ? (prevSame ? 1 : sp(cardStart, 13, 200)) : 0;

  return (
    <AbsoluteFill style={{background: SKY, overflow: 'hidden'}}>
      <AbsoluteFill style={{transform: `scale(${zoom})`, transformOrigin: '50% 40%'}}>
        <OffthreadVideo src={staticFile('adult2/main.mp4')} style={{width: '100%', height: '100%', objectFit: 'cover'}} />
      </AbsoluteFill>

      {/* hook: thumbnail look of the 15.9K reel */}
      {t < C1.s && (() => { const k = sp(.05, 11, 200), k2 = sp(.2, 11, 220), kb = sp(.55, 9, 160);
        return <>
          <Flag flag="🇬🇧" name="Mark T" x={190} y={560} k={sp(.3, 10, 200)} t={t} ph={0} />
          <Flag flag="🇰🇷" name="JOY T" x={880} y={330} k={sp(.45, 10, 200)} t={t} ph={1.5} />
          <div style={{position: 'absolute', left: 90, right: 90, top: 1010, textAlign: 'center', textShadow: SHADOW}}>
            <span style={{display: 'inline-block', fontFamily: CAP, fontSize: 46, color: INK, background: PINKT, padding: '2px 18px', textShadow: 'none', transform: `scale(${k})`}}>1기 모집</span>
            <div style={{fontFamily: HEAD, fontSize: 128, lineHeight: 1.12, color: YEL, marginTop: 14, transform: `scale(${.8 + .2 * k2})`, opacity: Math.min(1, k2 * 1.6),
              textShadow: SHADOW}}>2027 성인 영유</div>
            <div style={{fontFamily: CAP, fontSize: 84, color: WHITE, marginTop: 6, opacity: Math.min(1, k2 * 1.6)}}>모집합니다 <span style={{display: 'inline-block', fontFamily: EMO,
              transform: `translateX(${(1 - kb) * -300}px) translateY(${Math.abs(Math.sin(t * 9)) * -5}px)`}}>🚌</span></div>
          </div></>; })()}

      {/* her comment flood: IDs and photos blurred, a counter rising to 300 */}
      {inComments && <AbsoluteFill>
        <Sequence from={Math.round(C1.s * fps)} layout="none">
          <OffthreadVideo src={staticFile('adult2/comments.mp4')} muted style={{position: 'absolute', width: '100%', height: '100%', objectFit: 'cover', filter: 'blur(9px)', transform: 'scale(1.05)'}} /></Sequence>
        <AbsoluteFill style={{background: 'rgba(23,59,92,.55)'}} />
        {t >= 3.75 && (() => { const k = sp(3.75, 10, 220); const n = 300;  // Joy: only the number she says, popping in on "300" (3.8 s in the cut)
          return <div style={{position: 'absolute', left: 0, right: 0, top: 420, display: 'flex', justifyContent: 'center', transform: `scale(${k})`}}>
            <div style={{display: 'flex', alignItems: 'center', gap: 22, background: '#111', borderRadius: 60, padding: '18px 46px', boxShadow: '0 16px 36px rgba(0,0,0,.45)'}}>
              <svg width="96" height="96" viewBox="0 0 24 24"><path d="M20.66 16.6A9.5 9.5 0 1 0 17 20.3L21.5 21.5Z" fill="none" stroke="#fff" strokeWidth="1.9" strokeLinejoin="round" /></svg>
              <span style={{fontFamily: "'Pretendard', 'Do Hyeon', sans-serif", fontWeight: 700, fontSize: 104, color: '#fff', fontVariantNumeric: 'tabular-nums', minWidth: 200}}>{n}</span></div></div>; })()}
        {['저요 🙋', '저요!! 🙌', '저요 ❤️', '저요🔥', '저요 제발 🙏'].map((c, i) => { const at = C1.s + .5 + i * .35; if (t < at) return null; const k = sp(at, 13, 220);
          return <div key={i} style={{position: 'absolute', left: [130, 560, 220, 600, 330][i], top: [690, 760, 850, 930, 1010][i], fontFamily: CAP, fontSize: 50, background: '#fff', color: NAVY,
            borderRadius: 30, padding: '8px 28px', boxShadow: '0 8px 18px rgba(0,0,0,.25)', opacity: Math.min(1, k * 1.5), transform: `translateY(${(1 - k) * 40}px) scale(${.8 + .2 * k})`}}>{c}</div>; })}
      </AbsoluteFill>}

      {/* 어른이 영유 blocks on "어른이 영유의 하루" */}
      {t >= C2.s && t < C2.e && <div style={{position: 'absolute', top: 900, left: 0, right: 0, display: 'flex', justifyContent: 'center', gap: 14}}>
        {Array.from('어른이영유').map((ch, i) => { const k = sp(C2.s + .25 + .08 * i, 9, 220);
          return <div key={i} style={{width: 150, height: 150, borderRadius: 24, background: PAL[i], display: 'flex', alignItems: 'center', justifyContent: 'center', fontFamily: HEAD, fontSize: 104,
            color: '#fff', textShadow: '0 3px 6px rgba(0,0,0,.25)', boxShadow: '0 12px 24px rgba(0,0,0,.3)', marginLeft: i === 3 ? 26 : 0,
            transform: `translateY(${(1 - k) * -220 + Math.sin(t * 2 + i) * 3}px) rotate(${[-6, 4, -3, 5, -4][i] * k}deg)`}}>{ch}</div>; })}</div>}

      {/* Mark's flag where his voice / feedback is mentioned */}
      {sty?.mark && cap && <Flag flag="🇬🇧" name="Mark T" x={190} y={420} k={sp(cap.s + .1, 10, 200)} t={t} ph={0} />}

      {/* the yellow bus drives in on "첫 등원은 1월 4일" and again on the goodbye */}
      {[C9, C13].map((c, j) => { if (t < c.s || t >= c.e) return null; const k = interpolate(t, [c.s, c.s + 1.1], [0, 1], {...clamp, easing: Easing.out(Easing.cubic)});
        const out = j === 1 ? interpolate(t, [c.e - 1.2, c.e], [0, 1], {...clamp, easing: Easing.in(Easing.cubic)}) : 0;
        return <div key={j} style={{position: 'absolute', top: 1000, left: -220 + k * 680 + out * 900, fontFamily: EMO, fontSize: 125, lineHeight: 1,
          transform: `scaleX(-1) translateY(${Math.abs(Math.sin(t * 10)) * -8}px)`, filter: 'drop-shadow(0 12px 18px rgba(0,0,0,.35))'}}>🚌</div>; })}
      {t >= C9.s && t < C9.e && (() => { const k = sp(C9.s + .5, 11, 200);
        return <div style={{position: 'absolute', left: 0, right: 0, top: 380, textAlign: 'center', transform: `scale(${k})`}}>
          <span style={{display: 'inline-block', background: '#fff', borderRadius: 28, padding: '14px 40px', fontFamily: HEAD, fontSize: 76, color: NAVY, boxShadow: '0 14px 30px rgba(0,0,0,.3)'}}>
            2027. 1. 4 <span style={{color: '#7FB8E6'}}>(월)</span></span></div>; })()}

      {card && <CardView c={card} k={ck} />}

      {/* captions (not over the comment counter's own title area) */}
      {cap && sty && ci > 0 && (() => { const lines = cap.text.split('\n'); const narrow = false;
        const avail = narrow ? 1080 - 70 - 330 - 40 - 90 : 1080 - 180;
        const units = (l: string) => { let u = 0; l.split(/(\[[^\]]+\]|\{[^}]+\})/).filter(Boolean).forEach((p) => { const w = Array.from(p.replace(/[[\]{}]/g, '')).reduce((n, ch) => n + (/[ㄱ-힝]/.test(ch) ? 1 : .55), 0); u += /^[[{]/.test(p) ? w * 1.3 : w; }); return u; };
        const fit = avail / (Math.max(...lines.map(units)) * .86);
        const size = Math.min(62, fit); const k = sp(cap.s, 16, 260);
        const h = lines.length * size * 1.5 + (sty.aside ? 52 : 0) + (sty.chip ? 74 : 0);
        return <div key={cap.s} style={{position: 'absolute', left: 90, right: narrow ? 1080 - 90 - avail : 90, top: Math.max(1130, 1450 - h), textAlign: 'center', fontFamily: CAP,
          letterSpacing: -1.5, textShadow: SHADOW, opacity: Math.min(1, k * 1.6), transform: `translateY(${(1 - k) * 8}px)`}}>
          {sty.chip && <div style={{marginBottom: 14}}><span style={{display: 'inline-block', fontFamily: CAP, fontSize: 44, color: INK, background: sty.chip[1], padding: '2px 16px',
            textShadow: 'none', whiteSpace: 'nowrap', transform: `scale(${sp(cap.s, 10, 240)})`}}>{sty.chip[0]}</span></div>}
          {sty.aside && <div style={{fontFamily: HAND, fontSize: Math.min(48, size * .9), letterSpacing: -3, color: SKYT, marginBottom: 4, whiteSpace: 'nowrap'}}>{sty.aside}</div>}
          {lines.map((l, i) => { const show = i === 0 || !cap.l2 || t >= cap.l2; const lk = i > 0 && cap.l2 ? sp(cap.l2, 14, 260) : 1;
            return <div key={i} style={{fontSize: size, lineHeight: 1.22, visibility: show ? 'visible' : 'hidden', opacity: Math.min(1, lk * 1.6), transform: `translateY(${(1 - lk) * 10}px)`}}>
              <Line text={l} size={size} /></div>; })}
        </div>; })()}
    </AbsoluteFill>
  );
};
