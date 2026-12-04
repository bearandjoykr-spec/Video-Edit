// "2027 성인 영유 모집" (Joy, 4 Dec 2026): a recruitment ad, not our usual reel look (Joy asked for a fresh style; no DAY chip).
// Look: an admissions notice — white notice cards with a red rule, red ink stamps, red-pen ticks, Black Han Sans headlines,
// kindergarten colour blocks for "어른이 영유", teacher ID cards, a 12-seat class counter, and a comment CTA.
// Joy's footage full frame (pauses trimmed); graphics sit on her chest/hands area, captions on a white sticker bar, all in y 300–1450.
import React, {useEffect, useState} from 'react';
import {AbsoluteFill, Img, OffthreadVideo, continueRender, delayRender, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
import plan from './adult.json';

const RED = '#E0392B', INK = '#1B1B1F', NAVY = '#173B5C', PAPER = '#FFFDF8', YEL = '#FFD84D';
const HEAD = "'Black Han Sans', 'Pretendard', 'Noto Color Emoji', sans-serif";
const PRE = "'Pretendard', 'Noto Color Emoji', sans-serif";
const clamp = {extrapolateLeft: 'clamp' as const, extrapolateRight: 'clamp' as const};
const useFonts = () => {
  const [h] = useState(() => delayRender('fonts'));
  useEffect(() => {
    Promise.all([new FontFace('Black Han Sans', `url(${staticFile('fonts/BlackHanSans-Regular.ttf')})`).load(),
      ...[['700', 'Pretendard-Bold.woff2'], ['800', 'Pretendard-ExtraBold.woff2'], ['900', 'Pretendard-Black.woff2']].map(([w, f]) =>
        new FontFace('Pretendard', `url(${staticFile('fonts/' + f)})`, {weight: w}).load()),
      new FontFace('Noto Color Emoji', `url(${staticFile('fonts/Yq6P-KqIXTD0t4D9z1ESnKM3-HpFab4.ttf')})`).load()])
      .then((fs) => { fs.forEach((x) => document.fonts.add(x)); continueRender(h); }).catch(() => continueRender(h));
  }, [h]);
};
const C = plan.c;

export const AdultYeongyu: React.FC = () => {
  useFonts();
  const frame = useCurrentFrame(); const {fps} = useVideoConfig(); const t = frame / fps;
  const sp = (s: number, d = 13, st = 170) => spring({frame: Math.round((t - s) * fps), fps, config: {damping: d, stiffness: st, mass: .6}});
  const win = (a: number, b: number) => t >= a && t < b;
  const out = (b: number) => interpolate(t, [b - .2, b], [1, 0], clamp);
  const cap = plan.caps.find((c) => t >= c.s && t < c.e);
  const Card: React.FC<{a: number; b: number; children: React.ReactNode; top?: number; w?: number; rot?: number}> = ({a, b, children, top = 1040, w = 900, rot = -1.5}) => {
    if (!win(a - .05, b)) return null; const k = sp(a, 14);
    return <div style={{position: 'absolute', left: (1080 - w) / 2, top, width: w, opacity: out(b) * Math.min(1, k * 1.5), transform: `translateY(${(1 - k) * 60}px) rotate(${rot}deg)`,
      background: PAPER, borderRadius: 18, borderTop: `10px solid ${RED}`, boxShadow: '0 18px 40px rgba(0,0,0,.35)', padding: '22px 30px'}}>{children}</div>;
  };
  const Stamp: React.FC<{at: number; text: string; size?: number; rot?: number}> = ({at, text, size = 58, rot = -8}) => {
    const k = sp(at, 9, 260); if (t < at) return null;
    return <span style={{display: 'inline-block', fontFamily: HEAD, fontSize: size, color: RED, border: `6px solid ${RED}`, borderRadius: 12, padding: '0 18px', lineHeight: 1.25,
      transform: `rotate(${rot}deg) scale(${1.8 - .8 * k})`, opacity: Math.min(1, k * 2), mixBlendMode: 'multiply'}}>{text}</span>;
  };
  const tick = (at: number) => { const p = interpolate(t, [at + .15, at + .45], [0, 1], clamp);
    return <svg width={60} height={60} viewBox="0 0 60 60" style={{flex: 'none'}}><rect x={4} y={8} width={46} height={46} rx={8} fill="#fff" stroke={INK} strokeWidth={4} />
      <path d="M12 32 L26 46 L56 6" fill="none" stroke={RED} strokeWidth={8} strokeLinecap="round" strokeLinejoin="round" pathLength={1} strokeDasharray={1} strokeDashoffset={1 - p} /></svg>; };

  return (
    <AbsoluteFill style={{background: '#000'}}>
      <OffthreadVideo src={staticFile('adult/main.mp4')} style={{width: '100%', height: '100%', objectFit: 'cover'}} />
      <AbsoluteFill style={{background: 'linear-gradient(180deg, rgba(0,0,0,.25) 0%, rgba(0,0,0,0) 20%, rgba(0,0,0,0) 52%, rgba(0,0,0,.4) 100%)'}} />

      {/* top tag (after the hook): what this is */}
      {t > C.check[0] && <div style={{position: 'absolute', top: 300, left: 0, right: 0, textAlign: 'center', opacity: sp(C.check[0])}}>
        <span style={{fontFamily: HEAD, fontSize: 40, color: '#fff', background: RED, borderRadius: 10, padding: '6px 22px'}}>2027 성인 영유 · 1기 모집</span></div>}

      {/* HOOK: the notice is stamped */}
      {t < C.check[0] && (() => { const k = sp(.05, 9, 240);
        return <div style={{position: 'absolute', top: 1020, left: 0, right: 0, textAlign: 'center'}}>
          <div style={{display: 'inline-block', background: PAPER, borderRadius: 18, padding: '26px 40px', boxShadow: '0 18px 40px rgba(0,0,0,.35)', transform: `rotate(-2deg) scale(${.9 + .1 * k})`}}>
            <div style={{fontFamily: PRE, fontWeight: 800, fontSize: 34, color: NAVY, letterSpacing: 4}}>2027 입학 공고</div>
            <div style={{marginTop: 4, fontFamily: HEAD, fontSize: 104, color: INK, lineHeight: 1.05}}>성인 영유 <Stamp at={.25} text="모집" size={92} /></div></div></div>; })()}

      {/* CHECKLIST: three boxes ticked in red pen */}
      <Card a={C.check[0]} b={C.made} top={1010}>
        {['새해 목표 1번이 3년째 영어다', '"How are you?" → "I\'m fine" 뿐이다', '여행 가면 주문은 번역기가 한다'].map((x, i) => (
          <div key={i} style={{display: 'flex', alignItems: 'center', gap: 16, height: 76, opacity: t >= C.check[i] ? 1 : .25}}>
            {tick(C.check[i])}<span style={{fontFamily: PRE, fontWeight: 800, fontSize: 40, color: INK}}>{x}</span></div>))}
        {t >= C.me && <div style={{position: 'absolute', right: 24, bottom: -36, transform: `scale(${sp(C.me, 9)}) rotate(6deg)`}}>
          <span style={{fontFamily: HEAD, fontSize: 48, color: '#fff', background: NAVY, borderRadius: 999, padding: '6px 24px'}}>혹시… 나? 🙋</span></div>}
      </Card>

      {/* 어른이 영유: kindergarten colour blocks */}
      {win(C.made - .05, C.clock) && <div style={{position: 'absolute', top: 1060, left: 0, right: 0, display: 'flex', justifyContent: 'center', gap: 14, opacity: out(C.clock)}}>
        {[['어', '#F28B82'], ['른', '#FBBC04'], ['이', '#81C995'], ['영', '#78A9FF'], ['유', '#C58AF9']].map(([ch, col], i) => { const k = sp(C.made + .1 + i * .1, 9, 220);
          return <div key={i} style={{width: 150, height: 150, borderRadius: 24, background: col, display: 'flex', alignItems: 'center', justifyContent: 'center', fontFamily: HEAD, fontSize: 104, color: '#fff',
            textShadow: '0 4px 0 rgba(0,0,0,.18)', boxShadow: '0 12px 24px rgba(0,0,0,.3)', marginLeft: i === 3 ? 26 : 0, transform: `translateY(${(1 - k) * -220}px) rotate(${[-6, 4, -3, 5, -4][i] * k}deg)`}}>{ch}</div>; })}
      </div>}

      {/* 9 to 3, English only */}
      <Card a={C.clock} b={C.day} top={1060}>
        <div style={{display: 'flex', alignItems: 'center', gap: 18, fontFamily: HEAD, fontSize: 56, color: INK}}>
          <span>⏰ 9:00</span>
          <div style={{flex: 1, height: 26, borderRadius: 13, background: '#EEE', overflow: 'hidden'}}>
            <div style={{height: '100%', width: `${interpolate(t, [C.clock + .3, C.clock + 2.6], [0, 100], clamp)}%`, background: `linear-gradient(90deg, ${RED}, #FF8A65)`}} /></div>
          <span>3:00</span></div>
        <div style={{marginTop: 10, textAlign: 'center', fontFamily: PRE, fontWeight: 900, fontSize: 40, color: RED, letterSpacing: 3}}>ENGLISH ONLY 🇬🇧</div>
      </Card>

      {/* the whole day, into adult routines */}
      <Card a={C.day} b={C.one} top={1050}>
        <div style={{display: 'flex', alignItems: 'center', justifyContent: 'space-between', fontFamily: HEAD, color: INK}}>
          <div style={{textAlign: 'center'}}><div style={{fontSize: 64}}>🏫</div><div style={{fontSize: 40}}>영유의 하루</div></div>
          <div style={{fontSize: 70, color: RED, transform: `translateX(${Math.sin(t * 5) * 6}px)`}}>➜</div>
          <div style={{textAlign: 'center', opacity: sp(C.day + 1.2)}}><div style={{fontSize: 64}}>👩‍💼📱</div><div style={{fontSize: 40}}>어른이의 일과</div></div></div>
      </Card>

      {/* the one thing: keep going */}
      {win(C.one, C.mark) && (() => { const k = sp(C.keep - .2, 8, 220);
        return <div style={{position: 'absolute', top: 1030, left: 0, right: 0, textAlign: 'center', opacity: out(C.mark)}}>
          <div style={{fontFamily: PRE, fontWeight: 900, fontSize: 44, color: '#fff', textShadow: '0 3px 10px rgba(0,0,0,.7)', opacity: sp(C.one)}}>필요한 건 딱 하나 ☝️</div>
          {t >= C.keep - .2 && <div style={{marginTop: 10, display: 'inline-block', fontFamily: HEAD, fontSize: 120, color: INK, background: YEL, padding: '4px 34px', borderRadius: 18,
            transform: `scale(${k}) rotate(-3deg)`, boxShadow: '0 16px 34px rgba(0,0,0,.35)'}}>KEEP GOING!</div>}</div>; })()}

      {/* teacher ID cards */}
      {win(C.mark - .05, C.coffee) && <div style={{position: 'absolute', top: 1010, left: 0, right: 0, display: 'flex', justifyContent: 'center', gap: 18, opacity: out(C.coffee)}}>
        {([['brand/mark-avatar.png', '마크쌤 🇬🇧', '영국인 · 교육 경력 20년', C.mark], ['brand/joy-avatar.png', '담임쌤 🇰🇷', '영유 강사 출신', C.joy]] as [string, string, string, number][]).map(([img, name, sub, at], i) => {
          const k = sp(at, 12); if (t < at) return null;
          return <div key={i} style={{width: 470, background: PAPER, borderRadius: 20, borderTop: `10px solid ${i ? RED : NAVY}`, padding: '18px 20px', display: 'flex', gap: 16, alignItems: 'center',
            boxShadow: '0 16px 34px rgba(0,0,0,.35)', transform: `translateY(${(1 - k) * 80}px) rotate(${i ? 2 : -2}deg)`, opacity: Math.min(1, k * 1.5)}}>
            <Img src={staticFile(img)} style={{width: 110, height: 110, borderRadius: 14, objectFit: 'cover'}} />
            <div><div style={{fontFamily: HEAD, fontSize: 44, color: INK}}>{name}</div><div style={{marginTop: 4, fontFamily: PRE, fontWeight: 800, fontSize: 26, color: '#555', whiteSpace: 'nowrap'}}>{sub}</div></div></div>; })}
      </div>}

      {/* a coffee a day */}
      <Card a={C.coffee} b={C.seats - .3} top={1070} w={760}>
        <div style={{display: 'flex', alignItems: 'center', justifyContent: 'center', gap: 22, fontFamily: HEAD, fontSize: 60, color: INK}}>
          <span style={{fontSize: 90, transform: `rotate(${Math.sin(t * 3) * 6}deg)`, display: 'inline-block'}}>☕</span> 하루 = 커피 한 잔 값</div>
      </Card>

      {/* 12 seats in class 1 */}
      <Card a={C.seats - .3} b={C.jan} top={1030}>
        <div style={{textAlign: 'center', fontFamily: HEAD, fontSize: 56, color: INK}}>1기 정원 <span style={{color: RED}}>딱 12명</span></div>
        <div style={{marginTop: 14, display: 'grid', gridTemplateColumns: 'repeat(6, 1fr)', gap: 12, justifyItems: 'center'}}>
          {Array.from({length: 12}, (_, i) => { const k = sp(C.seats + i * .07, 10, 220);
            return <div key={i} style={{width: 84, height: 70, borderRadius: '16px 16px 8px 8px', background: i % 2 ? '#78A9FF' : '#FBBC04', transform: `scale(${k})`, boxShadow: '0 6px 10px rgba(0,0,0,.2)',
              display: 'flex', alignItems: 'center', justifyContent: 'center', fontFamily: HEAD, fontSize: 32, color: '#fff'}}>{i + 1}</div>; })}</div>
      </Card>

      {/* January 2027, or this month */}
      <Card a={C.jan} b={C.cta} top={1040} w={820}>
        <div style={{display: 'flex', alignItems: 'center', gap: 24}}>
          <div style={{width: 150, borderRadius: 16, overflow: 'hidden', boxShadow: '0 6px 14px rgba(0,0,0,.2)', textAlign: 'center', flex: 'none'}}>
            <div style={{background: RED, color: '#fff', fontFamily: HEAD, fontSize: 34, padding: '4px 0'}}>2027</div>
            <div style={{background: '#fff', fontFamily: HEAD, fontSize: 70, color: INK, lineHeight: 1.2}}>1월</div></div>
          <div style={{fontFamily: PRE, fontWeight: 800, fontSize: 38, color: INK, lineHeight: 1.35}}>개강 목표<br />
            {t >= C.now && <span style={{display: 'inline-block', marginTop: 8}}><Stamp at={C.now + .6} text="12명 모이면 이번 달 바로 시작!" size={40} rot={-4} /></span>}</div></div>
      </Card>

      {/* CTA: comment "저요" */}
      {win(C.cta, C.bye + 2) && (() => { const k = sp(C.cta, 12); const typed = Array.from('저요 🙋').slice(0, Math.floor(interpolate(t, [C.cta + .5, C.cta + 1.1], [0, 4], clamp))).join('');
        return <div style={{position: 'absolute', top: 1030, left: 90, right: 90, transform: `scale(${k})`}}>
          <div style={{background: '#fff', borderRadius: 22, padding: '18px 24px', display: 'flex', alignItems: 'center', gap: 18, boxShadow: '0 16px 34px rgba(0,0,0,.35)'}}>
            <div style={{width: 64, height: 64, borderRadius: 32, background: 'linear-gradient(135deg,#F7C66B,#E58FA0)'}} />
            <div style={{fontFamily: PRE, fontWeight: 800, fontSize: 46, color: INK}}>{typed}<span style={{opacity: Array.from(typed).length < 4 ? 1 : 0}}>|</span></div>
            <div style={{marginLeft: 'auto', fontSize: 44, color: RED}}>♥</div></div>
          {t >= C.guide && <div style={{marginTop: 18, textAlign: 'center', transform: `scale(${sp(C.guide, 9)})`}}>
            <span style={{fontFamily: HEAD, fontSize: 50, color: '#fff', background: NAVY, borderRadius: 14, padding: '8px 26px'}}>📩 입학 안내서 보내 드려요</span></div>}
        </div>; })()}

      {/* captions: white sticker bar */}
      {cap && t >= C.check[0] && (() => { const lines = cap.text.split('\n');
        return <div key={cap.s} style={{position: 'absolute', left: 60, right: 60, top: 1450 - (lines.length * 58 + 26), display: 'flex', justifyContent: 'center'}}>
          <div style={{background: 'rgba(255,255,255,.95)', borderRadius: 12, padding: '10px 22px', textAlign: 'center', boxShadow: '0 6px 16px rgba(0,0,0,.25)'}}>
            {lines.map((l, i) => <div key={i} style={{fontFamily: PRE, fontWeight: 800, fontSize: 42, lineHeight: '58px', color: INK}}>{l}</div>)}</div></div>; })()}
    </AbsoluteFill>
  );
};
