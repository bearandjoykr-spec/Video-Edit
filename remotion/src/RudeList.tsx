// Rude English: the ten polite phrases with Korean pronunciation (Joy: no ⭕, no rude lines) on one chalkboard image for commenters (Joy, 20 Dec). 1080×1350, same look as the reel (Rude.tsx).
import React from 'react';
import {AbsoluteFill, Img, staticFile} from 'remotion';
import {Board, CAP, CHALK, GAEGU, INK, LILAC, MINT, PAT, PH, SIT, SKY, YEL, chalk, fit, useFonts} from './Rude';
import {PRON} from './RudeRepeat';

export const RudeList: React.FC = () => {
  useFonts();
  return (
    <AbsoluteFill style={{overflow: 'hidden', background: '#2E4A3C'}}>
      <Board t={0} />
      <div style={{position: 'absolute', left: 70, right: 70, top: 46, textAlign: 'center'}}>
        <span style={{fontFamily: CAP, fontSize: 34, color: INK, background: LILAC, padding: '2px 18px', borderRadius: 8}}>🇬🇧 영국 원어민 마크가 알려주는</span>
        <div style={{fontFamily: PAT, fontSize: 74, lineHeight: 1, color: YEL, textShadow: chalk, marginTop: 6}}>Polite English 10</div>
        <div style={{fontFamily: GAEGU, fontWeight: 700, fontSize: 40, color: CHALK, textShadow: chalk}}>한글 발음까지! 소리 내어 따라 말해요 📌</div>
      </div>
      <div style={{position: 'absolute', left: 64, right: 64, top: 222, display: 'flex', flexDirection: 'column', gap: 6}}>
        {PH.map(([, , pol, pko], i) => (
          <div key={i} style={{display: 'flex', alignItems: 'center', gap: 16, background: 'rgba(255,255,255,.07)', borderRadius: 16, padding: '3px 16px', border: '1.5px solid rgba(244,241,232,.16)'}}>
            <div style={{flex: '0 0 auto', width: 48, height: 48, borderRadius: 24, background: i % 2 ? MINT : YEL, color: INK, fontFamily: CAP, fontSize: 32,
              display: 'flex', alignItems: 'center', justifyContent: 'center'}}>{i + 1}</div>
            <div style={{flex: 1, minWidth: 0}}>
              <div style={{fontFamily: PAT, fontSize: fit(pol, 35, 860), color: YEL, textShadow: chalk, whiteSpace: 'nowrap', lineHeight: 1.04}}>{pol}</div>
              <div style={{fontFamily: GAEGU, fontWeight: 700, fontSize: fit('🗣 ' + PRON[i], 25, 860), color: CHALK, textShadow: chalk, whiteSpace: 'nowrap', lineHeight: 1.05}}>🗣 {PRON[i]}</div>
              <div style={{display: 'flex', alignItems: 'center', gap: 10, whiteSpace: 'nowrap', marginTop: 1}}>
                <span style={{fontFamily: CAP, fontSize: 20, color: INK, background: 'rgba(255,253,246,.9)', padding: '0 8px', borderRadius: 6}}>{SIT[i]}</span>
                <span style={{fontFamily: GAEGU, fontWeight: 700, fontSize: 24, color: SKY, lineHeight: 1.1}}>{pko}</span></div>
            </div>
          </div>))}
      </div>
      <Img src={staticFile('bothered/logo-full.png')} style={{position: 'absolute', right: 58, top: 50, height: 46, background: 'rgba(255,253,246,.92)', borderRadius: 10, padding: '3px 8px'}} />
    </AbsoluteFill>
  );
};
