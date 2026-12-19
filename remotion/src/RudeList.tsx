// Rude English: the ten phrases on one chalkboard image for commenters (Joy, 20 Dec). 1080×1350, same look as the reel (Rude.tsx).
import React from 'react';
import {AbsoluteFill, Img, staticFile} from 'remotion';
import {Board, CAP, CHALK, GAEGU, INK, LILAC, MINT, PAT, PH, PINK, RED, SIT, SKY, YEL, chalk, fit, useFonts} from './Rude';

export const RudeList: React.FC = () => {
  useFonts();
  return (
    <AbsoluteFill style={{overflow: 'hidden', background: '#2E4A3C'}}>
      <Board t={0} />
      <div style={{position: 'absolute', left: 70, right: 70, top: 46, textAlign: 'center'}}>
        <span style={{fontFamily: CAP, fontSize: 34, color: INK, background: LILAC, padding: '2px 18px', borderRadius: 8}}>🇬🇧 영국 원어민 마크가 알려주는</span>
        <div style={{fontFamily: PAT, fontSize: 74, lineHeight: 1, color: YEL, textShadow: chalk, marginTop: 6}}>Rude → Polite English</div>
        <div style={{fontFamily: GAEGU, fontWeight: 700, fontSize: 40, color: CHALK, textShadow: chalk}}>무례하게 들리는 말 대신 이렇게! 📌 저장해 두세요</div>
      </div>
      <div style={{position: 'absolute', left: 64, right: 64, top: 222, display: 'flex', flexDirection: 'column', gap: 6}}>
        {PH.map(([rude, , pol, pko], i) => (
          <div key={i} style={{display: 'flex', alignItems: 'center', gap: 16, background: 'rgba(255,255,255,.07)', borderRadius: 16, padding: '3px 16px', border: '1.5px solid rgba(244,241,232,.16)'}}>
            <div style={{flex: '0 0 auto', width: 48, height: 48, borderRadius: 24, background: i % 2 ? MINT : YEL, color: INK, fontFamily: CAP, fontSize: 32,
              display: 'flex', alignItems: 'center', justifyContent: 'center'}}>{i + 1}</div>
            <div style={{flex: 1, minWidth: 0}}>
              <div style={{display: 'flex', alignItems: 'baseline', gap: 12, whiteSpace: 'nowrap'}}>
                <span style={{fontFamily: CAP, fontSize: 21, color: INK, background: 'rgba(255,253,246,.9)', padding: '0 8px', borderRadius: 6}}>{SIT[i]}</span>
                <span style={{fontFamily: PAT, fontSize: 25, lineHeight: 1.15, color: PINK, textDecoration: `line-through ${RED} 3px`}}>❌ {rude}</span></div>
              <div style={{fontFamily: PAT, fontSize: fit(pol, 35, 860), color: YEL, textShadow: chalk, whiteSpace: 'nowrap', lineHeight: 1.05}}>⭕ {pol}</div>
              <div style={{fontFamily: GAEGU, fontWeight: 700, fontSize: 24, color: SKY, whiteSpace: 'nowrap', lineHeight: 1.05}}>{pko}</div>
            </div>
          </div>))}
      </div>
      <Img src={staticFile('bothered/logo-full.png')} style={{position: 'absolute', right: 58, top: 50, height: 46, background: 'rgba(255,253,246,.92)', borderRadius: 10, padding: '3px 8px'}} />
    </AbsoluteFill>
  );
};
