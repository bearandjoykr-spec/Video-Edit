// V vs B mirror challenge (owner, 1 Dec 2026). Mark talks to camera; jump cuts with no dead air (BRAND.md DAY 35).
// Hook: "very ≠ berry" behind Mark's head (matte). Then: 한국어엔 V 소리 ❌ card → gold hand-mirror frame while practising →
// animated B (lips pop) and V (teeth on lip, buzz) mouth cards → pair board lighting up as he says them → karaoke mirror
// challenge "Bear's best vest is very blue." (B sky blue, V butter yellow) → save + follow, end card.
// Brand v2 type: Pretendard, butter #F6F0BA / sky #AECCE6, soft shadows; everything inside y 300–1450, 70 px from the sides.
// Plan: projects/2026-12-v-and-b/build_plan.py → src/vbmirror.json. Audio: projects/2026-12-v-and-b/mix.py.
import React, {useEffect, useState} from 'react';
import {AbsoluteFill, Img, OffthreadVideo, Sequence, continueRender, delayRender, interpolate, spring, random, staticFile, useCurrentFrame, useVideoConfig, Easing} from 'remotion';

type Wd = {w: string; t: number};
type Cap = {s: number; e: number; ko: string; en: string; hi: string; words: Wd[]};
type Ev = {kind: string; s: number; e: number; [k: string]: any};
export type VBPlan = {fps: number; frames: number; speechEnd: number; day: string; cuts: {src: number; start: number; frames: number}[]; captions: Cap[]; events: Ev[]};

const BUT = '#F6F0BA', SKY = '#AECCE6', NAVY = '#1E2D4D', INK = '#14203A', CREAM = '#F5F0E6', GOLD = '#E2C36B';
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
const LIFT = 280;
const clamp = {extrapolateLeft: 'clamp' as const, extrapolateRight: 'clamp' as const};
const soft = '0 3px 10px rgba(10,16,30,.6), 0 8px 34px rgba(10,16,30,.45)';
const pop = (t: number, s: number, fps: number, d = 9) => spring({frame: Math.round((t - s) * fps), fps, config: {damping: d, stiffness: 190, mass: 0.6}});
const out = (t: number, e: number, d = 0.22) => interpolate(t, [e - d, e], [1, 0], clamp);
const card: React.CSSProperties = {background: 'rgba(20,32,58,.86)', borderRadius: 40, boxShadow: '0 18px 50px rgba(0,0,0,.45)', border: '3px solid rgba(255,255,255,.14)'};
// colour B and V letters inside an English word/sentence
const BV: React.FC<{text: string}> = ({text}) => <>{text.split('').map((ch, i) =>
  /[bB]/.test(ch) ? <span key={i} style={{color: SKY}}>{ch}</span> : /[vV]/.test(ch) ? <span key={i} style={{color: BUT}}>{ch}</span> : <span key={i}>{ch}</span>)}</>;

// ── Mark: the footage, cut to the plan (straight cuts) ──
const Footage: React.FC<{plan: VBPlan; src: string; transparent?: boolean}> = ({plan, src, transparent}) => {
  const {fps} = useVideoConfig();
  return <>{plan.cuts.map((c, i) => (
    <Sequence key={i} from={c.start} durationInFrames={c.frames}>
      <OffthreadVideo src={staticFile(src)} muted transparent={transparent} startFrom={Math.round(c.src * fps)} style={{position: 'absolute', left: 0, top: -LIFT, width: 1080, height: 1920}} />
    </Sequence>
  ))}</>;
};

// ── captions: Korean (one butter word) + English words lighting up sky blue as spoken ──
const Caption: React.FC<{c: Cap; t: number; fps: number; top: number}> = ({c, t, fps, top}) => {
  const p = pop(t, c.s, fps, 12), o = out(t, c.e + 0.05);
  const [a, b] = c.hi && c.ko.includes(c.hi) ? [c.ko.slice(0, c.ko.indexOf(c.hi)), c.ko.slice(c.ko.indexOf(c.hi) + c.hi.length)] : [c.ko, ''];
  return (
    <div style={{position: 'absolute', left: 70, right: 70, top, textAlign: 'center', opacity: Math.min(p * 1.4, 1) * o, transform: `translateY(${(1 - p) * 26}px)`}}>
      <div style={{font: `800 56px ${PRE}`, color: '#fff', textShadow: soft, lineHeight: 1.25, wordBreak: 'keep-all', textWrap: 'balance'} as React.CSSProperties}>
        {a}{c.hi && c.ko.includes(c.hi) && <span style={{color: BUT}}>{c.hi}</span>}{b}
      </div>
      <div style={{font: `700 38px ${PRE}`, color: 'rgba(255,255,255,.9)', textShadow: soft, marginTop: 10, lineHeight: 1.3, textWrap: 'balance'} as React.CSSProperties}>
        {c.words.length ? c.words.map((w, i) => <span key={i} style={{color: t >= w.t ? SKY : 'rgba(255,255,255,.88)'}}>{w.w} </span>) : c.en}
      </div>
    </div>
  );
};

// ── hook (owner, 1 Dec 2026): "British teacher fixes your pronunciation in 30 s" headline + very = berry? ──
const Headline: React.FC<{ev: Ev; t: number; fps: number}> = ({ev, t, fps}) => {
  const a = pop(t, ev.s - 0.6, fps, 9), b = pop(t, ev.s - 0.5, fps, 7), c = pop(t, ev.s - 0.4, fps, 8), o = out(t, ev.e, 0.3);   // full size on frame 1 (the cover)
  return (
    <div style={{position: 'absolute', left: 60, right: 60, top: 300, textAlign: 'center', opacity: o}}>
      <div style={{display: 'inline-block', padding: '10px 28px', borderRadius: 40, background: '#fff', color: INK, font: `900 44px ${PRE}`, boxShadow: '0 8px 22px rgba(0,0,0,.4)', transform: `scale(${a}) rotate(-2deg)`}}>
        🇬🇧 영국 원어민 선생님의
      </div>
      <div style={{font: `900 132px ${PRE}`, color: BUT, lineHeight: 1.02, marginTop: 10, textShadow: '0 6px 0 #14203A, 0 10px 30px rgba(0,0,0,.6)', transform: `scale(${b}) rotate(${Math.sin(t * 6) * 0.6}deg)`}}>
        30초 발음 교정
      </div>
      <div style={{display: 'inline-block', marginTop: 10, padding: '8px 26px', borderRadius: 30, ...card, font: `900 50px ${PRE}`, color: '#fff', transform: `scale(${c})`}}>
        <span style={{color: SKY}}>B</span> vs <span style={{color: BUT}}>V</span> · 거울만 있으면 OK
      </div>
    </div>
  );
};
const HookFront: React.FC<{ev: Ev; t: number; fps: number}> = ({ev, t, fps}) => {
  const eq = t > ev.s + 2.1, p = pop(t, ev.s + (eq ? 2.1 : 0.5), fps, 7), o = out(t, ev.e);
  return (
    <div style={{position: 'absolute', left: 0, right: 0, top: 800, textAlign: 'center', opacity: o}}>
      <span style={{display: 'inline-block', padding: '18px 48px', borderRadius: 70, ...card, font: `900 84px ${PRE}`, color: '#fff', transform: `scale(${p})`}}>
        {eq ? <>똑같이 들려요? <span style={{color: BUT}}>🤔</span></> : <>very <span style={{color: BUT}}>=</span> berry ?</>}
      </span>
    </div>
  );
};

// ── 한국어엔 V 소리가 없어요 ──
const NoV: React.FC<{ev: Ev; t: number; fps: number}> = ({ev, t, fps}) => {
  const p = pop(t, ev.s + 0.2, fps), x = pop(t, ev.s + 1.4, fps, 7), arrow = pop(t, ev.s + 3.4, fps), o = out(t, ev.e);
  return (
    <div style={{position: 'absolute', left: 90, right: 90, top: 790, ...card, padding: '30px 20px', textAlign: 'center', opacity: o, transform: `scale(${0.8 + 0.2 * p})`}}>
      <div style={{font: `800 40px ${PRE}`, color: CREAM}}>한국어 자음 🇰🇷</div>
      <div style={{display: 'flex', justifyContent: 'center', alignItems: 'center', gap: 40, marginTop: 14}}>
        <div style={{position: 'relative', font: `900 150px ${PRE}`, color: BUT, lineHeight: 1}}>V
          <div style={{position: 'absolute', inset: -10, display: 'flex', alignItems: 'center', justifyContent: 'center', font: `900 170px ${PRE}`, color: '#ff6b6b', transform: `scale(${x})`, opacity: x}}>✕</div></div>
        <div style={{font: `900 80px ${PRE}`, color: '#fff', opacity: arrow, transform: `translateX(${(1 - arrow) * -30}px)`}}>→</div>
        <div style={{font: `900 150px ${PRE}`, color: SKY, lineHeight: 1, opacity: arrow, transform: `scale(${arrow})`}}>ㅂ</div>
      </div>
      <div style={{font: `800 40px ${PRE}`, color: '#fff', marginTop: 14, opacity: arrow}}>그래서 <span style={{color: SKY}}>B</span>로 대신 말해요</div>
    </div>
  );
};

// ── the hand mirror: a gold oval round Mark's face, with a shine sweeping across ──
const Mirror: React.FC<{ev: Ev; t: number; fps: number}> = ({ev, t, fps}) => {
  const p = pop(t, ev.s, fps, 12), o = out(t, ev.e, 0.4), sh = ((t - ev.s) % 3.2) / 3.2;
  const cx = 540, cy = 470, rx = 310 * (0.85 + 0.15 * p), ry = 380 * (0.85 + 0.15 * p);
  return (
    <AbsoluteFill style={{opacity: o * Math.min(1, p * 1.5), pointerEvents: 'none'}}>
      <svg width={1080} height={1920} style={{position: 'absolute', inset: 0}}>
        <defs>
          <mask id="mm"><rect width="1080" height="1920" fill="white" /><ellipse cx={cx} cy={cy} rx={rx} ry={ry} fill="black" /></mask>
          <linearGradient id="gold" x1="0" y1="0" x2="1" y2="1"><stop offset="0" stopColor="#fff1b8" /><stop offset=".45" stopColor={GOLD} /><stop offset="1" stopColor="#9c7a2c" /></linearGradient>
          <linearGradient id="shine" x1="0" y1="0" x2="1" y2="0"><stop offset="0" stopColor="#fff" stopOpacity="0" /><stop offset=".5" stopColor="#fff" stopOpacity=".28" /><stop offset="1" stopColor="#fff" stopOpacity="0" /></linearGradient>
          <clipPath id="mc"><ellipse cx={cx} cy={cy} rx={rx} ry={ry} /></clipPath>
        </defs>
        <rect width="1080" height="1920" fill="rgba(14,22,40,.5)" mask="url(#mm)" />
        <rect x={-300 + sh * 1700} y={0} width={220} height={1920} fill="url(#shine)" transform={`rotate(18 ${cx} ${cy})`} clipPath="url(#mc)" />
        <ellipse cx={cx} cy={cy} rx={rx} ry={ry} fill="none" stroke="url(#gold)" strokeWidth={22} style={{filter: 'drop-shadow(0 6px 14px rgba(0,0,0,.5))'}} />
        <ellipse cx={cx} cy={cy} rx={rx - 16} ry={ry - 16} fill="none" stroke="rgba(255,255,255,.35)" strokeWidth={3} />
      </svg>
    </AbsoluteFill>
  );
};

// ── mouth cards ──
const Lips: React.FC<{open: number; teeth?: boolean; buzz?: number; t: number}> = ({open, teeth, buzz = 0, t}) => {
  const up = 70 - open * 26, lo = 92 + open * 26;
  return (
    <svg width={300} height={200} viewBox="0 0 300 200">
      <ellipse cx={150} cy={100} rx={128} ry={26 + open * 30} fill="#5a1f2b" />
      {teeth && <rect x={92} y={up - 4} width={116} height={30} rx={8} fill="#fffdf6" stroke="#d9d2c2" strokeWidth={2} />}
      {teeth && [120, 150, 180].map((x) => <line key={x} x1={x} y1={up} x2={x} y2={up + 24} stroke="#d9d2c2" strokeWidth={2} />)}
      <path d={`M22,100 C70,${up - 34} 120,${up - 10} 150,${up + 4} C180,${up - 10} 230,${up - 34} 278,100 C230,${up + 14} 70,${up + 14} 22,100 Z`} fill="#e47a8c" />
      <path d={`M22,100 C70,${lo + 6} 230,${lo + 6} 278,100 C230,${lo + 40} 70,${lo + 40} 22,100 Z`} fill={teeth ? '#d9677b' : '#e47a8c'} />
      {buzz > 0 && [0, 1, 2].map((k) => {
        const ph = (t * 9 + k) % 3 / 3;
        return <path key={k} d={`M${248 + k * 14},${70 - ph * 10} q6,8 0,16 q-6,8 0,16 q6,8 0,16`} stroke={BUT} strokeWidth={5} fill="none" opacity={buzz * (1 - ph)} />;
      })}
    </svg>
  );
};
const MouthB: React.FC<{ev: Ev; t: number; fps: number}> = ({ev, t, fps}) => {
  const p = pop(t, ev.s, fps), o = out(t, ev.e);
  const cyc = t < ev.pop ? 0 : ((t - ev.pop) % 1.1) / 1.1, open = t < ev.pop ? 0 : Math.max(0, Math.sin(cyc * Math.PI)) * 0.9;
  const burst = t >= ev.pop ? interpolate((t - ev.pop) % 1.1, [0, 0.35], [0, 1], clamp) : 0;
  return (
    <div style={{position: 'absolute', left: 80, right: 80, top: 790, ...card, padding: '22px 26px', display: 'flex', alignItems: 'center', gap: 20, opacity: o, transform: `scale(${0.85 + 0.15 * p})`}}>
      <div style={{font: `900 170px ${PRE}`, color: SKY, lineHeight: 0.9, width: 150, textAlign: 'center'}}>B</div>
      <div style={{position: 'relative'}}>
        <Lips open={open} t={t} />
        {burst > 0 && burst < 1 && <div style={{position: 'absolute', left: 240, top: -10, font: `900 54px ${PRE}`, color: BUT, opacity: 1 - burst, transform: `scale(${0.7 + burst * 0.6}) rotate(-10deg)`}}>팝!</div>}
      </div>
      <div style={{font: `800 38px ${PRE}`, color: '#fff', lineHeight: 1.35}}>입술 <span style={{color: SKY}}>꾹</span><br />→ <span style={{color: BUT}}>팝!</span></div>
    </div>
  );
};
const MouthV: React.FC<{ev: Ev; t: number; fps: number}> = ({ev, t, fps}) => {
  const p = pop(t, ev.s, fps), o = out(t, ev.e), buzz = interpolate(t, [ev.buzz - 0.2, ev.buzz + 0.2], [0, 1], clamp);
  const ck = pop(t, ev.check, fps, 8);
  return (
    <div style={{position: 'absolute', left: 80, right: 80, top: 790, ...card, padding: '22px 26px', opacity: o, transform: `scale(${0.85 + 0.15 * p})`}}>
      <div style={{display: 'flex', alignItems: 'center', gap: 20}}>
        <div style={{font: `900 170px ${PRE}`, color: BUT, lineHeight: 0.9, width: 150, textAlign: 'center', transform: `translateX(${buzz ? Math.sin(t * 60) * 3 : 0}px)`}}>V</div>
        <Lips open={0.15} teeth buzz={buzz} t={t} />
        <div style={{font: `800 38px ${PRE}`, color: '#fff', lineHeight: 1.35}}>윗니 + <span style={{color: '#f3a3b0'}}>아랫입술</span><br /><span style={{color: BUT}}>진동~</span></div>
      </div>
      {t >= ev.check && <div style={{marginTop: 12, textAlign: 'center', font: `900 42px ${PRE}`, color: INK, background: BUT, borderRadius: 24, padding: '10px 0', transform: `scale(${ck})`}}>✨ 거울 속 윗니가 보이면 ✅</div>}
    </div>
  );
};

// ── B | V pair board ──
const Pairs: React.FC<{ev: Ev; t: number; fps: number}> = ({ev, t, fps}) => {
  const p = pop(t, ev.s, fps), o = out(t, ev.e);
  const rows = [[ev.items[0], ev.items[1]], [ev.items[2], ev.items[3]], [ev.items[4], ev.items[5]]];
  return (
    <div style={{position: 'absolute', left: 110, right: 110, top: 790, ...card, padding: '20px 30px', opacity: o, transform: `scale(${0.85 + 0.15 * p})`}}>
      <div style={{display: 'flex', font: `900 46px ${PRE}`, textAlign: 'center', marginBottom: 6}}>
        <div style={{flex: 1, color: SKY}}>B 💋 팝</div><div style={{flex: 1, color: BUT}}>V 🦷 진동</div></div>
      {rows.map((r, i) => (
        <div key={i} style={{display: 'flex', textAlign: 'center'}}>
          {r.map(([at, w, k]: [number, string, string]) => {
            const on = t >= at, q = pop(t, at, fps, 7);
            return <div key={w} style={{flex: 1, font: `900 76px ${PRE}`, color: on ? '#fff' : 'rgba(255,255,255,.28)', transform: `scale(${on ? 0.9 + 0.2 * q : 0.9})`, textShadow: on ? `0 0 24px ${k === 'b' ? SKY : BUT}` : 'none'}}>
              <span style={{color: on ? (k === 'b' ? SKY : BUT) : undefined}}>{w[0]}</span>{w.slice(1)}</div>;
          })}
        </div>
      ))}
    </div>
  );
};

// ── the mirror challenge: karaoke sentence + ×3 ──
const Challenge: React.FC<{ev: Ev; t: number; fps: number}> = ({ev, t, fps}) => {
  const p = pop(t, ev.s, fps, 8), o = out(t, ev.e);
  const three = ev.three[0], n = t < three ? 0 : Math.min(3, 1 + Math.floor((t - three) / 0.75));
  return (
    <div style={{position: 'absolute', left: 70, right: 70, top: 760, opacity: o}}>
      <div style={{textAlign: 'center', transform: `scale(${p}) rotate(${(1 - p) * -8}deg)`}}>
        <span style={{display: 'inline-block', padding: '12px 34px', borderRadius: 50, background: GOLD, font: `900 54px ${PRE}`, color: INK, boxShadow: '0 8px 20px rgba(0,0,0,.4)'}}>✨ 거울 챌린지</span>
      </div>
      <div style={{...card, marginTop: 18, padding: '22px 24px', textAlign: 'center', font: `900 62px ${PRE}`, color: '#fff', lineHeight: 1.2}}>
        {ev.sent.length ? ev.sent.map((w: Wd, i: number) => {
          const q = pop(t, w.t, fps, 8); const shown = t >= w.t - 0.05;
          return <span key={i} style={{display: 'inline-block', marginRight: 18, opacity: shown ? 1 : 0.22, transform: `translateY(${shown ? (1 - q) * -14 : 0}px)`}}><BV text={w.w} /></span>;
        }) : <BV text="Bear’s best vest is very blue." />}
        <div style={{display: 'flex', justifyContent: 'center', gap: 18, marginTop: 18}}>
          {[1, 2, 3].map((k) => {
            const on = n >= k, q = pop(t, three + (k - 1) * 0.75, fps, 7);
            return <div key={k} style={{width: 92, height: 92, borderRadius: 46, background: on ? BUT : 'rgba(255,255,255,.12)', color: on ? INK : 'rgba(255,255,255,.5)', font: `900 50px ${PRE}`, display: 'flex', alignItems: 'center', justifyContent: 'center', transform: `scale(${on ? 0.8 + 0.2 * q : 0.8})`}}>{k}</div>;
          })}
        </div>
        <div style={{font: `800 34px ${PRE}`, color: SKY, marginTop: 12, opacity: n ? 1 : 0}}>천천히 🐢 → 빠르게 🐇</div>
      </div>
    </div>
  );
};

// ── close: small change, big difference; save + follow ──
const Close: React.FC<{ev: Ev; t: number; fps: number}> = ({ev, t, fps}) => {
  const a = pop(t, ev.s, fps), s = pop(t, ev.save, fps, 7), f = pop(t, ev.follow, fps, 7);
  return (
    <div style={{position: 'absolute', left: 70, right: 70, top: 790, textAlign: 'center'}}>
      <div style={{font: `900 64px ${PRE}`, color: '#fff', textShadow: soft, transform: `scale(${a})`}}>작은 변화 → <span style={{color: BUT}}>큰 자신감</span> ✨</div>
      <div style={{display: 'flex', justifyContent: 'center', gap: 24, marginTop: 30}}>
        <div style={{padding: '22px 44px', borderRadius: 60, background: SKY, color: INK, font: `900 60px ${PRE}`, transform: `scale(${f})`, opacity: f}}>＋ 팔로우</div>
        <div style={{padding: '22px 44px', borderRadius: 60, background: BUT, color: INK, font: `900 60px ${PRE}`, transform: `scale(${s}) rotate(${(1 - s) * 10}deg)`, opacity: s}}>📌 저장</div>
      </div>
    </div>
  );
};

// ── 30-second countdown ring (owner: count down from 30 s when Mark starts explaining V and B) ──
const Countdown: React.FC<{ev: Ev; t: number; fps: number}> = ({ev, t, fps}) => {
  const p = pop(t, ev.s, fps, 9), el = t - ev.s, left = Math.max(0, 30 - el), n = Math.ceil(left), done = left <= 0;
  const d = pop(t, ev.s + 30, fps, 7), o = done ? out(t, ev.s + 31.6, 0.3) : 1, tickP = 1 - (el % 1);
  const R = 70, C2 = 2 * Math.PI * R;
  return (
    <div style={{position: 'absolute', left: 60, top: 300, width: 190, height: 190, opacity: o, transform: `scale(${p})`}}>
      <svg width={190} height={190} style={{position: 'absolute', inset: 0, filter: 'drop-shadow(0 6px 14px rgba(0,0,0,.45))'}}>
        <circle cx={95} cy={95} r={86} fill="rgba(20,32,58,.88)" />
        <circle cx={95} cy={95} r={R} fill="none" stroke="rgba(255,255,255,.15)" strokeWidth={14} />
        <circle cx={95} cy={95} r={R} fill="none" stroke={left <= 5 ? '#ff8a8a' : BUT} strokeWidth={14} strokeLinecap="round"
          strokeDasharray={C2} strokeDashoffset={C2 * (1 - left / 30)} transform="rotate(-90 95 95)" />
      </svg>
      <div style={{position: 'absolute', inset: 0, display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center'}}>
        {done ? <div style={{font: `900 46px ${PRE}`, color: BUT, transform: `scale(${d})`}}>완료 ✅</div> : <>
          <div style={{font: `900 78px ${PRE}`, color: '#fff', lineHeight: 1, transform: `scale(${1 + 0.12 * tickP * tickP})`}}>{n}</div>
          <div style={{font: `800 24px ${PRE}`, color: SKY, marginTop: 2}}>초</div></>}
      </div>
    </div>
  );
};

const DayBadge: React.FC<{day: string; t: number; fps: number}> = ({day, t, fps}) => {
  if (!day) return null; const p = pop(t, 6.6, fps, 12);   // not over the hook (BRAND.md)
  return <div style={{position: 'absolute', right: 70, top: 310, padding: '10px 22px', borderRadius: 30, background: 'rgba(20,32,58,.82)', font: `800 30px ${PRE}`, color: CREAM, transform: `scale(${p})`}}>🔥 DAY {day}</div>;
};

// ── end card (owner, 1 Dec 2026): visible logo, big "follow + save for more", Kakao channel line ──
const End: React.FC<{plan: VBPlan; t: number; fps: number}> = ({plan, t, fps}) => {
  const s = plan.speechEnd, a = pop(t, s, fps, 12), b = pop(t, s + 0.2, fps, 8), btn = pop(t, s + 0.45, fps, 8), k = pop(t, s + 2.2, fps, 9);
  const tapF = s + 1.2, tapS = s + 1.9;
  const press = (at: number) => interpolate(t, [at - 0.1, at, at + 0.12], [1, 0.88, 1], clamp);
  const fx = interpolate(t, [s + 0.6, tapF, tapF + 0.25, tapS], [0, 1, 1, 1], clamp), fingerX = t < tapF + 0.25 ? 300 : interpolate(t, [tapF + 0.25, tapS], [300, 720], clamp);
  return (
    <AbsoluteFill style={{background: `radial-gradient(circle at 50% 38%, #34528a, ${NAVY} 58%, #0f1830)`, opacity: interpolate(t, [s, s + 0.25], [0, 1], clamp)}}>
      <div style={{position: 'absolute', left: 0, right: 0, top: 300, textAlign: 'center', opacity: a, transform: `translateY(${(1 - a) * 20}px)`}}>
        <Img src={staticFile('vbmirror/bear.png')} style={{height: 150}} />
        <div><Img src={staticFile('vbmirror/wordmark-cream.png')} style={{width: 440, marginTop: 6}} /></div>
      </div>
      <div style={{position: 'absolute', left: 70, right: 70, top: 590, textAlign: 'center'}}>
        <div style={{font: `900 96px ${PRE}`, color: '#fff', lineHeight: 1.1, textShadow: soft, transform: `scale(${b})`}}>팔로우 & 저장!</div>
        <div style={{font: `900 64px ${PRE}`, color: BUT, marginTop: 10, textShadow: soft, transform: `scale(${b})`}}>발음 꿀팁 더 받아가세요</div>
        <div style={{display: 'flex', justifyContent: 'center', gap: 30, marginTop: 40, transform: `scale(${btn})`}}>
          <div style={{padding: '26px 50px', borderRadius: 70, background: t >= tapF ? 'rgba(255,255,255,.15)' : SKY, border: `4px solid ${SKY}`, color: t >= tapF ? '#fff' : INK, font: `900 64px ${PRE}`, transform: `scale(${press(tapF)})`}}>{t >= tapF ? '팔로잉 ✓' : '＋ 팔로우'}</div>
          <div style={{padding: '26px 50px', borderRadius: 70, background: t >= tapS ? 'rgba(255,255,255,.15)' : BUT, border: `4px solid ${BUT}`, color: t >= tapS ? '#fff' : INK, font: `900 64px ${PRE}`, transform: `scale(${press(tapS)})`}}>{t >= tapS ? '저장됨 ✓' : '📌 저장'}</div>
        </div>
        <div style={{position: 'absolute', left: fingerX, top: 390, font: `110px ${PRE}`, opacity: fx * (t < tapS + 0.4 ? 1 : 0)}}>👆</div>
      </div>
      <div style={{position: 'absolute', left: 80, right: 80, top: 1090, padding: '26px 30px', borderRadius: 36, background: '#FEE500', color: '#191600', textAlign: 'center',
        boxShadow: '0 14px 40px rgba(0,0,0,.45)', opacity: k, transform: `translateY(${(1 - k) * 40}px) scale(${0.9 + 0.1 * k})`}}>
        <div style={{font: `900 46px ${PRE}`}}>💬 내 챌린지, 카카오톡 채널로 보내주세요!</div>
        <div style={{font: `800 40px ${PRE}`, marginTop: 10}}>마크 선생님이 발음을 직접 봐드려요 👨‍🏫</div>
        <div style={{font: `800 32px ${PRE}`, marginTop: 10, opacity: 0.75}}>카카오 채널 링크는 프로필에 ☝️</div>
      </div>
    </AbsoluteFill>
  );
};

export const VBMirror: React.FC<{plan: VBPlan}> = ({plan}) => {
  useFonts();
  const f = useCurrentFrame(), {fps} = useVideoConfig(), t = f / fps;
  const E = (k: string) => plan.events.find((e) => e.kind === k)!;
  const live = (e: Ev) => t >= e.s - 0.05 && t < e.e + 0.3;
  const cap = plan.captions.find((c) => t >= c.s && t < c.e + 0.05);
  const capTop = 1240;
  return (
    <AbsoluteFill style={{background: `linear-gradient(180deg, #2b2420, ${NAVY} 92%)`}}>
      <Footage plan={plan} src="vbmirror/mark.mov" />
      <AbsoluteFill style={{top: 1920 - LIFT - 120, background: `linear-gradient(180deg, transparent, ${INK} 60%)`}} />
            <AbsoluteFill style={{background: 'linear-gradient(180deg, rgba(0,0,0,.25), transparent 22%, transparent 55%, rgba(8,12,24,.55) 78%, rgba(8,12,24,.7))'}} />
      {live(E('mirror')) && <Mirror ev={E('mirror')} t={t} fps={fps} />}
      {live(E('hook')) && <><Headline ev={E('hook')} t={t} fps={fps} /><HookFront ev={E('hook')} t={t} fps={fps} /></>}
      {live(E('nov')) && <NoV ev={E('nov')} t={t} fps={fps} />}
      {live(E('mouthB')) && <MouthB ev={E('mouthB')} t={t} fps={fps} />}
      {live(E('mouthV')) && <MouthV ev={E('mouthV')} t={t} fps={fps} />}
      {live(E('pairs')) && <Pairs ev={E('pairs')} t={t} fps={fps} />}
      {live(E('challenge')) && <Challenge ev={E('challenge')} t={t} fps={fps} />}
      {live(E('close')) && <Close ev={E('close')} t={t} fps={fps} />}
      {t >= E('nov').s && t < E('nov').s + 32 && <Countdown ev={E('nov')} t={t} fps={fps} />}
      {t < plan.speechEnd && <DayBadge day={plan.day} t={t} fps={fps} />}
      {cap && <Caption key={cap.s} c={cap} t={t} fps={fps} top={capTop} />}
      {t >= plan.speechEnd && <End plan={plan} t={t} fps={fps} />}
    </AbsoluteFill>
  );
};
