// 성인 영유 1기 모집 — clean & premium (Joy, 20 Dec 2026). Joy: "깔끔하고 고급지게, 쓸데없는 영상은 넣지 말고".
// Only our own material earns screen time: KakaoTalk class screens, Mark's photo, the website, the yellow bus. One stock shot (plane wing,
// Pexels 4396425) for the travel line. Inserts are a split screen: material on the left, Joy in a rounded window on the right (her face stays).
// Type: Pretendard ExtraBold captions (cream-gold / soft-blue keywords), Gowun Batang serif for titles, Gowun Dodum asides. Cream, navy, gold.
// Text in y 300–1450, 90 px sides. Timings from lux.json (built by projects/2026-12-adult-lux/build.py on the final cut).
import React, {useEffect, useState} from 'react';
import {AbsoluteFill, Easing, Img, OffthreadVideo, Sequence, continueRender, delayRender, interpolate, staticFile, useCurrentFrame} from 'remotion';
import plan from './lux.json';

export const LUX_FRAMES = plan.frames;
const PRE = "'Pretendard', 'Apple Color Emoji', 'Noto Color Emoji', sans-serif";
const CAPF = "'Paperlogy', 'Pretendard', 'Apple Color Emoji', 'Noto Color Emoji', sans-serif";   // Joy, 20 Dec: trendy reel type, tight tracking
const SERIF = "'Gowun Batang', 'Pretendard', serif";
const DODUM = "'Gowun Dodum', 'Pretendard', sans-serif";
const EMO = "'Apple Color Emoji', 'Noto Color Emoji', sans-serif";
const CREAM = '#F7F2E9', NAVY = '#1C2B45', GOLD = '#C9A464', GOLDT = '#F6DFA6', BLUET = '#CFE3F6', INK = '#2A2A2A';
const SHADOW = '0 2px 4px rgba(0,0,0,.55), 0 4px 18px rgba(0,0,0,.35)';
const clamp = {extrapolateLeft: 'clamp' as const, extrapolateRight: 'clamp' as const};
const EASE = Easing.bezier(.22, 1, .36, 1);

const useFonts = () => {
  const [h] = useState(() => delayRender('fonts'));
  useEffect(() => {
    const F: [string, string, string][] = [['Paperlogy', 'Paperlogy-8ExtraBold.woff2', '800'], ['Pretendard', 'Pretendard-ExtraBold.woff2', '800'], ['Pretendard', 'Pretendard-SemiBold.woff2', '600'],
      ['Gowun Batang', 'GowunBatang-Bold.ttf', '700'], ['Gowun Dodum', 'GowunDodum-Regular.ttf', '400'], ['Noto Color Emoji', 'Yq6P-KqIXTD0t4D9z1ESnKM3-HpFab4.ttf', '400']];
    Promise.all(F.map(([n, f, w]) => new FontFace(n, `url(${staticFile('fonts/' + f)})`, {weight: w}).load()))
      .then((fs) => { fs.forEach((x) => document.fonts.add(x)); continueRender(h); }).catch(() => continueRender(h));
  }, [h]);
};

type Cap = {id: string; s: number; e: number; text: string; l2?: number};
const caps = plan.caps as Cap[];
const C = Object.fromEntries(caps.map((c) => [c.id, c])) as Record<string, Cap>;
const FPS = 30;
// 0→1 in, 1→0 out, eased; d = fade length in s
const win = (t: number, s: number, e: number, d = .35) => EASE(interpolate(t, [s, s + d], [0, 1], clamp)) * EASE(interpolate(t, [e - d, e], [1, 0], clamp));
const rise = (t: number, s: number, d = .45) => EASE(interpolate(t, [s, s + d], [0, 1], clamp));

// ---------- captions ----------
const Line: React.FC<{text: string; size: number; dark?: boolean}> = ({text, size, dark}) => {
  const parts = text.split(/(\[[^\]]+\]|\{[^}]+\})/).filter(Boolean);
  return <div style={{whiteSpace: 'nowrap'}}>{parts.map((p, i) => p.startsWith('[') || p.startsWith('{')
    ? <span key={i} style={{color: p.startsWith('[') ? (dark ? '#A87A2E' : GOLDT) : (dark ? '#3F6E9E' : BLUET), fontSize: size * 1.12}}>{p.slice(1, -1)}</span>
    : <span key={i}>{p}</span>)}</div>;
};
const fitSize = (s: string, base: number) => {                                    // one line within 900 px
  const w = Array.from(s.replace(/[\[\]{}]/g, '')).reduce((a, ch) => a + (/[가-힣]/.test(ch) ? 1 : /[\u{1F000}-\u{1FFFF}]/u.test(ch) ? 1.1 : ch === ' ' ? .3 : .58), 0) * .98;
  return Math.min(base, 900 / w);
};
const Caption: React.FC<{c: Cap; t: number; big?: boolean; y?: number; dark?: boolean}> = ({c, t, big, y = 1265, dark}) => {
  const lines = c.text.split('\n'); const base = big ? 116 : 64;
  const size = Math.min(...lines.map((l) => fitSize(l, base)));
  const k = c.id === 'hook' ? 1 : rise(t, c.s, .22);
  const k2 = c.l2 === undefined || c.id === 'hook' ? 1 : rise(t, c.l2, .22);
  return <div style={{position: 'absolute', left: 90, right: 90, top: y, textAlign: 'center', fontFamily: CAPF, fontWeight: 800, color: dark ? NAVY : '#fff', lineHeight: 1.2,
    letterSpacing: '-0.045em', textShadow: dark ? 'none' : SHADOW, fontSize: size}}>
    <div style={{opacity: k, transform: `translateY(${(1 - k) * 14}px)`}}><Line text={lines[0]} size={size} dark={dark} /></div>
    {lines.slice(1).map((l, i) => <div key={i} style={{opacity: k2, transform: `translateY(${(1 - k2) * 14}px)`}}><Line text={l} size={size} dark={dark} /></div>)}
  </div>;
};

// ---------- pieces ----------
const Icon: React.FC<{o: number}> = ({o}) =>                                     // programme icon, top-right, away from her face
  <div style={{position: 'absolute', right: 70, top: 300, width: 132, height: 132, borderRadius: 32, background: CREAM, boxShadow: '0 8px 22px rgba(0,0,0,.18)',
    display: 'flex', flexDirection: 'column', alignItems: 'center', justifyContent: 'center', opacity: o, border: `2px solid ${GOLD}`}}>
    <div style={{fontFamily: SERIF, fontSize: 30, color: NAVY, lineHeight: 1.1}}>성인 영유</div>
    <div style={{fontFamily: SERIF, fontSize: 40, color: GOLD, lineHeight: 1.05}}>1기</div>
    <div style={{fontFamily: PRE, fontWeight: 600, fontSize: 12, color: NAVY, letterSpacing: 2, marginTop: 4}}>BEAR & JOY</div></div>;

const Card: React.FC<{children: React.ReactNode; k: number; style?: React.CSSProperties}> = ({children, k, style}) =>
  <div style={{position: 'absolute', background: 'rgba(255,253,248,.96)', borderRadius: 26, boxShadow: '0 16px 40px rgba(0,0,0,.28)', opacity: k,
    transform: `translateY(${(1 - k) * 30}px) scale(${.96 + .04 * k})`, ...style}}>{children}</div>;

const Tag: React.FC<{name: string; flag: string; role: string}> = ({name, flag, role}) =>
  <div style={{display: 'inline-flex', borderRadius: 14, overflow: 'hidden', fontFamily: PRE, fontWeight: 800}}>
    <span style={{background: NAVY, color: '#fff', fontSize: 30, padding: '8px 16px'}}>{name} <span style={{fontFamily: EMO}}>{flag}</span></span>
    <span style={{background: '#fff', color: NAVY, fontSize: 26, padding: '10px 16px', fontWeight: 600, border: `2px solid ${NAVY}`, borderLeft: 0, borderRadius: '0 14px 14px 0'}}>{role}</span></div>;

const CHECK = [['여행 가서 스몰톡', 'travel'], ['학원 갈 시간은 없고', 'busy'], ['영국 원어민 발음까지', 'mark']];

// split screen: material on the left, Joy in a rounded window on the right
type Media = {img?: string; vid?: string; start?: number; from: number; to: number; label?: string; fit?: 'top'};
const Split: React.FC<{t: number; s: number; e: number; media: Media[]; chip?: string}> = ({t, s, e, media, chip}) => {
  const k = win(t, s, e, .4);
  if (k <= 0) return null;
  return <AbsoluteFill style={{opacity: k}}>
    <AbsoluteFill style={{background: `linear-gradient(160deg, ${CREAM} 0%, #EFE6D6 100%)`}} />
    <div style={{position: 'absolute', left: 90, top: 420, width: 480, height: 830, borderRadius: 40, overflow: 'hidden', background: '#fff',
      boxShadow: '0 20px 50px rgba(40,30,10,.22)', border: '6px solid #fff', transform: `translateY(${(1 - k) * 40}px)`}}>
      {media.map((m, i) => { const o = win(t, m.from, m.to, .3); if (o <= 0) return null;
        const st: React.CSSProperties = {position: 'absolute', inset: 0, width: '100%', height: '100%', objectFit: 'cover', objectPosition: m.fit === 'top' ? 'top' : 'center', opacity: o};
        const zoom = 1 + .04 * interpolate(t, [m.from, m.to], [0, 1], clamp);
        return <div key={i} style={{position: 'absolute', inset: 0, opacity: o, transform: `scale(${zoom})`}}>
          {m.img ? <Img src={staticFile(m.img)} style={st} /> : <Sequence from={Math.round(m.from * FPS)} layout="none"><OffthreadVideo src={staticFile(m.vid!)} startFrom={Math.round((m.start ?? 0) * FPS)} muted style={st} /></Sequence>}
        </div>; })}
    </div>
    <div style={{position: 'absolute', left: 610, top: 520, width: 380, height: 560, borderRadius: 36, overflow: 'hidden', boxShadow: '0 20px 50px rgba(40,30,10,.25)',
      border: '6px solid #fff', transform: `translateY(${(1 - k) * 60}px)`}}>
      <OffthreadVideo src={staticFile('lux/main.mp4')} muted style={{position: 'absolute', width: 670, left: -145, top: -150}} />
    </div>
    {chip && <div style={{position: 'absolute', left: 610, width: 380, top: 1110, textAlign: 'center'}}>
      <span style={{fontFamily: PRE, fontWeight: 800, fontSize: 32, color: NAVY, background: GOLDT, padding: '10px 20px', borderRadius: 40}}>{chip}</span></div>}
  </AbsoluteFill>;
};

export const AdultLux: React.FC = () => {
  useFonts();
  const f = useCurrentFrame(); const t = f / FPS;
  const cur = caps.find((c) => t >= c.s && t < c.e + .02) ?? caps[caps.length - 1];
  // jump cuts alternate 100% / 106% so the cut reads as a zoom; push-ins on the title, the goal and "together"
  const ci = plan.cuts.filter((x) => x <= t).length;
  const push = Math.max(win(t, C.title.s, C['30'].s - .1, .6), win(t, C.goal.s, C.date.s - .1, .6)) * .05;
  const scale = (ci % 2 ? 1.06 : 1) + push;
  const inSplit = (a: number, b: number) => t >= a && t < b;
  const splitOn = inSplit(C.travel.s, C.busy.s) || inSplit(C['30'].s, C.lv1.s) || inSplit(C.date.s, C.bus.s);
  const sp = (s: number, e: number) => win(t, s, e, .4);
  const chk = (id: string) => t >= C[id].s;
  const busX = interpolate(t, [C.bus.s, C.bus.s + 1.1, C.see.s, C.see.s + 1.2], [1300, 300, 300, -1300], {...clamp, easing: EASE});

  return <AbsoluteFill style={{background: '#000'}}>
    <AbsoluteFill style={{transform: `scale(${scale})`, transformOrigin: '540px 700px'}}><OffthreadVideo src={staticFile('lux/main.mp4')} /></AbsoluteFill>

    {/* Joy and Mark, by name */}
    {(() => { const k = sp(C.joy.s, C.mark.s); return k > 0 && <Card k={k} style={{left: 90, top: 1060, padding: '18px 22px', display: 'flex', alignItems: 'center', gap: 16}}>
      <Img src={staticFile('brand/joy-avatar.png')} style={{width: 96, height: 96, borderRadius: 48, objectFit: 'cover'}} />
      <div><Tag name="Joy T" flag="🇰🇷" role="영유 선생님" /><div style={{fontFamily: DODUM, fontSize: 26, color: '#7a6a55', marginTop: 8}}>한국어로 쉽고 정확하게</div></div></Card>; })()}
    {(() => { const k = sp(C.mark.s, C.one.s); return k > 0 && <Card k={k} style={{right: 90, top: 1040, padding: '18px 22px', display: 'flex', alignItems: 'center', gap: 16}}>
      <Img src={staticFile('brand/mark-avatar.png')} style={{width: 110, height: 110, borderRadius: 55, objectFit: 'cover', border: `3px solid ${GOLD}`}} />
      <div><Tag name="Mark T" flag="🇬🇧" role="영국 원어민" /><div style={{fontFamily: DODUM, fontSize: 26, color: '#7a6a55', marginTop: 8}}>20년 교육 경력</div></div></Card>; })()}

    {/* the three "이런 분" ticks */}
    {(() => { const k = sp(C.one.s, C.title.s); return k > 0 && <Card k={k} style={{left: 190, right: 190, top: 960, padding: '22px 34px'}}>
      {CHECK.map(([s, id], i) => <div key={id} style={{display: 'flex', alignItems: 'center', gap: 16, padding: '6px 0', opacity: rise(t, C.one.s + i * .18, .3)}}>
        <span style={{width: 40, height: 40, borderRadius: 20, background: NAVY, color: GOLDT, fontFamily: PRE, fontWeight: 800, fontSize: 26, display: 'flex', alignItems: 'center', justifyContent: 'center'}}>✓</span>
        <span style={{fontFamily: PRE, fontWeight: 800, fontSize: 36, color: INK}}>{s}</span></div>)}</Card>; })()}

    {/* title */}
    {(() => { const k = sp(C.title.s + .2, C['30'].s); return k > 0 && <Card k={k} style={{left: 200, right: 200, top: 930, padding: '24px 20px 22px', textAlign: 'center', background: 'rgba(28,43,69,.94)'}}>
      <div style={{fontFamily: PRE, fontWeight: 600, fontSize: 22, letterSpacing: 6, color: GOLDT}}>BEAR & JOY · ADULT ENGLISH</div>
      <div style={{fontFamily: SERIF, fontSize: 76, color: '#fff', lineHeight: 1.15, marginTop: 6}}>성인 영유 <span style={{color: GOLDT}}>1기</span></div>
      <div style={{width: interpolate(k, [0, 1], [0, 220]), height: 2, background: GOLD, margin: '10px auto'}} />
      <div style={{fontFamily: PRE, fontWeight: 600, fontSize: 28, color: '#E9E2D3'}}>4주 과정 · 신입생 모집</div></Card>; })()}

    {/* two levels */}
    {[['lv1', '초급반', 'BASIC', 'Hello! I\'m ___.', '영어가 아직 어려운 분', 90], ['lv2', '중급반', 'INTERMEDIATE', 'Could I get ___, please?', '더 자연스럽게 말하고 싶은 분', 555]].map(([id, ko, en, ex, who, x]) => {
      const k = sp(C[id as string].s + .1, C.goal.s); if (k <= 0) return null;
      return <Card key={id as string} k={k} style={{left: x as number, top: 960, width: 435, padding: '20px 22px', textAlign: 'center'}}>
        <div style={{fontFamily: PRE, fontWeight: 600, fontSize: 18, letterSpacing: 4, color: GOLD}}>{en}</div>
        <div style={{fontFamily: SERIF, fontSize: 52, color: NAVY, lineHeight: 1.2}}>{ko}</div>
        <div style={{fontFamily: DODUM, fontSize: 24, color: '#7a6a55'}}>{who}</div>
        <div style={{fontFamily: SERIF, fontSize: 28, color: INK, background: '#F3ECDD', borderRadius: 12, padding: '8px 6px', marginTop: 10, whiteSpace: 'nowrap'}}>{ex}</div></Card>; })}

    {/* 2027 goal */}
    {(() => { const k = sp(C.goal.s + .1, C.together.s); return k > 0 && <Card k={k} style={{left: 270, right: 270, top: 980, padding: '18px 20px', textAlign: 'center'}}>
      <div style={{fontFamily: SERIF, fontSize: 30, color: GOLD, letterSpacing: 4}}>2027 NEW YEAR</div>
      <div style={{fontFamily: PRE, fontWeight: 800, fontSize: 40, color: NAVY, marginTop: 4}}>☑ 영어 공부</div></Card>; })()}

    {/* the yellow bus pulls in, waits, drives off */}
    {t >= C.bus.s && t < C.see.s + 1.3 && <Img src={staticFile('eyustarve/bus-sticker.png')} style={{position: 'absolute', left: busX, top: 950, width: 480,
      transform: `translateY(${Math.sin(t * 18) * 2}px)`, filter: 'drop-shadow(0 12px 18px rgba(0,0,0,.3))'}} />}
    {(() => { const k = sp(C.hurry.s, C.see.s); return k > 0 && <div style={{position: 'absolute', left: 0, right: 0, top: 900, textAlign: 'center', opacity: k}}>
      <span style={{fontFamily: PRE, fontWeight: 800, fontSize: 30, color: NAVY, background: GOLDT, padding: '8px 20px', borderRadius: 30}}>🚌 1월 4일 출발 · 1기 모집 중</span></div>; })()}

    {/* splits */}
    <Split t={t} s={C.travel.s} e={C.busy.s} chip="✈️ 여행 스몰톡" media={[{vid: 'lux/plane.mp4', from: C.travel.s, to: C.busy.s}]} />
    <Split t={t} s={C['30'].s} e={C.lv1.s} chip={t < C.speak.s ? '⏱ 평일 하루 30분' : t < C.fb.s ? '🗣 소리 내어 말하기' : '🎧 마크의 음성 피드백'}
      media={[{img: 'eyustarve/kakao1.png', from: C['30'].s, to: C.speak.s + .15, fit: 'top'}, {img: 'eyustarve/kakao2.png', from: C.speak.s - .15, to: C.fb.s + .15, fit: 'top'},
        {img: 'eyustarve/kakao3.png', from: C.fb.s - .15, to: C.lv1.s, fit: 'top'}]} />
    <Split t={t} s={C.date.s} e={C.bus.s} chip="📅 1월 4일(월) 개강" media={[{vid: 'eyustarve/site.mp4', from: C.date.s, to: C.bus.s, fit: 'top'}]} />

    {/* end card */}
    {(() => { const k = rise(t, C.bye.s - .2, .5); return k > 0 && <Card k={k} style={{left: 300, right: 300, top: 1000, padding: '16px 20px', textAlign: 'center'}}>
      <Img src={staticFile('brand/logo-full.png')} style={{height: 70}} />
      <div style={{fontFamily: PRE, fontWeight: 600, fontSize: 26, color: NAVY, marginTop: 6}}>@thebearandjoy</div></Card>; })()}

    <Icon o={splitOn ? 0 : 1} />
    <Caption c={cur} t={t} big={cur.id === 'hook'} dark={splitOn} y={splitOn ? 1290 : cur.id === 'hook' ? 1080 : 1265} />
  </AbsoluteFill>;
};
