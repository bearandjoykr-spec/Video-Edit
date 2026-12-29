// '아쉽다~' 영어로? (29 Dec 2026). Same family as ItHappens: Oxford blue page, boxed information (English + Korean reading), Joy in a window.
// The window slides down for the title and for the three-line recap. All text stays in y 296-1450.
import React, {useEffect, useState} from 'react';
import {AbsoluteFill, OffthreadVideo, continueRender, delayRender, interpolate, spring, staticFile, useCurrentFrame} from 'remotion';
import plan from './data/thatsAShame.json';

export const TS_FRAMES = plan.frames;
const EMO = "'Apple Color Emoji', sans-serif", PRE = `'Pretendard', ${EMO}`, HAND = `'Ownglyph Saehayan', '온글잎 새하얀체', 'Gaegu', ${EMO}`;
const INK = '#17171B', CREAM = '#FFF1A6', OX = '#002147', MINT = '#A8F0B4';
const useFonts = () => {
  const [h] = useState(() => delayRender('fonts'));
  useEffect(() => {
    const F: [string, string, string][] = [['Pretendard', 'Pretendard-Black.woff2', '900'], ['Pretendard', 'Pretendard-Bold.woff2', '700'], ['Pretendard', 'Pretendard-SemiBold.woff2', '600'], ['Gaegu', 'Gaegu-Bold.ttf', '700'], ['Kyobo', 'KyoboHand2025.ttf', '400']];
    // BM Kkubulim (Woowa Brothers, free): copy the file in when Joy has it; Gaegu stands in until then
    new FontFace('Kkubulim', `url(${staticFile('fonts/BMKkubulim.ttf')})`).load().then((x) => document.fonts.add(x)).catch(() => 0).finally(() => {
    Promise.all(F.map(([n, f, w]) => new FontFace(n, `url(${staticFile('fonts/' + f)})`, {weight: w}).load())).then((fs) => { fs.forEach((x) => document.fonts.add(x)); continueRender(h); }).catch(() => continueRender(h)); });
  }, [h]);
};
// colour sets offered to Joy (neon mint on navy looked dated): page, panel behind her, tab, reading, "me" box
type TH = {page: string; panel: string; tab: string; tabInk: string; read: string; me: string; pill: string; pillInk: string};
const THS: Record<string, TH> = {
  A: {page: '#F7F2E8', panel: '#A9CBEE', tab: OX, tabInk: '#fff', read: '#2F6DB5', me: '#CFE3F8', pill: OX, pillInk: '#fff'},
  B: {page: '#F7F2E8', panel: OX, tab: '#FFDB73', tabInk: OX, read: '#2F6DB5', me: '#FFEDB8', pill: '#FFDB73', pillInk: OX},
  C: {page: '#CFE2F5', panel: '#FFE59A', tab: OX, tabInk: '#fff', read: '#2F6DB5', me: '#FFF0BF', pill: OX, pillInk: '#fff'},
  D: {page: '#F8DFE2', panel: '#FFF9F2', tab: OX, tabInk: '#fff', read: '#2F6DB5', me: '#F8DFE2', pill: OX, pillInk: '#fff'}};
let C: TH = THS.A;
const ITEMS = [
  {en: "That's a shame.", rd: '댓츠 어 쉐임', tag: '약속이 취소됐을 때', es: 142, rs: 86},
  {en: 'So close!', rd: '쏘 클로우스', tag: '아깝게 놓쳤을 때', es: 142, rs: 86},
  {en: 'I wish we could stay longer.', rd: '아이 위시 위 쿠드 스테이 롱거', tag: '헤어지기 싫을 때', es: 98, rs: 66}];
// tall condensed letters: the row is drawn wide, then squeezed
const Tall: React.FC<{size: number; color?: string; stroke?: number; sx?: number; children: React.ReactNode}> = ({size, color = '#fff', stroke = size * .06, sx = .74, children}) =>
  <div style={{display: 'flex', justifyContent: 'center', whiteSpace: 'pre', fontFamily: PRE, fontWeight: 700, fontSize: size, lineHeight: 1.0, letterSpacing: '-.03em', color, WebkitTextStroke: `${stroke}px ${INK}`, paintOrder: 'stroke fill', transform: `scaleX(${sx})`, filter: 'drop-shadow(0 5px 10px rgba(30,20,10,.38))'}}><span>{children}</span></div>;

// Joy's reference (28 Dec): slim gothic label, no outline; ink on the light wall
const Slim: React.FC<{size: number; color?: string; sh?: string; children: React.ReactNode}> = ({size, color = INK, sh, children}) =>
  <div style={{display: 'flex', justifyContent: 'center', whiteSpace: 'pre', fontFamily: PRE, fontWeight: 700, fontSize: size, lineHeight: 1.1, letterSpacing: '-.03em', color, textShadow: sh, transform: 'scaleX(.7)'}}>{children}</div>;
const PALE = '#FBFFF4', LAB = '0 0 4px rgba(20,45,35,.95), 0 3px 8px rgba(20,45,35,.8), 0 5px 22px rgba(20,45,35,.6)';
const SH = '0 0 4px rgba(10,15,40,.85), 0 2px 7px rgba(10,15,40,.75), 0 4px 18px rgba(10,15,40,.5)';
const Hand: React.FC<{size: number; color?: string; children: React.ReactNode}> = ({size, color = OX, children}) =>
  <div style={{fontFamily: HAND, fontWeight: 700, letterSpacing: '-.02em', fontSize: size, lineHeight: 1, textAlign: 'center', whiteSpace: 'pre', color}}>{children}</div>;
const Read: React.FC<{size: number; color?: string; children: React.ReactNode}> = ({size, color = C.read, children}) =>
  <div style={{fontFamily: HAND, fontWeight: 700, letterSpacing: '-.03em', fontSize: size, lineHeight: 1, textAlign: 'center', whiteSpace: 'pre', color}}>{children}</div>;
const Badge: React.FC<{n: number; d?: number; style?: React.CSSProperties; bg?: string; color?: string}> = ({n, d = 60, style, bg = C.tab, color = C.tabInk}) =>
  <div style={{width: d, height: d, borderRadius: '50%', background: bg, display: 'flex', alignItems: 'center', justifyContent: 'center', flexShrink: 0, ...style}}><Slim size={d * .7} color={color}>{n}</Slim></div>;
// width a squeezed Slim line really takes, so boxes can hug it
const wide = (s: string, size: number) => [...s].reduce((x, h) => x + (h === ' ' ? .22 : /[.,'!]/.test(h) ? .27 : /[ -~]/.test(h) ? .52 : .84), 0) * size * .7;
// information box: mint outline, filled tab with the situation
const Box: React.FC<{top: number; h: number; tab: React.ReactNode; tabW: number; children: React.ReactNode}> = ({top, h, tab, tabW, children}) =>
  <div style={{position: 'absolute', left: 60, width: 960, top, height: h, background: '#fff', boxShadow: '0 6px 22px rgba(0,33,71,.10)', boxSizing: 'border-box'}}>
    <div style={{position: 'absolute', left: (960 - tabW) / 2, top: -35, width: tabW, height: 66, background: C.tab, display: 'flex', alignItems: 'center', justifyContent: 'center', gap: 6}}>{tab}</div>{children}</div>;

const KKU = `'Kkubulim', 'BM KKUBULIM', '배달의민족 꾸불림체', 'Gaegu', ${EMO}`;
// Joy as a sticker (white outline) popping out of a mint panel; `base` = where the 930 px wide cut-out starts
const Sticker: React.FC<{top: number}> = ({top}) => <>
  <div style={{position: 'absolute', left: 75, width: 930, top: top + 96, height: 1856 - top - 96, borderRadius: 52, background: C.panel}} />
  <div style={{position: 'absolute', left: 75, width: 930, top: top - 40, height: 1896 - top, borderRadius: '0 0 52px 52px', overflow: 'hidden'}}>
    <OffthreadVideo src={staticFile('sh/joy.webm')} transparent muted style={{position: 'absolute', left: 0, top: 40 - 340, width: 930, height: 1654}} /></div></>;
// "아쉽다~" drawn by hand for this reel: wobbly, round, even strokes
const WORD: [number, string][] = [
  [0, 'M78 58 C34 56 14 96 20 134 C26 176 62 196 98 180 C134 162 142 112 122 82 C110 64 94 58 78 58'],
  [0, 'M186 8 C176 62 196 118 184 168 C180 196 186 218 190 236'], [0, 'M190 118 C208 110 222 118 240 110'],
  [272, 'M92 6 C90 44 62 74 16 88'], [272, 'M88 42 C104 66 126 76 150 80'],
  [272, 'M8 124 C52 112 104 128 160 114'], [272, 'M88 124 C94 134 82 142 86 154'], [272, 'M200 4 C190 46 208 92 198 150'],
  [272, 'M58 176 C50 198 62 216 58 242 C94 248 140 236 178 242 C186 220 174 198 182 172'], [272, 'M60 208 C96 200 140 214 178 204'],
  [520, 'M134 46 C100 38 62 52 26 44 C14 86 32 128 18 172 C58 184 104 162 146 172'],
  [520, 'M190 8 C180 62 202 118 190 168 C186 196 192 218 196 236'], [520, 'M196 112 C214 104 228 112 246 104'],
  [796, 'M4 138 C22 88 62 92 84 122 C106 152 146 156 166 102']];
const Title: React.FC = () => <div style={{position: 'absolute', left: 0, right: 0, top: 0, textAlign: 'center', color: OX, fontFamily: PRE, whiteSpace: 'pre'}}>
  <div style={{position: 'absolute', left: 0, right: 0, top: 246, fontWeight: 700, fontSize: 46, lineHeight: '52px'}}>Bear &amp; Joy</div>
  <svg viewBox="-16 -16 1000 280" width={806} style={{position: 'absolute', left: 137, top: 334}} fill="none" stroke={OX} strokeWidth={27} strokeLinecap="round" strokeLinejoin="round">
    {WORD.map(([x, d], k) => <path key={k} d={d} transform={`translate(${x} 0)`} />)}</svg>
  <div style={{position: 'absolute', left: 0, right: 0, top: 594, fontWeight: 600, fontSize: 96, lineHeight: '110px', letterSpacing: '-.055em'}}>영어로 뭐라고 말할까?</div>
  <div style={{position: 'absolute', left: 0, right: 0, top: 726, display: 'flex', justifyContent: 'center'}}>
    <div style={{fontWeight: 600, fontSize: 52, lineHeight: '72px', letterSpacing: '-.04em', padding: '0 22px', background: OX, color: '#fff'}}>필수 문장 3개</div></div>
</div>;
export const ThatsAShame: React.FC<{cover?: boolean; theme?: string}> = ({cover, theme = 'A'}) => {
  C = THS[theme];
  useFonts();
  const f = useCurrentFrame(), t = f / 30, S = plan.sec;
  const sp = (s: number, d = 14, st = 220) => t < s ? 0 : spring({frame: Math.round((t - s) * 30), fps: 30, config: {damping: d, stiffness: st, mass: .6}});
  const up = (s: number): React.CSSProperties => ({opacity: Math.min(1, sp(s) * 1.6), transform: `translateY(${(1 - sp(s)) * 14}px)`});
  const i = cover ? -1 : t < S[0] ? -1 : t < S[1] ? 0 : t < S[2] ? 1 : t < S[3] ? 2 : t < S[4] ? 3 : 4;
  const it = i >= 0 && i < 3 ? ITEMS[i] : null;
  const slide = (s: number) => interpolate(t, [s - .12, s + .28], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: (x) => x * x * (3 - 2 * x)});
  const top = cover ? 868 : 868 - 228 * slide(S[0]) + 236 * slide(S[3]) - 236 * slide(S[4]);
  const c = plan.caps.find((x) => t >= x.s && t < x.e), ck = c ? sp(c.s, 18, 300) : 0, talk = c && c.rd !== '';
  return <AbsoluteFill style={{background: C.page, overflow: 'hidden', wordBreak: 'keep-all'}}>
    {i === -1 && <Title />}
    <Sticker top={top} />
    {it && <Box top={338} h={264} tabW={wide(it.tag, 52) + 116} tab={<><Badge n={i + 1} d={50} bg={C.tabInk} color={C.tab} /><div style={{width: wide(it.tag, 52) + 10}}><Slim size={52} color={C.tabInk}>{it.tag}</Slim></div></>}>
      <div style={{position: 'absolute', left: -200, right: -200, top: 40, height: 128, display: 'flex', alignItems: 'center', justifyContent: 'center', ...up(plan.word[i])}}><Slim size={it.es} color={OX}>{it.en}</Slim></div>
      <div style={{position: 'absolute', left: 0, right: 0, top: 160, height: 86, display: 'flex', alignItems: 'center', justifyContent: 'center', ...up(plan.word[i] + .15)}}><Read size={it.rs}>({it.rd})</Read></div></Box>}

    {i === 3 && <Box top={338} h={510} tabW={400} tab={<Slim size={54} color={C.tabInk}>오늘 기억할 3문장</Slim>}>
      {ITEMS.map((x, k) => <div key={k} style={{position: 'absolute', left: 30, top: 48 + k * 150, width: 890, height: 146, display: 'flex', alignItems: 'center', gap: 22, borderTop: k ? '2px solid rgba(0,33,71,.12)' : undefined}}>
        <Badge n={k + 1} d={64} />
        <div style={{position: 'relative', flex: 1, height: 146, ...up(plan.rec[k])}}>
          <div style={{position: 'absolute', left: 0, top: k === 2 ? 8 : 14, transformOrigin: '0 50%', transform: 'scaleX(.72)', fontFamily: PRE, fontWeight: 700, fontSize: k === 2 ? 74 : 78, lineHeight: 1, letterSpacing: '-.03em', color: OX, whiteSpace: 'pre'}}>{x.en}</div>
          <div style={{position: 'absolute', left: 0, top: 92, display: 'flex', alignItems: 'center', gap: 18}}><Read size={46}>({x.rd})</Read></div>
          <div style={{position: 'absolute', right: 0, top: k === 2 ? 97 : 30, transformOrigin: '100% 50%', transform: 'scaleX(.75)', fontFamily: PRE, fontWeight: 700, fontSize: 42, lineHeight: 1, color: '#7A8798', whiteSpace: 'pre'}}>{x.tag}</div>
        </div></div>)}</Box>}

    {i === 4 && <Box top={338} h={264} tabW={250} tab={<Slim size={54} color={C.tabInk}>올해 가장</Slim>}>
      <div style={{position: 'absolute', left: 0, right: 0, top: 42, ...up(S[4])}}><Slim size={108} color={OX}>아쉬웠던 일은?</Slim></div>
      <div style={{position: 'absolute', left: 0, right: 0, top: 168, ...up(S[4] + .3)}}><Read size={74}>댓글로 알려 주세요</Read></div></Box>}

    {i >= 0 && c && c.who !== 'x' && c.who !== 'k' && <div style={{position: 'absolute', left: 0, right: 0, bottom: 1920 - 1448, display: 'flex', justifyContent: 'center', opacity: Math.min(1, ck * 1.8), transform: `translateY(${(1 - ck) * 10}px)`}}>
      {/* spoken Korean: handwriting on separate, square, slim white strips (Joy, 29 Dec). Dialogue: filled box (friend white, me pale blue) so it never looks like the top box; the meaning sits under it */}
      {!talk ? <div style={{display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 14}}>{c.t.split('\n').map((l, n) => <div key={n} style={{fontFamily: HAND, fontWeight: 700, letterSpacing: '-.06em', whiteSpace: 'pre', fontSize: 76, lineHeight: '78px', padding: '0 16px', background: '#fff', color: OX}}>{l}</div>)}</div> :
        <div style={{display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 12}}>
          <div style={{background: c.who === 'f' ? '#fff' : C.me, padding: '8px 22px 8px', boxShadow: '0 6px 20px rgba(0,20,45,.35)', display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 6}}>
            <Hand size={c.t.length > 32 ? 52 : c.t.length > 26 ? 64 : 74} color={OX}>{c.t}</Hand>
            <Read size={c.rd.length > 20 ? 46 : 54} color="#1D5C8F">({c.rd})</Read></div>
          <div style={{display: 'flex', alignItems: 'center', gap: 12}}>
            <div style={{background: OX, height: 56, width: c.who === 'f' ? 80 : 54, display: 'flex', alignItems: 'center', justifyContent: 'center'}}><Slim size={44} color="#fff">{c.who === 'f' ? '친구' : '나'}</Slim></div>
            <div style={{fontFamily: HAND, fontWeight: 700, letterSpacing: '-.06em', fontSize: 66, lineHeight: '64px', whiteSpace: 'pre', color: '#fff', textShadow: '0 0 5px rgba(0,25,55,.9), 0 2px 8px rgba(0,25,55,.85), 0 3px 20px rgba(0,25,55,.7)'}}>{c.ko}</div></div></div>}</div>}
  </AbsoluteFill>;
};

