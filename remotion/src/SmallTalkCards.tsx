// Joy's small-talk lead-magnet reel (23 Dec 2026). Pure white background; Joy's proven reel-1 captions in three layers:
// box chip + main Do Hyeon (mint keywords) + handwritten point notes (Gaegu). A colour wipe after the hook turns the mood into a pixel skit.
// Mark/Joy pixel minimi chat (Mark answers in English); the DM cards scroll in a phone with the sentences pixelated. Text in y 300-1450.
import React, {useEffect, useState} from 'react';
import {AbsoluteFill, Easing, Img, OffthreadVideo, continueRender, delayRender, interpolate, spring, staticFile, useCurrentFrame} from 'remotion';

export const STC_FRAMES = 1063;
// scenes are timed on the tight v1 cut; v2 keeps Joy's own pauses, so real time -> cut time (a caption simply stays up through a pause)
const SEG = [[0, 2.88], [2.98, 9.18], [9.46, 13.8], [14.06, 14.8], [15.72, 26.1], [26.76, 32.52], [33.02, 35.5]];
const toCut = (t: number) => { let c = 0; for (let i = 0; i < SEG.length; i++) { const [a, b] = SEG[i]; if (t < a) return c - .01; if (t < b) return c + t - a; c += b - a; } return c - .01; };
const CAP = "'Do Hyeon', 'Apple Color Emoji', sans-serif", HAND = "'Gaegu', 'Apple Color Emoji', sans-serif", PRE = "'Pretendard', 'Apple Color Emoji', sans-serif";
const MINT = '#C8F5C4', PINK = '#F8C8E6', YEL = '#FFE98A', SKY = '#AECCE6', NAVY = '#1E2D4D', CORAL = '#F0607A';
const cl = {extrapolateLeft: 'clamp' as const, extrapolateRight: 'clamp' as const};
const io = Easing.inOut(Easing.cubic);
const useFonts = () => {
  const [h] = useState(() => delayRender('fonts'));
  useEffect(() => {
    const F: [string, string, string][] = [['Do Hyeon', 'DoHyeon-Regular.ttf', '400'], ['Gaegu', 'Gaegu-Bold.ttf', '700'], ['Black Han Sans', 'BlackHanSans-Regular.ttf', '400'], ['Jua', 'Jua-Regular.ttf', '400'], ['Paperlogy', 'Paperlogy-8ExtraBold.woff2', '800'], ['Pretendard', 'Pretendard-ExtraBold.woff2', '800'], ['Pretendard', 'Pretendard-SemiBold.woff2', '600']];
    Promise.all(F.map(([n, f, w]) => new FontFace(n, `url(${staticFile('fonts/' + f)})`, {weight: w}).load())).then((fs) => { fs.forEach((x) => document.fonts.add(x)); continueRender(h); }).catch(() => continueRender(h));
  }, [h]);
};
// scene changes (final cut, s)
const T = {skit: 2.88, back: 9.08, me: 13.42, chat: 14.2, ask: 17.86, phone: 21.08, follow: 24.66, cta: 26.9, dm: 29.05, bye: 30.4, end: 32.7};
type Cap = {s: number; e: number; t: string; l2?: number; chip?: [string, string]; note?: string; big?: boolean; kc?: string; kf?: string};
const HAN = "'Black Han Sans', 'Do Hyeon', sans-serif", JUA = "'Jua', 'Do Hyeon', sans-serif", PAP = "'Paperlogy', 'Do Hyeon', sans-serif";   // keyword type changes per scene (Joy: 폰트나 색깔도 바꿔도 좋아)
const CAPS: Cap[] = [
  {s: 0, e: 2.9, t: '영어 잘하고 싶은 사람\n[여기 주목하세요!]', l2: 1.72, chip: ['영국 원어민 스몰톡 🇬🇧', 'lux'], big: true, kc: '#FFC9E4', kf: HAND},
  {s: 3.02, e: 6.12, t: '혹시 [외국인]을 만나면\n그저 [웃거나]', l2: 4.36, kc: '#FFC9DD', kf: JUA},
  {s: 6.12, e: 9.08, t: '["Wow" "So good" "Thank you"]만\n반복하고 있나요?', l2: 7.95, kc: '#FFC9DD', kf: JUA},
  {s: 9.22, e: 11.46, t: '영어로 [더] 말하고 싶은데\n웃기만 하게 되면', l2: 10.6, kc: '#A9D8FF'},
  {s: 11.46, e: 13.419, t: '[어색하고 답답]하잖아요', kc: '#A9D8FF'},
  {s: 13.419, e: 14.18, t: '사실 [제가] 그랬거든요', note: '(제 얘기예요 🙋‍♀️)', kc: '#FFC9E4', kf: HAND},
  {s: 14.3, e: 17.84, t: '그래서 교육경력 [20년]\n영국 원어민 [마크]에게', l2: 16.2, kc: '#FFE28A', kf: JUA},
  {s: 17.84, e: 21.06, t: '[스몰톡]을 자연스럽게\n이어 가는 방법을 물어보고', l2: 18.95, kc: '#FFE28A', kf: JUA},
  {s: 21.12, e: 23.6, t: '실제로 [자주 쓰는] 표현을\n[상황별]로 모아', l2: 22.6, chip: ['상황별 정리', MINT], kc: MINT, kf: PAP},
  {s: 23.6, e: 24.54, t: '제가 [대본]으로\n만들었어요', chip: ['스몰톡 대본', MINT], kc: MINT, kf: PAP},
  {s: 24.54, e: 26.88, t: '[팔로우] 분들에게만\n살짝 공유할게요', l2: 25.8, chip: ['무료 🎁', PINK], kc: MINT, kf: PAP},
  {s: 26.92, e: 29.04, t: '댓글에 ["스몰톡"]\n남겨 주시면', l2: 28.1, chip: ['댓글 이벤트 🎁', 'lux'], kc: 'lux', kf: PAP},
  {s: 29.04, e: 30.3, t: '바로 [메시지]로\n보내드릴게요', l2: 29.72, kc: 'lux', kf: PAP},
  {s: 30.3, e: 32.8, t: '그럼 [내일] 만나요'},
];
const parts = (l: string) => l.split(/(\[[^\]]+\])/).filter(Boolean);
// the hook/CTA keyword: soft pearl gradient (champagne -> blush -> lilac), never a flat primary colour (Joy)
const LUX = 'linear-gradient(100deg, #FFF3DC 0%, #FFD9CF 42%, #F3C9E6 72%, #D9D2FA 100%)';
const luxText: React.CSSProperties = {background: LUX, WebkitBackgroundClip: 'text', backgroundClip: 'text', color: 'transparent', textShadow: 'none', filter: 'drop-shadow(0 1px 2px rgba(20,12,35,.75)) drop-shadow(0 3px 14px rgba(20,12,35,.65))', padding: '0 .06em'};
const units = (l: string) => parts(l).reduce((u, p) => u + Array.from(p.replace(/[[\]]/g, '')).reduce((n, ch) => n + (/[\u3131-\uD79D]/.test(ch) ? 1 : ch === ' ' ? .32 : /[A-Za-z]/.test(ch) ? .62 : .52), 0) * (p[0] === '[' ? 1.3 : 1), 0);
const DARK = '0 0 3px rgba(0,0,0,.95), 0 2px 6px rgba(0,0,0,.85), 0 4px 16px rgba(0,0,0,.45)';

export const SmallTalkCards: React.FC<{cover?: boolean}> = ({cover}) => {
  useFonts();
  const f = useCurrentFrame(), t = toCut(f / 30);
  const sp = (s: number, d = 13, st = 220) => t < s ? 0 : spring({frame: Math.round((t - s) * 30), fps: 30, config: {damping: d, stiffness: st, mass: .6}});
  const on = (a: number, b: number) => t >= a && t < b;
  const cap: Cap | undefined = cover ? {s: 0, e: 99, t: '영어 잘하고 싶은 사람\n[여기 주목]', chip: ['영국 원어민 스몰톡 🇬🇧', 'lux'], big: true, kc: '#FFC9E4', kf: HAND} : CAPS.find((c) => t >= c.s && t < c.e);
  const skit = false, chat = on(T.chat, T.phone), phone = on(T.phone, T.cta), stage = skit || chat;
  const full = !stage && !phone;
  const mode = stage ? 'stage' : phone ? 'phone' : 'full';

  // Joy: a slow push-in on the feeling lines, a punch on 주목; smaller at the start so the notes fit round her head
  const punch = interpolate(t, [1.72, 1.9], [0, 1], {...cl, easing: Easing.out(Easing.cubic)});
  const zoom = t < T.skit ? .86 + .12 * punch : on(T.skit, T.back) ? .9 : on(T.back, T.me) ? 1 + .06 * interpolate(t, [T.back, T.me], [0, 1], cl) : on(T.me, T.chat) ? 1.14 : 1;
  const Joy: React.FC<{style?: React.CSSProperties}> = ({style}) => <OffthreadVideo src={staticFile('stc/white.mp4')} muted style={{filter: 'brightness(1.012)', ...style}} />;

  // ---- captions ----
  const Caps = () => { if (!cap) return null;
    const lines = cap.t.split('\n'), light = full, w = 900;
    const base = cap.big ? 124 : 76;
    const fit = (l: string) => Math.min(base, w / (units(l) * .9)), all = Math.min(...lines.map(fit)), k = cap.s === 0 ? 1 : sp(cap.s, 16, 260);
    const pos: React.CSSProperties = mode === 'stage' ? {left: 90, right: 90, top: lines.length > 1 ? 858 : 900} : mode === 'phone' ? {left: 90, right: 90, top: 1240} : {left: 90, right: 90, top: cap.big ? 1010 : 1120};
    return <div style={{position: 'absolute', ...pos, textAlign: 'center', fontFamily: cap.big ? PAP : CAP, fontWeight: cap.big ? 800 : 400, letterSpacing: cap.big ? '-.045em' : -1.5, color: light ? '#fff' : NAVY, textShadow: light ? DARK : 'none', opacity: Math.min(1, k * 1.6), transform: `translateY(${(1 - k) * 10}px)`}}>
      {cap.chip && mode !== 'phone' && <div style={{marginBottom: 14}}><span style={{display: 'inline-block', fontSize: cap.big ? 50 : 40, color: cap.chip[1] === 'lux' ? '#3A3350' : '#1E2A22', background: cap.chip[1] === 'lux' ? 'linear-gradient(100deg, #FFFDF8, #F6ECF6)' : cap.chip[1], padding: cap.chip[1] === 'lux' ? '8px 28px' : '4px 20px', textShadow: 'none', borderRadius: cap.chip[1] === 'lux' ? 40 : 6, ...(cap.chip[1] === 'lux' ? {fontFamily: PRE, fontWeight: 800, fontSize: 38, letterSpacing: -.5, boxShadow: '0 6px 18px rgba(0,0,0,.25)'} : {})}}>{cap.chip[0]}</span></div>}
      {lines.map((l, i) => { const lk = i && cap.l2 ? sp(cap.l2, 14, 260) : 1, size = cap.big ? all : Math.max(all, Math.min(fit(l), 72));
        return <div key={i} style={{fontSize: size, lineHeight: 1.24, whiteSpace: 'nowrap', opacity: Math.min(1, lk * 1.6), transform: `translateY(${(1 - lk) * 12}px)`}}>
          {parts(l).map((p, j) => p[0] === '[' ? <span key={j} style={{fontSize: size * (cap.big ? (cover ? 2.25 : 1.8) : 1.3), ...(cap.big ? {WebkitTextStroke: `9px ${cap.kc}`, paintOrder: 'stroke fill', letterSpacing: '-.15em', wordSpacing: '-.12em', lineHeight: 1.05, textShadow: '0 2px 3px rgba(20,12,35,.8), 0 4px 18px rgba(20,12,35,.7)'} : {}), fontFamily: cap.kf ?? CAP, fontWeight: cap.kf === HAND ? 700 : cap.kf === PAP ? 800 : 400, ...(cap.kc === 'lux' && light ? luxText : {color: light ? (cap.kc ?? MINT) : NAVY, background: light ? 'none' : `linear-gradient(transparent 58%, ${cap.kc ?? MINT} 58%)`})}}>{p.slice(1, -1)}</span> : <span key={j}>{cap.big && p.includes('영어') ? <><span style={{WebkitTextStroke: '11px #FF86BE', paintOrder: 'stroke fill', textShadow: '0 0 22px rgba(255,120,185,.75)', marginRight: '.04em'}}>영어</span>{p.replace('영어', '')}</> : p}</span>)}</div>; })}
      {cap.note && mode !== 'phone' && <div style={{fontFamily: HAND, fontWeight: 700, fontSize: 58, color: light ? YEL : CORAL, marginTop: 8}}>{cap.note}</div>}
    </div>; };

  // ---- small pieces ----
  const Note: React.FC<{s: number; e: number; x: number; y: number; r: number; c?: string; size?: number; children: React.ReactNode}> = ({s, e, x, y, r, c = CORAL, size = 66, children}) => {
    if (t < s || t >= e) return null; const k = s === 0 ? 1 : sp(s, 9, 200);
    return <div style={{position: 'absolute', left: x, top: y, fontFamily: HAND, fontWeight: 700, fontSize: size, lineHeight: 1.05, color: c, whiteSpace: 'nowrap', WebkitTextStroke: `2.5px ${c}`, transform: `rotate(${r + Math.sin(t * 5 + x) * 1.5}deg) scale(${k})`, opacity: Math.min(1, k * 2)}}>{children}</div>; };
  const Bub: React.FC<{s: number; e: number; side: 'L' | 'R'; children: React.ReactNode; sub?: string; size?: number}> = ({s, e, side, children, sub, size = 46}) => {
    if (t < s || t >= e) return null; const k = sp(s, 11, 230);
    return <div style={{position: 'absolute', top: 40, [side === 'L' ? 'left' : 'right']: 36, background: side === 'L' ? '#fff' : MINT, border: `5px solid ${NAVY}`, borderRadius: 26, padding: '14px 26px', textAlign: 'center',
      fontFamily: PRE, fontWeight: 800, fontSize: size, lineHeight: 1.2, color: NAVY, whiteSpace: 'nowrap', transformOrigin: side === 'L' ? '20% 100%' : '80% 100%', transform: `scale(${k})`}}>{children}
      {sub && <div style={{fontWeight: 600, fontSize: 28, color: '#5B6478', marginTop: 2}}>{sub}</div>}
      <div style={{position: 'absolute', bottom: -19, [side === 'L' ? 'left' : 'right']: 90, width: 28, height: 28, background: side === 'L' ? '#fff' : MINT, borderRight: `5px solid ${NAVY}`, borderBottom: `5px solid ${NAVY}`, transform: 'rotate(45deg)'}} /></div>; };
  const Mini: React.FC<{who: 'mark' | 'joy'; x: number; talk: boolean}> = ({who, x, talk}) =>
    <div style={{position: 'absolute', left: x, bottom: 26, width: 192, textAlign: 'center'}}>
      <Img src={staticFile(`stc/${who}.png`)} style={{width: 192, imageRendering: 'pixelated', transform: `translateY(${talk ? -Math.abs(Math.sin(t * 11)) * 14 : 0}px)`}} /></div>;

  const STAGE = {left: 90, top: 300, width: 900, height: 540};
  const p = interpolate(t, [T.phone + .2, T.cta - .2], [0, 1], {...cl, easing: Easing.inOut(Easing.quad)});
  const pk = sp(T.phone, 15, 160), sk = sp(skit ? T.skit : T.chat, 15, 170);

  return <AbsoluteFill style={{background: '#fff', overflow: 'hidden'}}>
    {cover && <Img src={staticFile('stc/cover.png')} style={{position: 'absolute', width: 1080, height: 1920, top: 90}} />}
    {full && !cover && <AbsoluteFill style={{transform: `scale(${zoom})`, transformOrigin: on(T.me, T.chat) ? '50% 32%' : '50% 100%'}}><Joy /></AbsoluteFill>}

    {/* hook: what she used to say, floating round her head */}
    {(() => { type B = {w: string; sub?: string; x: number; y: number; fs: number; d: 'L' | 'R'; s: number; e: number; c: number};
      const L: B[] = cover ? [] : [
          {w: 'Gorgeous day, isn’t it?', sub: '날씨 정말 좋네요, 그렇죠?', x: 90, y: 300, fs: 56, d: 'L', s: 3.5, e: T.back, c: 0}, {w: 'Haha…', x: 790, y: 520, fs: 56, d: 'L', s: 4.5, e: 6.1, c: 1},
          {w: 'Wow!', x: 800, y: 480, fs: 66, d: 'L', s: 6.2, e: T.back, c: 1}, {w: 'So good!', x: 780, y: 640, fs: 52, d: 'L', s: 6.62, e: T.back, c: 2}, {w: 'Thank you!', x: 740, y: 800, fs: 52, d: 'L', s: 7.2, e: T.back, c: 1}];
      const G = ['linear-gradient(135deg, #BFE0FA, #9CCBF3)', 'linear-gradient(135deg, #CFE8FC, #AFD6F7)', 'linear-gradient(135deg, #B4D6F8, #98C3EF)'];   // pastel blue: pearl vanished on the white (Joy)
      return L.filter((b) => t >= b.s && t < b.e).map((b) => { const k = b.s < 0 ? 1 : sp(b.s, 18, 150), o = b.e > 50 ? 1 : interpolate(t, [b.e - .25, b.e - .05], [1, 0], cl);
        return <div key={b.w} style={{position: 'absolute', left: b.x, top: b.y + (cover ? 0 : Math.sin(t * 2 + b.x) * 5), background: G[b.c], borderRadius: b.d === 'L' ? '38px 38px 38px 10px' : '38px 38px 10px 38px', padding: '16px 34px 20px', color: '#1E2D4D', whiteSpace: 'nowrap', opacity: Math.min(1, k * 1.4) * o,
          boxShadow: '0 14px 34px rgba(60,45,90,.20), 0 2px 6px rgba(60,45,90,.10), inset 0 0 0 1.5px rgba(255,255,255,.9)', transform: `translateY(${(1 - k) * 24}px) scale(${.92 + .08 * k})`}}>
          <div style={{fontFamily: "'Playfair Display', serif", fontWeight: 600, fontStyle: 'italic', fontSize: b.fs, lineHeight: 1.15}}>{b.w}</div>
          {b.sub && <div style={{fontFamily: PRE, fontWeight: 600, fontSize: 28, color: '#3F5677', marginTop: 4}}>{b.sub}</div>}</div>; }); })()}

    {/* the freebie, shown from the first frame and on the thumbnail (Joy) */}
    {(cover || t < T.skit) && <div style={{position: 'absolute', left: cover ? 62 : 56, top: cover ? 262 : 300, width: 300, height: 330, transform: `translateY(${cover ? 0 : Math.sin(t * 2.2) * 6}px)`}}>
      {[[1178, 88, 14, 9], [0, 22, 6, -7]].map(([y, x, top, rot], i) => <div key={i} style={{position: 'absolute', left: x, top, width: 184, height: 232, borderRadius: 16, overflow: 'hidden', border: '5px solid #fff', boxSizing: 'border-box', boxShadow: '0 12px 28px rgba(40,50,90,.32)', transform: `rotate(${rot}deg)`}}><Img src={staticFile('stc/strip.png')} style={{position: 'absolute', width: 184, left: -5, top: -y * .4 - 5}} /></div>)}
      <div style={{position: 'absolute', left: -4, top: 196, transform: 'rotate(-4deg)', background: 'linear-gradient(135deg, #BFE0FA, #92C5F2)', border: '4px solid #fff', borderRadius: 44, padding: '9px 24px 11px', fontFamily: PAP, fontWeight: 800, fontSize: 46, letterSpacing: -1.5, color: '#1E2D4D', whiteSpace: 'nowrap', boxShadow: '0 10px 24px rgba(40,60,110,.3)'}}>무료 자료 🎁</div></div>}

    {/* feelings, handwritten on the white */}
    <Note s={9.9} e={T.me} x={78} y={330} r={-8} size={62}>할 말은<br />많은데…</Note>
    <Note s={11.6} e={T.me} x={806} y={330} r={7} size={70}>어색…</Note>
    <Note s={12.4} e={T.me} x={812} y={430} r={-5} size={70}>답답!</Note>

    {/* pixel stage: the awkward chat, then asking Mark */}
    {stage && <>
      <div style={{position: 'absolute', ...STAGE, borderRadius: 40, overflow: 'hidden', background: skit ? 'linear-gradient(#CFE6F8 0 74%, #BFE3B4 74%)' : 'linear-gradient(#FFF1C9 0 74%, #E9CFA8 74%)', border: `6px solid ${NAVY}`, boxSizing: 'border-box', transform: `scale(${.92 + .08 * sk})`}}>
        {skit ? [[120, 190, 1], [560, 250, .7]].map(([x, y, s], i) => <div key={i} style={{position: 'absolute', left: x + t * 9, top: y, width: 150 * s, height: 34 * s, background: '#fff', boxShadow: `${30 * s}px ${-26 * s}px 0 ${-6 * s}px #fff`}} />)
          : <div style={{position: 'absolute', left: 372, bottom: 60, width: 144, height: 22, background: '#8A5A35', boxShadow: '0 22px 0 -4px #6A4326', textAlign: 'center'}}><span style={{position: 'absolute', left: 32, top: -72, fontSize: 64}}>🫖</span></div>}
        <Mini who="mark" x={96} talk={on(3.5, 4.4) || on(18.9, 20) || on(20.4, 21)} />
        <Mini who="joy" x={600} talk={on(4.5, 5.6) || on(6.2, 8.4) || on(17.9, 18.8)} />
        {skit && <><Bub s={3.45} e={4.42} side="L" sub="날씨 정말 좋네요, 그렇죠?">Gorgeous day, isn’t it?</Bub>
          <Bub s={4.42} e={6.2} side="R">하하… 하하하 😅</Bub><Bub s={6.2} e={6.62} side="R" size={64}>Wow!</Bub><Bub s={6.62} e={7.2} side="R" size={64}>So good!</Bub><Bub s={7.2} e={7.95} side="R" size={64}>Thank you!</Bub>
          <Bub s={7.95} e={8.5} side="R" size={46}>Wow! So good! Thank you!</Bub><Bub s={8.5} e={9.2} side="L" size={64}>…?</Bub></>}
        {chat && <><Bub s={14.7} e={16.25} side="R" size={42}>영어 잘하는 법, 누구한테 묻지?</Bub><Bub s={16.25} e={17.86} side="L" sub="Mark 🇬🇧 · 교육경력 20년">Hello! I’m Mark.</Bub>
          <Bub s={17.86} e={18.95} side="R" size={42}>마크, 스몰톡 어떻게 이어 가?</Bub><Bub s={18.95} e={20.15} side="L" size={42} sub="답하고, 한마디 더 보태고">Answer, then add a bit more.</Bub>
          <Bub s={20.15} e={21.2} side="L" sub="그리고 다시 물어보기!">Then ask back!</Bub></>}
      </div>
      <div style={{position: 'absolute', left: 90, top: 1090, width: 900, height: 740, borderRadius: 40, overflow: 'hidden', border: '6px solid #EEF1F5', boxSizing: 'border-box', background: '#fff'}}>
        <Joy style={{position: 'absolute', width: 900, left: -6, top: -130}} /></div></>}

    {/* the cards in a phone, scrolling, sentences pixelated */}
    {phone && <>
      <div style={{position: 'absolute', left: 90, top: 300, width: 512, height: 920, borderRadius: 62, background: '#15181F', boxShadow: '0 26px 60px rgba(30,45,77,.28)', transform: `translateY(${(1 - pk) * 260}px) rotate(${(1 - pk) * -8}deg)`, padding: 14, boxSizing: 'border-box'}}>
        <div style={{position: 'relative', width: '100%', height: '100%', borderRadius: 50, overflow: 'hidden', background: '#fff'}}>
          <Img src={staticFile('stc/strip.png')} style={{position: 'absolute', left: 0, top: 104, width: 484, transform: `translateY(${-p * 2300}px)`}} />
          <div style={{position: 'absolute', left: 0, right: 0, top: 0, height: 104, background: '#fff', borderBottom: '2px solid #E6E9EE', display: 'flex', alignItems: 'flex-end', padding: '0 20px 12px', boxSizing: 'border-box', gap: 12, fontFamily: PRE, fontWeight: 800, fontSize: 25, color: NAVY}}>
            <span style={{width: 40, height: 40, borderRadius: 20, background: '#F5F0E6', display: 'flex', alignItems: 'center', justifyContent: 'center', fontSize: 24}}>🐻</span>thebearandjoy</div>
          <div style={{position: 'absolute', left: 172, top: 12, width: 140, height: 34, borderRadius: 18, background: '#15181F'}} />
        </div></div>
      <div style={{position: 'absolute', left: 636, top: 440, width: 354, height: 560, borderRadius: 40, overflow: 'hidden', border: '6px solid #EEF1F5', boxSizing: 'border-box'}}><Joy style={{position: 'absolute', width: 640, left: -150, top: -80}} /></div>
      {on(25, T.cta) && <div style={{position: 'absolute', left: 690, top: 930, transform: `scale(${sp(25, 9, 220)})`, background: '#2F7FEA', color: '#fff', fontFamily: PRE, fontWeight: 800, fontSize: 40, borderRadius: 18, padding: '14px 36px', boxShadow: '0 10px 24px rgba(47,127,234,.35)'}}>{t < 25.7 ? '팔로우' : '팔로잉 ✓'}</div>}
    </>}

    {phone && cap && <div style={{position: 'absolute', left: 636, width: 354, top: 340, textAlign: 'center'}}><span style={{fontFamily: CAP, fontSize: 46, color: NAVY, background: cap.chip ? cap.chip[1] : MINT, borderRadius: 6, padding: '4px 20px'}}>{cap.chip?.[0]}</span></div>}
    {on(24.9, T.cta) && <div style={{position: 'absolute', left: 636, width: 354, top: 1050, textAlign: 'center', fontFamily: HAND, fontWeight: 700, fontSize: 60, color: CORAL, transform: `rotate(-5deg) scale(${sp(24.9)})`}}>쉿! 우리끼리만 🤫</div>}

    {/* CTA: the comment types itself, then the DM lands */}
    {on(27.1, T.bye) && (() => { const k = sp(27.1), txt = '스몰톡'.slice(0, Math.max(0, Math.floor((t - 27.4) / .14)));
      return <div style={{position: 'absolute', left: 90, right: 90, top: t < T.dm ? 930 : 930, transform: `scale(${k})`, background: '#fff', borderRadius: 50, padding: '18px 28px', display: 'flex', alignItems: 'center', gap: 20, boxShadow: '0 14px 36px rgba(30,45,77,.35)', fontFamily: PRE, fontSize: 42, fontWeight: 800, color: NAVY, opacity: interpolate(t, [T.dm - .15, T.dm], [1, 0], cl)}}>
        <span style={{fontSize: 46}}>💬</span><span style={{flex: 1}}>{txt || <span style={{color: '#A9B1BD', fontWeight: 600}}>댓글 달기…</span>}{f % 16 < 8 && t < 28.6 ? '|' : ''}</span><span style={{color: '#2F7FEA', fontSize: 38}}>게시</span></div>; })()}
    {on(T.dm, T.bye) && (() => { const k = sp(T.dm, 13, 190);
      return <div style={{position: 'absolute', left: 90, right: 90, top: 860, transform: `translateY(${(1 - k) * -80}px)`, opacity: Math.min(1, k * 1.5), background: '#fff', borderRadius: 34, padding: 22, display: 'flex', alignItems: 'center', gap: 22, boxShadow: '0 14px 36px rgba(30,45,77,.35)', fontFamily: PRE, color: NAVY}}>
        <div style={{width: 132, height: 165, borderRadius: 14, overflow: 'hidden', border: '2px solid #E6E9EE'}}><Img src={staticFile('stc/strip.png')} style={{width: 132, marginTop: -170}} /></div>
        <div><div style={{fontWeight: 800, fontSize: 40}}>thebearandjoy 💌</div><div style={{fontWeight: 600, fontSize: 34, color: '#5B6478', marginTop: 6}}>스몰톡 카드 5장이 도착했어요!</div></div></div>; })()}
    {t >= 31.6 && <div style={{position: 'absolute', left: 0, right: 0, top: 1300, textAlign: 'center', opacity: sp(31.6)}}><span style={{fontFamily: PRE, fontWeight: 800, fontSize: 40, color: NAVY, background: '#fff', borderRadius: 40, padding: '14px 34px', boxShadow: '0 8px 24px rgba(0,0,0,.2)'}}>@thebearandjoy</span></div>}

    <Caps />

    {/* scene changes are plain cuts: no fades over Joy's face (Joy) */}
  </AbsoluteFill>;
};
