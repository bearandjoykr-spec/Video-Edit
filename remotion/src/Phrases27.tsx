// 새해릴스 2 — "늘 쓰던 영어 표현, 이렇게 바꿔보세요!" (Joy, 10 Dec 2026) — projects/2027-01-newyear-phrases. Real footage.
// Same look as 2027 새해영어 (NewYear27): the programme icon (Joy: a little smaller), reel-1 captions (Do Hyeon, mint keywords, chips),
// pastel-pink Gowun Dodum for small lines. Joy's rule for this one: while Joy asks (Mark is looking down) her question covers Mark's
// face; while Mark answers, his phrase sits on his chest. The icon is top-right in Joy's shots and top-left in the over-the-shoulder
// shot, where Mark's head is top-right. On the 'Cheers!' CTA the one-page sheet of the 10 phrases peeks in (show the freebie).
// All text in y 300–1450, 90 px side margins.
import React, {useEffect, useState} from 'react';
import {AbsoluteFill, Easing, OffthreadVideo, continueRender, delayRender, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
import plan from './phrases27.json';
import {Icon} from './NewYear27';

const EMO = "'Apple Color Emoji', 'Noto Color Emoji', sans-serif";
const CAP = `'Do Hyeon', ${EMO}`, DODUM = `'Gowun Dodum', ${EMO}`, PAT = `'Patrick Hand', 'Gaegu', ${EMO}`;
const MINT = '#C8F5C4', PINK = '#F8C8E6', ASIDE = '#FFC9E4', WHITE = '#FFFFFF', NAVY = '#13234F', INK = '#1E2A3A', GREY = '#D5DCE4';
const SHADOW = '0 0 3px rgba(0,0,0,.95), 0 2px 6px rgba(0,0,0,.85), 0 4px 16px rgba(0,0,0,.45)';
const clamp = {extrapolateLeft: 'clamp' as const, extrapolateRight: 'clamp' as const};
const useFonts = () => {
  const [h] = useState(() => delayRender('fonts'));
  useEffect(() => {
    Promise.all([['Do Hyeon', 'DoHyeon-Regular.ttf'], ['Gowun Dodum', 'GowunDodum-Regular.ttf'], ['Jua', 'Jua-Regular.ttf'], ['Patrick Hand', 'PatrickHand.ttf'], ['Gaegu', 'Gaegu-Bold.ttf'],
      ['Noto Color Emoji', 'Yq6P-KqIXTD0t4D9z1ESnKM3-HpFab4.ttf']].map(([n, f]) => new FontFace(n, `url(${staticFile('fonts/' + f)})`).load())
      .concat(new FontFace('Pretendard', `url(${staticFile('fonts/Pretendard-ExtraBold.woff2')})`, {weight: '800'}).load(),
        new FontFace('Playfair Display', `url(${staticFile('fonts/nuFvD-vYSZviVYUb_rj3ij__anPXJzDwcbmjWBN2PKeiukDQ.ttf')})`).load()))
      .then((fs) => { fs.forEach((x) => document.fonts.add(x)); continueRender(h); }).catch(() => continueRender(h));
  }, [h]);
};
type Cap = {s: number; e: number; text: string};
type Item = {s: number; l2: number; x: number; a: number; e: number; q: string; koOld: string; old: string; new: string; koNew: string};

const units = (l: string) => { let u = 0; l.split(/(\[[^\]]+\])/).filter(Boolean).forEach((p) => {
  const w = Array.from(p.replace(/[[\]]/g, '')).reduce((n, ch) => n + (/[ㄱ-힝]/.test(ch) ? 1 : .5), 0); u += p.startsWith('[') ? w * 1.3 : w; }); return u; };
const fitSize = (lines: string[], width: number, max: number) => Math.min(max, width / (Math.max(...lines.map(units)) * .86));
const Line: React.FC<{text: string; size: number}> = ({text, size}) =>
  <div style={{whiteSpace: 'nowrap'}}>{text.split(/(\[[^\]]+\])/).filter(Boolean).map((p, i) => p.startsWith('[')
    ? <span key={i} style={{color: MINT, fontSize: size * 1.3}}>{p.slice(1, -1)}</span> : <span key={i} style={{color: WHITE}}>{p}</span>)}</div>;
const Chip: React.FC<{text: string; col: string; k: number; size?: number}> = ({text, col, k, size = 42}) =>
  <span style={{display: 'inline-block', fontFamily: CAP, fontSize: size, color: '#1E2A22', background: col, padding: '2px 16px', textShadow: 'none', transform: `scale(${k})`}}>{text}</span>;

const SHEET = [["It's okay.", 'No worries!'], ["I'll pay.", "It's on me!"], ["I'm very hungry.", "I'm starving!"], ['Yes.', 'Sounds good!'], ['No, thank you.', "I'm alright, thanks!"]];

// Joy's 성인 영유 중급반 bus (her mock-up, 10 Dec), rebuilt at its own 786 px scale
const Win: React.FC<{x: number; y: number; w: number; h: number; r?: string}> = ({x, y, w, h, r = '12px'}) =>
  <div style={{position: 'absolute', left: x, top: y, width: w, height: h, borderRadius: r, border: '4px solid #1E2A44', boxSizing: 'border-box',
    background: 'linear-gradient(160deg, #EAF2FA 0%, #C9DBEC 55%, #AFC7DF 100%)'}} />;
const Wheel: React.FC<{x: number; rot: number}> = ({x, rot}) =>
  <div style={{position: 'absolute', left: x - 36, top: 304, width: 72, height: 72, borderRadius: 36, background: '#2B3150', display: 'flex', alignItems: 'center', justifyContent: 'center'}}>
    <div style={{width: 44, height: 44, borderRadius: 22, background: '#A9B0C8', display: 'flex', alignItems: 'center', justifyContent: 'center', transform: `rotate(${rot}deg)`}}>
      <div style={{width: 30, height: 30, borderRadius: 15, background: '#0F1424', position: 'relative'}}>
        {[0, 90, 180, 270].map((a) => <div key={a} style={{position: 'absolute', left: 13, top: 1, width: 4, height: 6, background: '#A9B0C8', transformOrigin: '2px 14px', transform: `rotate(${a}deg)`}} />)}</div></div></div>;
const Bus: React.FC<{rot: number}> = ({rot}) =>
  <div style={{position: 'relative', width: 786, height: 390}}>
    <div style={{position: 'absolute', left: 60, right: 40, top: 330, height: 40, borderRadius: '50%', background: 'rgba(0,0,0,.28)', filter: 'blur(14px)'}} />
    <div style={{position: 'absolute', left: 32, top: 18, width: 718, height: 324, borderRadius: '40px 40px 16px 16px', overflow: 'hidden',
      background: 'linear-gradient(180deg, #DE4B43 0%, #C93A36 55%, #B02A2C 100%)', boxShadow: 'inset 0 4px 0 rgba(255,255,255,.18)'}}>
      <div style={{position: 'absolute', left: 0, right: 0, bottom: 0, height: 26, background: '#23273A'}} /></div>
    {[58, 151, 243, 336, 428, 520].map((x) => <Win key={x} x={x} y={40} w={80} h={80} />)}
    <div style={{position: 'absolute', left: 612, top: 40, width: 112, height: 80, borderRadius: 14, background: '#141824', display: 'flex', alignItems: 'center', justifyContent: 'center',
      fontFamily: "'Pretendard', sans-serif", fontWeight: 800, fontSize: 36, color: '#F2CE52'}}>중급</div>
    <div style={{position: 'absolute', left: 58, top: 136, width: 666, height: 66, borderRadius: 10, background: '#F4EFE7', borderBottom: '4px solid #C9A64A', boxSizing: 'border-box',
      display: 'flex', alignItems: 'center', padding: '0 20px', gap: 14}}>
      <span style={{fontFamily: "'Pretendard', sans-serif", fontWeight: 800, fontSize: 30, color: '#1E2A44', whiteSpace: 'nowrap'}}>성인 영유 <span style={{fontFamily: EMO, fontSize: 22}}>🇬🇧🇰🇷</span></span>
      <span style={{fontFamily: "'Pretendard', sans-serif", fontWeight: 800, fontSize: 14, letterSpacing: 2, color: '#5B6275', marginLeft: 12, whiteSpace: 'nowrap'}}>INTERMEDIATE · 1기</span>
      <span style={{marginLeft: 'auto', fontFamily: "'Playfair Display', Georgia, serif", fontSize: 25, color: '#1E2A44', whiteSpace: 'nowrap'}}>one level up</span></div>
    {[58, 141, 224, 307, 390, 473].map((x) => <Win key={x} x={x} y={220} w={70} h={72} />)}
    <Win x={556} y={220} w={30} h={72} r="10px 0 0 10px" /><Win x={584} y={220} w={30} h={72} r="0 10px 10px 0" />
    <Win x={626} y={220} w={98} h={72} r="12px 34px 12px 12px" />
    <div style={{position: 'absolute', left: 716, top: 286, width: 24, height: 18, borderRadius: 9, background: '#FFF3D6', boxShadow: '0 0 18px 8px rgba(255,236,190,.65)'}} />
    <Wheel x={154} rot={rot} /><Wheel x={606} rot={rot} />
  </div>;

export const Phrases27: React.FC = () => {
  useFonts();
  const frame = useCurrentFrame(); const {fps} = useVideoConfig(); const t = frame / fps;
  const sp = (s: number, d = 12, st = 200) => spring({frame: Math.round((t - s) * fps), fps, config: {damping: d, stiffness: st, mass: .6}});
  const items = plan.items as Item[]; const ex = plan.extra; const shot2 = t >= plan.shot2 && t < plan.shot3;
  const low = [...(plan.intro as Cap[]), ...(plan.outro as Cap[])].find((c) => t >= c.s && t < c.e);
  // a gentle push-in on each of Mark's answers (reel-1 camera, restrained)
  let zoom = 1;
  items.forEach((it) => { zoom = Math.max(zoom, 1 + .06 * interpolate(t, [it.a, it.a + .3, it.e - .25, it.e], [0, 1, 1, 0], {...clamp, easing: Easing.inOut(Easing.cubic)})); });

  return (
    <AbsoluteFill style={{background: '#000', overflow: 'hidden'}}>
      <AbsoluteFill style={{transform: `scale(${zoom})`, transformOrigin: '78% 30%'}}>
        <OffthreadVideo src={staticFile('phrases27/main.mp4')} style={{width: '100%', height: '100%', objectFit: 'cover'}} />
      </AbsoluteFill>

      {/* programme icon, 72% of last reel's; it moves to the other corner with the shot (pops in again on the cut) */}
      <Icon key={shot2 ? 'l' : 'r'} left={shot2} sz={.72} k={sp(shot2 ? plan.shot2 : t < plan.shot2 ? .15 : plan.shot3, 10, 180)} t={t} />

      {/* Joy's question on a card that covers Mark's whole face (Joy, 10 Dec: text alone over his face looked awkward); his head stays in
          x 630–905, y 290–640 for all five questions */}
      {items.map((it, i) => { if (t < it.s - .05 || t >= it.a + .15) return null; const k = sp(it.s - .05, 13, 230); const lk = sp(it.l2, 14, 260);
        const out = interpolate(t, [it.a - .05, it.a + .15], [1, 0], {...clamp, easing: Easing.in(Easing.cubic)});
        const q = it.q.split('\n'); const size = fitSize(q, 440, 56), size2 = fitSize([`“${it.koOld}”`], 440, 60); const xk = interpolate(t, [it.x, it.x + .2], [0, 1], {...clamp, easing: Easing.out(Easing.cubic)});
        return <div key={i} style={{position: 'absolute', left: 470, right: 90, top: 300, height: 390, background: '#FFFDF7', borderRadius: 30, boxShadow: '0 16px 34px rgba(0,0,0,.35)',
          display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center', textAlign: 'center', fontFamily: CAP, letterSpacing: -1.5, color: NAVY,
          transform: `scale(${(.6 + .4 * k) * (.85 + .15 * out)}) rotate(${-1.5 * k}deg)`, opacity: Math.min(1, k * 1.6) * out}}>
          <div style={{marginBottom: 14}}><Chip text={`${i + 1} / 5`} col={MINT} k={sp(it.s + .05, 10, 240)} /></div>
          {q.map((l, j) => <div key={j} style={{fontSize: size, lineHeight: 1.18, whiteSpace: 'nowrap'}}>{l}</div>)}
          <div style={{fontSize: size2, lineHeight: 1.3, marginTop: 8, whiteSpace: 'nowrap', visibility: t >= it.l2 ? 'visible' : 'hidden', opacity: Math.min(1, lk * 1.6),
            transform: `translateY(${(1 - lk) * 10}px)`}}>
            {/* Joy, 10 Dec: no '대신' line; when she says 대신 a red bar strikes the old phrase through the middle */}
            <span style={{position: 'relative', display: 'inline-block'}}>“<span style={{color: '#D9568A'}}>{it.koOld}</span>”
              <span style={{position: 'absolute', left: -6, top: '52%', height: 8, marginTop: -4, width: `calc(${xk * 100}% + 12px)`, background: '#E5383B', borderRadius: 4}} /></span></div>
        </div>; })}

      {/* Mark's answer on his chest; it stays a moment into the next question */}
      {items.map((it, i) => { const end = i + 1 < items.length ? it.e + 1.1 : it.e; if (t < it.a || t >= end) return null;
        const k = sp(it.a, 11, 230); const out = interpolate(t, [end - .25, end], [1, 0], clamp); const size = fitSize([it.new], 540, 84);
        return <div key={i} style={{position: 'absolute', left: 400, right: 120, top: 830, textAlign: 'center', fontFamily: CAP, letterSpacing: -1, textShadow: SHADOW, opacity: Math.min(1, k * 1.6) * out}}>
          <div style={{fontFamily: PAT, fontSize: 52, color: GREY, letterSpacing: 0}}><span style={{textDecoration: 'line-through', textDecorationThickness: 4, textDecorationColor: '#FF8FA3'}}>{it.old}</span> →</div>
          <div style={{fontSize: size, lineHeight: 1.1, color: MINT, transform: `scale(${.7 + .3 * k})`}}>{it.new}</div>
          <div style={{fontFamily: DODUM, fontSize: 40, color: ASIDE, WebkitTextStroke: `1px ${ASIDE}`, marginTop: 6}}>“{it.koNew}”</div>
        </div>; })}

      {/* Mark's one more thing — Korean only (Joy, 10 Dec: English lines out, more margin so Instagram never crops it) */}
      {t >= ex.s && t < ex.e && (() => { const k = sp(ex.s, 14, 240), k2 = sp(ex.l2, 14, 240); const L1 = '아, 그리고 [하나 더!]', L2 = ['[중급 버스]가 새로 생겼어요,', '웹사이트에서 확인해 보세요!'];
        const size = fitSize([L1, ...L2], 700, 58);
        return <div style={{position: 'absolute', left: 190, right: 190, top: 790, textAlign: 'center', fontFamily: CAP, letterSpacing: -1.5, textShadow: SHADOW}}>
          <div style={{marginBottom: 10, opacity: Math.min(1, k * 1.6)}}><Chip text="Mark T 🇬🇧" col={MINT} k={k} size={40} /></div>
          <div style={{fontSize: size, lineHeight: 1.22, opacity: Math.min(1, k * 1.6)}}><Line text={L1} size={size} /></div>
          <div style={{opacity: Math.min(1, k2 * 1.6), visibility: t >= ex.l2 ? 'visible' : 'hidden', transform: `translateY(${(1 - k2) * 10}px)`}}>
            {L2.map((l, j) => <div key={j} style={{fontSize: size, lineHeight: 1.22}}><Line text={l} size={size} /></div>)}</div>
        </div>; })()}

      {/* Joy, 10 Dec: the 성인 영유 중급반 bus drives past while Mark talks about the new intermediate bus: in from the left, a short stop
          in the middle on 'intermediate bus', then off to the right before Joy's CTA */}
      {t >= ex.l2 - .3 && t < ex.e + .1 && (() => {
        const inK = interpolate(t, [ex.l2 - .3, ex.l2 + 1.1], [0, 1], {...clamp, easing: Easing.out(Easing.cubic)});
        const outK = interpolate(t, [ex.e - .75, ex.e + .1], [0, 1], {...clamp, easing: Easing.in(Easing.cubic)});
        const x = -760 + inK * (540 - 354 + 760) + outK * 1100; const moving = (inK > 0 && inK < .98) || outK > 0;
        const rot = (x + 760) * 1.6; const bob = moving ? Math.abs(Math.sin(t * 18)) * -4 : Math.sin(t * 3) * 1.5;
        return <div style={{position: 'absolute', left: x, top: 1125, transform: `scale(.9) translateY(${bob}px)`, transformOrigin: '0 0'}}><Bus rot={rot} /></div>; })()}

      {/* the one-page sheet of today's 10 phrases peeks in on the CTA */}
      {t >= plan.shot3 && (() => { const k = sp(plan.shot3 + .2, 12, 170);
        return <div style={{position: 'absolute', left: 640, top: 640, width: 350, background: '#FFFDF7', borderRadius: 18, padding: '18px 20px 20px', boxSizing: 'border-box',
          boxShadow: '0 18px 36px rgba(0,0,0,.4)', transform: `translateX(${(1 - k) * 420}px) rotate(${5 * k}deg)`, transformOrigin: '50% 100%'}}>
          <div style={{fontFamily: CAP, fontSize: 36, color: NAVY, lineHeight: 1.1}}>새해 영어 표현 <span style={{color: '#E07A9B'}}>10</span> ✨</div>
          <div style={{height: 3, background: MINT, margin: '8px 0 10px'}} />
          {SHEET.map(([o, n], j) => <div key={j} style={{fontFamily: PAT, fontSize: 24, lineHeight: 1.3, color: INK, filter: j >= 2 ? `blur(${j === 2 ? 2 : 3.5}px)` : undefined, marginBottom: 6}}>
            <span style={{color: '#8A96A5'}}>{o}</span> → <b style={{fontWeight: 400, background: j < 2 ? MINT : 'transparent', padding: '0 4px'}}>{n}</b></div>)}
          <div style={{fontFamily: CAP, fontSize: 26, color: '#8A96A5', marginTop: 4}}>💬 댓글에 ‘Cheers!’</div>
        </div>; })()}

      {/* Joy's own lines (intro, CTA): lower third */}
      {low && (() => { const lines = low.text.split('\n'); const size = fitSize(lines, 900, 66); const k = sp(low.s, 16, 260);
        return <div key={low.s} style={{position: 'absolute', left: 90, right: 90, bottom: 1920 - 1450, textAlign: 'center', fontFamily: CAP, letterSpacing: -1.5, textShadow: SHADOW,
          opacity: Math.min(1, k * 1.6), transform: `translateY(${(1 - k) * 8}px)`}}>
          {low === plan.intro[0] && <div style={{marginBottom: 12}}><Chip text="Joy T 🇰🇷" col={PINK} k={sp(0, 10, 240)} /></div>}
          {lines.map((l, j) => <div key={j} style={{fontSize: size, lineHeight: 1.22}}><Line text={l} size={size} /></div>)}
        </div>; })()}
    </AbsoluteFill>
  );
};
