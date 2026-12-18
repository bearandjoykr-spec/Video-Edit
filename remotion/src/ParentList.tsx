// 집에서 바로 쓰는 부모 버전 영어 표현 (Joy, 18 Dec 2026): the one image sent to commenters, same look as the 귀찮아 list (BotheredList).
// Three parts follow her three points: let them speak (praise), phrases to copy every day, saying it back the right way (recasts). 1080×1350.
import React, {useEffect, useState} from 'react';
import {AbsoluteFill, Img, continueRender, delayRender, staticFile} from 'remotion';

const CAP = "'Do Hyeon', 'Noto Color Emoji', sans-serif";
const PAT = "'Patrick Hand', 'Noto Color Emoji', sans-serif";
const GAEGU = "'Gaegu', 'Noto Color Emoji', sans-serif";
const INK = '#232036', KEY = '#FFE38A', PINK = '#FFC9E4', LILAC = '#DCCBFF', MINT = '#C8F5C4', SKY = '#CFE3F5';
export const useListFonts = () => {
  const [h] = useState(() => delayRender('fonts'));
  useEffect(() => {
    const f = (n: string, file: string, d?: FontFaceDescriptors) => new FontFace(n, `url(${staticFile('fonts/' + file)})`, d).load();
    Promise.all([f('Do Hyeon', 'DoHyeon-Regular.ttf'), f('Patrick Hand', 'PatrickHand.ttf'), f('Gaegu', 'Gaegu-Bold.ttf', {weight: '700'}),
      f('Noto Color Emoji', 'Yq6P-KqIXTD0t4D9z1ESnKM3-HpFab4.ttf')])
      .then((fs) => { fs.forEach((x) => document.fonts.add(x)); continueRender(h); }).catch(() => continueRender(h));
  }, [h]);
};
// [section title, colour, rows: [English, pronunciation, Korean, child's line (for recasts)?]]
const PARTS: [string, string, [string, string, string, string?][]][] = [
  ['① 틀려도 말하게: 칭찬부터', MINT, [
    ['Good try!', '굿 트라이!', '잘했어, 좋은 시도야!'],
    ['Tell me more!', '텔 미 모어!', '더 말해 줄래?'],
  ]],
  ['② 매일 따라 하는 생활 표현', SKY, [
    ['Time to wake up!', '타임 투 웨이크 업!', '일어날 시간이야!'],
    ['Wash your hands, please.', '워시 유어 핸즈, 플리즈', '손 씻자'],
    ['Time to tidy up!', '타임 투 타이디 업!', '정리할 시간이야!'],
  ]],
  ['③ 틀린 말은 바른 문장으로 다시', PINK, [
    ['Oh, you need the bathroom? Off you go!', '오, 유 니드 더 바쓰룸? 오프 유 고!', '아, 화장실 가고 싶구나? 다녀와!', 'I go bathroom.'],
    ["Oh, you're hungry? Let's have a snack.", '오, 유어 헝그리? 렛츠 해브 어 스낵', '배고프구나? 간식 먹자', 'Me hungry!'],
  ]],
];
export const ParentList: React.FC = () => {
  useListFonts();
  const pr = (s: string) => <span style={{fontFamily: GAEGU, fontWeight: 700, fontSize: 29, letterSpacing: -3, color: '#4a7bb5', background: 'rgba(255,227,138,.75)', padding: '0 8px', borderRadius: 6}}>[{s}]</span>;
  return <AbsoluteFill style={{background: '#F3EBDD', padding: 40, boxSizing: 'border-box', fontFamily: CAP, color: INK}}>
    <div style={{background: '#FFFDF6', borderRadius: 36, height: '100%', padding: '34px 50px', boxSizing: 'border-box', boxShadow: '0 16px 40px rgba(60,40,20,.15)', position: 'relative'}}>
      <span style={{fontSize: 30, background: LILAC, padding: '2px 16px', borderRadius: 8}}>🇬🇧 영국 원어민 Mark T × 전 영유 선생님 Joy</span>
      <div style={{fontSize: 70, lineHeight: 1.1, marginTop: 14, letterSpacing: -2}}>집에서 바로 쓰는 <span style={{background: 'linear-gradient(transparent 55%, #FFE38A 55%)'}}>부모 영어</span> 🏠</div>
      <div style={{fontSize: 31, color: '#5a5470', marginTop: 6}}>아이에게 매일 들려주세요 · 한글 발음 포함</div>
      {PARTS.map(([title, col, rows]) => <div key={title} style={{marginTop: 12}}>
        <div style={{fontSize: 36, marginBottom: 2}}><span style={{background: col, padding: '0 12px', borderRadius: 8}}>{title}</span></div>
        {rows.map(([en, p, ko, kid]) => <div key={en} style={{borderTop: '2px dashed #d8d2c4', padding: '4px 0 3px'}}>
          {kid && <div style={{fontSize: 26, color: '#8a8298'}}>👧 아이: <span style={{fontFamily: PAT, fontSize: 32, textDecoration: 'line-through', textDecorationColor: '#FF5A5F'}}>{kid}</span> → 👩 부모:</div>}
          <div style={{fontFamily: PAT, fontSize: kid ? 39 : 42, lineHeight: 1.08}}>{en}</div>
          <div style={{display: 'flex', gap: 12, alignItems: 'center', flexWrap: 'wrap'}}>{pr(p)}<span style={{fontSize: 29}}>{ko}</span></div></div>)}
      </div>)}
      <div style={{position: 'absolute', left: 50, right: 50, bottom: 26, display: 'flex', alignItems: 'center', justifyContent: 'space-between', borderTop: '2px solid #ece4d4', paddingTop: 14}}>
        <div style={{fontSize: 29, color: '#5a5470'}}>틀려도 괜찮아요, 매일 말하는 게 먼저 💬 &nbsp;@thebearandjoy</div>
        <Img src={staticFile('bothered/logo-full.png')} style={{height: 66}} /></div>
    </div>
  </AbsoluteFill>;
};
