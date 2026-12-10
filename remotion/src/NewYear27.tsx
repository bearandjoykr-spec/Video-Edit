// 2027 새해영어 🐑 (Joy, 8 Dec 2026) — projects/2027-01-newyear-english. Joy's real footage (no background swap).
// v2 (Joy: '머리에 넣지 말고 프로그램 아이콘처럼 오른쪽 상단에', '자막은 성인 영유 1기 첫 번째 영상 폰트 스타일과 편집 기술로'):
// the title is a programme icon top-right (after Joy's mock-up: cream rounded square, navy rounded type, yellow sparkle and arc, BEAR & JOY),
// captions are the AdultYeongyu.tsx style (Do Hyeon, white with soft shadow, bigger mint keywords, mint (aside) line, label chips
// Joy T 🇰🇷 / Mark T 🇬🇧), and its editing: push-ins on emphasis, ONE pull-back onto sky-blue paper, ONE spin (the hand-over Joy → Mark),
// ONE wiggling keyword (영어로). While Mark reads: a mint level chip and a white read-along card (English in Patrick Hand, small Korean
// in Gaegu under each line, the sentence he is saying highlighted). All text in y 300–1450, 90 px side margins.
import React, {useEffect, useState} from 'react';
import {AbsoluteFill, Easing, OffthreadVideo, continueRender, delayRender, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
import plan from './newyear27.json';

const EMO = "'Apple Color Emoji', 'Noto Color Emoji', sans-serif";
const CAP = `'Do Hyeon', ${EMO}`, JUA = `'Jua', ${EMO}`, HAND = `'Gaegu', ${EMO}`, PAT = `'Patrick Hand', 'Gaegu', ${EMO}`;
const DODUM = `'Gowun Dodum', ${EMO}`, ASIDE = '#FFC9E4';  // Joy, 8 Dec: (aside) in a pastel colour of its own, 굴림-like rounded gothic
const MINT = '#C8F5C4', PINK = '#F8C8E6', WHITE = '#FFFFFF', SKY = '#AECCE6', NAVY = '#13234F', GOLD = '#F2B705', CREAM = '#FBF6EA', INK = '#1E2A3A';
const SHADOW = '0 0 3px rgba(0,0,0,.95), 0 2px 6px rgba(0,0,0,.85), 0 4px 16px rgba(0,0,0,.45)';
const clamp = {extrapolateLeft: 'clamp' as const, extrapolateRight: 'clamp' as const};
const useFonts = () => {
  const [h] = useState(() => delayRender('fonts'));
  useEffect(() => {
    Promise.all([['Do Hyeon', 'DoHyeon-Regular.ttf'], ['Gowun Dodum', 'GowunDodum-Regular.ttf'], ['Gaegu', 'Gaegu-Bold.ttf'], ['Jua', 'Jua-Regular.ttf'], ['Patrick Hand', 'PatrickHand.ttf'], ['Noto Color Emoji', 'Yq6P-KqIXTD0t4D9z1ESnKM3-HpFab4.ttf']]
      .map(([n, f]) => new FontFace(n, `url(${staticFile('fonts/' + f)})`).load()).concat(new FontFace('Pretendard', `url(${staticFile('fonts/Pretendard-ExtraBold.woff2')})`, {weight: '800'}).load()))
      .then((fs) => { fs.forEach((x) => document.fonts.add(x)); continueRender(h); }).catch(() => continueRender(h));
  }, [h]);
};
type Cap = {s: number; e: number; text: string; l2?: number};
type Sent = {s: number; en: string; ko: string};
type Level = {s: number; e: number; name: string; ko: string; sents: Sent[]};
// one per caption in newyear27.json. [..] keyword (mint, bigger); {..} keyword that wiggles; aside = small mint line; chip = label box
type Sty = {t: string; aside?: string; chip?: [string, string]; cam?: 'in' | 'out'; big?: boolean};
const S: Sty[] = [
  {t: '[잠깐] 잠깐! ✋', chip: ['Joy T 🇰🇷', PINK], cam: 'in', big: true},
  {t: '[2027년] 영어 목표,'},
  {t: '영국인 마크랑\n{영어로} 말해볼까요?'},
  {t: '오늘은 [초급·중급]\n버전으로 준비했어요!', aside: '(듣고 따라 말하며 영어 말하기를 연습해요!)'},
  {t: "Let's start with the [beginner]\nand [intermediate] versions.", chip: ['Mark T 🇬🇧', MINT]},
  {t: '[고급 버전]도\n받아보고 싶다면', chip: ['Joy T 🇰🇷', PINK], cam: 'out'},
  {t: '댓글에 [\'고급\']이라고\n남겨주세요 💬', chip: ['댓글', PINK], cam: 'in'},
  {t: '[대본] 보내드릴게요!'},
  {t: '그럼 안녕! 👋'},
];

const Line: React.FC<{text: string; size: number; t: number}> = ({text, size, t}) => {
  const parts = text.split(/(\[[^\]]+\]|\{[^}]+\})/).filter(Boolean);
  return <div style={{whiteSpace: 'nowrap'}}>{parts.map((p, i) => p.startsWith('[')
    ? <span key={i} style={{color: MINT, fontSize: size * 1.38}}>{p.slice(1, -1)}</span>
    : p.startsWith('{')
      ? <span key={i} style={{color: MINT, fontSize: size * 1.38, display: 'inline-block'}}>{Array.from(p.slice(1, -1)).map((ch, j) =>
          <span key={j} style={{display: 'inline-block', transform: `translateY(${Math.sin(t * 9 - j * 1.1) * 10}px) rotate(${Math.cos(t * 9 - j * 1.1) * 8}deg) scaleY(${1 + Math.sin(t * 9 - j * 1.1 + 1) * .08})`}}>{ch}</span>)}</span>
      : <span key={i} style={{color: WHITE}}>{p}</span>)}</div>;
};

// programme icon, after Joy's mock-up (8 Dec)
export const Icon: React.FC<{k: number; t: number; sz?: number; left?: boolean}> = ({k, t, sz = 1, left = false}) => { const W = 240; const fat: React.CSSProperties = {WebkitTextStroke: `2.5px ${NAVY}`};
  return <div style={{position: 'absolute', [left ? 'left' : 'right']: 90, top: 300, width: W, height: W, transform: `scale(${k * sz}) rotate(${3 * Math.sin(t * 1.6)}deg)`, transformOrigin: sz === 1 ? '50% 50%' : left ? '0 0' : '100% 0'}}>
    <div style={{position: 'absolute', inset: 0, background: CREAM, borderRadius: 58, boxShadow: '0 12px 26px rgba(0,0,0,.32), inset 0 -4px 0 rgba(0,0,0,.05)'}} />
    <svg width={W} height={W} viewBox="0 0 240 240" style={{position: 'absolute', inset: 0}}>
      {[[-40, 8], [0, 0], [40, 8]].map(([a], i) => { const r = (a - 90) * Math.PI / 180, tw = .75 + .25 * Math.sin(t * 6 + i);
        return <line key={i} x1={120 + Math.cos(r) * 14} y1={40 + Math.sin(r) * 14} x2={120 + Math.cos(r) * (14 + 13 * tw)} y2={40 + Math.sin(r) * (14 + 13 * tw)} stroke={GOLD} strokeWidth={7} strokeLinecap="round" />; })}
      <path d="M62 96 Q120 84 178 96" fill="none" stroke={GOLD} strokeWidth={5} strokeLinecap="round" />
      <g transform="translate(120 210)" fill="none" stroke={NAVY} strokeWidth={1.6}><path d="M-8 -2 a8 6 0 0 1 16 0" /><circle cx={-7} cy={-6} r={2.4} /><circle cx={7} cy={-6} r={2.4} /></g>
    </svg>
    <div style={{position: 'absolute', left: 0, right: 0, top: 40, textAlign: 'center', fontFamily: JUA, color: NAVY, fontSize: 54, lineHeight: 1, letterSpacing: 0, ...fat}}>2027</div>
    <div style={{position: 'absolute', left: 0, right: 0, top: 100, textAlign: 'center', fontFamily: JUA, color: NAVY, fontSize: 54, lineHeight: .98, letterSpacing: 2, ...fat}}>새해<br />영어</div>
    <div style={{position: 'absolute', left: 0, right: 0, top: 216, textAlign: 'center', fontFamily: "'Pretendard', sans-serif", fontWeight: 800, color: NAVY, fontSize: 11, letterSpacing: 3}}>BEAR &amp; JOY</div>
    <div style={{position: 'absolute', left: -26, bottom: -14, fontFamily: EMO, fontSize: 58, transform: `translateY(${Math.abs(Math.sin(t * 3)) * -6}px) rotate(-8deg)`}}>🐑</div>
  </div>; };

const LINES: Record<string, string[]> = {
  '초급': ['In 2027, I want to speak English.', 'I will practise every day.', 'I will make mistakes, but…'],
  '중급': ['One of my goals for 2027 is to', 'speak English with more confidence.', "I'll practise a little every day…"],
};
const Letters: React.FC<{t: number; s: number; sp: (s: number, d?: number, st?: number) => number}> = ({t, s, sp}) => {
  const ke = sp(s, 14, 200);
  const sheets: [string, string, number, number][] = [['초급', MINT, -11, -150], ['고급', '#FFE9A8', 0, 0], ['중급', PINK, 11, 150]];
  return <div style={{position: 'absolute', left: 0, right: 0, top: 1060, height: 390, overflow: 'hidden', opacity: Math.min(1, ke * 1.5), transform: `translateY(${(1 - ke) * 80}px)`}}>
    <div style={{position: 'absolute', left: 240, top: 170, width: 600, height: 220, background: '#E3D2B1', borderRadius: '10px 10px 0 0'}} />
    {/* sheets behind the envelope front */}
    {sheets.map(([lv, col, rot, dx], i) => { const k = sp(s + .25 + [0, .3, .15][i], 12, 170); const up = 210 * k + (i === 1 ? 30 * k : 0);
      return <div key={lv} style={{position: 'absolute', left: 540 - 140 + dx, top: 260 - up, width: 280, height: 330, background: '#FFFDF7', borderRadius: 12,
        boxShadow: '0 6px 16px rgba(0,0,0,.25)', transform: `rotate(${rot * k}deg)`, transformOrigin: '50% 100%', padding: '14px 16px', boxSizing: 'border-box', zIndex: i === 1 ? 2 : 1}}>
        <div style={{display: 'flex', alignItems: 'center', justifyContent: 'space-between'}}>
          <span style={{fontFamily: CAP, fontSize: 30, background: col, color: '#1E2A22', padding: '0 10px'}}>{lv}</span>
          <span style={{fontFamily: EMO, fontSize: 24}}>{lv === '고급' ? '✨' : '🐑'}</span></div>
        <div style={{fontFamily: PAT, fontSize: 21, lineHeight: 1.25, color: INK, marginTop: 8, filter: lv === '고급' ? 'blur(4px)' : undefined}}>
          {(LINES[lv] ?? ['One of the goals I have set', 'for myself in 2027 is to', 'express my ideas fluently…']).map((l, j) => <div key={j}>{l}</div>)}</div>
      </div>; })}
    {/* envelope */}
    <svg width={600} height={230} viewBox="0 0 600 230" style={{position: 'absolute', left: 240, top: 160, zIndex: 3, filter: 'drop-shadow(0 14px 22px rgba(0,0,0,.35))'}}>
      <path d="M0 0 L300 120 L600 0 L600 230 L0 230 Z" fill="#F3E7CF" />
      <path d="M0 230 L250 105 M600 230 L350 105" stroke="#D9C7A4" strokeWidth={4} fill="none" />
      <path d="M0 0 L300 120 L600 0" stroke="#D9C7A4" strokeWidth={4} fill="none" />
    </svg>
    <div style={{position: 'absolute', left: 0, right: 0, top: 300, textAlign: 'center', zIndex: 4}}>
      <span style={{display: 'inline-block', fontFamily: CAP, fontSize: 40, color: NAVY, letterSpacing: -1, transform: `scale(${sp(s + .7, 10, 220)})`}}>2027 새해영어 대본 <span style={{color: '#E07A9B'}}>3종</span> 💌</span></div>
  </div>;
};

export const NewYear27: React.FC = () => {
  useFonts();
  const frame = useCurrentFrame(); const {fps} = useVideoConfig(); const t = frame / fps;
  const sp = (s: number, d = 12, st = 200) => spring({frame: Math.round((t - s) * fps), fps, config: {damping: d, stiffness: st, mass: .6}});
  const caps = plan.caps as Cap[]; const levels = plan.levels as Level[];
  const ci = caps.findIndex((c) => t >= c.s && t < c.e); const cap = ci >= 0 ? caps[ci] : null; const sty = ci >= 0 ? S[ci] : null;
  const lv = levels.find((l) => t >= l.s && t < l.e);

  // camera (AdultYeongyu): push-ins, one pull-back, one spin at the hand-over to Mark
  const ease = Easing.inOut(Easing.cubic);
  let zoom = 1, pull = 0;
  caps.forEach((c, i) => { const cm = S[i]?.cam; if (!cm) return; const a = Math.min(.45, (c.e - c.s) / 3);
    const k = interpolate(t, [c.s, c.s + a, c.e - a, c.e], [0, 1, 1, 0], {...clamp, easing: ease});
    if (cm === 'in') zoom = Math.max(zoom, 1 + .14 * k); else pull = Math.max(pull, k); });
  const spinP = interpolate(t, [plan.mark - .32, plan.mark + .32], [0, 1], {...clamp, easing: ease}); const spinning = spinP > 0 && spinP < 1;
  pull = Math.max(pull, spinning ? Math.sin(spinP * Math.PI) * .9 : 0);
  const scaleOut = 1 - .16 * pull;

  return (
    <AbsoluteFill style={{background: SKY, overflow: 'hidden'}}>
      <AbsoluteFill style={{backgroundImage: `url(${staticFile('paper/tex-mulberry.png')})`, backgroundSize: '700px', mixBlendMode: 'soft-light', opacity: .9}} />
      <AbsoluteFill style={{transform: `scale(${scaleOut * zoom}) rotate(${spinP * 360}deg)`, transformOrigin: '50% 45%', borderRadius: 34 * pull, overflow: 'hidden',
        boxShadow: pull > .01 ? `0 30px 60px rgba(0,0,0,${.3 * pull})` : undefined}}>
        <OffthreadVideo src={staticFile('newyear27/main.mp4')} style={{width: '100%', height: '100%', objectFit: 'cover'}} />
      </AbsoluteFill>

      <Icon k={sp(.15, 10, 180)} t={t} />

      {/* read-along card while Mark reads */}
      {lv && (() => { const k = sp(lv.s, 14, 200); const first = lv === levels[0]; const kin = first ? k : 1; const pop = first ? 1 : .94 + .06 * k;
        const big = lv.name === 'Beginner'; const en = big ? 60 : 49, ko = big ? 40 : 34;
        const act = lv.sents.reduce((a, s, i) => (t >= s.s - .1 ? i : a), -1);
        return <div style={{position: 'absolute', left: 90, right: 90, bottom: 1920 - 1450, opacity: Math.min(1, kin * 1.5), transform: `translateY(${(1 - kin) * 120}px) scale(${pop})`, transformOrigin: '50% 100%'}}>
          <div key={lv.name} style={{marginBottom: 14, transform: `scale(${sp(lv.s, 10, 240)})`, transformOrigin: '0 100%'}}>
            <span style={{display: 'inline-block', fontFamily: CAP, fontSize: 48, color: '#1E2A22', background: big ? MINT : PINK, padding: '2px 18px'}}>{lv.ko} · {lv.name}</span></div>
          <div style={{background: '#FFFDF7', borderRadius: 22, padding: '22px 26px 24px', boxShadow: '0 14px 34px rgba(0,0,0,.35)'}}>
            {lv.sents.map((s, i) => { const on = i === act; const hk = on ? interpolate(t, [s.s - .1, s.s + .25], [0, 1], {...clamp, easing: Easing.out(Easing.cubic)}) : 0;
              return <div key={i} style={{marginTop: i ? 12 : 0}}>
                <div style={{fontFamily: PAT, fontSize: en, lineHeight: 1.12, color: INK}}>
                  <span style={{backgroundImage: `linear-gradient(${MINT}, ${MINT})`, backgroundRepeat: 'no-repeat', backgroundSize: `${hk * 100}% 72%`, backgroundPosition: '0 70%',
                    boxDecorationBreak: 'clone', WebkitBoxDecorationBreak: 'clone', padding: '0 4px'}}>{s.en}</span></div>
                <div style={{fontFamily: HAND, fontSize: ko, lineHeight: 1.15, color: '#6A7889', paddingLeft: 4}}>{s.ko}</div></div>; })}
          </div></div>; })()}

      {/* Joy, 8 Dec: on '대본 보내드릴게요' the scripts peek out of an envelope like letters, so viewers see they get something */}
      {t >= caps[7].s && <Letters t={t} s={caps[7].s} sp={sp} />}

      {/* captions (AdultYeongyu style) */}
      {cap && sty && !lv && !spinning && (() => { const lines = sty.t.split('\n');
        const units = (l: string) => { let u = 0; l.split(/(\[[^\]]+\]|\{[^}]+\})/).filter(Boolean).forEach((p) => { const w = Array.from(p.replace(/[[\]{}]/g, '')).reduce((n, ch) => n + (/[\u3131-\uD79D]/.test(ch) ? 1 : .5), 0); u += /^[[{]/.test(p) ? w * 1.38 : w; }); return u; };
        const fit = 900 / (Math.max(...lines.map(units)) * .86);
        const size = Math.min(sty.big ? 78 : 62, fit); const k = sp(cap.s, 16, 260);
        const h = lines.length * size * 1.5 + (sty.aside ? 52 : 0) + (sty.chip ? 74 : 0);
        return <div key={cap.s} style={{position: 'absolute', left: 90, right: 90, top: ci >= 7 ? 930 : Math.min(1450 - h, 1100), textAlign: 'center', fontFamily: CAP,
          letterSpacing: -1.5, textShadow: SHADOW, opacity: Math.min(1, k * 1.6), transform: `translateY(${(1 - k) * 8}px)`}}>
          {sty.chip && <div style={{marginBottom: 14}}><span style={{display: 'inline-block', fontFamily: CAP, fontSize: 44, color: '#1E2A22', background: sty.chip[1], padding: '2px 16px',
            textShadow: 'none', transform: `scale(${sp(cap.s, 10, 240)})`}}>{sty.chip[0]}</span></div>}
          {sty.aside && <div style={{fontFamily: DODUM, fontSize: Math.min(40, size * .78), color: ASIDE, WebkitTextStroke: `1px ${ASIDE}`, letterSpacing: -1, marginBottom: 6, whiteSpace: 'nowrap'}}>{sty.aside}</div>}
          {lines.map((l, i) => { const show = i === 0 || !cap.l2 || t >= cap.l2; const lk = i > 0 && cap.l2 ? sp(cap.l2, 14, 260) : 1;
            return <div key={i} style={{fontSize: size, lineHeight: 1.22, visibility: show ? 'visible' : 'hidden', opacity: Math.min(1, lk * 1.6), transform: `translateY(${(1 - lk) * 10}px)`}}>
              <Line text={l} size={size} t={t} /></div>; })}
        </div>; })()}
    </AbsoluteFill>
  );
};
