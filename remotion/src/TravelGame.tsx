// 여행 영어 게임 EP1 · STAGE 1 입국심사 (Joy, 21 Dec 2026). Storyboard: projects/2026-12-travel-game/storyboard.html
// Drawn on a 270×480 stage and scaled ×4 to 1080×1920. SFX cues live in projects/2026-12-travel-game/sfx.py (same frame numbers).
import React, {useEffect, useState} from 'react';
import {AbsoluteFill, Freeze, Img, Sequence, continueRender, delayRender, interpolate, spring, staticFile, useCurrentFrame} from 'remotion';
import holdsJson from './travel_holds.json';

const SRC_FRAMES = 1230;
const HOLDS = holdsJson.holds as [number, number][];
export const TG_FRAMES = SRC_FRAMES + HOLDS.reduce((a, h) => a + h[1], 0);
const BUTTER = '#F6F0BA', SKY = '#AECCE6', NAVY = '#22304a', CREAM = '#fbf8ee';
const G = "'Galmuri11', 'Pretendard', sans-serif";
const P = "'Pretendard', sans-serif";
const SH = '0 3px 10px rgba(0,0,0,.5)';
const PIX = `2px 2px 0 ${NAVY}, 0 4px 10px rgba(0,0,0,.35)`;

const useFonts = () => {
  const [h] = useState(() => delayRender('fonts'));
  useEffect(() => {
    const list: [string, string, string][] = [
      ['Galmuri11', 'Galmuri11-Bold.woff2', '700'], ['Pretendard', 'Pretendard-Bold.woff2', '700'],
      ['Pretendard', 'Pretendard-ExtraBold.woff2', '800'], ['Pretendard', 'Pretendard-Black.woff2', '900']];
    Promise.all(list.map(([n, f, w]) => new FontFace(n, `url(${staticFile('fonts/' + f)})`, {weight: w}).load()))
      .then((fs) => { fs.forEach((x) => document.fonts.add(x)); continueRender(h); }).catch(() => continueRender(h));
  }, [h]);
};

const sp = (f: number, at: number, stiff = 200, damp = 11) => (f < at ? 0 : spring({frame: f - at, fps: 30, config: {damping: damp, stiffness: stiff}}));

const Pop: React.FC<{at: number; style?: React.CSSProperties; from?: number; children: React.ReactNode}> = ({at, style, from = 0.2, children}) => {
  const f = useCurrentFrame();
  if (f < at) return null;
  const s = sp(f, at);
  return <div style={{position: 'absolute', textAlign: 'center', zIndex: 6, ...style, transform: `${style?.transform ?? ''} scale(${from + (1 - from) * s})`, opacity: Math.min(1, (f - at) / 3)}}>{children}</div>;
};
const Drop: React.FC<{at: number; style?: React.CSSProperties; children: React.ReactNode}> = ({at, style, children}) => {
  const f = useCurrentFrame();
  if (f < at) return null;
  const y = interpolate(sp(f, at, 160, 12), [0, 1], [-260, 0]);
  return <div style={{position: 'absolute', zIndex: 6, ...style, transform: `translateY(${y}px)`}}>{children}</div>;
};

const Joy: React.FC<{x: number; y: number; s?: number; walkIn?: [number, number, number]; hop?: number; bob?: boolean; shake?: boolean}> = ({x, y, s = 1, walkIn, hop, bob, shake}) => {
  const f = useCurrentFrame();
  let cx = x, dy = 0;
  if (walkIn) { const [a, b, fromX] = walkIn; cx = interpolate(f, [a, b], [fromX, x], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'}); if (f >= a && f < b) dy = Math.floor(f / 4) % 2 ? -3 : 0; }
  if (bob) dy += Math.floor(f / 8) % 2 ? -2 : 0;
  if (hop !== undefined && f >= hop) dy -= Math.max(0, Math.sin(((f - hop) / 14) * Math.PI)) * 30 * (f - hop < 28 ? 1 : 0);
  const sx = shake ? Math.sin(f * 2.3) * 2 : 0;
  return (
    <div style={{position: 'absolute', left: cx + sx, top: y + dy, width: 100, height: 150, transform: `scale(${s})`, transformOrigin: 'bottom center', zIndex: 3}}>
      <Img src={staticFile('travel/joy-minimi.svg')} style={{position: 'absolute', left: 2, top: 24, width: 96, height: 126, imageRendering: 'pixelated', filter: 'drop-shadow(0 3px 0 rgba(0,0,0,.25))'}} />
    </div>
  );
};
const Officer: React.FC<{enter: number}> = ({enter}) => {
  const f = useCurrentFrame();
  const x = interpolate(sp(f, enter, 140, 14), [0, 1], [160, 0]);
  return (
    <div style={{position: 'absolute', left: 0, top: 0, width: 270, height: 480, transform: `translateX(${x}px)`}}>
      <div style={{position: 'absolute', right: 23, top: 160, width: 120, height: 130, zIndex: 2}}>
        <Img src={staticFile('travel/mark-minimi.svg')} style={{position: 'absolute', left: 12, top: 2, width: 96, height: 126, imageRendering: 'pixelated'}} />
      </div>
      <div style={{position: 'absolute', left: 128, right: 0, top: 250, height: 34, background: '#d9c9a3', borderTop: '6px solid #bfa97c', borderRadius: '4px 4px 0 0', zIndex: 4}}>
        <div style={{position: 'absolute', left: 0, right: 0, top: 6, textAlign: 'center', fontFamily: G, fontSize: 9, color: '#6b5a33', letterSpacing: 1}}>IMMIGRATION 🛂</div>
      </div>
    </div>
  );
};
const Bubble: React.FC<{at: number; who: string; en: string; ko: string; pr?: string; fast?: boolean; until?: number; top?: number}> = ({at, who, en, ko, pr, fast, until, top = 104}) => (useCurrentFrame() >= (until ?? 1e9) ? null :
  <Pop at={at} from={0.6} style={{left: 23, right: 23, top, textAlign: 'left', background: 'rgba(255,255,255,.96)', borderRadius: 14, padding: '8px 11px', color: NAVY, boxShadow: '0 3px 10px rgba(0,0,0,.2)', transformOrigin: '80% 100%'}}>
    <div style={{fontFamily: P, fontWeight: 700, fontSize: 10, color: '#7a8394'}}>Mark T 🇬🇧 · 심사관{fast ? ' (아주 빠르게)' : ''}</div>
    <div style={{fontFamily: "'Playfair Display', Georgia, serif", fontStyle: 'italic', fontWeight: 700, fontSize: 15, marginTop: 1}}>{en}</div>
    {pr && <div style={{fontFamily: P, fontWeight: 800, fontSize: 11.5, color: '#5d7fa3', marginTop: 1}}>{pr}</div>}
    <div style={{fontFamily: P, fontWeight: 700, fontSize: 12}}>{ko}</div>
    <div style={{position: 'absolute', right: 58, bottom: -9, borderLeft: '9px solid transparent', borderRight: '9px solid transparent', borderTop: '9px solid rgba(255,255,255,.96)'}} />
  </Pop>
);
const Answer: React.FC<{at: number; en: string; ko: string; pr: string; top?: number}> = ({at, en, ko, pr, top = 290}) => (
  <Pop at={at} style={{left: 23, right: 23, top}}>
    <div style={{fontFamily: P, fontWeight: 900, fontSize: 22, lineHeight: 1.15, color: SKY, textShadow: SH}}>{en}</div>
    <div style={{fontFamily: P, fontWeight: 800, fontSize: 14, color: '#fff', marginTop: 2, textShadow: SH}}>{ko}</div>
    <div style={{display: 'inline-block', marginTop: 3, background: 'rgba(246,240,186,.96)', color: NAVY, fontFamily: P, fontWeight: 800, fontSize: 12, padding: '3px 9px', borderRadius: 999}}>{pr}</div>
  </Pop>
);
const Tip: React.FC<{at: number; children: React.ReactNode}> = ({at, children}) => (
  <Pop at={at} from={0.7} style={{left: 23, right: 23, top: 110, background: 'rgba(174,204,230,.96)', color: NAVY, fontFamily: P, fontWeight: 800, fontSize: 11.5, padding: '7px 8px', borderRadius: 10}}>{children}</Pop>
);
const Cap: React.FC<{at: number; bottom?: number; children: React.ReactNode}> = ({at, bottom = 120, children}) => (
  <Pop at={at} from={0.9} style={{left: 23, right: 23, bottom, color: '#fff', fontFamily: P, fontWeight: 800, fontSize: 15, lineHeight: 1.35, textShadow: SH}}>{children}</Pop>
);
const Fx: React.FC<{at: number; x: number; y: number; size?: number; children: React.ReactNode; until?: number; style?: React.CSSProperties}> = ({at, x, y, size = 22, children, until, style}) => {
  const f = useCurrentFrame();
  if (until !== undefined && f >= until) return null;
  return <Pop at={at} style={{left: x, top: y, fontSize: size, zIndex: 7, ...style}}>{children}</Pop>;
};
const Item: React.FC<{at: number; top: number; tag: string; en: string; ko: string; pr: string}> = ({at, top, tag, en, ko, pr}) => (
  <Drop at={at} style={{left: 23, right: 23, top, background: '#fff', borderRadius: 14, padding: '8px 11px', color: NAVY, boxShadow: '0 4px 12px rgba(0,0,0,.25)'}}>
    <span style={{fontFamily: G, fontSize: 10, color: '#8a6d00', background: BUTTER, padding: '2px 7px', borderRadius: 6}}>{tag}</span>
    <div style={{fontFamily: P, fontWeight: 900, fontSize: 13, marginTop: 4, whiteSpace: 'nowrap'}}>{en}</div>
    <div style={{fontFamily: P, fontWeight: 700, fontSize: 11, marginTop: 2}}>{ko}</div>
    <div style={{fontFamily: P, fontWeight: 800, fontSize: 11, color: '#5d7fa3'}}>{pr}</div>
  </Drop>
);
const LvUp: React.FC<{at: number; x: number; y: number; children: React.ReactNode}> = ({at, x, y, children}) => (
  <Pop at={at} style={{left: x, top: y, fontFamily: G, color: NAVY, background: BUTTER, padding: '4px 9px', borderRadius: 8, fontSize: 12, boxShadow: '0 3px 8px rgba(0,0,0,.25)', transform: 'rotate(-6deg)', zIndex: 9}}>{children}</Pop>
);

const Home: React.FC = () => (
  <AbsoluteFill style={{background: 'linear-gradient(#7f7290 0 66%,#5f546e 66%)'}}>
    <div style={{position: 'absolute', left: 24, top: 120, width: 70, height: 90, borderRadius: 8, background: 'rgba(255,255,255,.12)'}} />
    <div style={{position: 'absolute', left: 134, top: 120, width: 70, height: 90, borderRadius: 8, background: 'rgba(255,255,255,.08)'}} />
  </AbsoluteFill>
);
const Airport: React.FC = () => (
  <AbsoluteFill style={{background: 'linear-gradient(#5b6f93 0 64%,#3e4d69 64%)'}}>
    <div style={{position: 'absolute', left: 0, right: 0, top: 60, height: 120, background: 'repeating-linear-gradient(90deg,rgba(255,255,255,.07) 0 58px,transparent 58px 66px)'}} />
  </AbsoluteFill>
);

// ---------- scenes (local frames) ----------
const S1: React.FC = () => (
  <AbsoluteFill><Home />
    <Pop at={2} from={0.5} style={{left: 0, right: 0, top: 76}}><span style={{fontFamily: G, fontSize: 11, color: NAVY, background: BUTTER, padding: '4px 8px', borderRadius: 7}}>PLAYER 1 READY ▶</span></Pop>
    <JoyPop at={6} />
    <Fx at={14} x={186} y={206} size={40}>🧳</Fx>
    <Fx at={18} x={52} y={110} size={18}>✨</Fx>
    <Pop at={20} style={{left: 0, right: 0, top: 266, fontFamily: G, lineHeight: 1.12, textShadow: PIX}}>
      <div style={{color: '#fff', fontSize: 16}}>영어 못해도</div>
      <div style={{color: BUTTER, fontSize: 29}}>클리어하는</div>
      <div style={{color: SKY, fontSize: 27}}>여행 치트키 🎮</div>
    </Pop>
  </AbsoluteFill>
);
const JoyPop: React.FC<{at: number}> = ({at}) => {
  const f = useCurrentFrame();
  if (f < at) return null;
  const s = sp(f, at, 220, 9);
  return <div style={{position: 'absolute', left: 0, top: 0, width: 270, height: 480, transform: `scale(${0.3 + 0.7 * s})`, transformOrigin: '135px 268px'}}><Joy x={85} y={118} s={1.2} bob /></div>;
};
const S2: React.FC = () => (
  <AbsoluteFill><Home />
    <Pop at={4} style={{left: 0, right: 0, top: 108, fontFamily: G, lineHeight: 1.12, textShadow: PIX}}>
      <div style={{color: '#fff', fontSize: 13, marginBottom: 4}}>NEW MISSION ✈️</div>
      <div style={{color: BUTTER, fontSize: 28}}>영어로 여행</div>
      <div style={{color: SKY, fontSize: 28}}>살아남기</div>
    </Pop>
    <Joy x={100} y={180} s={1.0} walkIn={[0, 24, -60]} />
    <Fx at={0} x={40} y={262} size={44}>🧳</Fx>
    <Fx at={40} x={86} y={254} size={16} style={{fontFamily: G, color: '#fff', textShadow: PIX}}>탁!</Fx>
    <Cap at={46}>이번 여행, 영어로 <span style={{color: BUTTER}}>내가</span> 다 한다!</Cap>
  </AbsoluteFill>
);
const S3: React.FC = () => (
  <AbsoluteFill><Home />
    <Pop at={4} style={{left: 0, right: 0, top: 106, fontFamily: G, fontSize: 21, color: BUTTER, textShadow: PIX}}>치트키 2개 획득!</Pop>
    <Item at={14} top={138} tag="🔁 다시 듣기" en="Sorry, could you say that again?" ko="다시 한 번 말해 주실래요?" pr="쏘리, 쿠쥬 세이 댓 어겐?" />
    <Item at={44} top={226} tag="⏸ 시간 멈춤" en="Just a moment, please." ko="잠시만요." pr="저스트 어 모먼트, 플리즈." />
    <Cap at={80}>못 알아들어도 괜찮아요. <span style={{color: BUTTER}}>이 두 개</span>면 돼요</Cap>
  </AbsoluteFill>
);
const S4: React.FC = () => {
  const f = useCurrentFrame();
  const nodes = [['🛂', 'STAGE 1 입국심사', '질문 3개 · 보스 1'], ['☕', 'STAGE 2 카페', ''], ['🍝', 'STAGE 3 식당', ''], ['🏆', '최종 스테이지', '']];
  const cur = f < 20 ? 3 : f < 30 ? 2 : f < 40 ? 1 : 0; // cursor moves up to stage 1
  const picked = f >= 52;
  return (
    <AbsoluteFill style={{background: '#1d222b'}}>
      <Pop at={2} style={{left: 0, right: 0, top: 80, fontFamily: G, fontSize: 21, color: BUTTER}}>STAGE SELECT</Pop>
      {nodes.map(([ic, t, sub], i) => {
        const on = i === 0 && (picked ? Math.floor(f / 3) % 2 === 0 || f > 64 : cur === 0);
        return (
          <Pop key={i} at={4 + i * 3} from={0.6} style={{left: 34, right: 30, top: 112 + i * 56, textAlign: 'left'}}>
            <div style={{display: 'flex', alignItems: 'center', gap: 10, height: 46, background: on ? BUTTER : 'rgba(255,255,255,.08)', border: `2px solid ${on ? '#fff' : 'rgba(255,255,255,.18)'}`, borderRadius: 14, padding: '0 12px', color: on ? NAVY : '#c9d2de', fontFamily: G, fontSize: 12, whiteSpace: 'nowrap'}}>
              <span style={{fontSize: 22}}>{ic}</span>
              <div>{t}{sub ? <div style={{fontSize: 10, opacity: 0.8}}>{sub}</div> : null}</div>
              <span style={{marginLeft: 'auto'}}>{i === 0 ? '▶' : '🔒'}</span>
            </div>
          </Pop>
        );
      })}
      <Img src={staticFile('travel/joy-minimi.svg')} style={{position: 'absolute', left: 4, top: 112 + cur * 56 - 2, height: 48, imageRendering: 'pixelated', zIndex: 8}} />
      <Pop at={20} style={{left: 0, right: 0, top: 336, fontFamily: G, fontSize: 12, color: '#c9d2de'}}>
        <Img src={staticFile('travel/joy-minimi.svg')} style={{height: 26, verticalAlign: 'middle', imageRendering: 'pixelated'}} /> VS <Img src={staticFile('travel/mark-minimi.svg')} style={{height: 26, verticalAlign: 'middle', imageRendering: 'pixelated'}} /> Mark T 🇬🇧
      </Pop>
    </AbsoluteFill>
  );
};
const S5: React.FC = () => (
  <AbsoluteFill><Airport />
    <Officer enter={0} />
    <Joy x={23} y={146} s={0.8} walkIn={[0, 30, -110]} />
    <Bubble at={34} who="" en="What's the purpose of your visit?" pr="왓츠 더 퍼-퍼스 오브 유어 비짓?" ko="방문 목적이 뭐예요?" until={112} />
    <Fx at={52} x={92} y={206} until={94}>⏳</Fx>
    <Answer at={95} en="I'm here on holiday." ko="휴가 왔어요." pr="아임 히어 온 홀리데이" />
    <Tip at={112}>💡 “Holiday.”(홀리데이) 한 단어도 통과!</Tip>
  </AbsoluteFill>
);
const S6: React.FC = () => (
  <AbsoluteFill><Airport />
    <Officer enter={-30} />
    <Joy x={23} y={146} s={0.8} bob />
    <Bubble at={4} who="" en="How long are you staying?" pr="하우 롱 아 유 스테잉?" ko="얼마나 머물러요?" until={68} />
    <Fx at={34} x={94} y={210}>☝️</Fx>
    <Answer at={38} en="For one week." ko="일주일이요." pr="포 원 위크" />
    <LvUp at={52} x={26} y={232}>LV UP! 자신감 +1</LvUp>
    <Tip at={68}>💡 숫자만 바꾸면 끝!<br />five days(파이브 데이즈)<br />two weeks(투 윅스)</Tip>
  </AbsoluteFill>
);
const S7: React.FC = () => {
  const f = useCurrentFrame();
  const shaking = f >= 18 && f < 48;
  const sx = shaking ? Math.sin(f * 3.1) * 4 : 0, sy = shaking ? Math.cos(f * 2.7) * 3 : 0;
  const bossHp = interpolate(f, [130, 155], [100, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  const slow = f >= 100;
  return (
    <AbsoluteFill style={{transform: `translate(${sx}px,${sy}px)`}}><Airport />
      <Officer enter={-30} />
      <Joy x={23} y={146} s={0.8} shake={f >= 30 && f < 70} />
      <Pop at={4} from={0.6} style={{left: 23, right: 23, top: 106, display: 'flex', alignItems: 'center', gap: 6, zIndex: 7}}>
        <span style={{fontFamily: G, fontSize: 9, color: '#fff', background: '#e07070', padding: '2px 6px', borderRadius: 5}}>⚠️ BOSS</span>
        <div style={{flex: 1, height: 10, borderRadius: 5, background: 'rgba(255,255,255,.25)', border: '1.5px solid #fff', overflow: 'hidden'}}><div style={{height: '100%', width: `${bossHp}%`, background: '#e07070'}} /></div>
      </Pop>
      {slow
        ? <Bubble at={100} who="" en="Where are you staying?" pr="웨어 아 유 스테잉?" ko="어디서 묵어요? (천천히)" until={160} top={124} />
        : <Bubble at={14} who="" en="Whereareyoustaying?!" pr="웨어라유스테잉?!" ko="어디서 묵어요?" fast top={124} />}
      <Fx at={34} x={88} y={228} size={15} until={100} style={{fontFamily: G, color: SKY, textShadow: PIX}}>💦 …네??</Fx>
      {f < 130 && <Drop at={72} style={{left: 30, right: 30, top: 300, background: '#fff', borderRadius: 14, padding: '6px 8px', color: NAVY, textAlign: 'center', boxShadow: '0 4px 12px rgba(0,0,0,.25)'}}>
        <span style={{fontFamily: G, fontSize: 10, color: '#8a6d00', background: BUTTER, padding: '2px 7px', borderRadius: 6}}>🔁 치트키 사용!</span>
        <div style={{fontFamily: P, fontWeight: 900, fontSize: 12.5, marginTop: 3}}>Sorry, could you say that again?</div>
        <div style={{fontFamily: P, fontWeight: 800, fontSize: 10.5, color: '#5d7fa3'}}>쏘리, 쿠쥬 세이 댓 어겐?</div>
      </Drop>}
      <Answer at={130} en="At a hotel." ko="호텔이요." pr="앳 어 호텔" />
      <Tip at={160}>💡 호텔 이름이 어려우면 예약 화면을 보여줘도 OK</Tip>
    </AbsoluteFill>
  );
};
const S8: React.FC = () => (
  <AbsoluteFill><Airport />
    <Joy x={85} y={60} s={0.95} hop={14} />
    <Fx at={4} x={186} y={110} size={30} style={{transform: 'rotate(-12deg)'}}>🛂</Fx>
    <Fx at={6} x={180} y={150} size={14} style={{fontFamily: G, color: BUTTER, textShadow: PIX}}>쾅!</Fx>
    <Fx at={16} x={40} y={100} size={26}>🙌</Fx>
    <Pop at={20} style={{left: 0, right: 0, top: 216, fontFamily: G, lineHeight: 1.12, textShadow: PIX}}>
      <div style={{color: '#fff', fontSize: 13, marginBottom: 4}}>STAGE 1</div>
      <div style={{color: BUTTER, fontSize: 33}}>미션 클리어!</div>
      <div style={{fontSize: 24}}>⭐⭐⭐</div>
      <div style={{color: '#fff', fontSize: 12, marginTop: 4}}>자신감 게이지 MAX!</div>
    </Pop>
    <LvUp at={34} x={156} y={196}>EXP +100</LvUp>
    <Cap at={52}>틀려도 <span style={{color: BUTTER}}>게임 오버</span> 없어요<div style={{fontSize: 13, fontWeight: 700}}>다시 물어보면 돼요</div></Cap>
  </AbsoluteFill>
);
const S9: React.FC = () => {
  const rows = [["I'm here on holiday.", '휴가 왔어요', '아임 히어 온 홀리데이'], ['For one week.', '일주일이요', '포 원 위크'], ['At a hotel.', '호텔이요', '앳 어 호텔'],
    ['Sorry, could you say that again?', '다시 말해 주실래요?', '쏘리, 쿠쥬 세이 댓 어겐?'], ['Just a moment, please.', '잠시만요', '저스트 어 모먼트, 플리즈']];
  return (
    <AbsoluteFill style={{background: `linear-gradient(160deg,${SKY},#8fb3d6)`}}>
      <Pop at={2} style={{left: 0, right: 0, top: 78, fontFamily: G, fontSize: 11, color: NAVY}}>STAGE 1 RESULT · ⭐⭐⭐</Pop>
      <Pop at={4} style={{left: 0, right: 0, top: 94, fontFamily: G, fontSize: 19, color: NAVY}}>🏆 획득한 문장 5개</Pop>
      <Pop at={8} from={0.8} style={{left: 23, right: 23, top: 122, background: '#fff', borderRadius: 16, padding: '6px 12px 2px', textAlign: 'left', color: NAVY}}>
        {rows.map(([e, k, p], i) => <Row key={i} at={12 + i * 6} first={i === 0} e={e} k={k} p={p} />)}
      </Pop>
      <Pop at={50} style={{left: 0, right: 0, top: 324, fontFamily: G, fontSize: 12, color: NAVY, lineHeight: 1.5}}>
        📸 캡처해 두세요<br />✈️ <span style={{background: BUTTER, padding: '0 5px', borderRadius: 5}}>여행 가는 친구한테</span> 보내주세요 👆
      </Pop>
    </AbsoluteFill>
  );
};
const Row: React.FC<{at: number; first: boolean; e: string; k: string; p: string}> = ({at, first, e, k, p}) => {
  const f = useCurrentFrame();
  return (
    <div style={{borderTop: first ? 'none' : '1px dashed #e3e0d2', padding: '4px 0', opacity: f < at ? 0 : Math.min(1, (f - at) / 4), transform: `translateX(${f < at ? 20 : interpolate(f - at, [0, 6], [20, 0], {extrapolateRight: 'clamp'})}px)`}}>
      <div style={{fontFamily: P, fontWeight: 900, fontSize: 12, whiteSpace: 'nowrap'}}>{e}</div>
      <div style={{fontFamily: P, fontWeight: 700, fontSize: 10, whiteSpace: 'nowrap'}}>{k} · <span style={{color: '#5d7fa3', fontWeight: 800}}>{p}</span></div>
    </div>
  );
};
const S10: React.FC = () => {
  const f = useCurrentFrame();
  const tapped = f >= 70;
  const hand = interpolate(f, [50, 68], [60, 0], {extrapolateLeft: 'clamp', extrapolateRight: 'clamp'});
  return (
    <AbsoluteFill style={{background: CREAM}}>
      <Pop at={2} style={{left: 0, right: 0, top: 78}}><Img src={staticFile('travel/bearjoy-pixel-mark.svg')} style={{width: 66, imageRendering: 'pixelated'}} /><div style={{fontFamily: G, fontSize: 14, color: NAVY, marginTop: 4, textShadow: `1.5px 1.5px 0 ${BUTTER}`}}>The Bear &amp; Joy Co.</div></Pop>
      <Pop at={8} style={{left: 0, right: 0, top: 172, fontFamily: G, fontSize: 13, color: NAVY}}>STAGE 1 CLEAR ✅</Pop>
      <Pop at={14} style={{left: 0, right: 0, top: 198, fontFamily: G, fontSize: 19, color: NAVY, lineHeight: 1.25}}>
        팔로우하고<br /><span style={{background: BUTTER, padding: '0 6px', borderRadius: 8}}>STAGE 2</span> 같이 봐요!
      </Pop>
      <Pop at={22} style={{left: 0, right: 0, top: 256, fontFamily: G, fontSize: 14, color: '#5d7fa3'}}>NEXT STAGE ▶ ☕ 카페</Pop>
      <Pop at={30} style={{left: 0, right: 0, top: 276}}>
        <span style={{display: 'inline-block', background: tapped ? NAVY : '#fff', color: tapped ? '#fff' : NAVY, fontFamily: G, borderRadius: 999, padding: '8px 24px', fontSize: 15, boxShadow: '0 4px 12px rgba(0,0,0,.25)', transform: `scale(${f >= 68 && f < 74 ? 0.92 : 1})`}}>{tapped ? '팔로잉 ✓' : '＋ 팔로우'}</span>
      </Pop>
      {f >= 50 && f < 90 ? <div style={{position: 'absolute', left: 160 + hand, top: 296 + hand, fontSize: 26, zIndex: 9}}>👆</div> : null}
      <Pop at={36} style={{left: 0, right: 0, top: 320}}>
        <span style={{display: 'inline-block', background: '#FEE500', color: '#3c1e1e', fontFamily: P, fontWeight: 800, borderRadius: 10, padding: '7px 16px', fontSize: 12}}>💬 카카오톡 채널에서 자료 받기</span>
      </Pop>
    </AbsoluteFill>
  );
};

// ---------- timeline (global frames) ----------
export const SCENES: [number, number, React.FC][] = [
  [0, 75, S1], [75, 180, S2], [180, 300, S3], [300, 375, S4], [375, 525, S5],
  [525, 645, S6], [645, 840, S7], [840, 960, S8], [960, 1095, S9], [1095, 1230, S10]];
const HP: [number, number][] = [[0, 30], [180, 40], [470, 40], [480, 55], [565, 55], [575, 75], [680, 75], [686, 35], [775, 35], [795, 60], [860, 60], [880, 100]];

const Hud: React.FC = () => {
  const f = useCurrentFrame();
  if (f < 75 || (f >= 300 && f < 375) || f >= 960) return null;
  const hp = interpolate(f, HP.map((x) => x[0]), HP.map((x) => x[1]), {extrapolateRight: 'clamp'});
  const low = f >= 686 && f < 775;
  const slot = (i: number) => {
    const has = f >= (i === 0 ? 239 : 269);
    const used = i === 0 && f >= 735;
    const glow = (has && f < (i === 0 ? 255 : 285)) || (i === 0 && f >= 715 && f < 735);
    return <span key={i} style={{width: 24, height: 24, borderRadius: 6, border: '2px solid #fff', background: 'rgba(20,28,44,.45)', display: 'flex', alignItems: 'center', justifyContent: 'center', fontSize: 12, opacity: used ? 0.35 : 1, boxShadow: glow ? `0 0 0 3px ${BUTTER}` : 'none'}}>{has ? (i === 0 ? '🔁' : '⏸') : ''}</span>;
  };
  return (
    <div style={{position: 'absolute', top: 78, left: 23, right: 23, display: 'flex', justifyContent: 'space-between', alignItems: 'center', zIndex: 20}}>
      <div style={{display: 'flex', alignItems: 'center', gap: 5, background: 'rgba(20,28,44,.55)', padding: '4px 7px', borderRadius: 8}}>
        <span style={{fontFamily: G, fontSize: 8.5, color: '#fff'}}>❤️ 자신감</span>
        <div style={{width: 74, height: 9, borderRadius: 5, background: 'rgba(255,255,255,.25)', overflow: 'hidden', border: '1.5px solid #fff'}}>
          <div style={{height: '100%', width: `${hp}%`, background: low ? '#ffb3b3' : `linear-gradient(90deg,${SKY},${BUTTER})`}} />
        </div>
      </div>
      <div style={{display: 'flex', gap: 4}}>{[0, 1].map(slot)}</div>
    </div>
  );
};
const Progress: React.FC = () => {
  const f = useCurrentFrame();
  if (f >= 1095) return null;
  const p = (f / 1095) * 100;
  return (<>
    <div style={{position: 'absolute', top: 66, left: 23, right: 23, height: 4, borderRadius: 2, background: 'rgba(255,255,255,.25)', zIndex: 21}}><div style={{height: '100%', width: `${p}%`, background: BUTTER}} /></div>
    <div style={{position: 'absolute', top: 56, left: `calc(23px + ${p * 2.24}px - 8px)`, fontSize: 11, zIndex: 21, transform: `translateY(${Math.floor(f / 6) % 2 ? -1 : 0}px)`}}>🐻</div>
  </>);
};

const Game: React.FC = () => {
  useFonts();
  return (
    <AbsoluteFill style={{background: '#000'}}>
      <div style={{position: 'absolute', left: 0, top: 0, width: 270, height: 480, transform: 'scale(4)', transformOrigin: '0 0', overflow: 'hidden'}}>
        {SCENES.map(([a, b, C], i) => <Sequence key={i} from={a} durationInFrames={b - a} layout="none"><AbsoluteFill><C /></AbsoluteFill></Sequence>)}
        <Hud />
        <Progress />
      </div>
    </AbsoluteFill>
  );
};

// Holds (Joy, 22 Dec: 'too fast to read'): play the game, hold still on chosen frames, play on. Output frame -> source frame.
export const TravelGame: React.FC = () => {
  const parts: React.ReactNode[] = []; let out = 0, src = 0;
  [...HOLDS, [SRC_FRAMES, 0] as [number, number]].forEach(([at, len], i) => {
    if (at > src) { parts.push(<Sequence key={'p' + i} from={out} durationInFrames={at - src} layout="none"><Sequence from={-src} layout="none"><Game /></Sequence></Sequence>); out += at - src; src = at; }
    if (len > 0) { parts.push(<Sequence key={'h' + i} from={out} durationInFrames={len} layout="none"><Freeze frame={at}><Game /></Freeze></Sequence>); out += len; }
  });
  return <AbsoluteFill style={{background: '#000'}}>{parts}</AbsoluteFill>;
};
