// 혼잣말 3가지 reel (Joy, 12 Dec 2026): "영어 공부는 하는데 입이 안 트인다면, 일상에 세팅할 세 가지".
// Cut: projects/2026-12-honjatmal/build.py (main take, a freeze for the 'imagine' bubble with think.mp4, alarm2 'Oh, time to eat!').
// Style = reel-1 captions (Do Hyeon, white, mint keywords, chips), Joy's real background kept, no spins.
// Inserts: teaser with the blurred script sheet; thought bubble; alarm screen recording; phone-language settings card;
// the two 혼잣말 script sheets big when she promises them; the 성인 영유 bus. Text inside y 300–1450, 90 px sides (150 on the right low down).
import React, {useEffect, useState} from 'react';
import {AbsoluteFill, Easing, Img, OffthreadVideo, Sequence, continueRender, delayRender, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';

// Joy, 12 Dec: the imagine bubble also opens the reel (4 s cold open); all times below are after it (t = real time − OFF)
export const OFF = 4.0;
export const HJ_FRAMES = Math.round((72.95 + OFF) * 30);
const TH = [24.4, 28.4], AL2 = [42.5, 44.8];
const EMO = "'Apple Color Emoji', 'Noto Color Emoji', sans-serif";
const CAP = `'Do Hyeon', ${EMO}`, DODUM = `'Gowun Dodum', ${EMO}`, PAT = `'Patrick Hand', ${EMO}`, PRE = `Pretendard, ${EMO}`;
const MINT = '#C8F5C4', MINTD = '#2E9E6A', PINK = '#F8C8E6', PINKD = '#D9568A', WHITE = '#FFFFFF', NAVY = '#13234F', CARD = '#FFFDF7';
const SHADOW = '0 0 3px rgba(0,0,0,.95), 0 2px 6px rgba(0,0,0,.85), 0 4px 16px rgba(0,0,0,.45)';
const clamp = {extrapolateLeft: 'clamp' as const, extrapolateRight: 'clamp' as const};
const useFonts = () => {
  const [h] = useState(() => delayRender('fonts'));
  useEffect(() => {
    Promise.all([['Do Hyeon', 'DoHyeon-Regular.ttf'], ['Gowun Dodum', 'GowunDodum-Regular.ttf'], ['Patrick Hand', 'PatrickHand.ttf'], ['Pretendard', 'Pretendard-Bold.woff2'],
      ['Noto Color Emoji', 'Yq6P-KqIXTD0t4D9z1ESnKM3-HpFab4.ttf']]
      .map(([n, f]) => new FontFace(n, `url(${staticFile('fonts/' + f)})`).load()))
      .then((fs) => { fs.forEach((x) => document.fonts.add(x)); continueRender(h); }).catch(() => continueRender(h));
  }, [h]);
};

// captions: [start, end, text, second-line start?]  ([..] = mint keyword)
const SUBS: [number, number, string, number?][] = [
  [0, 2.42, '영어 공부를 하는데\n막상 [입이 안 트인다면?]'],
  [2.46, 5.5, '이 [세 가지]가 일상에\n세팅되어 있는지 확인해 보세요', 3.47],
  [5.7, 9.0, '끝까지 보시면\n[바로 따라 할 수 있는] 방법도 알려드릴게요', 5.86],
  [9.22, 12.1, '첫째,\n[산책하면서 영어로 혼잣말]하기', 9.24],
  [12.24, 13.6, '지금 [해외에 있다고] 상상하며'],
  [13.66, 18.3, '눈에 보이는 것과 지금 드는 생각을\n[영어로] 말해 보세요', 15.65],
  [18.42, 20.0, '산책할 때는\n[소리 내어] 말하고', 18.44],
  [20.08, 22.8, '대중교통에서는\n[속으로] 문장을 만들어 봐요', 20.99],
  [22.88, 24.4, '[예를 들면?] 🤔'],
  [28.73, 32.6, '둘째,\n[매일 반복되는 순간 하나]를 영어 시간으로', 29.87],
  [32.72, 35.85, '아침에 일어날 때, 밥 먹을 때,\n커피 마실 때처럼', 34.77],
  [35.88, 39.2, '반복되는 순간 하나를 골라\n[알람]을 맞춰 놓으세요', 37.38],
  [39.28, 42.45, '그때 자주 쓰는 말을\n[5분 동안 영어로] 해 보는 거예요', 40.2],
  [45.05, 47.05, '셋째,\n[핸드폰 언어를 영어로] 바꾸기', 45.66],
  [47.12, 50.45, '하루에도 몇 번씩 보는 화면에서\n[영어]를 만나게 돼요', 49.01],
  [50.52, 54.7, '처음엔 낯설어도 자주 쓰는 메뉴부터\n[자연스럽게] 익숙해질 수 있어요', 53.29],
  [54.76, 57.55, '영어로 무슨 말을 해야 될지\n[막막하다면?]', 56.8],
  [57.58, 60.75, '따라 말할 수 있는 [혼잣말 대본] 보내드릴게요 📩'],
  [60.82, 62.75, '댓글에 ‘[혼잣말]’ 남겨 주세요 💬'],
  [62.8, 66.8, '아, 그리고 하루 전체를\n[영어로 채우는] 경험을 하고 싶다면', 64.89],
  [66.84, 68.62, '[성인 영유] 모집 중입니다 🚌'],
  [68.68, 70.78, '프로필 링크에서\n[신청]하실 수 있어요', 69.17],
  [70.82, 72.05, '그럼 내일 만나요 👋'], [72.08, 72.95, '안녕!'],
];
// real free stock video behind Joy (Mixkit free licence, raw-footage/2026-12-honjatmal/stock/), matched to what she says: [start, end, clip, start-in-clip]
const BGS: [number, number, string, number][] = [[-OFF, 9.2, '4457', 0], [9.2, 12.2, '40656', 0], [12.2, 18.4, '33823', 0], [18.4, 20.08, '40656', 3], [20.08, 22.88, '4333', 0],
  [22.88, 28.6, '40656', 4.7], [28.6, 34.7, '42897', 0], [34.7, 39.2, '236', 2], [39.2, 44.9, '42897', 6.1], [44.9, 50.5, '4079', 0], [50.5, 57.5, '4150', 0], [57.5, 66.7, '4457', 0], [66.7, 80, '33823', 3]];
const WALK: [number, number, string, string][] = [[9.6, 11.4, 'What a lovely day!', '날씨 정말 좋다!'], [12.4, 14.1, 'Wow, it\'s Big Ben!', '와, 빅벤이다!'],
  [14.2, 16.0, 'I love this street.', '이 거리 너무 좋다.'], [16.1, 18.3, 'Where should I go next?', '다음엔 어디 갈까?'], [18.45, 20.0, "I'll grab a coffee.", '커피 한 잔 해야지.'],
  [20.1, 21.5, "It's so crowded today.", '오늘 너무 붐빈다.'], [21.55, 22.85, "I'm almost there!", '거의 다 왔다!']];
const PUSH: [number, number][] = [[9.22, 12.1], [28.73, 32.6], [45.05, 47.05], [54.76, 57.55]];   // gentle push-ins on the three steps and the cliff-hanger

const units = (l: string) => Array.from(l.replace(/[[\]]/g, '')).reduce((n, ch) => n + (/[ㄱ-힝]/.test(ch) ? 1 : .55), 0);
const Kw: React.FC<{text: string}> = ({text}) =>
  <>{text.split(/(\[[^\]]+\])/).filter(Boolean).map((p, i) => p.startsWith('[') ? <span key={i} style={{color: MINT, fontSize: '1.18em'}}>{p.slice(1, -1)}</span> : <span key={i}>{p}</span>)}</>;
const Chip: React.FC<{text: React.ReactNode; bg?: string; col?: string; size?: number; k?: number}> = ({text, bg = NAVY, col = WHITE, size = 46, k = 1}) =>
  <span style={{display: 'inline-block', fontFamily: CAP, fontSize: size, color: col, background: bg, borderRadius: 30, padding: '6px 28px 9px', transform: `scale(${k})`, whiteSpace: 'nowrap', textShadow: 'none', boxShadow: '0 8px 20px rgba(10,20,50,.25)'}}>{text}</span>;

export const Honjat: React.FC = () => {
  useFonts();
  const frame = useCurrentFrame(); const {fps} = useVideoConfig(); const t = frame / fps - OFF;
  const sp = (s: number, d = 12, st = 200) => spring({frame: Math.round((t - s) * fps), fps, config: {damping: d, stiffness: st, mass: .6}});
  const hook = t < .4; const th0 = hook ? -OFF - .6 : TH[0];   // bubble timing: cold open (already open on frame 0) or the real moment
  const inTh = hook || (t >= TH[0] - .05 && t < TH[1] + .3);
  const thK = Easing.inOut(Easing.cubic)(hook ? interpolate(t, [-.35, .3], [1, 0], clamp) : interpolate(t, [TH[0], TH[0] + .45, TH[1] - .2, TH[1] + .25], [0, 1, 1, 0], clamp));
  const push = PUSH.reduce((z, [a, b]) => z + .05 * interpolate(t, [a, a + .5, b - .3, b + .2], [0, 1, 1, 0], {...clamp, easing: Easing.inOut(Easing.quad)}), 0);
  const sub = SUBS.find(([s, e]) => t >= s && t < e);
  const sheets = t >= 57.5 && t < 62.85, alarm = t >= 35.85 && t < 39.25, settings = t >= 45.0 && t < 54.75, bus = t >= 66.7 && t < 68.7;
  const capTop = sheets ? 1350 : alarm ? 1296 : 1180;

  return (
    <AbsoluteFill style={{background: '#EDE8E0', overflow: 'hidden'}}>
      {/* backgrounds that fit what she says (Joy, 12 Dec: the wall was boring): Oxford & Seoul, the riverside walk abroad, Oxford lawn, Oxford & Seoul */}
      {BGS.map(([a, b, id, from], i) => { if (t < a - .3 || t >= b + .3) return null; const o = i === 0 ? 1 : interpolate(t, [a - .05, a + .25], [0, 1], clamp);
        return <Sequence key={i} from={Math.round((a + OFF) * fps)} durationInFrames={Math.round((Math.min(b, 72.95) - a + .3) * fps)} layout="none">
          <AbsoluteFill style={{opacity: o}}><OffthreadVideo src={staticFile(`honjat/bg_${id}.mp4`)} muted startFrom={Math.round(from * fps)} style={{width: '100%', height: '100%', objectFit: 'cover', filter: 'brightness(.92) saturate(1.05)'}} /></AbsoluteFill></Sequence>; })}
      {/* English lines she could say to herself, one at a time, behind her beside her head (Joy, 12 Dec) */}
      {WALK.map(([a, b, en, ko], i) => { if (t < a || t >= b) return null; const k = sp(a, 13, 200), out = interpolate(t, [b - .2, b], [1, 0], clamp); const left = i % 2 === 0;
        return <div key={i} style={{position: 'absolute', top: 350 + (i % 3) * 40, [left ? 'left' : 'right']: 90, width: 320, textAlign: left ? 'left' : 'right', opacity: Math.min(1, k * 1.5) * out,
          transform: `translateY(${(1 - k) * 30}px)`}}>
          <div style={{display: 'inline-block', background: 'rgba(255,255,255,.93)', borderRadius: 24, padding: '10px 20px 12px', boxShadow: '0 10px 24px rgba(20,30,50,.3)', textAlign: 'left'}}>
            <div style={{fontFamily: PAT, fontSize: 46, color: NAVY, lineHeight: 1.05}}>{en}</div>
            <div style={{fontFamily: DODUM, fontSize: 27, color: PINKD, WebkitTextStroke: '.5px currentColor', marginTop: 4}}>{ko}</div></div></div>; })}
      <AbsoluteFill style={{transform: `scale(${(1 + push) * (1 - .38 * thK)})`, transformOrigin: thK > 0 ? '0% 100%' : '50% 45%'}}>
        <OffthreadVideo src={staticFile('honjat/joy_fixed.webm')} transparent muted style={{width: '100%', height: '100%', filter: 'drop-shadow(5px 0 0 #fff) drop-shadow(-5px 0 0 #fff) drop-shadow(0 5px 0 #fff) drop-shadow(0 -5px 0 #fff) drop-shadow(0 12px 26px rgba(20,30,50,.3))'}} />   {/* white sticker band (Joy: fine if it shows) */}
      </AbsoluteFill>

      {/* cold-open line */}
      {hook && t < .2 && <div style={{position: 'absolute', left: 90, top: 330, width: 380, fontFamily: CAP, fontSize: 70, lineHeight: 1.12, color: WHITE, textShadow: SHADOW, letterSpacing: -1.5,
        opacity: interpolate(t, [-.1, .2], [1, 0], clamp)}}>머릿속으로<br /><span style={{color: '#FFC9E4'}}>영어 혼잣말</span> 💭</div>}

      {/* cover / hook title: big, pastel accents, inside the 3:4 profile crop (Joy, 12 Dec) */}
      {t >= 0 && t < 2.6 && <div style={{position: 'absolute', left: 90, right: 90, top: 960, textAlign: 'center', fontFamily: CAP, color: WHITE, textShadow: SHADOW, letterSpacing: -3,
        opacity: interpolate(t, [2.35, 2.6], [1, 0], clamp)}}>
        <Chip text={<>입이 트이는 <span style={{color: MINT}}>일상 세팅</span> <span style={{color: '#FFE3A3'}}>3가지</span> ✅</>} size={58} />
        <div style={{fontSize: 112, lineHeight: 1.1, marginTop: 16}}>영어 공부를 하는데</div>
        <div style={{fontSize: 134, lineHeight: 1.06, color: '#FFC9E4'}}>입이 안 트인다면?</div></div>}

      {/* teaser: her two 혼잣말 scripts pop up (may cover her face for a moment) */}
      {t >= 5.7 && t < 9.1 && (() => { const out = interpolate(t, [8.8, 9.1], [1, 0], clamp);
        return [['sheet1', 90, 5.75], ['sheet2', 550, 6.05]].map(([src, x, a]) => { const k = sp(a as number, 12, 190);
          return <Img key={src as string} src={staticFile(`honjat/${src}.png`)} style={{position: 'absolute', left: x as number, top: 320, width: 440, borderRadius: 22, boxShadow: '0 16px 36px rgba(20,30,50,.35)',
            opacity: Math.min(1, k * 1.6) * out, transform: `translateY(${(1 - k) * 300}px)`}} />; }); })()}
      {t >= 5.7 && t < 9.1 && <div style={{position: 'absolute', left: 0, right: 0, top: 900, textAlign: 'center', opacity: interpolate(t, [8.8, 9.1], [1, 0], clamp)}}>
        <Chip text={<>🎁 끝까지 보면 <span style={{color: MINT}}>혼잣말 대본</span> 받는 법!</>} size={46} k={sp(6.3, 9, 220)} /></div>}

      {/* imagine bubble: what she says to herself */}
      {inTh && thK > .01 && (() => { const k = sp(th0 + .25, 12, 180);
        const dot = (x: number, y: number, r: number, a: number) => <div style={{position: 'absolute', left: x - r, top: y - r, width: 2 * r, height: 2 * r, borderRadius: r, background: WHITE,
          boxShadow: '0 6px 16px rgba(20,30,50,.25)', opacity: t >= a ? Math.min(1, sp(a, 12, 260) * 1.5) * thK : 0}} />;
        return <>
          {dot(470, 1010, 15, th0 + .15)}{dot(520, 950, 22, th0 + .22)}
          <div style={{position: 'absolute', left: 470, top: 310, width: 520, height: 560, borderRadius: '46% 46% 44% 44%', background: WHITE, padding: 16, boxSizing: 'border-box',
            boxShadow: '0 18px 40px rgba(20,30,50,.3)', opacity: Math.min(1, k * 1.5) * thK, transform: `scale(${.7 + .3 * k})`, transformOrigin: '20% 100%'}}>
            <div style={{width: '100%', height: '100%', borderRadius: '44% 44% 42% 42%', overflow: 'hidden'}}>
              <Sequence from={Math.round(((hook ? -OFF : TH[0]) + OFF) * fps)} layout="none"><OffthreadVideo src={staticFile('honjat/think.mp4')} muted style={{width: '100%', height: '100%', objectFit: 'cover', objectPosition: '50% 28%', transform: 'scale(1.35)'}} /></Sequence></div></div>
          <div style={{position: 'absolute', left: 500, right: 90, top: 900, textAlign: 'center', opacity: Math.min(1, sp(th0 + .3, 14, 200) * 1.5) * thK}}>
            <div style={{display: 'inline-block', background: CARD, borderRadius: 26, padding: '14px 26px 16px', boxShadow: '0 12px 28px rgba(20,30,50,.28)'}}>
              <div style={{fontFamily: PAT, fontSize: 50, color: NAVY, lineHeight: 1.05}}>Should I go<br />to the gym or<br />have some food? 🤔</div>
              <div style={{fontFamily: DODUM, fontSize: 32, color: PINKD, WebkitTextStroke: '.6px currentColor', marginTop: 8}}>헬스장 갈까,<br />아니면 뭐 좀 먹을까?</div></div></div></>; })()}

      {/* alarms: her real screen recording */}
      {alarm && (() => { const k = sp(35.88, 13, 200), out = interpolate(t, [38.95, 39.25], [1, 0], clamp);
        return <div style={{position: 'absolute', left: 540 - 360, top: 300, width: 720, height: 980, borderRadius: 40, overflow: 'hidden', background: '#000', border: '8px solid #1B1E25', boxSizing: 'border-box',
          boxShadow: '0 22px 48px rgba(0,0,0,.4)', opacity: Math.min(1, k * 1.6) * out, transform: `translateY(${(1 - k) * 80}px)`}}>
          <Sequence from={Math.round((35.88 + OFF) * fps)} layout="none"><OffthreadVideo src={staticFile('honjat/alarm1.mp4')} muted style={{position: 'absolute', width: 704, left: 0, top: -190}} /></Sequence>
          <div style={{position: 'absolute', left: 0, right: 0, top: 18, textAlign: 'center'}}><Chip text="⏰ 반복되는 순간마다 알람" bg={MINT} col={NAVY} size={36} /></div></div>; })()}

      {/* the alarm rings → she says it in English */}
      {t >= AL2[0] && t < AL2[1] && (() => { const k = sp(AL2[0], 12, 220), sh = Math.sin(t * 60) * 4 * interpolate(t, [AL2[0], AL2[0] + .8], [1, 0], clamp);
        return <div style={{position: 'absolute', left: 90, right: 90, top: 310, opacity: Math.min(1, k * 1.6), transform: `translate(${sh}px, ${(1 - k) * -80}px)`}}>
          <div style={{background: 'rgba(250,250,252,.96)', borderRadius: 30, padding: '16px 24px', display: 'flex', alignItems: 'center', gap: 18, boxShadow: '0 14px 30px rgba(20,30,50,.25)'}}>
            <div style={{fontSize: 56, fontFamily: EMO}}>⏰</div>
            <div><div style={{fontFamily: PRE, fontSize: 30, color: '#555'}}>알람 · 지금</div><div style={{fontFamily: PRE, fontSize: 40, color: '#111'}}>12:00 PM · 점심 시간!</div></div></div></div>; })()}
      {t >= AL2[0] + .2 && t < AL2[1] && (() => { const k = sp(AL2[0] + .25, 13, 220);
        return <div style={{position: 'absolute', left: 90, right: 150, top: 1180, textAlign: 'center', opacity: Math.min(1, k * 1.6), transform: `translateY(${(1 - k) * 10}px)`}}>
          <div style={{fontFamily: PAT, fontSize: 96, color: WHITE, textShadow: SHADOW, lineHeight: 1}}>Oh, <span style={{color: MINT}}>time to eat!</span></div>
          <div style={{fontFamily: CAP, fontSize: 52, color: WHITE, textShadow: SHADOW, marginTop: 8}}>앗, 밥 먹을 시간!</div></div>; })()}

      {/* phone language → English */}
      {settings && (() => { const k = sp(45.1, 13, 200), out = interpolate(t, [54.45, 54.75], [1, 0], clamp), sw = interpolate(t, [46.2, 46.7], [0, 1], {...clamp, easing: Easing.inOut(Easing.cubic)});
        return <div style={{position: 'absolute', left: 110, right: 110, top: 960, background: WHITE, borderRadius: 26, padding: '16px 30px', whiteSpace: 'nowrap', boxShadow: '0 14px 30px rgba(20,30,50,.28)', fontFamily: PRE,
          opacity: Math.min(1, k * 1.6) * out, transform: `translateY(${(1 - k) * 40}px)`}}>
          <div style={{fontSize: 26, color: '#8A8F98'}}>⚙️ 설정 › 일반 › 언어 및 지역</div>
          <div style={{display: 'flex', alignItems: 'center', justifyContent: 'space-between', marginTop: 10, fontSize: 38, color: '#111'}}>
            <span>📱 {sw < .5 ? 'iPhone 언어' : 'iPhone Language'}</span>
            <span style={{display: 'flex', alignItems: 'center', gap: 12}}>
              <span style={{color: '#9AA', textDecoration: sw > .2 ? 'line-through' : 'none', opacity: 1 - .5 * sw}}>한국어</span>
              <span style={{color: MINTD, opacity: sw, transform: `scale(${.7 + .3 * sw})`}}>→ English ✓</span></span></div></div>; })()}

      {/* the two 혼잣말 scripts, big */}
      {sheets && (() => { const k1 = sp(57.6, 13, 190), k2 = sp(59.3, 13, 190), out = interpolate(t, [62.55, 62.85], [1, 0], clamp);
        const S = (src: string, k: number, dx: number) => <Img src={staticFile(src)} style={{position: 'absolute', left: 90 + dx, top: 300, width: 900, borderRadius: 34, boxShadow: '0 22px 50px rgba(20,30,50,.35)',
          opacity: Math.min(1, k * 1.6) * out, transform: `translateY(${(1 - k) * 260}px)`}} />;
        return <>{S('honjat/sheet1.png', k1, 0)}{t >= 59.3 && S('honjat/sheet2.png', 1, (1 - k2) * 1000)}
          {t >= 60.82 && <div style={{position: 'absolute', left: 0, right: 0, top: 1318, textAlign: 'center', opacity: out}}><Chip text={<>💬 댓글에 ‘<span style={{color: MINT}}>혼잣말</span>’</>} size={64} k={sp(60.85, 9, 240)} /></div>}</>; })()}

      {/* 성인 영유 bus */}
      {bus && (() => { const x = interpolate(t, [66.7, 67.5, 68.1, 68.7], [-900, 130, 130, 1150], {...clamp, easing: Easing.inOut(Easing.cubic)}); const bob = Math.abs(Math.sin(t * 16)) * -4;
        return <Img src={staticFile('honjat/bus-sticker.png')} style={{position: 'absolute', left: x, top: 900, width: 820, transform: `translateY(${bob}px)`, filter: 'drop-shadow(0 16px 24px rgba(20,40,70,.35))'}} />; })()}

      {/* captions */}
      {sub && t >= 2.42 && !(t >= AL2[0] && t < AL2[1]) && !sheets && (() => { const [s, , text, l2] = sub; const lines = text.split('\n'); const k = sp(s, 16, 260);
        const size = Math.min(76, 830 / (Math.max(...lines.map(units)) * 1.02));
        return <div key={s} style={{position: 'absolute', left: 90, right: 150, top: bus ? 1330 : capTop, textAlign: 'center', fontFamily: CAP, color: WHITE, textShadow: SHADOW, letterSpacing: -1.5,
          opacity: s === 0 ? 1 : Math.min(1, k * 1.6), transform: `translateY(${s === 0 ? 0 : (1 - k) * 8}px)`}}>
          {lines.map((l, i) => <div key={i} style={{fontSize: size, lineHeight: 1.2, opacity: i === 1 && l2 && t < l2 ? 0 : 1}}><Kw text={l} /></div>)}</div>; })()}
    </AbsoluteFill>
  );
};
