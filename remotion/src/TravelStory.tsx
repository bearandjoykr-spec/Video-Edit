// 여행 영어 게임 · 입국심사 보너스 질문 — Instagram story slides for people who only watch stories (Joy, 22 Dec 2026).
// Same look as the EP1 reel (TravelGame.tsx): Galmuri pixel headings, Pretendard text, Gowun Dodum pronunciation in blue, minimi avatars.
// 1080×1920, all text inside y 300–1450 and 90 px from the sides. Render one still per slide: --props='{"slide":N}' (0–5).
import React, {useEffect, useState} from 'react';
import {AbsoluteFill, Img, continueRender, delayRender, staticFile} from 'remotion';

const BUTTER = '#F6F0BA', SKY = '#AECCE6', NAVY = '#22304a', CREAM = '#fbf8ee', PROC = '#2c6aa6';
const G = "'Galmuri11', 'Pretendard', 'Apple Color Emoji', sans-serif";
const P = "'Pretendard', 'Apple Color Emoji', sans-serif";
const PRO = "'Gowun Dodum', 'Pretendard', sans-serif";
const PIX = `8px 8px 0 ${NAVY}`;

const useFonts = () => {
  const [h] = useState(() => delayRender('fonts'));
  useEffect(() => {
    const list: [string, string, string][] = [['Galmuri11', 'Galmuri11-Bold.woff2', '700'], ['Pretendard', 'Pretendard-Bold.woff2', '700'],
      ['Pretendard', 'Pretendard-ExtraBold.woff2', '800'], ['Pretendard', 'Pretendard-Black.woff2', '900'], ['Gowun Dodum', 'GowunDodum-Regular.ttf', '400']];
    Promise.all(list.map(([n, f, w]) => new FontFace(n, `url(${staticFile('fonts/' + f)})`, {weight: w}).load()))
      .then((fs) => { fs.forEach((x) => document.fonts.add(x)); continueRender(h); }).catch(() => continueRender(h));
  }, [h]);
};

// [question, question pronunciation, meaning, answer, answer pronunciation, answer meaning, tip]
export const QS: string[][] = [
  ['Can I see your passport, please?', '캔 아이 씨 유어 파-스포트, 플리즈?', '여권 좀 볼 수 있을까요?', 'Here you go.', '히어 유 고우', '여기 있어요.', '여권 건네면서 이 한마디면 끝!'],
  ['Where are you travelling from?', '웨어 아 유 트래블링 프롬?', '어디에서 오셨어요?', 'From Seoul.', '프롬 서울', '서울에서요.', '도시 이름만 말해도 OK'],
  ['Is this your first time in the UK?', '이즈 디스 유어 퍼-스트 타임 인 더 유케이?', '영국은 처음이에요?', "Yes, it's my first time.", '예스, 잇츠 마이 퍼-스트 타임', '네, 처음이에요.', '두 번째라면: my second time(세컨드)'],
  ['What do you do?', '왓 두 유 두?', '무슨 일 하세요?', "I'm an office worker.", '아임 언 오피스 워-커', '회사원이에요.', '주부라면: I’m a stay-at-home mum.'],
  ['Are you travelling alone?', '아 유 트래블링 얼로운?', '혼자 여행하세요?', 'No, with my family.', '노우, 위드 마이 패밀리', '아니요, 가족이랑요.', '친구랑이면: with a friend(프렌드)'],
  ['When are you flying home?', '웬 아 유 플라잉 홈?', '언제 돌아가세요?', 'Next Sunday.', '넥스트 썬데이', '다음 주 일요일이요.', '항공권 화면을 보여줘도 돼요'],
  ['Do you have a return ticket?', '두 유 해브 어 리턴 티켓?', '돌아가는 항공권 있어요?', 'Yes, here it is.', '예스, 히어 잇 이즈', '네, 여기 있어요.', 'return ticket = 왕복·귀국 항공권'],
  ['Do you have anything to declare?', '두 유 해브 애니띵 투 디클레어?', '신고할 물건 있어요?', 'No, nothing.', '노우, 너띵', '아니요, 없어요.', '세관 앞에서 자주 듣는 질문이에요'],
];

const Head: React.FC<{n: number}> = ({n}) =>
  <div style={{position: 'absolute', left: 90, right: 90, top: 310, display: 'flex', justifyContent: 'space-between', alignItems: 'center'}}>
    <span style={{fontFamily: G, fontSize: 40, color: NAVY, background: BUTTER, padding: '10px 22px', borderRadius: 18}}>🛂 입국심사 BONUS</span>
    <span style={{fontFamily: G, fontSize: 40, color: NAVY}}>{n} / 4</span>
  </div>;

const QCard: React.FC<{q: string[]; i: number}> = ({q, i}) => {
  const [qe, qp, qk, ae, ap, ak, tip] = q;
  return <div>
    {/* officer's question */}
    <div style={{display: 'flex', alignItems: 'flex-start', gap: 22}}>
      <Img src={staticFile('travel/mark-minimi.svg')} style={{width: 96, imageRendering: 'pixelated', flexShrink: 0}} />
      <div style={{flex: 1, background: '#fff', borderRadius: 30, padding: '14px 26px', boxShadow: '0 10px 26px rgba(0,0,0,.18)'}}>
        <div style={{fontFamily: G, fontSize: 24, color: '#8a6d00'}}>Q{i + 1} · 심사관</div>
        <div style={{fontFamily: P, fontWeight: 900, fontSize: 38, color: NAVY, lineHeight: 1.15, marginTop: 2, wordBreak: 'keep-all'}}>{qe}</div>
        <div style={{fontFamily: PRO, fontSize: 32, color: PROC, marginTop: 4, wordBreak: 'keep-all'}}>{qp}</div>
        <div style={{fontFamily: P, fontWeight: 700, fontSize: 28, color: NAVY}}>{qk}</div>
      </div>
    </div>
    {/* my answer */}
    <div style={{display: 'flex', alignItems: 'flex-start', gap: 22, marginTop: 14, flexDirection: 'row-reverse'}}>
      <Img src={staticFile('travel/joy-minimi.svg')} style={{width: 96, imageRendering: 'pixelated', flexShrink: 0}} />
      <div style={{flex: 1, background: SKY, borderRadius: 30, padding: '14px 26px', textAlign: 'right'}}>
        <div style={{fontFamily: G, fontSize: 24, color: NAVY}}>나 · 이렇게 대답!</div>
        <div style={{fontFamily: P, fontWeight: 900, fontSize: 44, color: NAVY, lineHeight: 1.15, marginTop: 2}}>{ae}</div>
        <div style={{fontFamily: PRO, fontSize: 32, color: PROC, marginTop: 2}}>{ap}</div>
        <div style={{fontFamily: P, fontWeight: 700, fontSize: 28, color: NAVY}}>{ak}</div>
      </div>
    </div>
    <div style={{marginTop: 12, textAlign: 'center', fontFamily: P, fontWeight: 800, fontSize: 28, color: NAVY, background: BUTTER, borderRadius: 18, padding: '8px 18px', wordBreak: 'keep-all'}}>💡 {tip}</div>
  </div>;
};

const Bg: React.FC<{c?: string}> = ({c}) => <AbsoluteFill style={{background: c ?? `linear-gradient(170deg, ${CREAM} 0%, #e9eef6 100%)`}}>
  <div style={{position: 'absolute', inset: 0, backgroundImage: 'radial-gradient(rgba(34,48,74,.08) 3px, transparent 3px)', backgroundSize: '44px 44px'}} />
</AbsoluteFill>;

export const TravelStory: React.FC<{slide: number}> = ({slide}) => {
  useFonts();
  if (slide === 0) return <AbsoluteFill><Bg c={`linear-gradient(170deg, #5b6f93 0%, #3e4d69 100%)`} />
    <div style={{position: 'absolute', left: 90, right: 90, top: 330, textAlign: 'center'}}>
      <span style={{fontFamily: G, fontSize: 40, color: NAVY, background: BUTTER, padding: '10px 24px', borderRadius: 18}}>여행 영어 게임 · STAGE 1</span>
      <div style={{fontFamily: G, fontSize: 96, color: BUTTER, lineHeight: 1.15, marginTop: 60, textShadow: PIX}}>입국심사<br />보너스 질문</div>
      <div style={{fontFamily: G, fontSize: 150, color: '#fff', textShadow: PIX, marginTop: 10}}>8</div>
      <div style={{fontFamily: P, fontWeight: 800, fontSize: 44, color: '#fff', marginTop: 10, wordBreak: 'keep-all'}}>릴스에 못 넣은 질문까지 다 모았어요</div>
    </div>
    <div style={{position: 'absolute', left: 0, right: 0, top: 1150, display: 'flex', justifyContent: 'center', gap: 80, alignItems: 'flex-end'}}>
      <Img src={staticFile('travel/joy-minimi.svg')} style={{width: 190, imageRendering: 'pixelated'}} />
      <span style={{fontFamily: G, fontSize: 54, color: '#fff', marginBottom: 60}}>VS</span>
      <Img src={staticFile('travel/mark-minimi.svg')} style={{width: 190, imageRendering: 'pixelated'}} />
    </div>
    <div style={{position: 'absolute', left: 0, right: 0, top: 1390, textAlign: 'center', fontFamily: G, fontSize: 36, color: BUTTER}}>탭해서 넘겨 보세요 ▶</div>
  </AbsoluteFill>;
  if (slide >= 1 && slide <= 4) { const a = (slide - 1) * 2;
    return <AbsoluteFill><Bg /><Head n={slide} />
      <div style={{position: 'absolute', left: 90, right: 90, top: 400, display: 'flex', flexDirection: 'column', gap: 40}}><QCard q={QS[a]} i={a} /><QCard q={QS[a + 1]} i={a + 1} /></div></AbsoluteFill>; }
  return <AbsoluteFill><Bg c={`linear-gradient(160deg, ${SKY}, #8fb3d6)`} />
    <div style={{position: 'absolute', left: 90, right: 90, top: 320, textAlign: 'center'}}>
      <div style={{fontFamily: G, fontSize: 46, color: NAVY}}>🏆 오늘의 치트키</div>
      <div style={{background: '#fff', borderRadius: 36, padding: '22px 34px', marginTop: 26, textAlign: 'left'}}>
        {QS.map((q, i) => <div key={i} style={{borderTop: i ? '2px dashed #e3e0d2' : 'none', padding: '7px 0'}}>
          <div style={{fontFamily: P, fontWeight: 900, fontSize: 36, color: NAVY}}>{q[3]}</div>
          <div style={{fontFamily: P, fontWeight: 700, fontSize: 26, color: NAVY}}>{q[5]} · <span style={{fontFamily: PRO, fontWeight: 400, fontSize: 30, color: PROC}}>{q[4]}</span></div>
        </div>)}
      </div>
      <div style={{fontFamily: G, fontSize: 36, color: NAVY, marginTop: 22, lineHeight: 1.45}}>📸 캡처해 두세요<br /><span style={{background: BUTTER, padding: '0 14px', borderRadius: 12}}>여행 가는 친구한테</span> 공유 ✈️</div>
    </div>
  </AbsoluteFill>;
};
