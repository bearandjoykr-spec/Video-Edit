// 부모 버전 표현 reel (Joy, 18 Dec 2026). Joy's 1기 caption style (from MomEnglish.tsx). Hook first: "we made a parents' version",
// with the real list image; then her three points (speak even when wrong, love copying, hear the right sentence again) with handwritten English
// cards for the kids' and teacher's lines; every pause squeezed out in cut.py. Text kept in y 300–1450, x 90–990.
import React, {useEffect, useState} from 'react';
import {AbsoluteFill, Easing, Img, Loop, OffthreadVideo, Sequence, continueRender, delayRender, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';

export const PA_FRAMES = Math.round(58.47 * 30);
const CAP = "'Do Hyeon', 'Noto Color Emoji', sans-serif";
const PAT = "'Patrick Hand', 'Noto Color Emoji', sans-serif";
const DODUM = "'Gowun Dodum', 'Noto Color Emoji', sans-serif";
const KAKAO = "'Pretendard', 'Apple SD Gothic Neo', 'Noto Color Emoji', sans-serif";
const KEY = '#FFE38A', PINK = '#FFC9E4', LILAC = '#DCCBFF', MINT = '#C8F5C4', WHITE = '#FFFFFF', SKY = '#CFE3F5', INK = '#232036';
const SHADOW = '0 0 3px rgba(0,0,0,.95), 0 2px 6px rgba(0,0,0,.85), 0 4px 16px rgba(0,0,0,.45)';
const clamp = {extrapolateLeft: 'clamp' as const, extrapolateRight: 'clamp' as const};
const useFonts = () => {
  const [h] = useState(() => delayRender('fonts'));
  useEffect(() => {
    const f = (n: string, file: string, d?: FontFaceDescriptors) => new FontFace(n, `url(${staticFile('fonts/' + file)})`, d).load();
    Promise.all([f('Do Hyeon', 'DoHyeon-Regular.ttf'), f('Patrick Hand', 'PatrickHand.ttf'), f('Gowun Dodum', 'GowunDodum-Regular.ttf'),
      f('Pretendard', 'Pretendard-SemiBold.woff2'), f('Noto Color Emoji', 'Yq6P-KqIXTD0t4D9z1ESnKM3-HpFab4.ttf')])
      .then((fs) => { fs.forEach((x) => document.fonts.add(x)); continueRender(h); }).catch(() => continueRender(h));
  }, [h]);
};

// [start, end, text, second-line start?, style]. [..] keyword. chip = label box; aside = small pink line above; cam in = push-in.
type Sty = {chip?: [string, string]; aside?: string; cam?: 'in' | 'out'; big?: boolean};
const CAPS: [number, number, string, number | null, Sty?][] = [
  [2.5, 5.1, '영국인 원어민 선생님과 함께\n집에서 바로 쓰는 [부모 버전 표현]!', 2.5],
  [5.18, 6.68, '[한글 발음]까지 넣었어요', null, {chip: ['🇬🇧 한글 발음 포함', LILAC]}],
  [6.73, 9.6, '영어 잘하는 아이는\n[파닉스] 먼저 뗀 아이가 아니었어요', 7.41, {cam: 'in'}],
  [9.64, 13.95, '영유 담임할 때 첫 달이면 티가 났는데\n공통점이 [딱 세 가지] 있었어요', 11.88, {chip: ['영유 담임 시절 👩‍🏫', PINK]}],
  [14.04, 15.58, '[틀려도] 말하는 아이', null, {chip: ['첫째 ☝️', MINT], big: true}],
  [17.07, 19.95, '문법은 엉망인데\n[매일매일] 말해요', 17.73, {aside: '(그래도 괜찮아요)'}],
  [20.0, 21.95, '결국 그런 아이가\n[제일 빨리] 늘어요', 20.66, {cam: 'in'}],
  [22.0, 23.72, '[따라 하는 걸] 좋아하는 아이', null, {chip: ['둘째 ✌️', SKY], big: true}],
  [23.77, 27.95, '제가 [Line up, please!] 하면\n쉬는 시간에 친구들한테 똑같이', 26.0],
  [28.05, 31.05, '"라인업, 라인업, [라인업 플리즈~]"\n이야기하는 아이들이에요', 29.92, {aside: '(쉬는 시간 🤭)'}],
  [31.11, 33.4, '뜻은 다 몰라도\n[소리부터] 따라 해요', 31.85],
  [33.5, 35.75, '[바른 문장]을 한 번 더 들은 아이', null, {chip: ['셋째 🤟', PINK], big: true}],
  [35.83, 40.75, '교사일 때 저는 아이가 틀리게 말해도\n["그렇게 말하면 안 돼"] 하지 않았어요', 38.4],
  [40.8, 43.95, '아이가 [I go bathroom] 하면', null],
  [44.0, 48.65, '바른 문장으로\n[다시] 말해 줬어요', 46.54],
  [48.72, 52.3, '아이는 [주눅 들지 않고]\n맞는 문장은 귀에 남아요', 50.35],
  [52.35, 54.45, '[집에서도] 똑같이\n해 주시면 돼요', 52.86, {cam: 'in'}],
  [54.5, 56.6, '댓글에 [이모지] 남겨 주세요\n보내 드릴게요!', 55.9, {chip: ['💬 댓글 이벤트', PINK]}],
  [56.64, 57.71, '그럼 내일 만나요', null],
  [57.71, 58.47, '안녕! 👋', null],
];
// handwritten English: [from, to, text, colour, side, small Korean]
const HAND: [number, number, string, string, 'l' | 'r', string][] = [
  [15.6, 17.05, 'Teacher,\nI go bathroom!', '#C2410C', 'l', '🙋 영유 아이'],
  [24.06, 27.95, 'Line up,\nplease!', '#1D4ED8', 'r', '👩‍🏫 선생님'],
  [28.05, 31.05, 'Line up!', '#BE185D', 'l', ''], [28.51, 31.05, 'Line up!', '#047857', 'r', ''], [29.02, 31.05, 'Line up,\nplease!', '#6D28D9', 'l', '🧒 친구한테'],
  [41.54, 48.65, 'I go bathroom.', '#B91C1C', 'l', '❌ 아이'],
  [44.22, 48.65, 'Oh, you need\nthe bathroom?\nOff you go!', '#047857', 'r', '⭕ 선생님'],
];
const BGS: [number, number, string, number][] = [[0, 9.62, '4549', 22], [9.62, 35.8, '36046', 38.4], [35.8, 52.33, '5940', 37], [52.33, 59, '8833', 22.2]];
const IMG: [number, number][] = [[0.15, 6.68], [54.5, 58.2]];   // the real phrase-list image (Joy: put the image in the video)
const Line: React.FC<{text: string; size: number}> = ({text, size}) => (
  <div style={{whiteSpace: 'nowrap'}}>{text.split(/(\[[^\]]+\])/).filter(Boolean).map((p, i) => p.startsWith('[')
    ? <span key={i} style={{color: KEY, fontSize: size * 1.3}}>{p.slice(1, -1)}</span> : <span key={i} style={{color: WHITE}}>{p}</span>)}</div>);

export const ParentReel: React.FC = () => {
  useFonts();
  const frame = useCurrentFrame(); const {fps} = useVideoConfig(); const t = frame / fps;
  const sp = (s: number, d = 12, st = 200) => spring({frame: Math.round((t - s) * fps), fps, config: {damping: d, stiffness: st, mass: .6}});
  const ease = Easing.inOut(Easing.cubic);
  let zoom = 1, pull = 0;
  CAPS.forEach(([s, e, , , st]) => { if (!st?.cam) return; const a = Math.min(.45, (e - s) / 3);
    const k = interpolate(t, [s, s + a, e - a, e], [0, 1, 1, 0], {...clamp, easing: ease}); if (st.cam === 'in') zoom = Math.max(zoom, 1 + .12 * k); else pull = Math.max(pull, k); });
  const ci = CAPS.findIndex(([s, e]) => t >= s && t < e); const cap = ci >= 0 ? CAPS[ci] : null;
  const ph = null as null | number[]; const chatOn = false;

  return (
    <AbsoluteFill style={{background: SKY, overflow: 'hidden'}}>
      {/* real backgrounds (Joy, 18 Dec: the wall looked boring): home for the hook, kindergarten classrooms for her 영유 stories, home again for "집에서도" */}
      {BGS.map(([a, b, id, len]) => { if (t < a - .35 || t >= b + .35) return null; const o = interpolate(t, [a - .35, a, b, b + .35], [0, 1, 1, 0], clamp);
        return <AbsoluteFill key={id} style={{opacity: a === 0 ? 1 : o}}><Sequence from={Math.round(Math.max(0, a - .35) * fps)} layout="none">
          <Loop durationInFrames={Math.round(len * fps)}><OffthreadVideo src={staticFile(`parent/bg_${id}.mp4`)} muted style={{width: '100%', height: '100%', objectFit: 'cover', filter: 'brightness(.95)'}} /></Loop>
        </Sequence></AbsoluteFill>; })}
      {/* Joy, cut out, white sticker band; push-ins move her only */}
      <AbsoluteFill style={{transform: `scale(${zoom})`, transformOrigin: '50% 42%'}}>
        <OffthreadVideo src={staticFile('parent/joy_fixed.webm')} transparent muted style={{width: '100%', height: '100%',
          filter: 'drop-shadow(5px 0 0 #fff) drop-shadow(-5px 0 0 #fff) drop-shadow(0 5px 0 #fff) drop-shadow(0 -5px 0 #fff) drop-shadow(0 14px 30px rgba(0,0,0,.4))'}} />
      </AbsoluteFill>

      {/* handwritten English lines */}
      {HAND.map(([a, b, txt, col, side, ko], i) => { if (t < a || t >= b) return null; const k = sp(a, 11, 220); const left = side === 'l';
        const stack = HAND.filter(([a2, b2, , , s2], j) => j < i && s2 === side && a2 <= t && t < b2).length;
        return <div key={i} style={{position: 'absolute', top: 360 + stack * 210, [left ? 'left' : 'right']: 90, width: 360, textAlign: left ? 'left' : 'right',
          opacity: Math.min(1, k * 1.6) * interpolate(t, [b - .25, b], [1, 0], clamp), transform: `translateY(${(1 - k) * 24}px) rotate(${(left ? -1 : 1) * (3 + (i % 3))}deg) scale(${.8 + .2 * k})`,
          transformOrigin: left ? '0% 50%' : '100% 50%'}}>
          {ko && <div style={{fontFamily: CAP, fontSize: 32, color: INK, background: 'rgba(255,255,255,.85)', padding: '0 10px', borderRadius: 8, display: 'inline-block', marginBottom: 4}}>{ko}</div>}
          <div style={{fontFamily: PAT, fontSize: 68, lineHeight: .98, color: col, whiteSpace: 'pre-line', textShadow: '0 0 3px #fff, 0 0 3px #fff, 0 0 6px #fff, 0 4px 12px rgba(0,0,0,.25)',
            textDecoration: ko.startsWith('❌') ? 'line-through' : 'none', textDecorationColor: '#FF5A5F', textDecorationThickness: 3}}>{txt}</div></div>; })}

      {/* the phrase-list image */}
      {IMG.map(([a, b], i) => t >= a && t < b && (() => { const k = sp(a, 12, 190) * interpolate(t, [b - .3, b], [1, 0], clamp);
        return <div key={i} style={{position: 'absolute', left: 90, top: 330, opacity: Math.min(1, k * 1.5), transform: `rotate(${-5 * k}deg) scale(${.7 + .3 * k})`, transformOrigin: '0% 0%'}}>
          <Img src={staticFile('parent/list.jpg')} style={{width: 290, borderRadius: 18, border: '5px solid #fff', boxShadow: '0 14px 30px rgba(0,0,0,.4)', display: 'block'}} />
          <span style={{position: 'absolute', right: -30, top: -22, fontFamily: CAP, fontSize: 34, color: INK, background: KEY, padding: '3px 14px', borderRadius: 10,
            transform: `rotate(8deg) scale(${sp(a + .5, 9, 260)})`, boxShadow: '0 8px 18px rgba(0,0,0,.35)'}}>🎁 무료</span></div>; })())}

      {/* cover / hook title: big, readable from the profile grid */}
      {t < 2.55 && <div style={{position: 'absolute', left: 90, right: 90, top: 1010, textAlign: 'center', fontFamily: CAP, color: WHITE, textShadow: SHADOW, letterSpacing: -3,
        opacity: interpolate(t, [2.3, 2.55], [1, 0], clamp)}}>
        <span style={{display: 'inline-block', fontSize: 56, color: INK, background: LILAC, padding: '2px 22px', borderRadius: 8, textShadow: 'none'}}>🇬🇧 원어민 × 영유 선생님 🎁</span>
        <div style={{fontSize: 112, lineHeight: 1.1, marginTop: 16}}>집에서 바로 쓰는</div>
        <div style={{fontSize: 150, lineHeight: 1.02}}><span style={{color: KEY}}>부모 영어</span> 🏠</div></div>}

      {/* captions (1기 style) */}
      {cap && cap[2] && !(t < 2.55) && (() => { const [s, , text, l2, st = {}] = cap; const lines = text.split('\n'); const narrow = !!ph;
        const avail = narrow ? 650 - 30 - 90 : 1080 - 180;
        const units = (l: string) => l.split(/(\[[^\]]+\])/).filter(Boolean).reduce((u, p) => { const w = Array.from(p.replace(/[[\]]/g, '')).reduce((n, ch) => n + (/[ㄱ-힝]/.test(ch) ? 1 : .5), 0); return u + (p.startsWith('[') ? w * 1.3 : w); }, 0);
        const size = Math.min(st.big ? 80 : narrow ? 54 : 64, avail / (Math.max(...lines.map(units)) * .86)); const k = sp(s, 16, 260);
        const h = lines.length * size * 1.45 + (st.aside ? 54 : 0) + (st.chip ? 76 : 0);
        return <div key={s} style={{position: 'absolute', left: 90, right: narrow ? 460 : 90, top: Math.min(1440 - h, st.big ? 900 : 1060), textAlign: 'center', fontFamily: CAP,
          letterSpacing: -1.5, textShadow: SHADOW, opacity: Math.min(1, k * 1.6), transform: `translateY(${(1 - k) * 8}px)`}}>
          {st.chip && <div style={{marginBottom: 14}}><span style={{display: 'inline-block', fontFamily: CAP, fontSize: st.big ? 52 : 44, color: INK, background: st.chip[1], padding: '2px 18px',
            borderRadius: 6, textShadow: 'none', transform: `scale(${sp(s, 10, 240)})`}}>{st.chip[0]}</span></div>}
          {st.aside && <div style={{fontFamily: DODUM, fontSize: Math.min(40, size * .7), color: PINK, WebkitTextStroke: '.6px currentColor', marginBottom: 6, whiteSpace: 'nowrap'}}>{st.aside}</div>}
          {lines.map((l, i) => { const show = i === 0 || !l2 || t >= l2; const lk = i > 0 && l2 ? sp(l2, 14, 260) : 1;
            return <div key={i} style={{fontSize: size, lineHeight: 1.22, visibility: show ? 'visible' : 'hidden', opacity: Math.min(1, lk * 1.6), transform: `translateY(${(1 - lk) * 10}px)`}}>
              <Line text={l} size={size} /></div>; })}
        </div>; })()}
    </AbsoluteFill>
  );
};
