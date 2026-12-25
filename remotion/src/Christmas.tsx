// Christmas message reel (25 Dec 2026). Joy in a twinkling room, Mark's words as a letter that writes itself and scrolls, Joy's goodbye.
// Text stays in y 300-1450. Times come from projects/2026-12-christmas/build.py (data/christmas.json).
import React, {useEffect, useState} from 'react';
import {AbsoluteFill, Easing, OffthreadVideo, continueRender, delayRender, interpolate, random, spring, staticFile, useCurrentFrame} from 'remotion';
import plan from './data/christmas.json';

export const XM_FRAMES = plan.frames;
const EMO = "'Apple Color Emoji', sans-serif", BAT = `'Gowun Batang', ${EMO}`, HAND = `'Gaegu', ${EMO}`, EN = `'Patrick Hand', 'Gaegu', ${EMO}`, CAP = `'Jua', ${EMO}`, PLAY = "'Playfair Display', serif";
const INK = '#2B2A3A', RED = '#B3202E', GOLD = '#FFE3A0', GREEN = '#2F6B43';
const cl = {extrapolateLeft: 'clamp' as const, extrapolateRight: 'clamp' as const};
const SH = '0 0 3px rgba(50,15,5,.9), 0 3px 8px rgba(50,15,5,.75), 0 6px 26px rgba(50,15,5,.55)';
const useFonts = () => {
  const [h] = useState(() => delayRender('fonts'));
  useEffect(() => {
    const F: [string, string, string, string][] = [['Gowun Batang', 'GowunBatang-Bold.ttf', '700', 'normal'], ['Gaegu', 'Gaegu-Bold.ttf', '700', 'normal'], ['Patrick Hand', 'PatrickHand.ttf', '400', 'normal'], ['Jua', 'Jua-Regular.ttf', '400', 'normal'], ['Playfair Display', 'nuFRD-vYSZviVYUb_rj3ij__anPXDTnCjmHKM4nYO7KN_naUbtY.ttf', '600', 'italic']];
    Promise.all(F.map(([n, f, w, s]) => new FontFace(n, `url(${staticFile('fonts/' + f)})`, {weight: w, style: s}).load())).then((fs) => { fs.forEach((x) => document.fonts.add(x)); continueRender(h); }).catch(() => continueRender(h));
  }, [h]);
};
// Joy's captions: [start, end, text with [gold] words]; second list is relative to her goodbye clip
const b = plan.m1 - plan.b0;
const CAPS: [number, number, string][] = [
  [0, 1.62, '해피 크리스마스! 🎄'], [1.78, 3.62, '올해가 가기 전에'], [2.98 + .64, 5.75, '[고맙다고] 말하고 싶은\n사람 있으세요?'], [6.0, 8.3, '오늘은 [영어로]\n이 말을 전해 보세요'],
  [b + 11.42, b + 12.72, '지금 떠오르는\n사람이 있다면'], [b + 12.72, b + 14.72, '[이 영상]을 보내 주세요 💌'], [b + 14.76, 999, 'Have a lovely\nChristmas! 🤍']];
const rich = (s: string, c: string) => s.split(/(\[[^\]]+\])/).filter(Boolean).map((p, i) => p[0] === '[' ? <span key={i} style={{color: c}}>{p.slice(1, -1)}</span> : <span key={i}>{p}</span>);

const Snow: React.FC<{t: number; n: number; seed: string; op?: number; face?: boolean}> = ({t, n, seed, op = 1, face}) => <>{Array.from({length: n}, (_, i) => {
  const r = (k: string) => random(seed + k + i), z = r('z'), size = 5 + z * z * 20, sp = 70 + z * 130, y = ((r('y') * 2100 + t * sp) % 2100) - 90, x = r('x') * 1120 - 20 + Math.sin(t * (.5 + r('f')) + r('p') * 6) * 26;
  const d = Math.hypot((x + size / 2 - 530) / 250, (y + size / 2 - 880) / 330), clear = face ? Math.min(1, Math.max(0, (d - 1) * 4)) : 1;      // no flakes on her face
  return <div key={i} style={{position: 'absolute', left: x, top: y, width: size, height: size, borderRadius: '50%', background: 'radial-gradient(circle, rgba(255,255,255,.98) 25%, rgba(255,255,255,0) 72%)', opacity: clear * op * (.45 + .5 * r('o'))}} />; })}</>;

// pine garland with berries, drawn along a shallow swag
const Garland: React.FC<{w: number}> = ({w}) => { const N = 190, at = (u: number) => [u * w, 26 + 46 * 4 * u * (1 - u)];
  return <svg width={w} height={190} style={{position: 'absolute', left: 0, top: -34, overflow: 'visible'}}>
    {Array.from({length: N * 4}, (_, i) => { const u = (i % N) / (N - 1), [x, y] = at(u), a = random('ga' + i) * Math.PI * 2, L = 20 + random('gl' + i) * 26; return <line key={i} x1={x} y1={y} x2={x + Math.cos(a) * L} y2={y + Math.sin(a) * L * .78} stroke={['#2F6B43', '#3E8455', '#24563A', '#5A9A68'][i % 4]} strokeWidth={4.5} strokeLinecap="round" />; })}
    {Array.from({length: 11}, (_, i) => { const [x, y] = at((i + .5) / 11); return <g key={i}>{[[0, 0], [15, 8], [3, 17]].map(([dx, dy], j) => <g key={j}><circle cx={x + dx - 6} cy={y + dy - 4} r={10} fill={RED} /><circle cx={x + dx - 9} cy={y + dy - 7} r={3} fill="#F7A9A9" /></g>)}</g>; })}
    <g transform={`translate(${w / 2} 74)`}><path d="M0 0 C-40 -52 -112 -48 -104 -4 C-100 34 -40 28 0 0Z M0 0 C40 -52 112 -48 104 -4 C100 34 40 28 0 0Z" fill="#C92A3A" /><path d="M-4 4 L-52 92 L-26 84 L-14 106 L8 8Z M4 4 L52 92 L26 84 L14 106 L-8 8Z" fill="#A91D2C" /><path d="M-14 -4 C-40 -26 -74 -30 -84 -10 M14 -4 C40 -26 74 -30 84 -10" stroke="#E9707B" strokeWidth={5} fill="none" strokeLinecap="round" /><circle r={19} fill="#D9384A" /></g></svg>; };

const EH = 94, KH = 72, HEAD = 320, GAP = 74, PW = 940;      // letter metrics
let acc = HEAD; const LAY = plan.lines.map((l) => { const rows = Math.max(...l.words.map((w) => w.r)) + 1, kr = l.ko.split('\n').length, y = acc, h = rows * EH + 16 + kr * KH; acc += h + GAP; return {y, h}; }); const PAGE = acc + 250;

export const Christmas: React.FC<{cover?: boolean}> = ({cover}) => {
  useFonts(); const f = useCurrentFrame(), t = f / 30, sp = (s: number, d = 18) => spring({frame: f - s * 30, fps: 30, config: {damping: d, stiffness: 120}});
  const up = interpolate(t, [plan.m0 - .05, plan.m0 + 1.15], [0, 1], {...cl, easing: Easing.out(Easing.cubic)}), away = interpolate(t, [plan.m1 - .7, plan.m1 + .05], [0, 1], {...cl, easing: Easing.in(Easing.cubic)});
  // the line being read rests around the middle; earlier ones slide up and out
  const rest = LAY.map((l, i) => i === 0 ? 268 : 860 - (l.y + l.h / 2)); let y = rest[0];
  plan.lines.forEach((l, i) => { if (i) y = interpolate(t, [l.s - .95, l.s + .35], [y, rest[i]], {...cl, easing: Easing.inOut(Easing.cubic)}); });
  const top = y + (1 - up) * 1750 - away * (PAGE + y + 60), letter = !cover && t > plan.m0 - .05 && t < plan.m1 + .05;
  const cap = !cover && CAPS.find(([a, z]) => t >= a && t < z), k = cap ? sp(cap[0], 16) : 0, title = cover ? 1 : interpolate(t, [0, .01, 5.6, 5.95], [1, 1, 1, 0], cl), dim = letter ? Math.min(up, 1 - away) * .34 : 0;
  return <AbsoluteFill style={{background: '#7a5236', color: INK, wordBreak: 'keep-all'}}>
    <OffthreadVideo src={staticFile('xm/base.mp4')} muted />
    <AbsoluteFill style={{background: `rgba(30,14,8,${dim})`}} />
    <Snow t={t + 5} n={46} seed="a" face={!letter} />
    {title > 0 && <div style={{position: 'absolute', left: 0, right: 0, top: cover ? 304 : 304, textAlign: 'center', opacity: title, fontFamily: BAT, fontWeight: 700, color: '#fff', textShadow: SH, whiteSpace: 'nowrap', letterSpacing: '-.055em', lineHeight: 1.17}}>
      <div style={{fontSize: 88}}>올해가 가기 전에</div><div style={{fontSize: 98}}><span style={{color: GOLD}}>못 한 말</span>, 영어로 전해요</div></div>}
    {cover && <div style={{position: 'absolute', left: 0, right: 0, top: 1262, textAlign: 'center', fontFamily: PLAY, fontStyle: 'italic', fontWeight: 600, fontSize: 112, color: '#fff', textShadow: SH, letterSpacing: '-.01em'}}>Happy Christmas</div>}
    {letter && <div style={{position: 'absolute', left: (1080 - PW) / 2, top, width: PW, height: PAGE, background: 'linear-gradient(180deg,#FFFDF6,#FFF8E8)', borderRadius: 14, boxShadow: '0 26px 70px rgba(30,10,0,.45)'}}>
      <div style={{position: 'absolute', inset: 22, border: '3px solid #E3C98F', borderRadius: 8}} />
      <Garland w={PW} />
      <div style={{position: 'absolute', left: 0, right: 0, top: 196, textAlign: 'center', fontFamily: HAND, fontWeight: 700, fontSize: 58, color: RED, letterSpacing: -1}}>가장 소중한 당신에게</div>
      {plan.lines.map((l, i) => { const L = LAY[i], rows = Math.max(...l.words.map((w) => w.r)) + 1, on = t >= l.s - .1, past = interpolate(t, [l.e + .5, l.e + 1.3], [1, i === 3 ? 1 : .5], cl), kos = l.ko.split('\n'), kw = l.words.filter((w) => w.r === 0).length;
        return on && <div key={i} style={{position: 'absolute', left: 40, right: 40, top: L.y, textAlign: 'center', opacity: past}}>
          {Array.from({length: rows}, (_, r) => <div key={r} style={{height: EH, fontFamily: EN, fontSize: 78, lineHeight: `${EH}px`, whiteSpace: 'pre', letterSpacing: '-.01em'}}>{l.words.filter((w) => w.r === r).map((w, j) => { const q = interpolate(t, [w.t - .06, w.t + .24], [0, 1], cl); return <span key={j} style={{display: 'inline-block', marginRight: 17, opacity: q, transform: `translateY(${(1 - q) * 16}px)`}}>{w.w}</span>; })}</div>)}
          <div style={{marginTop: 16}}>{kos.map((s, r) => { const st = kos.length > 1 ? (r ? l.words[kw].t + .25 : l.s + .45) : l.s + .7, q = interpolate(t, [st, st + 1.0], [0, 112], cl); return <div key={r} style={{height: KH, lineHeight: `${KH}px`, fontFamily: HAND, fontWeight: 700, fontSize: 62, letterSpacing: -1.5, color: GREEN, whiteSpace: 'nowrap', WebkitMaskImage: `linear-gradient(90deg,#000 ${q - 12}%,transparent ${q}%)`}}>{s}</div>; })}</div></div>; })}
      <div style={{position: 'absolute', left: 0, right: 0, top: acc + 6, textAlign: 'center', fontFamily: PLAY, fontStyle: 'italic', fontWeight: 600, fontSize: 74, color: RED, opacity: interpolate(t, [plan.lines[3].e - .1, plan.lines[3].e + .4], [0, 1], cl)}}>Happy Christmas <span style={{fontFamily: EMO, fontStyle: 'normal', fontSize: 58}}>🎄</span></div>
    </div>}
    <Snow t={t} n={16} seed="b" op={letter ? .8 : .9} face={!letter} />
    {cap && <div style={{position: 'absolute', left: 50, right: 50, bottom: 1920 - 1448, textAlign: 'center', fontFamily: CAP, fontSize: 90, lineHeight: 1.16, letterSpacing: -2.5, color: '#fff', textShadow: SH, whiteSpace: 'pre', opacity: Math.min(1, k * 2), transform: `translateY(${(1 - k) * 18}px)`}}>{rich(cap[2], GOLD)}</div>}
  </AbsoluteFill>;
};
