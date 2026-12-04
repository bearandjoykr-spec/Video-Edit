// "2027 성인 영유 모집" (Joy, 4 Dec 2026), no DAY chip. Caption-led edit in the style of Joy's reference reels (forestofheedo):
// tall condensed type (Do Hyeon), white lines with a soft shadow, keywords bigger in mint, small mint "(aside)" lines,
// little label chips (mint / pink), centred on her chest — but larger than the reference. Camera keyframes (Joy):
// the frame pulls back onto an olive paper border on worry/thinking lines, and pushes in on emphasis. The "어른이 영유" blocks
// she liked stay. Teachers: "Mark 🇬🇧", "Joy 🇰🇷". All text in y 300–1450.
import React, {useEffect, useState} from 'react';
import {AbsoluteFill, Easing, OffthreadVideo, continueRender, delayRender, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
import plan from './adult.json';

const CAP = "'Do Hyeon', 'Noto Color Emoji', sans-serif";
const HEAD = "'Black Han Sans', 'Do Hyeon', 'Noto Color Emoji', sans-serif";
const MINT = '#C8F5C4', PINK = '#F8C8E6', WHITE = '#FFFFFF';
const PAL = ['#F28B82', '#FBBC04', '#81C995', '#78A9FF', '#C58AF9'];
const clamp = {extrapolateLeft: 'clamp' as const, extrapolateRight: 'clamp' as const};
const useFonts = () => {
  const [h] = useState(() => delayRender('fonts'));
  useEffect(() => {
    Promise.all([new FontFace('Do Hyeon', `url(${staticFile('fonts/DoHyeon-Regular.ttf')})`).load(), new FontFace('Black Han Sans', `url(${staticFile('fonts/BlackHanSans-Regular.ttf')})`).load(),
      new FontFace('Noto Color Emoji', `url(${staticFile('fonts/Yq6P-KqIXTD0t4D9z1ESnKM3-HpFab4.ttf')})`).load()])
      .then((fs) => { fs.forEach((x) => document.fonts.add(x)); continueRender(h); }).catch(() => continueRender(h));
  }, [h]);
};
const C = plan.c;

// one styled caption per spoken line (same order as plan.caps). In `t`, [..] = keyword (mint, bigger); `aside` = small mint (…) line above;
// `chip` = a little label box above. `cam`: 'out' pulls back (thinking), 'in' pushes in (emphasis).
type Sty = {t: string; aside?: string; chip?: [string, string]; cam?: 'in' | 'out'; big?: boolean};
const S: Sty[] = [
  {t: '[2027 성인 영유]\n모집합니다', chip: ['1기 모집', PINK], big: true, cam: 'in'},
  {t: '새해 목표 1번이\n[3년째 영어다]', chip: ['체크 1', MINT]},
  {t: '"How are you?"에 할 수 있는 말이\n["I\'m fine"]뿐이다', chip: ['체크 2', MINT]},
  {t: '여행 가면 주문은\n[번역기]가 한다', chip: ['체크 3', MINT], aside: '(메뉴판에 손가락만 콕콕)'},
  {t: '혹시… [나]라고 생각하는 분\n계신가요?', aside: '(뜨끔)', cam: 'out'},
  {t: '[맞아요.]'},
  {t: '그래서 [만들었습니다]'},
  {t: '어른이들을 위한 영유!', cam: 'in'},
  {t: '영유 다니는 [일곱 살]은\n왜 영어를 잘할까요?', cam: 'out'},
  {t: '아침 [9시]부터 [3시]까지\n[영어만] 듣거든요'},
  {t: '사실 우리는 그게\n[어렵잖아요]', aside: '(출근해야 하니까…)', cam: 'out'},
  {t: '그래서 [영유의 하루]를 통째로\n어른이들의 일과에 넣었어요'},
  {t: '필요한 건\n[딱 하나]예요', chip: ['딱 하나!', PINK]},
  {t: '틀려도\n[부끄러워하지 않고]'},
  {t: '열정을 갖고\n[킵고잉] 하는 사람!', aside: '(Keep going!)', cam: 'in'},
  {t: '교육 경력 [20년]의\n영국인 마크쌤', chip: ['Mark 🇬🇧', MINT]},
  {t: '그리고 [영유 강사] 출신인 제가\n여러분의 [담임]이 될 거예요', chip: ['Joy 🇰🇷', PINK]},
  {t: '하루 [커피 한 잔] 값으로\n다니는 영유 ☕'},
  {t: '한 명 한 명 챙기기 위해\n1기는 [딱 12명]만 받아요', cam: 'in'},
  {t: '[2027년 1월] 개강이 목표지만'},
  {t: '12명이 모이면\n[이번 달에 바로] 시작해요', cam: 'in'},
  {t: '위에서 하나라도 해당되면\n댓글에 ["저요"] 남겨 주세요', chip: ['댓글', PINK]},
  {t: '[입학 안내서] 보내 드릴게요!'},
  {t: '안녕! 👋'},
];
const SHADOW = '0 0 3px rgba(0,0,0,.95), 0 2px 6px rgba(0,0,0,.85), 0 4px 16px rgba(0,0,0,.45)';

const Line: React.FC<{text: string; size: number}> = ({text, size}) => {
  const parts = text.split(/(\[[^\]]+\])/).filter(Boolean);
  return <div style={{whiteSpace: 'nowrap'}}>{parts.map((p, i) => p.startsWith('[')
    ? <span key={i} style={{color: MINT, fontSize: size * 1.38, verticalAlign: 'baseline'}}>{p.slice(1, -1)}</span>
    : <span key={i} style={{color: WHITE}}>{p}</span>)}</div>;
};

export const AdultYeongyu: React.FC = () => {
  useFonts();
  const frame = useCurrentFrame(); const {fps} = useVideoConfig(); const t = frame / fps;
  const sp = (s: number, d = 12, st = 200) => spring({frame: Math.round((t - s) * fps), fps, config: {damping: d, stiffness: st, mass: .6}});
  const caps = plan.caps; const ci = caps.findIndex((c) => t >= c.s && t < c.e); const cap = ci >= 0 ? caps[ci] : null; const sty = ci >= 0 ? S[ci] : null;

  // camera keyframes: ease into the line's move, hold, ease back before the next line starts
  const ease = Easing.inOut(Easing.cubic);
  let zoom = 1, pull = 0;
  caps.forEach((c, i) => { const cm = S[i]?.cam; if (!cm) return; const a = Math.min(.45, (c.e - c.s) / 3);
    const k = interpolate(t, [c.s, c.s + a, c.e - a, c.e], [0, 1, 1, 0], {...clamp, easing: ease});
    if (cm === 'in') zoom = Math.max(zoom, 1 + .14 * k); else pull = Math.max(pull, k); });
  const scaleOut = 1 - .16 * pull;

  return (
    <AbsoluteFill style={{background: '#7F8A55', overflow: 'hidden'}}>
      {/* olive paper behind, seen when the frame pulls back */}
      <AbsoluteFill style={{backgroundImage: `url(${staticFile('paper/tex-mulberry.png')})`, backgroundSize: '700px', mixBlendMode: 'overlay', opacity: .8}} />
      <AbsoluteFill style={{transform: `scale(${scaleOut * zoom})`, transformOrigin: '50% 40%', borderRadius: 34 * pull, overflow: 'hidden',
        boxShadow: pull > .01 ? `0 30px 60px rgba(0,0,0,${.35 * pull})` : undefined}}>
        <OffthreadVideo src={staticFile('adult/main.mp4')} style={{width: '100%', height: '100%', objectFit: 'cover'}} />
      </AbsoluteFill>

      {/* 어른이 영유 blocks (Joy liked these) */}
      {t >= C.made - .05 && t < C.seven && <div style={{position: 'absolute', top: 960, left: 0, right: 0, display: 'flex', justifyContent: 'center', gap: 14,
        opacity: interpolate(t, [C.seven - .2, C.seven], [1, 0], clamp)}}>
        {Array.from('어른이영유').map((ch, i) => { const k = sp(C.made + .08 * i, 9, 220);
          return <div key={i} style={{width: 150, height: 150, borderRadius: 24, background: PAL[i], display: 'flex', alignItems: 'center', justifyContent: 'center', fontFamily: HEAD, fontSize: 104,
            color: '#fff', textShadow: '0 4px 0 rgba(0,0,0,.18)', boxShadow: '0 12px 24px rgba(0,0,0,.3)', marginLeft: i === 3 ? 26 : 0,
            transform: `translateY(${(1 - k) * -220 + Math.sin(t * 2 + i) * 3}px) rotate(${[-6, 4, -3, 5, -4][i] * k}deg)`}}>{ch}</div>; })}
      </div>}

      {/* captions */}
      {cap && sty && (() => { const lines = sty.t.split('\n'); const size = sty.big ? 78 : 62; const k = sp(cap.s, 16, 260);
        const blocks = ci === 7;                                   // under the 어른이 영유 blocks the caption sits lower
        const h = lines.length * size * 1.5 + (sty.aside ? 52 : 0) + (sty.chip ? 74 : 0);
        return <div key={cap.s} style={{position: 'absolute', left: 30, right: 30, top: blocks ? 1170 : Math.min(1450 - h, 1040), textAlign: 'center', fontFamily: CAP,
          letterSpacing: -1.5, textShadow: SHADOW, opacity: Math.min(1, k * 1.6), transform: `translateY(${(1 - k) * 8}px)`}}>
          {sty.chip && <div style={{marginBottom: 14}}><span style={{display: 'inline-block', fontFamily: CAP, fontSize: 44, color: '#1E2A22', background: sty.chip[1], padding: '2px 16px',
            textShadow: 'none', transform: `scale(${sp(cap.s, 10, 240)})`}}>{sty.chip[0]}</span></div>}
          {sty.aside && <div style={{fontSize: 40, color: MINT, marginBottom: 4}}>{sty.aside}</div>}
          {lines.map((l, i) => <div key={i} style={{fontSize: size, lineHeight: 1.22}}><Line text={l} size={size} /></div>)}
        </div>; })()}
    </AbsoluteFill>
  );
};
