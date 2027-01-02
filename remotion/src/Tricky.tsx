// '애매하다' 영어로? with Mark (2 Jan 2027). Mark's version of ThatsAShame: Oxford blue page (Joy, 2 Jan), sticker cut-out on a sky panel, cream and sky type.
// Captions sit between the box and his hair (never on his face); small English subtitle under the Korean. All text stays in y 246-1450.
import React, {useEffect, useState} from 'react';
import {AbsoluteFill, OffthreadVideo, continueRender, delayRender, interpolate, spring, staticFile, useCurrentFrame} from 'remotion';
import plan from './data/tricky.json';

export const TR_FRAMES = plan.frames;
const EMO = "'Apple Color Emoji', sans-serif", PRE = `'Pretendard', ${EMO}`, HAND = `'Ownglyph Saehayan', '온글잎 새하얀체', 'Gaegu', ${EMO}`;
const OX = '#002147', INK = OX, CREAM = '#F7F2E8', SKY = '#A9CBEE', C = {page: OX, panel: SKY, tab: SKY, tabInk: OX, read: '#2F6DB5'};
const useFonts = () => {
  const [h] = useState(() => delayRender('fonts'));
  useEffect(() => {
    const F: [string, string, string][] = [['Pretendard', 'Pretendard-Black.woff2', '900'], ['Pretendard', 'Pretendard-Bold.woff2', '700'], ['Pretendard', 'Pretendard-SemiBold.woff2', '600'], ['Gaegu', 'Gaegu-Bold.ttf', '700'], ['Kyobo', 'KyoboHand2025.ttf', '400']];
    // BM Kkubulim (Woowa Brothers, free): copy the file in when Joy has it; Gaegu stands in until then
    new FontFace('Kkubulim', `url(${staticFile('fonts/BMKkubulim.ttf')})`).load().then((x) => document.fonts.add(x)).catch(() => 0).finally(() => {
    Promise.all(F.map(([n, f, w]) => new FontFace(n, `url(${staticFile('fonts/' + f)})`, {weight: w}).load())).then((fs) => { fs.forEach((x) => document.fonts.add(x)); continueRender(h); }).catch(() => continueRender(h)); });
  }, [h]);
};
const ITEMS = [
  {en: "I'm not sure yet.", rd: '아임 낫 슈어 옛', tag: '아직 못 정했을 때', es: 142},
  {en: "It's hard to tell.", rd: '잇츠 하드 투 텔', tag: '판단하기 어려울 때', es: 142},
  {en: "That's a tricky question.", rd: '댓츠 어 트리키 퀘스천', tag: '어려운 질문을 받았을 때', es: 112}];
const Slim: React.FC<{size: number; color?: string; sh?: string; children: React.ReactNode}> = ({size, color = INK, sh, children}) =>
  <div style={{display: 'flex', justifyContent: 'center', whiteSpace: 'pre', fontFamily: PRE, fontWeight: 700, fontSize: size, lineHeight: 1.1, letterSpacing: '-.03em', color, textShadow: sh, transform: 'scaleX(.7)'}}>{children}</div>;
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

// `head` = y of the top of his hair; the cut-out is 930 wide and the hair starts 258 px down
const Sticker: React.FC<{head: number}> = ({head}) => <>
  <div style={{position: 'absolute', left: 75, width: 930, top: head + 110, height: Math.min(1856, head + 1000) - head - 110, borderRadius: 52, background: C.panel}} />
  <div style={{position: 'absolute', left: 75, width: 930, top: head - 24, height: Math.min(1856, head + 1000) - head + 24, borderRadius: '0 0 52px 52px', overflow: 'hidden'}}>
    <OffthreadVideo src={staticFile('tr/mark.webm')} transparent muted style={{position: 'absolute', left: 0, top: 24 - 258, width: 930, height: 1654}} /></div></>;
// "애매하다~" drawn by hand, same wobbly round strokes as "아쉽다~"
const AE: string[] = ['M150 22 C142 70 158 120 148 204', 'M152 116 C168 110 182 116 200 110', 'M204 6 C194 62 212 122 202 170 C198 198 202 220 206 238'];
const WORD: [number, string][] = [
  [0, 'M66 62 C28 60 8 96 12 132 C18 172 50 190 80 176 C112 160 118 114 102 86 C92 68 80 62 66 62'], ...AE.map((d): [number, string] => [0, d]),
  [262, 'M20 66 C14 104 26 140 18 178 C50 184 84 174 112 180 C120 142 106 106 114 70 C82 62 50 74 20 66'], ...AE.map((d): [number, string] => [262, d]),
  [526, 'M54 22 C70 28 88 24 106 26'], [526, 'M12 66 C52 56 102 70 148 58'], [526, 'M82 98 C46 96 26 124 30 152 C36 188 70 202 100 188 C130 172 136 136 118 114 C108 102 96 98 82 98'],
  [526, 'M190 8 C180 62 202 118 190 168 C186 196 192 218 196 236'], [526, 'M196 112 C214 104 228 112 246 104'],
  [800, 'M134 46 C100 38 62 52 26 44 C14 86 32 128 18 172 C58 184 104 162 146 172'], [800, 'M190 8 C180 62 202 118 190 168 C186 196 192 218 196 236'], [800, 'M196 112 C214 104 228 112 246 104'],
  [1076, 'M4 138 C22 88 62 92 84 122 C106 152 146 156 166 102']];
const Title: React.FC = () => <div style={{position: 'absolute', left: 0, right: 0, top: 0, textAlign: 'center', color: CREAM, fontFamily: PRE, whiteSpace: 'pre'}}>
  <div style={{position: 'absolute', left: 0, right: 0, top: 246, fontWeight: 700, fontSize: 46, lineHeight: '52px'}}>Bear &amp; Joy</div>
  <svg viewBox="-16 -16 1276 280" width={890} style={{position: 'absolute', left: 95, top: 346}} fill="none" stroke={CREAM} strokeWidth={29} strokeLinecap="round" strokeLinejoin="round">
    {WORD.map(([x, d], k) => <path key={k} d={d} transform={`translate(${x} 0)`} />)}</svg>
  <div style={{position: 'absolute', left: 0, right: 0, top: 572, fontWeight: 600, fontSize: 96, lineHeight: '110px', letterSpacing: '-.055em'}}>영어로 뭐라고 말할까?</div>
  <div style={{position: 'absolute', left: 0, right: 0, top: 704, display: 'flex', justifyContent: 'center'}}>
    <div style={{fontWeight: 600, fontSize: 52, lineHeight: '72px', letterSpacing: '-.04em', padding: '0 22px', background: SKY, color: OX}}>필수 문장 3개</div></div>
</div>;
export const Tricky: React.FC<{cover?: boolean}> = ({cover}) => {
  useFonts();
  const f = useCurrentFrame(), t = f / 30, S = plan.sec;
  const sp = (s: number, d = 14, st = 220) => t < s ? 0 : spring({frame: Math.round((t - s) * 30), fps: 30, config: {damping: d, stiffness: st, mass: .6}});
  const up = (s: number): React.CSSProperties => ({opacity: Math.min(1, sp(s) * 1.6), transform: `translateY(${(1 - sp(s)) * 14}px)`});
  const i = cover ? -1 : S.filter((s) => t >= s).length - 1, it = i >= 1 && i <= 3 ? ITEMS[i - 1] : null;   // -1 title, 0 intro, 1-3 phrases, 4 recap
  const slide = (s: number) => interpolate(t, [s - .12, s + .28], [0, 1], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp', easing: (x) => x * x * (3 - 2 * x)});
  const head = cover ? 884 : 884 - 96 * slide(S[0]) + 142 * slide(S[4]);
  const n = plan.caps.findIndex((x) => t >= x.s && t < x.e), c = plan.caps[n], ko = c && c.ko !== '-' ? c.ko : '';
  const s0 = ko && n > 0 && plan.caps[n - 1].ko === ko ? plan.caps[n - 1].s : c ? c.s : 0;
  return <AbsoluteFill style={{background: C.page, overflow: 'hidden', wordBreak: 'keep-all'}}>
    {i === -1 && <Title />}
    <Sticker head={head} />
    {i === 0 && <Box top={338} h={264} tabW={wide('애매하다', 52) + 70} tab={<Slim size={52} color={C.tabInk}>애매하다</Slim>}>
      <div style={{position: 'absolute', left: 0, right: 0, top: 46, ...up(S[0])}}><Slim size={124} color={OX}>상황마다 달라요</Slim></div>
      <div style={{position: 'absolute', left: 0, right: 0, top: 174, ...up(S[0] + .25)}}><Read size={66}>세 가지 상황으로 나눠 봐요</Read></div></Box>}
    {it && <Box top={338} h={264} tabW={wide(it.tag, 52) + 116} tab={<><Badge n={i} d={50} bg={C.tabInk} color={C.tab} /><div style={{width: wide(it.tag, 52) + 10}}><Slim size={52} color={C.tabInk}>{it.tag}</Slim></div></>}>
      {t < plan.word[i - 1] && <div style={{position: 'absolute', left: 0, right: 0, top: 78, ...up(S[i])}}><Slim size={116} color="#A9BBD0">애매하다 = ?</Slim></div>}
      <div style={{position: 'absolute', left: -200, right: -200, top: 30, height: 128, display: 'flex', alignItems: 'center', justifyContent: 'center', ...up(plan.word[i - 1])}}><Slim size={it.es} color={OX}>{it.en}</Slim></div>
      <div style={{position: 'absolute', left: 0, right: 0, top: 168, height: 86, display: 'flex', alignItems: 'center', justifyContent: 'center', ...up(plan.word[i - 1] + .15)}}><Read size={80}>({it.rd})</Read></div></Box>}
    {i === 4 && <Box top={338} h={424} tabW={400} tab={<Slim size={54} color={C.tabInk}>오늘 기억할 3문장</Slim>}>
      {ITEMS.map((x, k) => <div key={k} style={{position: 'absolute', left: 30, top: 42 + k * 125, width: 890, height: 123, display: 'flex', alignItems: 'center', gap: 22, borderTop: k ? '2px solid rgba(0,33,71,.12)' : undefined}}>
        <Badge n={k + 1} d={60} />
        <div style={{position: 'relative', flex: 1, height: 123, ...up(S[4] + .15 + k * .35)}}>
          <div style={{position: 'absolute', left: 0, top: 4, transformOrigin: '0 50%', transform: 'scaleX(.72)', fontFamily: PRE, fontWeight: 700, fontSize: 70, lineHeight: 1, letterSpacing: '-.03em', color: OX, whiteSpace: 'pre'}}>{x.en}</div>
          <div style={{position: 'absolute', left: 0, top: 80}}><Read size={42}>({x.rd})</Read></div>
          <div style={{position: 'absolute', right: 0, top: 78, transformOrigin: '100% 50%', transform: 'scaleX(.75)', fontFamily: PRE, fontWeight: 700, fontSize: 38, lineHeight: 1, color: '#6B798A', whiteSpace: 'pre'}}>{x.tag}</div>
        </div></div>)}</Box>}
    {c && !cover && <div style={{position: 'absolute', left: 0, right: 0, top: i === -1 ? 800 : i === 4 ? 780 : 620, display: 'flex', flexDirection: 'column', alignItems: 'center', gap: 10}}>
      {ko && <div style={{fontFamily: HAND, fontWeight: 700, letterSpacing: '-.06em', whiteSpace: 'pre', fontSize: 74, lineHeight: '78px', padding: '0 16px', background: '#fff', color: OX, opacity: Math.min(1, sp(s0, 18, 300) * 1.8)}}>{ko}</div>}
      <div style={{fontFamily: PRE, fontWeight: 600, fontSize: 40, lineHeight: '50px', letterSpacing: '-.02em', whiteSpace: 'pre', color: CREAM, marginTop: i === 0 ? 50 : 0}}>{c.en}</div></div>}
  </AbsoluteFill>;
};
