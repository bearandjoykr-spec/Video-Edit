// 성인 영유 1분 체험 "I'm starving!" — remade in our style (Joy, 11 Dec 2026: Mark's paper-collage version felt 촌스러워).
// Voice = the cleaned take from Mark's hand-over (raw-footage/eyu-starving/voice.wav, its 61 s timeline; times below are from his LINES).
// Our look: sky-blue paper, Mark/Joy sticker cut-outs (white edge) at the bottom while they speak, ONE white learning card in the middle
// (Patrick Hand English with the "ar" sound in mint, Gowun Dodum pronunciation/meaning), Joy's words as Do Hyeon captions with mint
// keywords, label chips. Joy: no spinning, no "별" gloss for "star", clean enough that a learner follows. Text in y 300–1450, 90 px sides.
import React, {useEffect, useState} from 'react';
import {AbsoluteFill, Easing, Sequence, Img, OffthreadVideo, continueRender, delayRender, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';

// Joy, 11 Dec: example sentences inserted after the challenge (voice track gets EX_D s of music-only gap at EX_AT; mix.py does the same)
export const EX_AT = 49.35, EX_D = 8.5;
export const EYU_FRAMES = Math.round((61 + EX_D) * 30);
// Mark's Monday video in the KakaoTalk demo: several sentences, so 영유 doesn't look too easy (Joy, 11 Dec)
const MON = ['I’m starving.', 'I’m craving something sweet.', 'Let’s grab a bite.', 'I’m stuffed.', 'What are you in the mood for?'];
const EXAMPLES: [string, string, string][] = [
  ['Can we get something to eat?', '나 너무 배고파. 뭐 좀 먹을 수 있을까?', '🍽️'], ['Let’s have a snack.', '나 너무 배고파. 간식 먹자.', '🍪'],
  ['What’s for dinner?', '나 너무 배고파. 저녁은 뭐야?', '🍲'], ['I could eat a horse!', '나 엄청 배고파! 말 한 마리도 먹을 수 있겠어!', '🐴']];
const EMO = "'Apple Color Emoji', 'Noto Color Emoji', sans-serif";
const CAP = `'Do Hyeon', ${EMO}`, DODUM = `'Gowun Dodum', ${EMO}`, PAT = `'Patrick Hand', ${EMO}`;
const MINT = '#C8F5C4', MINTD = '#2E9E6A', PINK = '#F8C8E6', PINKD = '#D9568A', WHITE = '#FFFFFF', SKY = '#AECCE6', NAVY = '#13234F', CARD = '#FFFDF7';
const SHADOW = '0 0 3px rgba(0,0,0,.9), 0 2px 6px rgba(0,0,0,.7), 0 4px 16px rgba(0,0,0,.35)';
const clamp = {extrapolateLeft: 'clamp' as const, extrapolateRight: 'clamp' as const};
const useFonts = () => {
  const [h] = useState(() => delayRender('fonts'));
  useEffect(() => {
    Promise.all([['Do Hyeon', 'DoHyeon-Regular.ttf'], ['Gowun Dodum', 'GowunDodum-Regular.ttf'], ['Patrick Hand', 'PatrickHand.ttf'], ['Noto Color Emoji', 'Yq6P-KqIXTD0t4D9z1ESnKM3-HpFab4.ttf']]
      .map(([n, f]) => new FontFace(n, `url(${staticFile('fonts/' + f)})`).load()))
      .then((fs) => { fs.forEach((x) => document.fonts.add(x)); continueRender(h); }).catch(() => continueRender(h));
  }, [h]);
};

// who speaks when (Mark's timings on the voice track)
const LINES: [number, number, 'M' | 'J' | 'B'][] = [[1.7, 5.4, 'M'], [6.8, 9.5, 'M'], [9.9, 11.3, 'M'], [11.6, 15.3, 'M'], [16.5, 17.4, 'M'], [19.5, 22.9, 'J'], [23.4, 28.5, 'J'],
  [29.1, 31.5, 'J'], [31.9, 34.3, 'J'], [35.1, 36.1, 'J'], [36.7, 40.0, 'J'], [40.8, 45.1, 'M'], [45.8, 46.7, 'M'], [49.5, 50.9, 'M'], [51.7, 54.8, 'J'], [55.3, 57.8, 'J'], [58.2, 61, 'B']];
// Joy's words as captions (Do Hyeon; [..] mint)
const SUBS: [number, number, string][] = [
  [19.5, 23.3, '“배고파”보다\n[훨씬 배고픈] 느낌이에요'], [23.4, 28.7, '“아~”는 입을 크게 벌리고\n[길게]'],
  [29.1, 31.8, '우리 함께\n[한 번만 더] 해 볼까요?'], [31.9, 35.0, '“아~”만 조금 더\n[길게] 해 볼까요?'],
  [36.7, 40.6, '너무 쉬웠다면?\n좋아요, [도전 문장] 갑니다!'], [51.7, 55.1, '1기 왕초보반,\n딱 [세 자리] 남았어요!'], [55.3, 58.1, '매일 한 문장,\n[성인 영유]에서 만나요'], [58.2, 61, '안녕! 👋']];

const units = (l: string) => Array.from(l.replace(/[[\]]/g, '')).reduce((n, ch) => n + (/[ㄱ-힝]/.test(ch) ? 1 : .5), 0);
const Kw: React.FC<{text: string; col?: string; big?: number}> = ({text, col = MINT, big = 1.25}) =>
  <>{text.split(/(\[[^\]]+\])/).filter(Boolean).map((p, i) => p.startsWith('[') ? <span key={i} style={{color: col, fontSize: `${big}em`}}>{p.slice(1, -1)}</span> : <span key={i}>{p}</span>)}</>;
// English with the "ar" sound marked: {ar} → mint highlighter
const Say: React.FC<{text: string; hl?: number}> = ({text, hl = 1}) =>
  <>{text.split(/(\{[^}]+\})/).filter(Boolean).map((p, i) => p.startsWith('{')
    ? <span key={i} style={{color: MINTD, backgroundImage: `linear-gradient(${MINT}, ${MINT})`, backgroundRepeat: 'no-repeat', backgroundSize: `${hl * 100}% 38%`, backgroundPosition: '0 88%', padding: '0 2px'}}>{p.slice(1, -1)}</span>
    : <span key={i}>{p}</span>)}</>;
const Chip: React.FC<{text: string; col: string; k?: number}> = ({text, col, k = 1}) =>
  <span style={{display: 'inline-block', fontFamily: CAP, fontSize: 46, color: '#1E2A22', background: col, padding: '3px 20px', textShadow: 'none', borderRadius: 8, transform: `scale(${k})`, whiteSpace: 'nowrap'}}>{text}</span>;

type Scene = {s: number; e: number; chip?: [string, string]; render: (t: number, sp: (s: number, d?: number, st?: number) => number) => React.ReactNode};
const Big: React.FC<{size: number; children: React.ReactNode}> = ({size, children}) => <div style={{fontFamily: PAT, fontSize: size, lineHeight: 1.05, color: NAVY, whiteSpace: 'nowrap'}}>{children}</div>;
const Sub: React.FC<{children: React.ReactNode; col?: string; size?: number}> = ({children, col = PINKD, size = 54}) =>
  <div style={{fontFamily: DODUM, fontSize: size, color: col, WebkitTextStroke: `.8px ${col}`, marginTop: 14, whiteSpace: 'nowrap'}}>{children}</div>;
const Mean: React.FC<{children: React.ReactNode; size?: number}> = ({children, size = 64}) => <div style={{fontFamily: CAP, fontSize: size, color: NAVY, letterSpacing: -1, marginTop: 10, whiteSpace: 'nowrap'}}>{children}</div>;
const Bar: React.FC<{t: number; s: number; e: number}> = ({t, s, e}) =>
  <div style={{margin: '26px auto 0', width: 520, height: 16, borderRadius: 8, background: '#E6ECF3', overflow: 'hidden'}}>
    <div style={{width: `${interpolate(t, [s, e], [0, 100], clamp)}%`, height: '100%', background: MINTD, borderRadius: 8}} /></div>;

const SCENES: Scene[] = [
  {s: 1.7, e: 6.8, chip: ['오늘의 소리', MINT], render: (t) => <><Big size={230}><Say text="{ah}" /></Big><Sub>입을 크게 벌리고 “아~” 👄</Sub></>},
  {s: 6.8, e: 9.9, chip: ['오늘의 소리', MINT], render: () => <><Big size={200}>st<Say text="{ar}" /></Big><Sub>스<b style={{fontWeight: 400, color: MINTD}}>타~</b></Sub></>},
  {s: 9.9, e: 11.6, chip: ['오늘의 단어', MINT], render: () => <><Big size={170}>st<Say text="{ar}" />ving</Big><Sub>스<span style={{color: MINTD}}>타~</span>빙</Sub><Mean>배고파 죽겠는</Mean></>},
  {s: 11.6, e: 16.4, chip: ['오늘의 문장', MINT], render: () => <><Big size={130}>I'm st<Say text="{ar}" />ving!</Big><Sub>암 스<span style={{color: MINTD}}>타~</span>빙!</Sub><Mean>배고파 죽겠어요!</Mean></>},
  {s: 16.4, e: 19.4, chip: ['Your turn! 🎤', PINK], render: (t) => <><Big size={130}>I'm st<Say text="{ar}" />ving!</Big><Mean size={58}>따라 말해 보세요</Mean><Bar t={t} s={16.6} e={19.3} /></>},
  {s: 19.4, e: 23.4, chip: ['Joy T 🇰🇷 꿀팁', PINK], render: (t, sp) => { const k = sp(20.6, 12, 200);
    return <div style={{display: 'flex', alignItems: 'center', justifyContent: 'center', gap: 26}}>
      <div><Big size={96}>hungry</Big><Sub col="#7C8AA0" size={46}>배고파 🙂</Sub></div>
      <div style={{fontFamily: CAP, fontSize: 90, color: MINTD, opacity: k}}>→</div>
      <div style={{opacity: k, transform: `scale(${.7 + .3 * k})`}}><Big size={96}>st<Say text="{ar}" />ving</Big><Sub size={46}>훨씬 더 배고파 😵</Sub></div></div>; }},
  {s: 23.4, e: 28.8, chip: ['Joy T 🇰🇷 꿀팁', PINK], render: (t) => <><Mean size={60}>입 크게, “아~” 길게 👄</Mean>
    <Big size={150}>St<Say text="{ar}" hl={interpolate(t, [24.2, 26.2], [0, 1], clamp)} />ving</Big></>},
  {s: 36.6, e: 40.6, chip: ['도전 문장 🔥', PINK], render: () => <Mean size={92}>너무 쉬웠다면?<br /><span style={{color: PINKD}}>도전!</span> 🔥</Mean>},
  {s: 40.6, e: 49.4, chip: ['도전 문장 🔥', PINK], render: (t) => <><Big size={92}>I'm so hungry,<br />I could eat a horse! 🐴</Big><Sub size={46}>말 한 마리도 먹을 수 있을 만큼 배고파요!</Sub>
    {t >= 45.8 && <><Mean size={54}>🎤 따라 말해 보세요</Mean><Bar t={t} s={45.9} e={49.3} /></>}</>},
  {s: 58.2, e: 61.1, chip: ['성인 영유 🇬🇧🇰🇷', MINT], render: () => <div style={{fontFamily: CAP, color: NAVY, lineHeight: 1.25, whiteSpace: 'nowrap'}}>
    <div style={{fontSize: 60}}>🇬🇧 <span style={{color: MINTD}}>20년 교육 경력</span> Mark T</div><div style={{fontFamily: DODUM, fontSize: 36, color: '#5B6B86', WebkitTextStroke: '.5px #5B6B86', marginBottom: 18}}>영국 원어민 발음 그대로</div>
    <div style={{fontSize: 60}}>🇰🇷 <span style={{color: PINKD}}>한국어로 설명하는</span> Joy T</div><div style={{fontFamily: DODUM, fontSize: 36, color: '#5B6B86', WebkitTextStroke: '.5px #5B6B86'}}>모르는 건 한국어로 편하게</div></div>},
  {s: 49.4, e: 51.4, chip: ['Mark T 🇬🇧', MINT], render: () => <><Big size={120}>See you in class! 👋</Big><Sub>수업에서 만나요!</Sub></>},
];

const Sticker: React.FC<{who: 'mark' | 'joy'; on: number; x: number; w: number; t: number; talk: boolean}> = ({who, on, x, w, t, talk}) => {
  const bob = talk ? Math.abs(Math.sin(t * 9)) * 8 : 0;
  return <Img src={staticFile(`eyustarve/${who}-sticker.png`)} style={{position: 'absolute', left: x, bottom: -40, width: w, transform: `translateY(${(1 - on) * 1000 - bob}px)`,
    filter: 'drop-shadow(0 14px 22px rgba(20,40,70,.28))'}} />;
};
// name tag on the speaker (Joy, 11 Dec): Mark T 🇬🇧 / Joy T 🇰🇷 plus what makes each of us special
const NameTag: React.FC<{who: 'mark' | 'joy'; on: number; pos: React.CSSProperties; k: number}> = ({who, on, pos, k}) => on < .02 ? null :
  <div style={{position: 'absolute', top: 1318, ...pos, background: NAVY, borderRadius: 22, padding: '10px 26px 12px', boxShadow: '0 10px 24px rgba(10,20,50,.3)',
    opacity: on * on, transform: `translateY(${(1 - on) * 500}px) scale(${.85 + .15 * k})`, transformOrigin: '50% 100%', whiteSpace: 'nowrap'}}>
    <div style={{fontFamily: CAP, fontSize: 56, color: WHITE, lineHeight: 1.05}}>{who === 'mark' ? 'Mark T 🇬🇧' : 'Joy T 🇰🇷'}</div>
    <div style={{fontFamily: DODUM, fontSize: 29, color: who === 'mark' ? MINT : PINK, WebkitTextStroke: '.5px currentColor', marginTop: 4}}>{who === 'mark' ? '20년 교육 경력' : '한국어로 쉽고 정확하게'}</div></div>;

// lively background (Joy: the flat blue was boring). Colour follows the part of the lesson; soft light blobs and food doodles drift. Nothing rotates.
const BG: [number, string, string][] = [[0, '#FFD9E6', '#F7A8C4'], [1.6, '#D6E9FA', '#8FBCE6'], [19.2, '#FFE3D6', '#F6B29A'], [28.6, '#DDF4DF', '#97D5A4'], [36.5, '#FFF0C2', '#F5C95E'], [49.2, '#D6E9FA', '#8FBCE6'], [57.9, '#FFD9E6', '#F7A8C4']];
const mixHex = (a: string, b: string, k: number) => '#' + [1, 3, 5].map((i) => Math.round(parseInt(a.slice(i, i + 2), 16) * (1 - k) + parseInt(b.slice(i, i + 2), 16) * k).toString(16).padStart(2, '0')).join('');
const FOOD = ['🍔', '🍕', '🍜', '🍙', '🍩', '🍗', '🥐', '🍝', '🌮', '🍰'];
const Backdrop: React.FC<{t: number; c: number}> = ({t, c: tc}) => {
  let i = 0; while (i + 1 < BG.length && tc >= BG[i + 1][0]) i++;
  const k = i > 0 ? Easing.inOut(Easing.cubic)(interpolate(tc, [BG[i][0], BG[i][0] + .6], [0, 1], clamp)) : 1; const p = BG[Math.max(0, i - 1)], c = BG[i];
  const top = mixHex(p[1], c[1], k), bot = mixHex(p[2], c[2], k);
  return <AbsoluteFill style={{background: `linear-gradient(180deg, ${top} 0%, ${bot} 100%)`}}>
    <AbsoluteFill style={{backgroundImage: 'radial-gradient(rgba(255,255,255,.55) 3px, transparent 3.5px)', backgroundSize: '54px 54px', backgroundPosition: `0 ${-(t * 14) % 54}px`, opacity: .6}} />
    {[[180, 420, 380, .8], [900, 760, 460, 1.1], [260, 1380, 420, .7], [880, 1600, 360, .9]].map(([x, y, r, s], j) =>
      <div key={j} style={{position: 'absolute', left: x - r / 2 + Math.sin(t * .35 * s + j) * 60, top: y - r / 2 + Math.cos(t * .3 * s + j * 2) * 50, width: r, height: r, borderRadius: '50%',
        background: 'rgba(255,255,255,.35)', filter: 'blur(30px)'}} />)}
    {FOOD.map((f, j) => { const x = 60 + ((j * 397) % 960), speed = 38 + (j % 4) * 9, y = 2050 - ((t * speed + j * 233) % 2250);
      return <div key={f} style={{position: 'absolute', left: x + Math.sin(t * .8 + j) * 18, top: y, fontSize: 64 + (j % 3) * 14, fontFamily: EMO, opacity: tc < 1.7 ? .12 : .38}}>{f}</div>; })}
  </AbsoluteFill>;
};


export const EyuStarve: React.FC = () => {
  useFonts();
  const frame = useCurrentFrame(); const {fps} = useVideoConfig(); const T = frame / fps;
  const ex = T >= EX_AT && T < EX_AT + EX_D; const t = T < EX_AT ? T : ex ? EX_AT - .001 : T - EX_D;   // t = time on the voice track
  const sp = (s: number, d = 12, st = 200) => spring({frame: Math.round((t - s) * fps), fps, config: {damping: d, stiffness: st, mass: .6}});
  const cur = LINES.find(([s, e]) => t >= s - .05 && t < e); const last = [...LINES].reverse().find(([s]) => t >= s - .05);
  const who = t < 1.7 ? 'M' : (last?.[2] ?? 'M');
  const dip = Math.max(interpolate(t, [51.2, 51.6, 57.9, 58.3], [0, 1, 1, 0], clamp), interpolate(T, [EX_AT - .1, EX_AT + .3, EX_AT + EX_D - .4, EX_AT + EX_D], [0, 1, 1, 0], clamp), interpolate(t, [28.6, 28.95, 36.4, 36.8], [0, 1, 1, 0], clamp));   // and for the KakaoTalk screens     // stickers step aside for the bus and the website
  const ease = (a: number, b: number) => interpolate(t, [a, b], [0, 1], {...clamp, easing: Easing.inOut(Easing.cubic)});
  const markOn = Math.max(0, (who === 'M' || who === 'B' ? 1 : 0) - dip); const joyOn = Math.max(0, (who === 'J' || who === 'B' ? 1 : 0) - dip);
  // smooth swaps: each sticker slides up/down over .35 s around a speaker change
  const swapK = (target: 'M' | 'J') => { let v = 0; for (let i = 0; i < 12; i++) { const tt = t - i * .03; const l = [...LINES].reverse().find(([s]) => tt >= s - .05); const w = tt < 1.7 ? 'M' : l?.[2] ?? 'M'; v += (w === target || w === 'B') ? 1 : 0; } return Easing.inOut(Easing.cubic)(v / 12); };
  const mk = Math.min(swapK('M'), 1 - dip), jk = Math.min(swapK('J'), 1 - dip);
  const both = who === 'B';
  const hookK = interpolate(t, [1.5, 2.1], [1, 0], {...clamp, easing: Easing.inOut(Easing.cubic)});   // Mark bigger on the thumbnail (Joy, 11 Dec)
  const scene = ex ? undefined : SCENES.find((s) => t >= s.s && t < s.e);
  const sub = ex ? undefined : SUBS.find(([s, e]) => t >= s && t < e);
  const spT = (s: number, d = 12, st = 200) => spring({frame: Math.round((T - s) * fps), fps, config: {damping: d, stiffness: st, mass: .6}});
  void markOn; void joyOn; void cur; void ease;

  return (
    <AbsoluteFill style={{overflow: 'hidden'}}>
      <Backdrop t={T} c={ex ? 34 : t} />
      <AbsoluteFill style={{backgroundImage: `url(${staticFile('paper/tex-mulberry.png')})`, backgroundSize: '700px', mixBlendMode: 'soft-light', opacity: .7}} />

      <Sticker who="mark" on={mk} x={both ? -70 : 140 - 70 * hookK} w={both ? 920 : 880 + 140 * hookK} t={t} talk={!!cur && (cur[2] === 'M' || cur[2] === 'B')} />
      <Sticker who="joy" on={jk} x={both ? 500 : 40} w={both ? 640 : 720} t={t} talk={!!cur && (cur[2] === 'J' || cur[2] === 'B')} />
      {!both && <NameTag who="mark" on={mk} pos={{left: 90}} k={1} />}
      {!both && <NameTag who="joy" on={jk} pos={{right: 150}} k={1} />}

      {/* hook */}
      {t < 1.75 && (() => { const out = interpolate(t, [1.5, 1.75], [1, 0], clamp); const breathe = 1 + .02 * Math.sin(t * 5);
        return <div style={{position: 'absolute', left: 90, right: 90, top: 330, textAlign: 'center', fontFamily: CAP, color: WHITE, textShadow: SHADOW, letterSpacing: -2, opacity: out}}>
          <div style={{display: 'inline-block', fontFamily: CAP, fontSize: 56, color: WHITE, background: NAVY, borderRadius: 40, padding: '8px 36px 10px', letterSpacing: 0, textShadow: 'none'}}>성인 영유 1분 체험 🇬🇧🇰🇷</div>
          <div style={{fontSize: 166, lineHeight: 1.05, marginTop: 26, transform: `scale(${breathe})`}}>아 배고파~ 🍚</div>
          <div style={{fontSize: 112, lineHeight: 1.15, marginTop: 10}}><span style={{position: 'relative', fontFamily: PAT, color: WHITE}}>I'm hungry
            <span style={{position: 'absolute', left: -8, right: -8, top: '52%', height: 10, borderRadius: 5, background: '#E5383B', boxShadow: '0 2px 6px rgba(0,0,0,.4)'}} /></span> 말고</div>
          <div style={{fontSize: 180, lineHeight: 1.05, color: MINT, transform: `scale(${breathe})`}}>영어로는?</div></div>; })()}

      {/* Joy, 11 Dec: early teaser so people stay for the example sentences at the end */}
      {t >= 2.0 && t < 6.7 && (() => { const k = sp(2.0, 12, 200), out = interpolate(t, [6.4, 6.7], [1, 0], clamp);
        return <div style={{position: 'absolute', left: 0, right: 0, top: 905, display: 'flex', justifyContent: 'center', opacity: Math.min(1, k * 1.6) * out, transform: `translateY(${(1 - k) * 40}px)`}}>
          <div style={{position: 'relative', width: 820, height: 180, background: CARD, borderRadius: 28, boxShadow: '0 14px 30px rgba(20,40,70,.25)', overflow: 'hidden'}}>
            <div style={{filter: 'blur(6px)', opacity: .8, padding: '18px 34px', fontFamily: PAT, fontSize: 46, lineHeight: 1.1, color: NAVY}}>
              <div><span style={{color: MINTD}}>I’m starving.</span> Can we get…</div><div><span style={{color: MINTD}}>I’m starving.</span> Let’s have…</div><div><span style={{color: MINTD}}>I’m starving.</span> What’s for…</div></div>
            <div style={{position: 'absolute', inset: 0, display: 'flex', alignItems: 'center', justifyContent: 'center'}}>
              <span style={{fontFamily: CAP, fontSize: 44, color: WHITE, background: NAVY, borderRadius: 30, padding: '8px 30px 10px', whiteSpace: 'nowrap', transform: `scale(${.9 + .1 * sp(2.3, 9, 220)})`}}>🎁 끝까지 보면 <span style={{color: MINT}}>바로 쓰는 문장 4개!</span></span></div>
          </div></div>; })()}

      {/* Joy, 11 Dec: what 성인 영유 looks like — her three KakaoTalk 공지방 screens (examples), big and scrolling */}
      {!ex && t >= 28.8 && t < 36.6 && (() => { const k = sp(28.8, 14, 200), out = interpolate(t, [36.3, 36.6], [1, 0], clamp);
        const S = [28.8, 31.4, 34.0, 36.6], H = 900 * 1144 / 656 - 900;
        return <>
          <div style={{position: 'absolute', left: 0, right: 0, top: 312, textAlign: 'center', opacity: Math.min(1, k * 1.6) * out}}>
            <span style={{display: 'inline-block', fontFamily: CAP, fontSize: 48, color: WHITE, background: NAVY, borderRadius: 30, padding: '6px 30px 8px', transform: `scale(${.85 + .15 * k})`}}>📱 성인 영유는 <span style={{color: MINT}}>카톡으로</span> 이렇게 와요</span></div>
          <div style={{position: 'absolute', left: 90, top: 400, width: 900, height: 900, borderRadius: 44, overflow: 'hidden', background: '#B4C6D9', boxShadow: '0 22px 48px rgba(20,40,70,.3)', border: '8px solid #1B1E25',
            opacity: Math.min(1, k * 1.6) * out, transform: `translateY(${(1 - k) * 80}px)`, boxSizing: 'border-box'}}>
            {[0, 1, 2].map((i) => { const a = S[i], b = S[i + 1]; if (t < a - .35 || t >= b + .35) return null;
              const x = interpolate(t, [a - .35, a, b - .05, b + .3], [884, 0, 0, -884], {...clamp, easing: Easing.inOut(Easing.cubic)});
              const y = interpolate(t, [a + .5, b - .25], [0, -H], {...clamp, easing: Easing.inOut(Easing.quad)});
              return <Img key={i} src={staticFile(`eyustarve/kakao${i + 1}.png`)} style={{position: 'absolute', left: 0, top: 0, width: 884, transform: `translate(${i === 0 && t < a + .01 ? 0 : x}px, ${y}px)`}} />; })}
            <div style={{position: 'absolute', right: 18, bottom: 16, fontFamily: CAP, fontSize: 28, color: WHITE, background: 'rgba(20,30,50,.6)', borderRadius: 12, padding: '2px 14px'}}>예시 화면</div>
            <div style={{position: 'absolute', left: 0, right: 0, bottom: 18, display: 'flex', justifyContent: 'center', gap: 12}}>{[0, 1, 2].map((i) =>
              <div key={i} style={{width: 14, height: 14, borderRadius: 7, background: t >= S[i] && t < S[i + 1] ? NAVY : 'rgba(27,30,37,.3)'}} />)}</div>
          </div></>; })()}

      {/* the learning card */}
      {scene && (() => { const first = SCENES.indexOf(scene) === 0 || SCENES[SCENES.indexOf(scene) - 1].e < scene.s - .01; const k = sp(scene.s, 13, 220);
        const sameChip = !first && SCENES[SCENES.indexOf(scene) - 1].chip?.[0] === scene.chip?.[0];
        return <div style={{position: 'absolute', left: 90, right: 90, top: 330, height: 560, background: CARD, borderRadius: 40, boxShadow: '0 20px 44px rgba(20,40,70,.25)',
          display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center', textAlign: 'center', padding: '30px 34px', boxSizing: 'border-box',
          transform: `translateY(${first ? (1 - sp(scene.s, 14, 200)) * -60 : 0}px)`, opacity: first ? Math.min(1, sp(scene.s, 14, 200) * 1.6) : 1}}>
          {scene.chip && <div style={{position: 'absolute', top: 34}}><Chip text={scene.chip[0]} col={scene.chip[1]} k={sameChip ? 1 : sp(scene.s, 10, 240)} /></div>}
          <div key={scene.s} style={{marginTop: 40, opacity: Math.min(1, k * 1.6), transform: `translateY(${(1 - k) * 16}px) scale(${.92 + .08 * k})`}}>{scene.render(t, sp)}</div>
        </div>; })()}

      {/* Joy, 11 Dec: sentences you can say with it */}
      {ex && (() => { const k = spT(EX_AT, 14, 200), out = interpolate(T, [EX_AT + EX_D - .35, EX_AT + EX_D], [1, 0], clamp);
        return <div style={{position: 'absolute', left: 90, right: 90, top: 330, height: 1090, background: CARD, borderRadius: 40, boxShadow: '0 20px 44px rgba(20,40,70,.25)', padding: '40px 40px', boxSizing: 'border-box', 
          opacity: Math.min(1, k * 1.6) * out, transform: `translateY(${(1 - k) * -60}px)`}}>
          <div style={{textAlign: 'center'}}><Chip text="이렇게 써 보세요 ✍️" col={MINT} k={spT(EX_AT + .1, 10, 240)} /></div>
          {EXAMPLES.map(([en, ko, em], i) => { const a = EX_AT + .5 + i * 1.6, q = spT(a, 13, 220);
            return <div key={i} style={{marginTop: i ? 34 : 30, opacity: Math.min(1, q * 1.6), transform: `translateY(${(1 - q) * 24}px)`, display: 'flex', gap: 22, alignItems: 'flex-start'}}>
              <div style={{fontFamily: EMO, fontSize: 70, lineHeight: 1.15}}>{em}</div>
              <div style={{fontFamily: PAT, fontSize: 64, lineHeight: 1.06, color: NAVY}}><Say text="{I’m starving}" />{i === 3 ? '!' : '.'}<br />{en}
                <div style={{fontFamily: DODUM, fontSize: 37, color: PINKD, WebkitTextStroke: '.6px currentColor', marginTop: 8, whiteSpace: 'nowrap', lineHeight: 1.25}}>{ko}</div></div></div>; })}
        </div>; })()}

      {/* the bus: 1기 왕초보반, three seats left */}
      {t >= 51.3 && t < 55.2 && (() => { const k = interpolate(t, [51.3, 52.4], [0, 1], {...clamp, easing: Easing.out(Easing.cubic)}); const out = interpolate(t, [54.6, 55.2], [0, 1], {...clamp, easing: Easing.in(Easing.cubic)});
        const bob = k < 1 || out > 0 ? Math.abs(Math.sin(t * 16)) * -5 : 0;
        return <><Img src={staticFile('eyustarve/bus-sticker.png')} style={{position: 'absolute', left: -1000 + k * 1045 + out * 1200, top: 470, width: 990, transform: `translateY(${bob}px)`,
          filter: 'drop-shadow(0 18px 26px rgba(20,40,70,.3))'}} />
          <div style={{position: 'absolute', left: 0, right: 0, top: 360, textAlign: 'center', opacity: Math.min(1, sp(52.4, 10, 220) * 1.5)}}><Chip text="남은 자리 딱 3개 🔥" col={PINK} k={sp(52.4, 10, 220)} /></div></>; })()}

      {/* the real website */}
      {t >= 55.0 && t < 58.3 && (() => { const siteFrom = Math.round((55.0 + EX_D) * fps); const k = sp(55.0, 13, 200), out = interpolate(t, [58.0, 58.3], [1, 0], clamp);
        return <div style={{position: 'absolute', left: 540 - 205, top: 330, width: 410, height: 830, borderRadius: 54, background: '#11141C', padding: 14, boxSizing: 'border-box',
          boxShadow: '0 24px 50px rgba(20,40,70,.35)', transform: `translateY(${(1 - k) * 300}px)`, opacity: Math.min(1, k * 1.5) * out}}>
          <div style={{width: '100%', height: '100%', borderRadius: 42, overflow: 'hidden'}}>
            <Sequence from={siteFrom} layout="none"><OffthreadVideo src={staticFile('eyustarve/site.mp4')} muted style={{width: '100%', height: '100%', objectFit: 'cover', objectPosition: '50% 0%'}} /></Sequence></div></div>; })()}

      {/* Joy's captions */}
      {sub && (() => { const lines = sub[2].split('\n'); const size = Math.min(t >= 28.8 && t < 36.6 ? 54 : 70, 840 / (Math.max(...lines.map(units)) * 1.05)); const k = sp(sub[0], 16, 260);
        const top = t >= 51.3 && t < 58.2 ? (t >= 55 ? 1190 : 1030) : t >= 58.2 ? 950 : t >= 28.8 && t < 36.6 ? 1318 : 915;
        return <div key={sub[0]} style={{position: 'absolute', left: 90, right: 150, top, textAlign: 'center', fontFamily: CAP, color: WHITE, textShadow: SHADOW, letterSpacing: -1.5,
          opacity: Math.min(1, k * 1.6), transform: `translateY(${(1 - k) * 8}px)`}}>
          {lines.map((l, i) => <div key={i} style={{fontSize: size, lineHeight: 1.22}}><Kw text={l} /></div>)}</div>; })()}
    </AbsoluteFill>
  );
};
