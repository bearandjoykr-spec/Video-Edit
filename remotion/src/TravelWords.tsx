// Joy's split-screen travel-words reel (23 Dec 2026): pink Joy (left) says the Konglish, knit Joy (right) the English, Mark says the example.
// Everything sits on one pure white wall. Text stays above the two heads, in y 300-1450. Times come from build.py (data/travelWords.json).
import React, {useEffect, useState} from 'react';
import {AbsoluteFill, Img, OffthreadVideo, continueRender, delayRender, interpolate, spring, staticFile, useCurrentFrame} from 'remotion';
import plan from './data/travelWords.json';

export const TW_FRAMES = plan.frames;
const EMO = "'Apple Color Emoji', sans-serif", CAP = `'Do Hyeon', ${EMO}`, JUA = `'Jua', ${EMO}`, PAP = `'Paperlogy', ${EMO}`, PRE = `'Pretendard', ${EMO}`, HAND = `'Gaegu', ${EMO}`;
const NAVY = '#1E2D4D', SKY = '#A9D8FF', PINK = '#FFC9DD', MINT = '#C8F5C4', SUB = '#5B6478';
const cl = {extrapolateLeft: 'clamp' as const, extrapolateRight: 'clamp' as const};
const DARK = '0 0 3px rgba(0,0,0,.95), 0 2px 6px rgba(0,0,0,.85), 0 4px 16px rgba(0,0,0,.45)';
const useFonts = () => {
  const [h] = useState(() => delayRender('fonts'));
  useEffect(() => {
    const F: [string, string, string][] = [['Do Hyeon', 'DoHyeon-Regular.ttf', '400'], ['Gaegu', 'Gaegu-Bold.ttf', '700'], ['Jua', 'Jua-Regular.ttf', '400'], ['Paperlogy', 'Paperlogy-8ExtraBold.woff2', '800'], ['Pretendard', 'Pretendard-ExtraBold.woff2', '800'], ['Pretendard', 'Pretendard-SemiBold.woff2', '600']];
    Promise.all(F.map(([n, f, w]) => new FontFace(n, `url(${staticFile('fonts/' + f)})`, {weight: w}).load())).then((fs) => { fs.forEach((x) => document.fonts.add(x)); continueRender(h); }).catch(() => continueRender(h));
  }, [h]);
};
// [target phrase] is highlighted in Mark's sentence
const W: {ko: string; en: string; size: number; sub?: string; say: string; mean: string}[] = [
  {ko: '콘센트', en: 'socket', size: 104, sub: '미국에서는 outlet 🇺🇸', say: 'Is there a [socket]\nnear the bed?', mean: '침대 근처에 콘센트 있나요?'},
  {ko: '모닝콜', en: 'wake-up call', size: 73, say: 'Could I get a [wake-up call]\nat seven, please?', mean: '7시에 모닝콜 해 주시겠어요?'},
  {ko: '린스', en: 'conditioner', size: 78, say: 'Could I have some\n[conditioner], please?', mean: '린스 좀 주시겠어요?'},
  {ko: '캐리어', en: 'suitcase', size: 98, say: 'Can I leave\nmy [suitcase] here?', mean: '캐리어 여기 맡겨도 돼요?'},
  {ko: '원 플러스 원', en: 'buy one,\nget one free', size: 70, say: 'Is this\n[buy one, get one free]?', mean: '이거 원 플러스 원이에요?'},
  {ko: '서비스', en: 'on the house', size: 73, say: 'Is this\n[on the house]?', mean: '이거 서비스예요?'},
  {ko: '더치페이', en: 'split the bill', size: 78, say: 'Can we [split the bill],\nplease?', mean: '따로 계산할 수 있을까요?'}];
// repeat after Mark: [stressed syllable] in the Korean reading
const SAY: [string, string, number][] = [['socket', '[소]킷', 150], ['wake-up call', '[웨]이크업 콜', 122], ['conditioner', '컨[디]셔너', 128], ['suitcase', '[수]트케이스', 146], ['buy one, get one free', '바이 [원], 겟 원 [프리]', 80], ['on the house', '온 더 [하]우스', 118], ['split the bill', '스플릿 더 [빌]', 122]];
const O = plan.out - plan.o0;   // source second -> reel second, for the ending
const END = [{s: 39.1, e: 40.72, t: '바로 쓸 수 있는\n[예문]까지', c: MINT}, {s: 40.72, e: 42.3, t: '[카드 한 장]에\n담았어요', c: MINT}, {s: 42.3, e: 43.12, t: '받고 싶은 분들은', c: SKY}, {s: 43.12, e: 45.6, t: '댓글로 ["카드"]\n남겨 주세요', c: PINK}, {s: 45.6, e: 60, t: '여행 가는 [친구]에게\n보내 주세요 ✈️', c: SKY}].map((x) => ({...x, s: x.s + O, e: x.e + O}));
const parts = (l: string) => l.split(/(\[[^\]]+\])/).filter(Boolean);
const mark = (l: string, c: string) => parts(l).map((p, j) => p[0] === '[' ? <span key={j} style={{background: `linear-gradient(transparent 56%, ${c} 56%)`, padding: '0 .06em'}}>{p.slice(1, -1)}</span> : <span key={j}>{p}</span>);

export const TravelWords: React.FC<{cover?: boolean}> = ({cover}) => {
  useFonts();
  const f = useCurrentFrame(), t = f / 30;
  const sp = (s: number, d = 14, st = 220) => t < s ? 0 : spring({frame: Math.round((t - s) * 30), fps: 30, config: {damping: d, stiffness: st, mass: .6}});
  const hook = cover || t < plan.hookEnd, i = plan.items.findIndex((x) => t >= x.s && t < x.e), it = i >= 0 && !hook ? plan.items[i] : null, w = it ? W[i] : null, end = !hook && t >= plan.out;
  const Free: React.FC<{x: number; y: number; w: number; r: number}> = ({x, y, w: cw, r}) => <div style={{position: 'absolute', left: x - cw / 2, top: y, width: cw, height: cw * 16 / 9, transform: `rotate(${r}deg)`}}>
    <Img src={staticFile('tw/card.png')} style={{width: cw, borderRadius: cw * .07, border: `${Math.max(4, cw * .02)}px solid #fff`, boxSizing: 'border-box', boxShadow: '0 14px 34px rgba(40,50,90,.38)'}} /></div>;
  const Chip: React.FC<{c: string; children: React.ReactNode}> = ({c, children}) => <span style={{display: 'inline-block', background: c, borderRadius: 40, padding: '7px 24px 8px', fontFamily: PRE, fontWeight: 800, fontSize: 32, letterSpacing: -.5, color: NAVY}}>{children}</span>;

  return <AbsoluteFill style={{background: '#fff', overflow: 'hidden', color: NAVY, wordBreak: 'keep-all'}}>
    <OffthreadVideo src={staticFile('tw/base.mp4')} muted style={{width: 1080, height: 1920, filter: 'brightness(1.03)'}} />

    {hook && <>
      <div style={{position: 'absolute', left: 0, right: 0, top: 302, textAlign: 'center', fontFamily: PAP, fontWeight: 800, letterSpacing: '-.05em', lineHeight: 1.12, whiteSpace: 'nowrap'}}>
        <div style={{fontSize: 110}}>해외에서 <span style={{color: '#F0607A'}}>잘 안 통하는</span></div>
        <div style={{fontSize: 206, lineHeight: 1.1, marginTop: 6}}>단어, <span style={{background: `linear-gradient(transparent 60%, ${SKY} 60%)`}}>7개</span>만</div>
        <div style={{fontSize: 132}}>알고 가세요!</div></div>
      <div style={{position: 'absolute', inset: 0, transform: `translateY(${cover ? 0 : Math.sin(t * 2.2) * 6}px)`}}>
        <Free x={556} y={880} w={196} r={5} />
        <div style={{position: 'absolute', left: 556, top: 1180, transform: 'translateX(-50%) rotate(-4deg)', background: `linear-gradient(135deg, #CFE8FC, ${SKY})`, border: '4px solid #fff', borderRadius: 44, padding: '8px 22px 10px', fontFamily: PAP, fontWeight: 800, fontSize: 42, letterSpacing: -1.5, whiteSpace: 'nowrap', boxShadow: '0 10px 24px rgba(40,60,110,.3)'}}>단어 카드 무료 🎁</div></div></>}

    {it && w && <>
      <div style={{position: 'absolute', left: 540, top: 300, transform: 'translateX(-50%)', fontFamily: JUA, fontSize: 40, color: '#8A94A8', whiteSpace: 'nowrap'}}><span style={{color: NAVY}}>{i + 1}</span> / 7</div>
      {/* left: what Koreans say */}
      <div style={{position: 'absolute', left: 30, width: 480, top: 300, textAlign: 'center'}}>
        <Chip c={PINK}>한국에서는</Chip>
        <div style={{opacity: Math.min(1, sp(it.word) * 1.6), transform: `scale(${.9 + .1 * sp(it.word)})`, height: 160, marginTop: 8, display: 'flex', alignItems: 'center', justifyContent: 'center', fontFamily: CAP, fontSize: w.ko.length > 4 ? 82 : 104, letterSpacing: -2, whiteSpace: 'nowrap'}}>{w.ko}</div></div>
      {/* right: what works abroad */}
      <div style={{position: 'absolute', left: 556, width: 480, top: 300, textAlign: 'center'}}>
        <Chip c={SKY}>해외에서는</Chip>
        <div style={{opacity: Math.min(1, sp(it.en) * 1.6), transform: `scale(${.9 + .1 * sp(it.en, 11)})`, height: 160, marginTop: 8, display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center', fontFamily: PAP, fontWeight: 800, fontSize: w.size, lineHeight: 1.06, letterSpacing: '-.04em', color: '#2A6BC2', whiteSpace: 'pre'}}>{w.en}{w.sub && <span style={{fontFamily: PRE, fontWeight: 600, fontSize: 30, letterSpacing: -.5, color: SUB, marginTop: 10}}>{w.sub}</span>}</div></div>
      {t >= it.en && <div style={{position: 'absolute', left: 508, top: 414, transform: `translateX(-50%) scale(${sp(it.en, 9)})`, fontFamily: EMO, fontSize: 44}}>✈️</div>}
      {/* Mark's example */}
      {t >= it.mark - .15 && (() => { const k = sp(it.mark - .15, 15, 210), talk = t >= it.mark && t < it.me, pulse = talk ? .5 + .5 * Math.sin(t * 13) : 0;
        return <div style={{position: 'absolute', left: 70, right: 70, top: 588, height: 262, background: '#F3F9FF', border: `4px solid ${SKY}`, borderRadius: 40, boxSizing: 'border-box', display: 'flex', alignItems: 'center', padding: '0 30px 0 26px', gap: 28, opacity: Math.min(1, k * 1.5), transform: `translateY(${(1 - k) * 26}px)`, boxShadow: '0 12px 30px rgba(60,90,140,.14)'}}>
          <div style={{width: 172, flex: 'none', textAlign: 'center'}}><Img src={staticFile('tw/mark.png')} style={{width: 160, height: 160, borderRadius: '50%', boxShadow: `0 0 0 ${pulse * 10}px rgba(169,216,255,.75)`}} /><div style={{fontFamily: PRE, fontWeight: 800, fontSize: 27, marginTop: 8, whiteSpace: 'nowrap'}}>🇬🇧 마크</div></div>
          <div><div style={{fontFamily: PRE, fontWeight: 800, fontSize: 52, lineHeight: 1.22, letterSpacing: '-.03em', whiteSpace: 'pre'}}>{w.say.split('\n').map((l, j) => <div key={j}>{mark(l, MINT)}</div>)}</div>
            <div style={{fontFamily: CAP, fontSize: 42, color: SUB, marginTop: 10, whiteSpace: 'nowrap'}}>{w.mean}</div></div></div>; })()}</>}

    {!hook && t >= plan.practice[0].s && t < plan.out && (() => { const n = plan.practice.findIndex((x) => t >= x.s && t < x.e), P = plan.practice[Math.max(0, n)], k = sp(P.s, 16, 230), intro = t < plan.practice[0].mark - .2;
      const you = t >= P.say - .1, talk = t >= P.mark && t < P.me, pulse = talk ? .5 + .5 * Math.sin(t * 13) : 0, bar = interpolate(t, [P.say - .1, P.e - .1], [0, 100], cl), [en, ko, size] = SAY[Math.max(0, n)];
      if (intro) return <div style={{position: 'absolute', left: 0, right: 0, top: 380, textAlign: 'center', opacity: Math.min(1, k * 1.5), transform: `scale(${.9 + .1 * k})`, fontFamily: PAP, fontWeight: 800, letterSpacing: '-.045em', lineHeight: 1.16, whiteSpace: 'nowrap'}}>
        <div style={{fontSize: 92}}>이제 마크쌤 따라</div><div style={{fontSize: 150}}><span style={{background: `linear-gradient(transparent 60%, ${SKY} 60%)`}}>말해 보세요!</span></div></div>;
      // listen: Mark's face large with the English word; repeat: the Korean reading large
      const count = <span style={{position: 'absolute', right: 34, top: 26, fontFamily: JUA, fontSize: 40, color: '#8A94A8'}}><span style={{color: NAVY}}>{n + 1}</span> / 7</span>;
      const koSize = [210, 150, 178, 164, 104, 134, 140][Math.max(0, n)], y = sp(P.say - .1, 10);
      return <div style={{position: 'absolute', left: 60, right: 60, top: 302, height: 560, background: '#F3F9FF', border: `4px solid ${you ? '#8FDB8A' : SKY}`, borderRadius: 46, boxSizing: 'border-box', textAlign: 'center', boxShadow: '0 12px 30px rgba(60,90,140,.14)', overflow: 'hidden'}}>
        {count}
        {!you ? <>
          <Img src={staticFile('tw/mark.png')} style={{display: 'block', width: 296, height: 296, borderRadius: '50%', margin: '26px auto 0', boxShadow: `0 0 0 ${pulse * 16}px rgba(169,216,255,.7)`, transform: `scale(${.92 + .08 * k})`}} />
          <div style={{height: 206, display: 'flex', alignItems: 'center', justifyContent: 'center', fontFamily: PAP, fontWeight: 800, fontSize: size, letterSpacing: '-.04em', color: '#2A6BC2', whiteSpace: 'nowrap'}}>{en}</div>
        </> : <>
          <div style={{height: 108, marginTop: 28, display: 'flex', alignItems: 'center', justifyContent: 'center'}}><span style={{background: MINT, borderRadius: 44, padding: '12px 34px 14px', fontFamily: PRE, fontWeight: 800, fontSize: 46, letterSpacing: -1, transform: `scale(${.9 + .1 * y})`}}>🗣️ 따라 말해 보세요!</span></div>
          <div style={{height: 228, display: 'flex', alignItems: 'center', justifyContent: 'center', fontFamily: JUA, fontSize: koSize, letterSpacing: -2, whiteSpace: 'pre', transform: `scale(${.92 + .08 * y})`}}><span>{parts(ko).map((p, j) => p[0] === '[' ? <span key={j} style={{color: '#F0607A'}}>{p.slice(1, -1)}</span> : <span key={j}>{p}</span>)}</span></div>
          <div style={{fontFamily: PAP, fontWeight: 800, fontSize: 62, letterSpacing: '-.03em', color: '#2A6BC2', whiteSpace: 'nowrap'}}>{en}</div>
          <div style={{fontFamily: PRE, fontWeight: 600, fontSize: 29, color: SUB, marginTop: 12}}><span style={{color: '#F0607A', fontWeight: 800}}>분홍색</span>은 더 힘줘서!</div>
        </>}
        <div style={{position: 'absolute', left: 0, bottom: 0, height: 14, width: `${bar}%`, background: '#8FDB8A'}} /></div>; })()}

    {end && (() => { const c = END.find((x) => t >= x.s && t < x.e) ?? END[END.length - 1], k = sp(plan.out, 13, 170), ck = sp(c.s, 16, 260), cta = END[3].s, bk = sp(cta + .25, 11, 220);
      return <><div style={{position: 'absolute', inset: 0, transform: `translateY(${(1 - k) * 60 + Math.sin(t * 2) * 5}px) scale(${.85 + .15 * k})`, transformOrigin: '50% 30%', opacity: Math.min(1, k * 1.5)}}><Free x={540} y={304} w={318} r={interpolate(t, [plan.out, plan.out + 7], [-3, 3], cl)} /></div>
        {t >= cta + .25 && <div style={{position: 'absolute', left: 540, top: 796, transform: `translateX(-50%) scale(${bk})`, background: '#fff', border: `4px solid ${SKY}`, borderRadius: 50, padding: '10px 34px 12px', fontFamily: PRE, fontWeight: 800, fontSize: 48, whiteSpace: 'nowrap', boxShadow: '0 12px 28px rgba(40,60,110,.28)'}}>💬 카드</div>}
        <div style={{position: 'absolute', left: 60, right: 60, top: 1250, textAlign: 'center', fontFamily: CAP, color: '#fff', textShadow: DARK, fontSize: 72, lineHeight: 1.12, letterSpacing: -1.5, whiteSpace: 'nowrap', opacity: Math.min(1, ck * 1.6), transform: `translateY(${(1 - ck) * 10}px)`}}>
          {c.t.split('\n').map((l, j) => <div key={j}>{parts(l).map((p, q) => p[0] === '[' ? <span key={q} style={{color: c.c, fontSize: 90, fontFamily: JUA}}>{p.slice(1, -1)}</span> : <span key={q}>{p}</span>)}</div>)}</div></>; })()}
  </AbsoluteFill>;
};
