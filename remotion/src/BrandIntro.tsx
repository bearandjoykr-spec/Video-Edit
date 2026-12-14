// Bear & Joy brand-intro reel (Joy, 14 Dec 2026), pinned to the profile. Cut only from real lines (projects/2026-12-brand-intro/build.py).
// ★ Proven 성인 영유 style: Do Hyeon captions, white with a soft shadow, keywords bigger in mint; pastel pink asides in Gowun Dodum;
// Mark 🇬🇧 / Joy 🇰🇷 chips; real materials pop up bottom-right; restrained camera (two push-ins). All text in y 300–1450.
// Two-shot parts are stacked (Mark top, Joy bottom); their lines sit beside their faces so nothing covers a mouth.
import React, {useEffect, useState} from 'react';
import {AbsoluteFill, Easing, Img, OffthreadVideo, continueRender, delayRender, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
import plan from './brandintro.json';

const EMO = "'Noto Color Emoji'";
const CAP = `'Do Hyeon', ${EMO}, sans-serif`, HEAD = `'Black Han Sans', 'Do Hyeon', ${EMO}, sans-serif`, DODUM = `'Gowun Dodum', ${EMO}, sans-serif`;
const MINT = '#C8F5C4', PINK = '#F8C8E6', WHITE = '#FFFFFF', NAVY = '#1F2E4D', SKY = '#AECCE6', CREAM = '#FBF6EC', BUTTER = '#FFE7A3';
const SHADOW = '0 0 3px rgba(0,0,0,.95), 0 2px 6px rgba(0,0,0,.85), 0 4px 16px rgba(0,0,0,.45)';
const clamp = {extrapolateLeft: 'clamp' as const, extrapolateRight: 'clamp' as const};
const useFonts = () => {
  const [h] = useState(() => delayRender('fonts'));
  useEffect(() => {
    Promise.all([['Do Hyeon', 'DoHyeon-Regular.ttf'], ['Black Han Sans', 'BlackHanSans-Regular.ttf'], ['Gowun Dodum', 'GowunDodum-Regular.ttf'], ['Noto Color Emoji', 'Yq6P-KqIXTD0t4D9z1ESnKM3-HpFab4.ttf']]
      .map(([n, f]) => new FontFace(n, `url(${staticFile('fonts/' + f)})`).load()))
      .then((fs) => { fs.forEach((x) => document.fonts.add(x)); continueRender(h); }).catch(() => continueRender(h));
  }, [h]);
};
type Cap = {s: number; e: number; text: string; l2?: number; who?: 'joy' | 'mark' | 'both'; aside?: string; sub?: string; chip?: [string, string]};
type Pop = {img: string; s: number; e: number; kind: 'sticker' | 'card' | 'book' | 'logo'; pos?: 'top'; tag?: [string, string]; label?: string};
const caps = plan.caps as Cap[], pops = plan.pops as Pop[];

const units = (l: string) => l.split(/(\[[^\]]+\])/).filter(Boolean).reduce((u, p) => {
  const w = Array.from(p.replace(/[[\]]/g, '')).reduce((n, ch) => n + (/[ㄱ-힝]/.test(ch) ? 1 : .55), 0); return u + (p.startsWith('[') ? w * 1.38 : w); }, 0);
const Line: React.FC<{text: string; size: number}> = ({text, size}) => <div style={{whiteSpace: 'nowrap'}}>
  {text.split(/(\[[^\]]+\])/).filter(Boolean).map((p, i) => p.startsWith('[')
    ? <span key={i} style={{color: MINT, fontSize: size * 1.38}}>{p.slice(1, -1)}</span> : <span key={i} style={{color: WHITE}}>{p}</span>)}</div>;

export const BrandIntro: React.FC<{hook?: string[]}> = ({hook = (plan as any).hook as string[]}) => {
  useFonts();
  const frame = useCurrentFrame(); const {fps} = useVideoConfig(); const t = frame / fps;
  const sp = (s: number, d = 12, st = 200) => spring({frame: Math.round((t - s) * fps), fps, config: {damping: d, stiffness: st, mass: .6}});
  const ci = caps.findIndex((c) => t >= c.s && t < c.e); const cap = ci >= 0 ? caps[ci] : null;
  const pop = pops.find((p) => t >= p.s && t < p.e) || null;
  const inSplit = (t < plan.seams.hook[1]) || t >= plan.seams.bye[0];
  const cta = t >= plan.cta;

  // camera: push-ins on "영국인 마크쌤" and on "함께 사용하는 거예요"
  const ease = Easing.inOut(Easing.cubic); let zoom = 1;
  [2, 6].forEach((i) => { const c = caps[i]; const a = .5; zoom = Math.max(zoom, 1 + .1 * interpolate(t, [c.s, c.s + a, c.e - a, c.e], [0, 1, 1, 0], {...clamp, easing: ease})); });

  // pop (real material) bottom-right
  const pk = pop ? sp(pop.s, 13, 200) * interpolate(t, [pop.e - .18, pop.e], [1, 0], clamp) : 0;
  const narrow = !!pop && !inSplit && pop.pos !== 'top' && !cta;

  const caption = () => {
    if (!cap || cta) return null;
    const lines = cap.text.split('\n'); const k = sp(cap.s, 16, 260);
    if (inSplit && cap.who !== 'both') {                    // a speech line beside the speaker's face
      const top = cap.who === 'mark' ? 330 : 1150; const size = 66;
      return <div key={cap.s} style={{position: 'absolute', left: 640, right: 50, top, textAlign: 'left', fontFamily: CAP, letterSpacing: -1.5, textShadow: SHADOW,
        opacity: Math.min(1, k * 1.6), transform: `translateY(${(1 - k) * 10}px)`}}>
        <div style={{marginBottom: 10}}><span style={{fontFamily: CAP, fontSize: 40, color: '#1E2A22', background: cap.who === 'mark' ? MINT : PINK, padding: '2px 14px', textShadow: 'none'}}>
          {cap.who === 'mark' ? 'Mark 🇬🇧' : 'Joy 🇰🇷'}</span></div>
        {lines.map((l, i) => <div key={i} style={{fontSize: size, lineHeight: 1.15}}><Line text={l} size={size * .8} /></div>)}
        {cap.aside && <div style={{fontFamily: DODUM, fontSize: 34, color: PINK, marginTop: 8, whiteSpace: 'nowrap'}}>{cap.aside}</div>}
      </div>;
    }
    const avail = narrow ? 610 - 30 - 90 : 1080 - 180;
    const size = Math.min(cap.who === 'both' ? 74 : narrow ? 54 : 64, avail / (Math.max(...lines.map(units)) * .86));
    const h = lines.length * size * 1.5 + (cap.aside ? 56 : 0) + (cap.sub ? 56 : 0) + (cap.chip ? 74 : 0);
    const top = inSplit ? 960 - h / 2 : Math.min(1450 - h, 1060);
    return <div key={cap.s} style={{position: 'absolute', left: 90, right: narrow ? 500 : 90, top, textAlign: 'center', fontFamily: CAP, letterSpacing: -1.5, textShadow: SHADOW,
      opacity: Math.min(1, k * 1.6), transform: `translateY(${(1 - k) * 8}px)`}}>
      {cap.chip && <div style={{marginBottom: 14}}><span style={{display: 'inline-block', fontSize: 44, color: '#1E2A22', background: cap.chip[1] === 'mint' ? MINT : PINK, padding: '2px 16px',
        textShadow: 'none', transform: `scale(${sp(cap.s, 10, 240)})`}}>{cap.chip[0]}</span></div>}
      {cap.aside && <div style={{fontFamily: DODUM, fontSize: Math.min(40, size * .75), color: PINK, marginBottom: 6, whiteSpace: 'nowrap', WebkitTextStroke: '.6px currentColor'}}>{cap.aside}</div>}
      {lines.map((l, i) => { const show = i === 0 || !cap.l2 || t >= cap.l2; const lk = i > 0 && cap.l2 ? sp(cap.l2, 14, 260) : 1;
        return <div key={i} style={{fontSize: size, lineHeight: 1.22, visibility: show ? 'visible' : 'hidden', opacity: Math.min(1, lk * 1.6), transform: `translateY(${(1 - lk) * 10}px)`}}>
          <Line text={l} size={size} /></div>; })}
      {cap.sub && <div style={{fontFamily: DODUM, fontSize: Math.min(40, size * .6), color: PINK, marginTop: 6, whiteSpace: 'nowrap', WebkitTextStroke: '.6px currentColor'}}>{cap.sub}</div>}
    </div>;
  };

  // hook headline on the seam (first lines), before "And welcome to Bear & Joy"
  const hookOn = t < plan.seams.hook[1]; const hk = sp(-.12, 11, 240); const hk2 = sp(.55, 11, 240);
  // end card: follow CTA (BRAND.md: follow button tapped early, link-in-bio card)
  const ck = cta ? sp(plan.cta, 14, 200) : 0; const tc = t - plan.cta;
  const tapped = tc > 1.2; const tapK = cta ? sp(plan.cta + 1.2, 10, 300) : 0;

  return (
    <AbsoluteFill style={{background: NAVY, overflow: 'hidden'}}>
      <AbsoluteFill style={{transform: `scale(${zoom})`, transformOrigin: '50% 40%'}}>
        <OffthreadVideo src={staticFile('brandintro/main.mp4')} style={{width: '100%', height: '100%', objectFit: 'cover'}} />
      </AbsoluteFill>
      {inSplit && <div style={{position: 'absolute', left: 0, right: 0, top: 957, height: 6, background: CREAM, boxShadow: '0 0 12px rgba(0,0,0,.25)'}} />}

      {hookOn && (plan as any).hookStyle === 'plain' && <div style={{position: 'absolute', left: 40, right: 40, top: 960 - 118, textAlign: 'center', fontFamily: CAP, letterSpacing: -1.5, textShadow: SHADOW}}>
        <div style={{fontSize: 84, lineHeight: 1.15, transform: `scale(${1.15 - .15 * hk})`}}><Line text={hook[0]} size={62} /></div>
        <div style={{fontSize: 72, color: WHITE, lineHeight: 1.2, opacity: Math.min(1, hk2 * 1.6), transform: `translateY(${(1 - hk2) * 16}px)`}}>{hook[1]}</div>
      </div>}
      {hookOn && (plan as any).hookStyle !== 'plain' && <div style={{position: 'absolute', left: 0, right: 0, top: 960, transform: 'translateY(-50%)', display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 10}}>
        {hook.map((l, i) => { const k = i === 0 ? hk : hk2; return <div key={i} style={{fontFamily: HEAD, fontSize: i === 0 ? 86 : 70, lineHeight: 1.12, letterSpacing: -2, whiteSpace: 'nowrap',
          background: i === 0 ? NAVY : CREAM, color: i === 0 ? WHITE : NAVY, padding: '10px 30px 14px', borderRadius: 20, boxShadow: '0 12px 28px rgba(0,0,0,.35)',
          transform: `scale(${i === 0 ? 1.12 - .12 * k : .9 + .1 * k}) rotate(${i === 0 ? -1.5 : 1}deg)`, opacity: i === 0 ? 1 : Math.min(1, k * 1.6)}}>
          {l.split(/(\[[^\]]+\])/).filter(Boolean).map((p, j) => p.startsWith('[')
            ? <span key={j} style={{color: i === 0 ? BUTTER : '#2F6FB0'}}>{p.slice(1, -1)}</span> : <span key={j}>{p}</span>)}</div>; })}
      </div>}

      {pop && !cta && (() => {
        const base: React.CSSProperties = {position: 'absolute', opacity: Math.min(1, pk * 1.5), transform: `translateY(${(1 - pk) * 140}px) rotate(${(pop.kind === 'book' ? -4 : 3) * pk}deg) scale(${.85 + .15 * pk})`};
        if (pop.kind === 'sticker') return <div style={{...base, left: 690, top: 300, width: 360}}>
          <Img src={staticFile(`brandintro/${pop.img}`)} style={{width: 360, filter: 'drop-shadow(0 14px 22px rgba(20,40,70,.35))'}} />
          {pop.tag && <div style={{position: 'absolute', left: 10, top: 330, background: NAVY, borderRadius: 22, padding: '8px 24px 10px', boxShadow: '0 10px 24px rgba(10,20,50,.3)', whiteSpace: 'nowrap'}}>
            <div style={{fontFamily: CAP, fontSize: 50, color: WHITE, lineHeight: 1.05}}>{pop.tag[0]}</div>
            <div style={{fontFamily: DODUM, fontSize: 28, color: pop.img.startsWith('mark') ? MINT : PINK, WebkitTextStroke: '.5px currentColor', marginTop: 4}}>{pop.tag[1]}</div></div>}
        </div>;
        if (pop.kind === 'logo') return <div style={{...base, left: 610, top: 1010, width: 380, padding: '22px 26px', background: CREAM, borderRadius: 26, boxShadow: '0 16px 34px rgba(0,0,0,.35)'}}>
          <Img src={staticFile(`brandintro/${pop.img}`)} style={{width: '100%'}} /></div>;
        const w = pop.kind === 'book' ? 400 : 330, hh = pop.kind === 'book' ? 400 : 575;
        return <div style={{...base, left: pop.pos === 'top' ? 710 : 610, top: pop.pos === 'top' ? 330 : 1030, width: w}}>
          <Img src={staticFile(`brandintro/${pop.img}`)} style={{width: w, height: hh, objectFit: 'cover', borderRadius: 14, border: '5px solid #fff', boxShadow: '0 16px 34px rgba(0,0,0,.4)'}} />
          {pop.label && <div style={{position: 'absolute', left: 16, top: -26, fontFamily: DODUM, fontSize: 28, color: NAVY, background: BUTTER, padding: '4px 14px', borderRadius: 12,
            WebkitTextStroke: '.4px currentColor', boxShadow: '0 4px 10px rgba(0,0,0,.2)'}}>{pop.label}</div>}
        </div>;
      })()}

      {caption()}

      {cta && <AbsoluteFill style={{background: SKY, opacity: Math.min(1, ck * 1.4)}}>
        <AbsoluteFill style={{backgroundImage: `url(${staticFile('paper/tex-mulberry.png')})`, backgroundSize: '700px', mixBlendMode: 'soft-light', opacity: .9 * Math.min(1, ck)}} />
        <div style={{position: 'absolute', left: 0, right: 0, top: 330, display: 'flex', flexDirection: 'column', alignItems: 'center', opacity: Math.min(1, ck * 1.5), transform: `translateY(${(1 - ck) * 60}px)`}}>
          <div style={{background: CREAM, borderRadius: 30, padding: '20px 34px', boxShadow: '0 14px 30px rgba(20,40,70,.25)'}}>
            <Img src={staticFile('brandintro/logo-full.png')} style={{width: 330}} /></div>
          <div style={{fontFamily: CAP, fontSize: 82, color: NAVY, lineHeight: 1.15, textAlign: 'center', marginTop: 44, letterSpacing: -1.5}}>
            팔로우하고<br />매일 영어 <span style={{color: '#3B7A57'}}>한 문장</span> 같이 해요!</div>
          <div style={{marginTop: 36, position: 'relative', fontFamily: CAP, fontSize: 58, padding: '14px 56px', borderRadius: 22,
            background: tapped ? WHITE : NAVY, color: tapped ? NAVY : WHITE, border: `4px solid ${NAVY}`, transform: `scale(${1 - .08 * Math.sin(Math.min(1, tapK) * Math.PI)})`}}>
            {tapped ? '팔로잉 ✓' : '＋ 팔로우'}
            <span style={{position: 'absolute', right: -60, bottom: -64, fontFamily: EMO, fontSize: 84,
              transform: `translate(${interpolate(tc, [.3, 1.1, 1.3, 2], [120, 0, 0, 60], clamp)}px, ${interpolate(tc, [.3, 1.1, 1.2, 1.3, 2], [140, 0, 14, 0, 80], clamp)}px)`,
              opacity: interpolate(tc, [.3, .6, 1.8, 2.1], [0, 1, 1, 0], clamp)}}>👆</span></div>
          <div style={{marginTop: 46, background: BUTTER, borderRadius: 22, padding: '16px 30px', fontFamily: DODUM, fontSize: 40, color: NAVY, WebkitTextStroke: '.6px currentColor',
            boxShadow: '0 10px 22px rgba(20,40,70,.2)', transform: `scale(${sp(plan.cta + 1.9, 11, 220)})`}}>🔗 성인 영유 · 무료 체험은 프로필 링크에서</div>
        </div>
      </AbsoluteFill>}
    </AbsoluteFill>
  );
};
