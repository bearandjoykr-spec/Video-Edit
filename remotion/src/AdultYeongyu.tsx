// "2027 성인 영유 모집" (Joy, 4 Dec 2026), no DAY chip. Joy liked only the "어른이 영유" colour blocks and found the rest
// (white notice cards, stamps, UI panels) generic, so the whole reel now speaks in that one language: chunky pastel toy blocks
// that drop and bounce, a few pastel pills, round Jua type. No white cards. Teachers are "Mark 🇬🇧" and "Joy 🇰🇷" (Joy, 4 Dec).
// Joy's footage full frame (pauses trimmed); graphics on her chest/hands area, captions below them, all in y 300–1450.
import React, {useEffect, useState} from 'react';
import {AbsoluteFill, Img, OffthreadVideo, continueRender, delayRender, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
import plan from './adult.json';

const HEAD = "'Black Han Sans', 'Jua', 'Noto Color Emoji', sans-serif";
const ROUND = "'Jua', 'Pretendard', 'Noto Color Emoji', sans-serif";
const PAL = ['#F28B82', '#FBBC04', '#81C995', '#78A9FF', '#C58AF9', '#FF9E80'];
const clamp = {extrapolateLeft: 'clamp' as const, extrapolateRight: 'clamp' as const};
const useFonts = () => {
  const [h] = useState(() => delayRender('fonts'));
  useEffect(() => {
    Promise.all([new FontFace('Black Han Sans', `url(${staticFile('fonts/BlackHanSans-Regular.ttf')})`).load(), new FontFace('Jua', `url(${staticFile('fonts/Jua-Regular.ttf')})`).load(),
      new FontFace('Pretendard', `url(${staticFile('fonts/Pretendard-ExtraBold.woff2')})`, {weight: '800'}).load(),
      new FontFace('Noto Color Emoji', `url(${staticFile('fonts/Yq6P-KqIXTD0t4D9z1ESnKM3-HpFab4.ttf')})`).load()])
      .then((fs) => { fs.forEach((x) => document.fonts.add(x)); continueRender(h); }).catch(() => continueRender(h));
  }, [h]);
};
const C = plan.c;

export const AdultYeongyu: React.FC = () => {
  useFonts();
  const frame = useCurrentFrame(); const {fps} = useVideoConfig(); const t = frame / fps;
  const sp = (s: number, d = 10, st = 220) => spring({frame: Math.round((t - s) * fps), fps, config: {damping: d, stiffness: st, mass: .6}});
  const out = (b: number) => interpolate(t, [b - .2, b], [1, 0], clamp);
  const cap = plan.caps.find((c) => t >= c.s && t < c.e);

  // a row of toy blocks, one syllable each, dropping in one after another
  const Blocks: React.FC<{text: string; at: number; until: number; top: number; size?: number; gapAt?: number[]; seed?: number}> = ({text, at, until, top, size = 150, gapAt = [], seed = 0}) => {
    if (t < at - .05 || t >= until) return null; const ch = Array.from(text);
    return <div style={{position: 'absolute', top, left: 0, right: 0, display: 'flex', justifyContent: 'center', gap: size * .09, opacity: out(until)}}>
      {ch.map((c, i) => { const k = sp(at + i * .08); const bob = Math.sin(t * 2.2 + i) * 3;
        return <div key={i} style={{width: size, height: size, borderRadius: size * .16, background: PAL[(i + seed) % PAL.length], display: 'flex', alignItems: 'center', justifyContent: 'center',
          fontFamily: HEAD, fontSize: size * .68, color: '#fff', textShadow: '0 4px 0 rgba(0,0,0,.18)', boxShadow: `0 ${size * .08}px ${size * .16}px rgba(0,0,0,.3)`,
          marginLeft: gapAt.includes(i) ? size * .2 : 0, transform: `translateY(${(1 - k) * -260 + bob}px) rotate(${[-6, 4, -3, 5, -4, 3, -5, 4][(i + seed) % 8] * k}deg)`}}>{c}</div>; })}
    </div>;
  };
  // a pastel pill that bounces in
  const Pill: React.FC<{at: number; until: number; top: number; color: string; children: React.ReactNode; size?: number; rot?: number}> = ({at, until, top, color, children, size = 48, rot = -2}) => {
    if (t < at - .05 || t >= until) return null; const k = sp(at);
    return <div style={{position: 'absolute', top, left: 0, right: 0, textAlign: 'center', opacity: out(until)}}>
      <span style={{display: 'inline-block', fontFamily: ROUND, fontSize: size, color: '#fff', background: color, borderRadius: 999, padding: `${size * .2}px ${size * .6}px`,
        boxShadow: '0 10px 20px rgba(0,0,0,.28)', textShadow: '0 2px 0 rgba(0,0,0,.15)', transform: `scale(${k}) rotate(${rot}deg)`}}>{children}</span></div>;
  };

  return (
    <AbsoluteFill style={{background: '#000'}}>
      <OffthreadVideo src={staticFile('adult/main.mp4')} style={{width: '100%', height: '100%', objectFit: 'cover'}} />
      <AbsoluteFill style={{background: 'linear-gradient(180deg, rgba(0,0,0,.2) 0%, rgba(0,0,0,0) 20%, rgba(0,0,0,0) 55%, rgba(0,0,0,.35) 100%)'}} />

      {/* hook */}
      <Blocks text="성인영유" at={.05} until={C.check[0]} top={1000} size={160} gapAt={[2]} />
      <Pill at={.45} until={C.check[0]} top={1190} color="#E0392B" size={56} rot={-4}>2027 모집 ✋</Pill>

      {/* checklist: three pastel pills, each ticked */}
      {['새해 목표 1번 = 3년째 영어', '"How are you?" → "I\'m fine"', '주문은 번역기가 👀'].map((x, i) => (
        <Pill key={i} at={C.check[i]} until={C.made} top={1000 + i * 92} color={PAL[[3, 0, 2][i]]} size={40} rot={[-2, 1.5, -1][i]}>✔ {x}</Pill>))}
      <Pill at={C.me} until={C.made} top={1290} color="#C58AF9" size={44} rot={4}>혹시… 나? 🙋</Pill>

      {/* 어른이 영유 (Joy liked this one) */}
      <Blocks text="어른이영유" at={C.made} until={C.clock} top={1060} gapAt={[3]} />

      {/* 9 to 3 */}
      <Blocks text="9→3" at={C.clock} until={C.day} top={1010} size={150} seed={3} />
      <Pill at={C.clock + .5} until={C.day} top={1190} color="#78A9FF" size={44}>하루 종일 ENGLISH ONLY 🇬🇧</Pill>

      {/* the whole day, into adult routines */}
      <Blocks text="🏫→📱" at={C.day} until={C.one} top={1030} size={150} seed={1} />
      <Pill at={C.day + .6} until={C.one} top={1210} color="#FF9E80" size={44}>영유의 하루를 어른이 일과 속으로</Pill>

      {/* keep going */}
      <Pill at={C.one} until={C.mark} top={1000} color="#81C995" size={42}>필요한 건 딱 하나 ☝️</Pill>
      <Blocks text="KEEP" at={C.keep - .2} until={C.mark} top={1090} size={120} seed={2} />
      <Blocks text="GOING" at={C.keep + .1} until={C.mark} top={1225} size={120} seed={4} />

      {/* teachers: Mark 🇬🇧, Joy 🇰🇷 */}
      {t >= C.mark - .05 && t < C.coffee && <div style={{position: 'absolute', top: 1020, left: 0, right: 0, display: 'flex', justifyContent: 'center', gap: 30, opacity: out(C.coffee)}}>
        {([['brand/mark-avatar.png', 'Mark 🇬🇧', '교육 경력 20년', C.mark, '#78A9FF'], ['brand/joy-avatar.png', 'Joy 🇰🇷', '영유 강사 출신 · 담임', C.joy, '#F28B82']] as [string, string, string, number, string][]).map(([img, name, sub, at, col], i) => {
          if (t < at) return null; const k = sp(at);
          return <div key={i} style={{width: 430, borderRadius: 30, background: col, padding: '18px 20px', display: 'flex', gap: 16, alignItems: 'center', boxShadow: '0 14px 26px rgba(0,0,0,.3)',
            transform: `translateY(${(1 - k) * -200}px) rotate(${i ? 3 : -3}deg)`}}>
            <Img src={staticFile(img)} style={{width: 110, height: 110, borderRadius: 55, objectFit: 'cover', border: '5px solid #fff'}} />
            <div style={{color: '#fff', textShadow: '0 2px 0 rgba(0,0,0,.15)'}}><div style={{fontFamily: HEAD, fontSize: 52}}>{name}</div>
              <div style={{fontFamily: ROUND, fontSize: 30, whiteSpace: 'nowrap'}}>{sub}</div></div></div>; })}
      </div>}

      {/* a coffee a day */}
      <Blocks text="☕=1일" at={C.coffee} until={C.seats - .3} top={1030} size={140} seed={1} />

      {/* class 1: 12 seats */}
      {t >= C.seats - .35 && t < C.jan && <div style={{position: 'absolute', top: 1000, left: 150, right: 150, display: 'grid', gridTemplateColumns: 'repeat(6, 1fr)', gap: 14, opacity: out(C.jan)}}>
        {Array.from({length: 12}, (_, i) => { const k = sp(C.seats - .3 + i * .07);
          return <div key={i} style={{height: 104, borderRadius: 18, background: PAL[i % PAL.length], display: 'flex', alignItems: 'center', justifyContent: 'center', fontFamily: HEAD, fontSize: 56,
            color: '#fff', boxShadow: '0 8px 14px rgba(0,0,0,.28)', transform: `translateY(${(1 - k) * -200}px) rotate(${(i % 3 - 1) * 4 * k}deg)`}}>{i + 1}</div>; })}
      </div>}
      <Pill at={C.seats + .5} until={C.jan} top={1250} color="#E0392B" size={44}>1기는 딱 12명!</Pill>

      {/* January 2027, or this month */}
      <Blocks text="27.01" at={C.jan} until={C.cta} top={1010} size={130} seed={3} />
      <Pill at={C.now + .4} until={C.cta} top={1180} color="#81C995" size={44} rot={3}>12명 모이면 이번 달 바로 시작! 🚀</Pill>

      {/* CTA */}
      <Blocks text="저요🙋" at={C.cta + .2} until={C.bye + 2} top={1010} size={150} seed={0} />
      <Pill at={C.guide} until={C.bye + 2} top={1200} color="#78A9FF" size={46}>📩 입학 안내서 보내 드려요</Pill>

      {/* captions: round type, white with a soft dark edge, under the graphics */}
      {cap && t >= C.check[0] && (() => { const lines = cap.text.split('\n');
        return <div key={cap.s} style={{position: 'absolute', left: 60, right: 60, top: 1450 - lines.length * 58, textAlign: 'center'}}>
          {lines.map((l, i) => <div key={i} style={{fontFamily: ROUND, fontSize: 46, lineHeight: '58px', color: '#fff',
            textShadow: '0 0 6px rgba(0,0,0,.9), 0 3px 10px rgba(0,0,0,.8), 2px 2px 0 rgba(0,0,0,.6)'}}>{l}</div>)}</div>; })()}
    </AbsoluteFill>
  );
};
