// 100일 영어 book reel on DAY 3 (owner, 3 Dec 2026). "Let me teach you real British English in 30 seconds."
// Hook headline + "끝까지 보면 50% 할인" teaser; on "put 30 seconds on the clock" a clock pops above Mark's raised hand (WOW) and
// docks top-left, counting 30 → 0; the book's own Day 3 page crops illustrate each line (mistake ✕, today's line highlight,
// tone ladder rows); café challenge; the book cover with its selling points; CTA: link in bio + comment BEAR for 50% off digital.
// Brand v2 type (Pretendard, butter/sky), all text inside y 300–1450. Plan: projects/2026-12-100days-day3/build_plan.py.
import React, {useEffect, useState} from 'react';
import {AbsoluteFill, Img, OffthreadVideo, Sequence, continueRender, delayRender, interpolate, spring, random, staticFile, useCurrentFrame, useVideoConfig, Easing} from 'remotion';

type Wd = {w: string; t: number};
type Cap = {s: number; e: number; ko: string; en: string; hi: string; words: Wd[]};
type Ev = {kind: string; s: number; e: number; [k: string]: any};
export type BookPlan = {fps: number; frames: number; speechEnd: number; day: string; cuts: {src: number; start: number; frames: number}[]; captions: Cap[]; events: Ev[]};

const BUT = '#F6F0BA', SKY = '#AECCE6', NAVY = '#1E2D4D', INK = '#14203A', GOLD = '#E2C36B', RED = '#E5484D', GREEN = '#5BC08A';
const PRE = "'Pretendard', 'Noto Color Emoji', sans-serif";
const FONTS: [string, string, string][] = [
  ['Pretendard', '700', 'Pretendard-Bold.woff2'], ['Pretendard', '800', 'Pretendard-ExtraBold.woff2'], ['Pretendard', '900', 'Pretendard-Black.woff2'],
  ['Noto Color Emoji', '400', 'Yq6P-KqIXTD0t4D9z1ESnKM3-HpFab4.ttf'],
];
const useFonts = () => {
  const [h] = useState(() => delayRender('fonts'));
  useEffect(() => {
    Promise.all(FONTS.map(([f, w, file]) => new FontFace(f, `url(${staticFile('fonts/' + file)})`, {weight: w}).load().then((x) => document.fonts.add(x))))
      .then(() => continueRender(h)).catch((e) => { console.error(e); continueRender(h); });
  }, [h]);
};
const clamp = {extrapolateLeft: 'clamp' as const, extrapolateRight: 'clamp' as const};
const soft = '0 3px 10px rgba(10,16,30,.6), 0 8px 34px rgba(10,16,30,.45)';
const pop = (t: number, s: number, fps: number, d = 9) => spring({frame: Math.round((t - s) * fps), fps, config: {damping: d, stiffness: 190, mass: 0.6}});
const out = (t: number, e: number, d = 0.22) => interpolate(t, [e - d, e], [1, 0], clamp);
const card: React.CSSProperties = {background: 'rgba(20,32,58,.88)', borderRadius: 36, boxShadow: '0 18px 50px rgba(0,0,0,.45)', border: '3px solid rgba(255,255,255,.14)'};
const pill = (bg: string, fg: string, size = 46): React.CSSProperties => ({display: 'inline-block', padding: '12px 30px', borderRadius: 60, background: bg, color: fg, font: `900 ${size}px ${PRE}`, boxShadow: '0 8px 22px rgba(0,0,0,.4)'});
const src = (f: string) => staticFile('bookday3/' + f);

const Footage: React.FC<{plan: BookPlan}> = ({plan}) => {
  const {fps} = useVideoConfig();
  return <>{plan.cuts.map((c, i) => (
    <Sequence key={i} from={c.start} durationInFrames={c.frames}>
      <OffthreadVideo src={src('mark.mov')} muted startFrom={Math.round(c.src * fps)} style={{width: 1080, height: 1920}} />
    </Sequence>
  ))}</>;
};

const Caption: React.FC<{c: Cap; t: number; fps: number}> = ({c, t, fps}) => {
  const p = pop(t, c.s, fps, 12), o = out(t, c.e + 0.05);
  const i = c.hi ? c.ko.indexOf(c.hi) : -1;
  return (
    <div style={{position: 'absolute', left: 70, right: 70, top: 1270, textAlign: 'center', opacity: Math.min(p * 1.4, 1) * o, transform: `translateY(${(1 - p) * 26}px)`}}>
      <div style={{font: `800 54px ${PRE}`, color: '#fff', textShadow: soft, lineHeight: 1.25, wordBreak: 'keep-all', textWrap: 'balance'} as React.CSSProperties}>
        {i < 0 ? c.ko : <>{c.ko.slice(0, i)}<span style={{color: BUT}}>{c.hi}</span>{c.ko.slice(i + c.hi.length)}</>}
      </div>
      <div style={{font: `700 36px ${PRE}`, color: 'rgba(255,255,255,.9)', textShadow: soft, marginTop: 8, lineHeight: 1.3, textWrap: 'balance'} as React.CSSProperties}>
        {c.words.map((w, k) => <span key={k} style={{color: t >= w.t ? SKY : 'rgba(255,255,255,.88)'}}>{w.w} </span>)}
      </div>
    </div>
  );
};

// ── hook: headline on the chest from frame 1, reward teaser above the head ──
const Hook: React.FC<{ev: Ev; t: number; fps: number}> = ({ev, t, fps}) => {
  const a = pop(t, ev.s - 0.6, fps, 9), b = pop(t, ev.s - 0.5, fps, 7), c = pop(t, ev.s + 1.2, fps, 8), o = out(t, ev.e, 0.3);
  return (
    <div style={{opacity: o}}>
      <div style={{position: 'absolute', left: 60, right: 60, top: 900, textAlign: 'center'}}>
        <div style={{...pill('#fff', INK, 44), transform: `scale(${a}) rotate(-2deg)`}}>🇬🇧 영국 원어민 선생님의</div>
        <div style={{font: `900 126px ${PRE}`, color: BUT, lineHeight: 1.05, marginTop: 8, textShadow: '0 6px 0 #14203A, 0 10px 30px rgba(0,0,0,.6)', transform: `scale(${b}) rotate(${Math.sin(t * 6) * 0.6}deg)`}}>30초 영국 영어</div>
      </div>
      <div style={{position: 'absolute', left: 0, right: 0, top: 310, textAlign: 'center', transform: `scale(${c})`}}>
        <span style={pill(RED, '#fff', 42)}>🎁 끝까지 보면 50% 할인!</span>
      </div>
    </div>
  );
};
// reward teaser, docked top-right after the hook (retention)
const Teaser: React.FC<{t: number; fps: number; s: number; e: number}> = ({t, fps, s, e}) => {
  const p = pop(t, s, fps, 10), o = out(t, e);
  return <div style={{position: 'absolute', right: 60, top: 310, opacity: o, transform: `scale(${p})`, transformOrigin: 'right center'}}>
    <span style={{...pill(RED, '#fff', 32), padding: '10px 22px'}}>🎁 끝까지 → 50% 할인</span></div>;
};

// ── the clock: pops above Mark's raised hand, then flies to the top-left and counts 30 → 0 ──
const Clock: React.FC<{ev: Ev; t: number; fps: number}> = ({ev, t, fps}) => {
  const p = pop(t, ev.s, fps, 6), fly = interpolate(t, [ev.dock, ev.dock + 0.45], [0, 1], {...clamp, easing: Easing.inOut(Easing.cubic)});
  const left = Math.max(0, 30 - Math.max(0, t - ev.start)), done = left <= 0, n = Math.ceil(left);
  const [hx, hy] = ev.hand, x = interpolate(fly, [0, 1], [hx, 155]), y = interpolate(fly, [0, 1], [hy - 150, 395]);
  const size = interpolate(fly, [0, 1], [250, 190]), R = 70, C2 = 2 * Math.PI * R, tickP = 1 - ((t - ev.start) % 1 + 1) % 1;
  const d = pop(t, ev.start + 30, fps, 7), o = out(t, ev.e, 0.3);
  const shake = fly < 1 ? Math.sin(t * 50) * 4 * (1 - p) : 0;
  return (
    <div style={{position: 'absolute', left: x - size / 2, top: y - size / 2, width: size, height: size, opacity: o, transform: `scale(${p}) rotate(${shake}deg)`}}>
      <svg viewBox="0 0 190 190" width={size} height={size} style={{position: 'absolute', inset: 0, overflow: 'visible', filter: 'drop-shadow(0 8px 18px rgba(0,0,0,.5))'}}>
        <circle cx={48} cy={30} r={22} fill={GOLD} /><circle cx={142} cy={30} r={22} fill={GOLD} />
        <circle cx={95} cy={98} r={86} fill={NAVY} stroke={GOLD} strokeWidth={8} />
        <circle cx={95} cy={98} r={R} fill="none" stroke="rgba(255,255,255,.15)" strokeWidth={14} />
        <circle cx={95} cy={98} r={R} fill="none" stroke={left <= 5 ? '#ff8a8a' : BUT} strokeWidth={14} strokeLinecap="round"
          strokeDasharray={C2} strokeDashoffset={C2 * (1 - left / 30)} transform="rotate(-90 95 98)" />
      </svg>
      <div style={{position: 'absolute', inset: 0, paddingTop: size * 0.05, display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center'}}>
        {done ? <div style={{font: `900 ${size * 0.22}px ${PRE}`, color: BUT, transform: `scale(${d})`}}>완료 ✅</div> : <>
          <div style={{font: `900 ${size * 0.4}px ${PRE}`, color: '#fff', lineHeight: 1, transform: `scale(${t >= ev.start ? 1 + 0.12 * tickP * tickP : 1})`}}>{n}</div>
          <div style={{font: `800 ${size * 0.12}px ${PRE}`, color: SKY}}>초</div></>}
      </div>
    </div>
  );
};

// ── a book crop as a paper card sliding in ──
const Paper: React.FC<{img: string; w: number; h: number; t: number; s: number; e: number; fps: number; rot?: number; top?: number; children?: React.ReactNode}> = ({img, w, h, t, s, e, fps, rot = -1.5, top = 880, children}) => {
  const p = pop(t, s, fps, 11), o = out(t, e);
  const W = 940, H = W * h / w;
  return (
    <div style={{position: 'absolute', left: (1080 - W) / 2, top, width: W, height: H, opacity: o, transform: `translateX(${(1 - p) * 700}px) rotate(${rot + (1 - p) * 8}deg)`}}>
      <div style={{position: 'absolute', inset: -14, background: '#fbf6ea', borderRadius: 22, boxShadow: '0 22px 50px rgba(0,0,0,.45)'}} />
      <Img src={src(img)} style={{position: 'absolute', inset: 0, width: W, height: H, borderRadius: 10}} />
      <div style={{position: 'absolute', left: -14, top: -50, ...pill(NAVY, BUT, 26), padding: '6px 16px'}}>📖 『100일 영어』 DAY 3</div>
      {children}
    </div>
  );
};

const Mistake: React.FC<{ev: Ev; t: number; fps: number}> = ({ev, t, fps}) => {
  const st = pop(t, ev.stamp, fps, 6), seat = pop(t, ev.seat, fps, 8);
  return (
    <>
      <Paper img="mistake.png" w={1826} h={563} t={t} s={ev.s} e={ev.e} fps={fps}>
        {t >= ev.stamp && <div style={{position: 'absolute', left: 20, top: 60, width: 300, height: 90, border: `8px solid ${RED}`, borderRadius: 16, transform: `scale(${2 - st}) rotate(-8deg)`, opacity: Math.min(1, st * 1.5),
          display: 'flex', alignItems: 'center', justifyContent: 'center', font: `900 52px ${PRE}`, color: RED, background: 'rgba(255,255,255,.75)'}}>✕ 어색해요</div>}
      </Paper>
      {t >= ev.seat && <div style={{position: 'absolute', left: 0, right: 0, top: 1150, textAlign: 'center', transform: `scale(${seat})`, opacity: out(t, ev.e)}}>
        <span style={pill(NAVY, '#fff', 44)}>장소 <span style={{color: '#ff9a9a'}}>here ✕</span> → 자리 <span style={{color: BUT}}>seat 🪑</span></span></div>}
    </>
  );
};
const Line: React.FC<{ev: Ev; t: number; fps: number}> = ({ev, t, fps}) => {
  const sweep = interpolate(t, [ev.hl, ev.hl + 1.2], [0, 1], {...clamp, easing: Easing.out(Easing.cubic)}), fr = pop(t, ev.free, fps, 8);
  return (
    <>
      <Paper img="line.png" w={1907} h={538} t={t} s={ev.s} e={ev.e} fps={fps} rot={1.2}>
        <div style={{position: 'absolute', left: 14, top: 64, height: 82, width: 830 * sweep, background: 'rgba(246,220,90,.38)', borderRadius: 10, mixBlendMode: 'multiply'}} />
      </Paper>
      {t >= ev.free && <div style={{position: 'absolute', left: 0, right: 0, top: 1160, textAlign: 'center', transform: `scale(${fr})`, opacity: out(t, ev.e)}}>
        <span style={pill(BUT, INK, 46)}>“Is this seat free?” 도 OK ✅</span></div>}
    </>
  );
};
const Ladder: React.FC<{ev: Ev; t: number; fps: number}> = ({ev, t, fps}) => {
  const a = pop(t, ev.polite, fps, 8), b = pop(t, ev.order, fps, 7);
  return (
    <Paper img="ladder.png" w={1826} h={720} t={t} s={ev.s} e={ev.e} fps={fps} top={860}>
      {t >= ev.polite && <div style={{position: 'absolute', left: 6, right: 6, top: 228, height: 58, border: `6px solid ${GREEN}`, borderRadius: 14, transform: `scale(${0.9 + 0.1 * a})`, opacity: a,
        boxShadow: `0 0 24px ${GREEN}`}}><span style={{position: 'absolute', right: -10, top: -44, ...pill(GREEN, '#fff', 28), padding: '4px 14px'}}>모르는 사람 옆 ✨</span></div>}
      {t >= ev.order && <div style={{position: 'absolute', left: 6, right: 6, top: 302, height: 58, border: `6px solid ${RED}`, borderRadius: 14, transform: `scale(${0.9 + 0.1 * b})`, opacity: b}}>
        <span style={{position: 'absolute', right: -10, top: 50, ...pill(RED, '#fff', 30), padding: '4px 14px'}}>🚫 명령처럼 들려요</span></div>}
    </Paper>
  );
};
const Challenge: React.FC<{ev: Ev; t: number; fps: number}> = ({ev, t, fps}) => {
  const p = pop(t, ev.s, fps, 8), o = out(t, ev.e + 0.75), g = pop(t, ev.great, fps, 7);
  const words = ['Sorry,', 'is', 'anyone', 'sitting', 'here?'];
  return (
    <div style={{position: 'absolute', left: 70, right: 70, top: 880, textAlign: 'center', opacity: o}}>
      <div style={{transform: `scale(${p}) rotate(${(1 - p) * -8}deg)`}}><span style={pill(GOLD, INK, 52)}>☕ 오늘의 카페 챌린지</span></div>
      <div style={{...card, marginTop: 18, padding: '24px 20px', font: `900 64px ${PRE}`, color: '#fff', lineHeight: 1.2}}>
        {words.map((w, i) => { const at = ev.say + i * 0.3, on = t >= at, q = pop(t, at, fps, 8);
          return <span key={i} style={{display: 'inline-block', marginRight: 16, color: on ? BUT : 'rgba(255,255,255,.35)', transform: `translateY(${on ? (1 - q) * -12 : 0}px)`}}>{w}</span>; })}
        <div style={{font: `800 34px ${PRE}`, color: SKY, marginTop: 8}}>의자를 가리키며 👉🪑</div>
      </div>
      {t >= ev.great && <div style={{position: 'absolute', left: 0, right: 0, top: 120, transform: `scale(${g}) rotate(-6deg)`}}><span style={pill(GREEN, '#fff', 90)}>Great! 👏</span></div>}
    </div>
  );
};
const Confetti: React.FC<{t: number; s: number}> = ({t, s}) => {
  const k = t - s; if (k < 0 || k > 1.6) return null;
  return <AbsoluteFill style={{pointerEvents: 'none'}}>{Array.from({length: 46}).map((_, i) => {
    const a = random('a' + i) * Math.PI * 2, v = 600 + random('v' + i) * 700, x = 540 + Math.cos(a) * v * k, y = 820 + Math.sin(a) * v * k + 900 * k * k;
    return <div key={i} style={{position: 'absolute', left: x, top: y, width: 18, height: 30, background: [BUT, SKY, GOLD, '#fff', '#f3a3b0'][i % 5], transform: `rotate(${k * 720 + i * 40}deg)`, opacity: 1 - k / 1.6, borderRadius: 4}} />;
  })}</AbsoluteFill>;
};

// ── the book: cover + selling points ──
const Book: React.FC<{ev: Ev; t: number; fps: number}> = ({ev, t, fps}) => {
  const p = pop(t, ev.s + 0.7, fps, 9), o = out(t, ev.e), bob = Math.sin(t * 2.2) * 6;   // after the 'Great!' beat
  const chips = ['📅 100일 · 15주 코스', '💬 실전 문장 1,000+', '▶ 페이지마다 30초 영상'];
  const outP = pop(t, ev.out, fps, 7);
  return (
    <div style={{opacity: o}}>
      <div style={{position: 'absolute', left: 70, top: 880 + bob, width: 300, height: 440, perspective: 900, transform: `translateY(${(1 - p) * 500}px)`}}>
        <Img src={src('p20.png')} style={{position: 'absolute', left: 60, top: 14, width: 280, height: 411, borderRadius: 8, boxShadow: '0 12px 30px rgba(0,0,0,.4)', transform: 'rotate(7deg)'}} />
        <Img src={src('p1.png')} style={{position: 'absolute', inset: 0, width: 300, height: 440, borderRadius: 10, boxShadow: '0 22px 50px rgba(0,0,0,.55)', transform: `rotateY(${-14 + Math.sin(t) * 4}deg) rotate(-4deg)`}} />
      </div>
      <div style={{position: 'absolute', left: 400, right: 60, top: 900}}>
        {chips.map((c, i) => { const q = pop(t, ev.chips + i * 0.5, fps, 8);
          return <div key={i} style={{...pill('rgba(20,32,58,.9)', '#fff', 36), display: 'block', marginBottom: 16, padding: '12px 22px', transform: `translateX(${(1 - q) * 400}px)`, opacity: q}}>{c}</div>; })}
        {t >= ev.out && <div style={{...pill(BUT, INK, 40), display: 'block', textAlign: 'center', transform: `scale(${outP}) rotate(-3deg)`}}>📱 디지털 + 📖 종이책 출간!</div>}
      </div>
    </div>
  );
};
const Cta: React.FC<{ev: Ev; t: number; fps: number}> = ({ev, t, fps}) => {
  const a = pop(t, ev.bio, fps, 8), f = pop(t, ev.follow, fps, 7), s = pop(t, ev.save, fps, 7);
  return (
    <div style={{position: 'absolute', left: 60, right: 60, top: 900, textAlign: 'center'}}>
      <div style={{...pill(BUT, INK, 56), transform: `scale(${a})`}}>🔗 링크는 프로필에 ☝️</div>
      <div style={{display: 'flex', justifyContent: 'center', gap: 24, marginTop: 26}}>
        <div style={{...pill(SKY, INK, 54), transform: `scale(${f})`, opacity: f}}>＋ 팔로우</div>
        <div style={{...pill('#fff', INK, 54), transform: `scale(${s})`, opacity: s}}>📌 저장</div>
      </div>
    </div>
  );
};

// ── end card: comment BEAR → 50% off the digital edition ──
const End: React.FC<{plan: BookPlan; t: number; fps: number}> = ({plan, t, fps}) => {
  const s = plan.speechEnd, a = pop(t, s, fps, 10), b = pop(t, s + 0.3, fps, 7), c = pop(t, s + 0.9, fps, 8), tapF = s + 2.4, tapS = s + 3.1;
  const press = (at: number) => interpolate(t, [at - 0.1, at, at + 0.12], [1, 0.88, 1], clamp);
  const fx = interpolate(t, [s + 1.8, tapF], [0, 1], clamp), fingerX = t < tapF + 0.25 ? 330 : interpolate(t, [tapF + 0.25, tapS], [330, 690], clamp);
  const bear = Math.sin(t * 5) * 3;
  return (
    <AbsoluteFill style={{background: `radial-gradient(circle at 50% 35%, #34528a, ${NAVY} 60%, #0f1830)`, opacity: interpolate(t, [s, s + 0.25], [0, 1], clamp)}}>
      <div style={{position: 'absolute', left: 0, right: 0, top: 300, textAlign: 'center', opacity: a}}>
        <Img src={src('wordmark-cream.png')} style={{width: 380}} />
      </div>
      <Img src={src('p1.png')} style={{position: 'absolute', left: 90, top: 420, width: 330, height: 485, borderRadius: 12, boxShadow: '0 24px 60px rgba(0,0,0,.6)', transform: `translateY(${(1 - a) * 300}px) rotate(-5deg)`}} />
      <div style={{position: 'absolute', left: 460, right: 60, top: 450, transform: `scale(${b})`, transformOrigin: 'left center'}}>
        <div style={{font: `900 52px ${PRE}`, color: '#fff', lineHeight: 1.2}}>댓글에</div>
        <div style={{font: `900 120px ${PRE}`, color: BUT, lineHeight: 1, transform: `rotate(${bear}deg)`, display: 'inline-block', textShadow: '0 6px 0 #14203A'}}>BEAR</div>
        <div style={{font: `900 52px ${PRE}`, color: '#fff', lineHeight: 1.2}}>남기면</div>
        <div style={{...pill(RED, '#fff', 44), marginTop: 14}}>🎁 디지털 50% 할인</div>
      </div>
      <div style={{position: 'absolute', left: 60, right: 60, top: 960, textAlign: 'center', opacity: c, transform: `translateY(${(1 - c) * 30}px)`}}>
        <div style={{font: `800 44px ${PRE}`, color: SKY}}>『하루 한 문장 100일 영어』 · 디지털 & 종이책</div>
        <div style={{display: 'flex', justifyContent: 'center', gap: 26, marginTop: 30}}>
          <div style={{...pill(t >= tapF ? 'rgba(255,255,255,.15)' : SKY, t >= tapF ? '#fff' : INK, 60), border: `4px solid ${SKY}`, transform: `scale(${press(tapF)})`}}>{t >= tapF ? '팔로잉 ✓' : '＋ 팔로우'}</div>
          <div style={{...pill(t >= tapS ? 'rgba(255,255,255,.15)' : BUT, t >= tapS ? '#fff' : INK, 60), border: `4px solid ${BUT}`, transform: `scale(${press(tapS)})`}}>{t >= tapS ? '저장됨 ✓' : '📌 저장'}</div>
        </div>
        <div style={{position: 'absolute', left: fingerX, top: 200, font: `100px ${PRE}`, opacity: fx * (t < tapS + 0.4 ? 1 : 0)}}>👆</div>
        <div style={{...pill(BUT, INK, 44), marginTop: 40}}>🔗 구매 링크는 프로필에 ☝️</div>
      </div>
    </AbsoluteFill>
  );
};

const DayBadge: React.FC<{day: string; t: number; fps: number}> = ({day, t, fps}) => {
  if (!day) return null; const p = pop(t, 9.2, fps, 12);
  return <div style={{position: 'absolute', right: 60, top: 380, ...pill('rgba(20,32,58,.85)', '#F5F0E6', 28), padding: '8px 20px', transform: `scale(${p})`}}>🔥 DAY {day}</div>;
};

export const BookDay3: React.FC<{plan: BookPlan}> = ({plan}) => {
  useFonts();
  const f = useCurrentFrame(), {fps} = useVideoConfig(), t = f / fps;
  const E = (k: string) => plan.events.find((e) => e.kind === k)!;
  const live = (e: Ev, pad = 0.3) => t >= e.s - 0.05 && t < e.e + pad;
  const cap = plan.captions.find((c) => t >= c.s && t < c.e + 0.05);
  return (
    <AbsoluteFill style={{background: '#000'}}>
      <Footage plan={plan} />
      <AbsoluteFill style={{background: 'linear-gradient(180deg, rgba(0,0,0,.2), transparent 20%, transparent 50%, rgba(8,12,24,.5) 72%, rgba(8,12,24,.72))'}} />
      {live(E('hook')) && <Hook ev={E('hook')} t={t} fps={fps} />}
      {t >= E('hook').e && t < E('book').s && <Teaser t={t} fps={fps} s={E('hook').e} e={E('book').s} />}
      {live(E('mistake')) && <Mistake ev={E('mistake')} t={t} fps={fps} />}
      {live(E('line')) && <Line ev={E('line')} t={t} fps={fps} />}
      {live(E('ladder')) && <Ladder ev={E('ladder')} t={t} fps={fps} />}
      {live(E('challenge'), 0.8) && <Challenge ev={E('challenge')} t={t} fps={fps} />}
      <Confetti t={t} s={E('challenge').great} />
      {live(E('book')) && <Book ev={E('book')} t={t} fps={fps} />}
      {live(E('cta')) && <Cta ev={E('cta')} t={t} fps={fps} />}
      {live(E('clock')) && <Clock ev={E('clock')} t={t} fps={fps} />}
      {t < plan.speechEnd && <DayBadge day={plan.day} t={t} fps={fps} />}
      {cap && <Caption key={cap.s} c={cap} t={t} fps={fps} />}
      {t >= plan.speechEnd && <End plan={plan} t={t} fps={fps} />}
    </AbsoluteFill>
  );
};
