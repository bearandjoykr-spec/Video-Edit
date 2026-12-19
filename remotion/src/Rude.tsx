// Rude English Phrases (Mark, 19 Dec 2026). Joy: Mark's face looked too big — he is cut out and shown smaller at the bottom; behind him a
// chalkboard shows the rude phrase first (in chalk), then it is crossed out and the polite line Mark says appears in yellow chalk with Korean.
// The 성인 영유 bus drives in (engine + horn) when he says seats are selling fast. Chalk fonts: Gaegu (Korean) + Patrick Hand (English).
// Timings come from projects/2026-12-rude-phrases/segments.json (cut.py). All text in y 300–1450, x 90–990.
import React, {useEffect, useState} from 'react';
import {AbsoluteFill, Img, OffthreadVideo, continueRender, delayRender, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
import SEG from './rude_segments.json';   // copy of projects/2026-12-rude-phrases/segments.json (cut.py)

export const RU_FRAMES = Math.round(SEG.end * 30);
export const CAP = "'Do Hyeon', 'Noto Color Emoji', sans-serif";
export const PAT = "'Patrick Hand', 'Noto Color Emoji', sans-serif";
export const GAEGU = "'Gaegu', 'Noto Color Emoji', sans-serif";
export const CHALK = '#F4F1E8', YEL = '#FFE38A', PINK = '#FFB3C7', SKY = '#A8D8FF', RED = '#FF6B6B', INK = '#232036', MINT = '#C8F5C4', LILAC = '#DCCBFF';
export const chalk = '0 3px 0 rgba(0,0,0,.55), 0 0 3px rgba(0,0,0,.6), 0 0 14px rgba(0,0,0,.35)';   // dark edge so chalk text reads on the phone (Joy)
export const clamp = {extrapolateLeft: 'clamp' as const, extrapolateRight: 'clamp' as const};
export const useFonts = () => {
  const [h] = useState(() => delayRender('fonts'));
  useEffect(() => {
    const f = (n: string, file: string, d?: FontFaceDescriptors) => new FontFace(n, `url(${staticFile('fonts/' + file)})`, d).load();
    Promise.all([f('Do Hyeon', 'DoHyeon-Regular.ttf'), f('Patrick Hand', 'PatrickHand.ttf'), f('Gaegu', 'Gaegu-Bold.ttf', {weight: '700'}),
      f('Noto Color Emoji', 'Yq6P-KqIXTD0t4D9z1ESnKM3-HpFab4.ttf')])
      .then((fs) => { fs.forEach((x) => document.fonts.add(x)); continueRender(h); }).catch(() => continueRender(h));
  }, [h]);
};
const B = SEG.beat as Record<string, number>, OUT = (SEG.outro as Record<string, number>)['0'];
// polite line reveal: when he says it, but never less than 0.7 s after the rude line (where he ran lines together)
const S = Object.fromEntries(Object.entries(SEG.say as Record<string, number>).map(([k, v]) => [k, Math.max(v, B[k] + .7)]));
const O = OUT - 51.57;   // outro times below were set on the first cut; shift with it
// [rude, its Korean feel, polite, Korean]
export const PH: [string, string, string, string][] = [
  ['I want coffee.', '커피 원해.', 'Could I have a coffee, please?', '커피 한 잔 주시겠어요?'],
  ['What?', '뭐?', 'Could you say that again, please?', '다시 한번 말씀해 주시겠어요?'],
  ['Move.', '비켜.', 'Excuse me, could I get past?', '실례합니다, 좀 지나가도 될까요?'],
  ['Give me that.', '그거 줘.', 'Could you pass that to me, please?', '그것 좀 건네주시겠어요?'],
  ["You're wrong.", '네가 틀렸어.', 'I see it a little differently.', '저는 조금 다르게 생각해요'],
  ['Calm down.', '진정해.', "I can see you're upset. Would you like to talk?", '속상해 보이네요. 얘기 좀 할까요?'],
  ["That's not my problem.", '내 알 바 아니야.', "I'm afraid I can't help with that.", '죄송하지만 그건 도와드리기 어려워요'],
  ['Hurry up.', '빨리 해.', 'We need to leave soon. Could you get ready, please?', '곧 나가야 해요. 준비해 줄래요?'],
  ["I don't care.", '상관없어. (관심 없어)', 'Either is fine with me.', '저는 둘 다 좋아요'],
  ["That's boring.", '지루해.', "It's not really my thing.", '제 취향은 아니에요'],
];
// when you'd say it (shown with the number)
export const SIT = ['☕ 카페에서 주문할 때', '👂 잘 못 알아들었을 때', '🚶 사람 많은 곳을 지나갈 때', '🤲 물건을 받고 싶을 때', '💬 의견이 다를 때',
  '🫂 상대가 화났을 때', '🙏 도와줄 수 없을 때', '⏰ 서둘러야 할 때', '🤷 뭘 고를지 물을 때', '🎬 별로 안 끌릴 때'];
// talk lines on the board: [from, to, English, Korean ([..] = yellow)]
const TALK: [number, number, string, string][] = [
  [4.03, 10.75, 'If you use these three phrases in English, you might sound a bit rude without even realising it.', '이렇게 말하면\n[나도 모르게] 무례하게\n들릴 수 있어요'],
  [10.95, 14.0, "They're not always rude, but depending on the situation,", '항상 무례한 건 아니지만\n[상황에 따라]'],
  [14.0, 16.35, 'it can sound a little bit blunt.', '[퉁명스럽게] 들릴 수 있어요'],
  [16.45, B['0'] - .02, 'Here are 10 ways to sound more polite.', '더 [공손하게] 말하는 법\n10가지! 🇬🇧'],
  [OUT, O + 55.2, "Is there an English expression you'd like me to help you with?", '궁금한 영어 표현 있나요?'],
  [O + 55.2, O + 56.6, 'Comment below.', '[댓글]로 남겨 주세요! 💬'],
];
const HOOK: [number, string, string][] = [[0.0, 'I want coffee.', '커피 원해.'], [1.88, 'What?', '뭐?'], [2.62, 'Give me that.', '그거 줘.']];
const BUS: [number, number] = [O + 56.7, SEG.end];   // seats are selling fast … bye-bye

// estimated Gaegu width (em) of a line: Hangul ~.92, Latin/digits ~.5, spaces and punctuation ~.3
const emW = (l: string) => [...l.replace(/\[|\]/g, '')].reduce((a, c) => a + (/[가-힣]/.test(c) ? .92 : /[\s.,!?~()…]/.test(c) ? .3 : /\p{Extended_Pictographic}/u.test(c) ? 1.1 : .5), 0);
export const fit = (l: string, size: number, w = 880) => Math.min(size, Math.floor(w / Math.max(1, emW(l))));
const Ko: React.FC<{text: string; size: number}> = ({text, size}) => <>{text.split('\n').map((l, i) => <div key={i} style={{whiteSpace: 'nowrap', fontSize: fit(l, size)}}>{l.split(/(\[[^\]]+\])/).filter(Boolean).map((p, j) =>
  p.startsWith('[') ? <span key={j} style={{color: YEL}}>{p.slice(1, -1)}</span> : <span key={j}>{p}</span>)}</div>)}</>;
// English that lights up word by word over [s, e]
export const En: React.FC<{s: number; e: number; text: string; t: number; size: number; base?: string; on?: string}> = ({s, e, text, t, size, base = CHALK, on = YEL}) => {
  const w = text.split(' '); const d = Math.max(.4, e - s);
  return <div style={{fontFamily: PAT, fontSize: size, lineHeight: 1.08, textShadow: chalk, textWrap: 'balance', wordBreak: 'keep-all'} as React.CSSProperties}>{w.map((x, i) => <span key={i} style={{color: t >= s + d * i / w.length ? on : base}}>{x}{i < w.length - 1 ? ' ' : ''}</span>)}</div>;
};

export const Board: React.FC<{t: number}> = ({t}) => <>
      {/* chalkboard: green slate with chalk dust, wooden frame */}
      <AbsoluteFill style={{background: 'radial-gradient(ellipse at 30% 25%, rgba(255,255,255,.08), transparent 55%), radial-gradient(ellipse at 75% 60%, rgba(255,255,255,.06), transparent 50%), radial-gradient(ellipse at 50% 100%, rgba(0,0,0,.35), transparent 60%), #2E4A3C'}} />
      <AbsoluteFill style={{border: '34px solid #8B5E3C', boxShadow: 'inset 0 0 0 6px #6E4528, inset 0 0 60px rgba(0,0,0,.45)'}} />
      <svg style={{position: 'absolute', inset: 0, width: '100%', height: '100%', opacity: .16, mixBlendMode: 'screen'}}>
        <filter id="chalknoise"><feTurbulence type="fractalNoise" baseFrequency=".9" numOctaves="2" seed="3" /><feColorMatrix values="0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 .55 -.18" /></filter>
        <rect width="100%" height="100%" filter="url(#chalknoise)" /></svg>
      <svg style={{position: 'absolute', inset: 0, width: '100%', height: '100%', opacity: .1}}>
        <filter id="smudge"><feTurbulence type="fractalNoise" baseFrequency=".004 .012" numOctaves="3" seed="8" /><feColorMatrix values="0 0 0 0 1  0 0 0 0 1  0 0 0 0 1  0 0 0 1.4 -.55" /></filter>
        <rect width="100%" height="100%" filter="url(#smudge)" /></svg>
      <AbsoluteFill style={{background: 'radial-gradient(ellipse at 50% 45%, transparent 55%, rgba(0,0,0,.35))'}} />
      {/* chalk dust drifting */}
      {Array.from({length: 26}).map((_, i) => { const x = (i * 397) % 1000 + 40, y = ((i * 211) % 1500) + 200 - ((t * (8 + i % 5) * 6) % 1600);
        return <div key={i} style={{position: 'absolute', left: x, top: (y + 1700) % 1700 + 100, width: 3 + i % 3, height: 3 + i % 3, borderRadius: '50%', background: 'rgba(255,255,255,.16)'}} />; })}
</>;

export const Rude: React.FC = () => {
  useFonts();
  const frame = useCurrentFrame(); const {fps} = useVideoConfig(); const t = frame / fps;
  const sp = (s: number, d = 12, st = 200) => spring({frame: Math.round((t - s) * fps), fps, config: {damping: d, stiffness: st, mass: .6}});
  const k = PH.findIndex((_, i) => t >= B[String(i)] && t < (i < 9 ? B[String(i + 1)] : OUT));
  const talk = TALK.find(([a, b]) => t >= a && t < b);
  const bob = Math.sin(t * 2.2) * 3;
  const punch = Math.max(0, ...PH.map((_, i) => { const s0 = S[String(i)]; return interpolate(t, [s0, s0 + .25, s0 + 1.4, s0 + 1.8], [0, 1, 1, 0], clamp); }));
  const hit = Math.max(0, ...HOOK.map(([a]) => interpolate(t, [a, a + .25], [1, 0], clamp)));
  const shake = hit * Math.sin(t * 40) * 3;   // gentle bump, not a scary shake (Joy)
  // board change between phrases: an eraser sweep
  const sw = [...PH.map((_, i) => B[String(i)]), OUT, BUS[0]].map((b) => interpolate(t, [b - .2, b + .2], [0, 1], clamp)).find((v) => v > 0 && v < 1) ?? 0;

  return (
    <AbsoluteFill style={{overflow: 'hidden', background: '#2E4A3C'}}>
      <Board t={t} />
      {/* 1-10 progress, chalk dashes along the top */}
      {k >= 0 && <div style={{position: 'absolute', left: 150, right: 150, top: 310, display: 'flex', gap: 12}}>{PH.map((_, i) =>
        <div key={i} style={{flex: 1, height: 10, borderRadius: 5, background: i < k ? MINT : i === k ? YEL : 'rgba(244,241,232,.22)', transform: `scaleY(${i === k ? 1.3 : 1})`}} />)}</div>}
      {/* eraser sweep between boards */}
      {sw > 0 && <div style={{position: 'absolute', top: 300, height: 650, width: 420, left: -420 + sw * 1500, background: 'linear-gradient(90deg, transparent, rgba(220,230,220,.18) 40%, rgba(220,230,220,.28) 60%, transparent)', filter: 'blur(18px)'}} />}
      {/* chalk doodles */}

      {/* Mark in a photo frame pinned to the board (Joy, 19 Dec: the faded cut-out looked odd; the shot ends at his shoulders) */}
      <div style={{position: 'absolute', left: 215, width: 650, top: 1010, height: 720, transform: `translateX(${shake}px) rotate(-1.2deg) translateY(${bob}px)`,
        borderRadius: 30, border: '10px solid #FFFDF6', boxShadow: '0 22px 44px rgba(0,0,0,.5)', overflow: 'hidden', background: '#e9dcc4'}}>
        <OffthreadVideo src={staticFile('rude/main.mp4')} muted style={{width: '100%', height: '100%', objectFit: 'cover', objectPosition: '50% 48%',
          transform: `scale(${1 + .06 * punch})`, transformOrigin: '50% 40%'}} />
      </div>
      {[[195, 990, -28], [785, 985, 24]].map(([x, y, r], i) => <div key={i} style={{position: 'absolute', left: x, top: y, width: 120, height: 44, background: i ? 'rgba(255,201,228,.85)' : 'rgba(255,227,138,.85)',
        transform: `rotate(${r}deg)`, boxShadow: '0 3px 6px rgba(0,0,0,.2)'}} />)}

      {/* hook: each blunt line slammed big, one at a time, then the question */}
      {t < 4.0 && (() => { const i = t >= HOOK[2][0] ? 2 : t >= HOOK[1][0] ? 1 : 0; const [a, en, ko] = HOOK[i]; const kk = sp(a, 9, 320);
        return <div style={{position: 'absolute', left: 90, right: 90, top: 380, textAlign: 'center', opacity: interpolate(t, [3.75, 4.0], [1, 0], clamp)}}>
          <div style={{fontFamily: CAP, fontSize: 44, color: INK, background: PINK, display: 'inline-block', padding: '2px 18px', borderRadius: 8}}>😠 이렇게 말하면?</div>
          <div key={i} style={{transform: `scale(${1.5 - .5 * kk}) rotate(${[-3, 2, -2][i]}deg)`, opacity: Math.min(1, kk * 2), marginTop: 26}}>
            <div style={{fontFamily: PAT, fontSize: en.length > 8 ? 150 : 190, color: CHALK, textShadow: chalk, lineHeight: .95}}>"{en}"</div>
            <div style={{fontFamily: GAEGU, fontWeight: 700, textShadow: chalk, fontSize: 70, color: PINK, marginTop: 6}}>{ko}</div></div>
          {t >= 3.05 && <div style={{display: 'inline-block', marginTop: 30, fontFamily: CAP, fontSize: 70, color: INK, background: RED, padding: '6px 30px', borderRadius: 14,
            transform: `rotate(-5deg) scale(${sp(3.05, 8, 280)})`, boxShadow: '0 10px 24px rgba(0,0,0,.35)'}}>무례하게 들려요?! 😬</div>}
        </div>; })()}

      {/* cover title over the hook's first second (frame 15) */}
      {t < 1.1 && <div style={{position: 'absolute', left: 90, right: 90, top: 330, textAlign: 'center', background: '#2E4A3C', paddingBottom: 30, opacity: interpolate(t, [.9, 1.1], [1, 0], clamp)}}>
        <span style={{display: 'inline-block', fontFamily: CAP, fontSize: 52, color: INK, background: LILAC, padding: '2px 22px', borderRadius: 8}}>🇬🇧 영국 원어민이 알려주는</span>
        <div style={{fontFamily: PAT, fontSize: 150, lineHeight: 1, color: YEL, textShadow: chalk, marginTop: 14}}>Rude English</div>
        <div style={{fontFamily: GAEGU, fontWeight: 700, textShadow: chalk, fontSize: 92, lineHeight: 1.05, color: CHALK, textShadow: chalk}}>이렇게 말하면<br />무례해요 😬</div>
        <div style={{fontFamily: CAP, fontSize: 52, color: INK, background: YEL, display: 'inline-block', padding: '2px 20px', borderRadius: 8, marginTop: 16}}>공손한 표현 10가지 ✨</div></div>}

      {/* talk lines (intro / outro), written on the board */}
      {talk && !(t >= BUS[0]) && (() => { const [a, b, en, ko] = talk; const kk = sp(a, 14, 240);
        return <div key={a} style={{position: 'absolute', left: 100, right: 100, top: 440, textAlign: 'center', opacity: Math.min(1, kk * 1.6) * interpolate(t, [b - .15, b], [1, 0], clamp),
          transform: `translateY(${(1 - kk) * 14}px)`}}>
          <div style={{fontFamily: GAEGU, fontWeight: 700, textShadow: chalk, fontSize: 88, lineHeight: 1.1, color: CHALK, textShadow: chalk}}><Ko text={ko} size={88} /></div>
          <div style={{marginTop: 16}}><En s={a} e={b - .3} text={en} t={t} size={en.length > 60 ? 50 : 58} base={CHALK} on={SKY} /></div></div>; })()}

      {/* the ten: rude first, crossed out, then the polite line he says */}
      {k >= 0 && (() => { const [rude, rko, pol, pko] = PH[k]; const b0 = B[String(k)], s0 = S[String(k)]; const end = k < 9 ? B[String(k + 1)] : OUT;
        const kr = sp(b0, 11, 260); const strike = interpolate(t, [s0 - .15, s0 + .15], [0, 1], clamp); const kp = sp(s0 + .05, 13, 220);
        const out = interpolate(t, [end - .12, end], [1, 0], clamp);
        const meter = interpolate(t, [b0, b0 + .3, s0, s0 + .6], [.5, .08, .08, .92], clamp);
        return <div key={k} style={{position: 'absolute', left: 90, right: 90, top: 352, textAlign: 'center', opacity: out}}>
          {/* number + situation, and the politeness meter */}
          <div style={{display: 'flex', justifyContent: 'space-between', alignItems: 'center'}}>
            <span style={{fontFamily: CAP, fontSize: 44, color: INK, background: YEL, padding: '2px 16px', borderRadius: 8, transform: `scale(${kr})`, transformOrigin: '0% 50%'}}>{k + 1}. {SIT[k]}</span>
            <div style={{display: 'flex', alignItems: 'center', gap: 8}}>
              <span style={{fontSize: 40}}>😠</span>
              <div style={{position: 'relative', width: 170, height: 16, borderRadius: 8, background: 'linear-gradient(90deg, #FF6B6B, #FFE38A, #8EE6A0)', boxShadow: 'inset 0 0 0 2px rgba(0,0,0,.15)'}}>
                <div style={{position: 'absolute', top: -9, left: `calc(${meter * 100}% - 8px)`, width: 16, height: 34, borderRadius: 6, background: '#fff', boxShadow: '0 2px 6px rgba(0,0,0,.4)'}} /></div>
              <span style={{fontSize: 40}}>😊</span></div></div>
          {/* rude line, written on, then crossed out */}
          <div style={{position: 'relative', display: 'inline-block', marginTop: 22, clipPath: `inset(-30% ${100 - 100 * interpolate(t, [b0, b0 + .4], [0, 1], clamp)}% -30% -5%)`,
            transform: `rotate(${(k % 2 ? 1.5 : -1.5)}deg) scale(${1 - .18 * strike})`, opacity: 1 - .5 * strike}}>
            <div style={{fontFamily: PAT, fontSize: rude.length > 16 ? 88 : 124, lineHeight: 1, whiteSpace: 'nowrap', color: CHALK, textShadow: chalk}}>"{rude}"</div>
            <div style={{fontFamily: GAEGU, fontWeight: 700, textShadow: chalk, fontSize: fit('❌ ' + rko, 62), whiteSpace: 'nowrap', color: PINK}}>❌ {rko}</div>
            <svg style={{position: 'absolute', left: -20, top: 0, width: 'calc(100% + 40px)', height: '70%', overflow: 'visible'}} viewBox="0 0 100 20" preserveAspectRatio="none">
              <path d="M2 14 Q 30 8, 50 11 T 98 6" stroke={RED} strokeWidth="2.6" fill="none" strokeLinecap="round" pathLength={1} strokeDasharray="1" strokeDashoffset={1 - strike} /></svg>
          </div>
          {/* the polite line Mark says */}
          {t >= s0 && <div style={{marginTop: 26, opacity: Math.min(1, kp * 1.6), transform: `translateY(${(1 - kp) * 20}px)`, clipPath: `inset(-20% ${100 - 100 * interpolate(t, [s0, s0 + .5], [0, 1], clamp)}% -20% -5%)`}}>
            <span style={{fontFamily: CAP, fontSize: 42, color: INK, background: MINT, padding: '2px 16px', borderRadius: 8}}>⭕ 이렇게 말해요</span>
            <div style={{marginTop: 10}}><En s={s0} e={end - .4} text={pol} t={t} size={pol.length > 40 ? 66 : pol.length > 22 ? 74 : 90} base={CHALK} on={YEL} /></div>
            <svg style={{display: 'block', margin: '0 auto', width: 520, height: 18}} viewBox="0 0 100 10" preserveAspectRatio="none">
              <path d="M2 6 Q 50 2, 98 6" stroke={YEL} strokeWidth="2" fill="none" strokeLinecap="round" opacity=".8" pathLength={1} strokeDasharray="1" strokeDashoffset={1 - interpolate(t, [s0 + .3, s0 + .8], [0, 1], clamp)} /></svg>
            <div style={{fontFamily: GAEGU, fontWeight: 700, textShadow: chalk, fontSize: fit(pko, 70), whiteSpace: 'nowrap', color: SKY, marginTop: 2}}>{pko}</div></div>}
        </div>; })()}

      {/* the 성인 영유 bus: drives in on "seats are selling fast", leaves on "bye-bye" */}
      {t >= BUS[0] && (() => { const inK = interpolate(t, [BUS[0], BUS[0] + 1.1], [0, 1], {...clamp, easing: (x) => 1 - Math.pow(1 - x, 3)});
        const off = interpolate(t, [SEG.end - .65, SEG.end], [0, 1], {...clamp, easing: (x) => x * x}); const x = 1100 * (1 - inK) - 1300 * off;
        const shake = inK < 1 ? Math.sin(t * 60) * 3 : Math.sin(t * 30) * 1.2;
        return <>
          <Img src={staticFile('honjat/bus-sticker.png')} style={{position: 'absolute', left: 130 + x, top: 520 + shake, width: 820, filter: 'drop-shadow(0 18px 24px rgba(0,0,0,.45))'}} />
          <div style={{position: 'absolute', left: 90, right: 90, top: 330, textAlign: 'center', opacity: Math.min(1, sp(O + 57.3, 10, 240) * 1.5) * (1 - off)}}>
            <span style={{display: 'inline-block', fontFamily: CAP, fontSize: 62, color: INK, background: YEL, padding: '4px 24px', borderRadius: 12, transform: `rotate(-3deg) scale(${sp(O + 57.3, 9, 260)})`}}>🔥 성인 영유, 자리 빠르게 마감 중!</span></div>
          {t >= O + 60.6 && <div style={{position: 'absolute', left: 90, right: 90, top: 440, textAlign: 'center', opacity: 1 - off}}>
            <span style={{display: 'inline-block', fontFamily: CAP, fontSize: 52, color: INK, background: '#fff', padding: '6px 24px', borderRadius: 40, boxShadow: '0 10px 24px rgba(0,0,0,.4)',
              transform: `scale(${sp(O + 60.66, 9, 260)})`}}>💬 댓글 또는 👆 프로필 링크 확인</span></div>}
        </>; })()}
    </AbsoluteFill>
  );
};
