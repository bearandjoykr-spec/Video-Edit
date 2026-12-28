// '그럴 수도 있지' 영어로? (28 Dec 2026). List style from Joy's references: number badge, tall condensed type, mint label, cream title.
// Joy's real wall stays (no made-up background). Text stays in y 300-1450.
import React, {useEffect, useState} from 'react';
import {AbsoluteFill, OffthreadVideo, continueRender, delayRender, spring, staticFile, useCurrentFrame} from 'remotion';
import plan from './data/itHappens.json';

export const IH_FRAMES = plan.frames;
const EMO = "'Apple Color Emoji', sans-serif", PRE = `'Pretendard', ${EMO}`, HAND = `'Gaegu', ${EMO}`;
const INK = '#17171B', CREAM = '#FFF1A6', MINT = '#A8F0B4';
const useFonts = () => {
  const [h] = useState(() => delayRender('fonts'));
  useEffect(() => {
    const F: [string, string, string][] = [['Pretendard', 'Pretendard-Black.woff2', '900'], ['Pretendard', 'Pretendard-Bold.woff2', '700'], ['Gaegu', 'Gaegu-Bold.ttf', '700'], ['Kyobo', 'KyoboHand2025.ttf', '400']];
    Promise.all(F.map(([n, f, w]) => new FontFace(n, `url(${staticFile('fonts/' + f)})`, {weight: w}).load())).then((fs) => { fs.forEach((x) => document.fonts.add(x)); continueRender(h); }).catch(() => continueRender(h));
  }, [h]);
};
const ITEMS = [
  {en: 'It happens.', ko: '(잇 해픈즈)', tag: '실수를 다독일 때'},
  {en: 'Fair enough.', ko: '(페어 이너프)', tag: '상대의 이유를 이해할 때'},
  {en: 'I get that.', ko: '(아이 겟 댓)', tag: '상대의 감정에 공감할 때'}];
// tall condensed letters: the row is drawn wide, then squeezed
const Tall: React.FC<{size: number; color?: string; stroke?: number; sx?: number; children: React.ReactNode}> = ({size, color = '#fff', stroke = size * .06, sx = .74, children}) =>
  <div style={{display: 'flex', justifyContent: 'center', whiteSpace: 'pre', fontFamily: PRE, fontWeight: 700, fontSize: size, lineHeight: 1.0, letterSpacing: '-.03em', color, WebkitTextStroke: `${stroke}px ${INK}`, paintOrder: 'stroke fill', transform: `scaleX(${sx})`, filter: 'drop-shadow(0 5px 10px rgba(30,20,10,.38))'}}><span>{children}</span></div>;

// Joy's reference (28 Dec): slim gothic label, no outline; ink on the light wall
const Slim: React.FC<{size: number; color?: string; sh?: string; children: React.ReactNode}> = ({size, color = INK, sh, children}) =>
  <div style={{display: 'flex', justifyContent: 'center', whiteSpace: 'pre', fontFamily: PRE, fontWeight: 700, fontSize: size, lineHeight: 1.1, letterSpacing: '-.03em', color, textShadow: sh, transform: 'scaleX(.7)'}}>{children}</div>;
const PALE = '#FBFFF4', LAB = '0 0 4px rgba(20,45,35,.95), 0 3px 8px rgba(20,45,35,.8), 0 5px 22px rgba(20,45,35,.6)';
const SH = '0 0 4px rgba(10,15,40,.85), 0 2px 7px rgba(10,15,40,.75), 0 4px 18px rgba(10,15,40,.5)';
// handwriting captions: Gaegu, mint (Joy preferred this to Kyobo Handwriting)
const Hand: React.FC<{size: number; sh: string; children: React.ReactNode}> = ({size, sh, children}) =>
  <div style={{fontFamily: HAND, fontWeight: 700, letterSpacing: '-.02em', fontSize: size, lineHeight: 1, textAlign: 'center', whiteSpace: 'pre', color: MINT, textShadow: sh}}>{children}</div>;
// Korean reading under the top label: Kyobo Handwriting, mint with a soft shadow (Joy chose this look)
const Read: React.FC<{size: number; children: React.ReactNode}> = ({size, children}) =>
  <div style={{fontFamily: `'Kyobo', ${EMO}`, fontSize: size, lineHeight: .98, textAlign: 'center', whiteSpace: 'pre', color: MINT, WebkitTextStroke: `${size * .022}px ${MINT}`, textShadow: LAB}}>{children}</div>;

// layout round her (window cut out of a plain colour page)
const FR: Record<string, {bg: string; clip: string; dy?: number}> = {A: {bg: '#1F4A3C', clip: 'inset(674px 44px 100px 44px round 56px)', dy: 36}, B: {bg: MINT, clip: 'inset(40px 34px 40px 34px round 60px)'}};
export const ItHappens: React.FC<{cover?: boolean; frame?: string}> = ({cover, frame = 'A'}) => {
  useFonts();
  const f = useCurrentFrame(), t = f / 30;
  const sp = (s: number, d = 14, st = 220) => t < s ? 0 : spring({frame: Math.round((t - s) * 30), fps: 30, config: {damping: d, stiffness: st, mass: .6}});
  const i = cover ? -1 : t < plan.sec[0] ? -1 : t < plan.sec[1] ? 0 : t < plan.sec[2] ? 1 : t < plan.sec[3] ? 2 : 3;
  const it = i >= 0 && i < 3 ? ITEMS[i] : null, s0 = i >= 0 ? plan.sec[i] : 0, w0 = it ? plan.word[i] : 0;
  const c = plan.caps.find((x) => t >= x.s && t < x.e), ck = c ? sp(c.s, 18, 300) : 0, talk = c && c.who !== 'j';
  const big = c && !talk && /^\[?[A-Z“]?[A-Za-z' .\[\]]+$/.test(c.t);
  return <AbsoluteFill style={{background: FR[frame]?.bg ?? '#D9C9B3', overflow: 'hidden', wordBreak: 'keep-all'}}>
    <OffthreadVideo src={staticFile('ih/base.mp4')} muted style={{width: 1080, height: 1920, clipPath: FR[frame]?.clip, transform: `translateY(${FR[frame]?.dy ?? 0}px)`}} />

    {i === -1 && <div style={{position: 'absolute', left: -200, right: -200, top: 296}}>
      <Tall size={216} color={CREAM} sx={.6}>“그럴 수도 있지”</Tall><Tall size={178} sx={.62}>영어로?</Tall></div>}

    {it && <>
      <div style={{position: 'absolute', left: 506, top: 302, width: 68, height: 68, borderRadius: '50%', background: MINT, display: 'flex', alignItems: 'center', justifyContent: 'center', transform: `scale(${sp(s0, 10)})`}}><Slim size={46}>{i + 1}</Slim></div>
      <div style={{position: 'absolute', left: 0, right: 0, top: 364, opacity: Math.min(1, sp(w0) * 1.6), transform: `translateY(${(1 - sp(w0)) * 14}px)`}}><Slim size={138} color={PALE} sh={LAB}>{it.en}</Slim></div>
      <div style={{position: 'absolute', left: 0, right: 0, top: 510, opacity: Math.min(1, sp(w0 + .15) * 1.6)}}><Read size={94}>{it.ko}</Read></div>
      <div style={{position: 'absolute', left: 0, right: 0, top: 612, display: 'flex', justifyContent: 'center', opacity: Math.min(1, sp(w0 + .35) * 1.6), transform: `translateY(${(1 - sp(w0 + .35)) * 14}px)`}}>
        <div style={{background: MINT, height: 78, width: it.tag.length * 31 + 24, display: 'flex', alignItems: 'center', justifyContent: 'center'}}><Slim size={53}>{it.tag}</Slim></div></div></>}

    {i === 3 && <div style={{position: 'absolute', left: 0, right: 0, top: 330, opacity: Math.min(1, sp(s0) * 1.6), transform: `translateY(${(1 - sp(s0)) * 14}px)`}}>
      <Slim size={136} color={PALE} sh={LAB}>궁금한 영어 표현</Slim>
      <div style={{background: MINT, width: 600, height: 140, margin: '14px auto 0', display: 'flex', alignItems: 'center', justifyContent: 'center'}}><Slim size={102}>댓글로 알려 주세요</Slim></div></div>}

    {/* captions: handwriting on her sweater; dialogue lines get a mint name tag */}
    {!cover && c && <div style={{position: 'absolute', left: 30, right: 30, bottom: 1920 - 1446, display: 'flex', flexDirection: 'column', alignItems: 'center', opacity: Math.min(1, ck * 1.8), transform: `translateY(${(1 - ck) * 10}px)`}}>
      <Hand size={big ? (c.t.length < 18 ? 144 : 100) : talk ? (c.t.includes('\n') ? 78 : 86) : 98} sh={SH}>{c.t.replace(/[[\]]/g, '')}</Hand>
      {/* name tag sits beside the Korean line, so it never covers her mouth; the squeezed text leaves empty side space, taken back with negative margins */}
      {talk && (() => { const w = [...c.sub].reduce((x, h) => x + (h === ' ' ? .22 : h === '.' || h === ',' ? .25 : .84), 0) * 52 * .15;
        return <div style={{marginTop: 10, display: 'flex', alignItems: 'center', gap: 14}}>
          <div style={{background: c.who === 'f' ? '#fff' : MINT, height: 56, padding: '0 8px', display: 'flex', alignItems: 'center'}}><Slim size={42}>{c.who === 'f' ? '친구' : '나'}</Slim></div>
          <div style={{margin: `0 ${-w}px`, textShadow: SH}}><Slim size={52} color="#fff">{c.sub}</Slim></div></div>; })()}</div>}
  </AbsoluteFill>;
};

