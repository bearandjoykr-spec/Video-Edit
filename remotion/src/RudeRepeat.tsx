// Rude English — 따라 말하기 Part 1 (phrases 1-5) and Part 2 (6-10). Joy, 19 Dec: let viewers repeat after Mark.
// Per phrase: rude line on the board -> Mark says the polite line -> "한 번 더" replay with Korean pronunciation -> next.
// Timelines: rude_rep.json / rude_rep2.json (projects/2026-12-rude-phrases/build_rep.py).
// Same chalkboard look as Rude.tsx. Text in y 300–1450, x 90–990.
import React from 'react';
import {AbsoluteFill, Audio, OffthreadVideo, Sequence, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
import REP1 from './rude_rep.json';
import REP2 from './rude_rep2.json';
import REP3 from './rude_rep3.json';
import {Board, CAP, CHALK, En, GAEGU, INK, LILAC, MINT, PAT, PH, PINK, RED, SIT, SKY, YEL, chalk, clamp, fit, useFonts} from './Rude';

export const RR_FRAMES = Math.round(REP1.end * 30), RR2_FRAMES = Math.round(REP2.end * 30), RR3_FRAMES = Math.round(REP3.end * 30);   // part 3 = all ten
type It = {kind: string; start: number; dur: number; k?: number; clip?: number[]};
// Korean pronunciation (British, Mark's delivery)
export const PRON = ['쿠다이 해버 커피, 플리즈?', '쿠쥬 세이 댓 어겐, 플리즈?', '익스큐즈 미, 쿠다이 겟 파-스트?', '쿠쥬 파-스 댓 투 미, 플리즈?', '아이 씨 잇 어 리틀 디퍼런틀리',
  '아이 캔 씨 유어 업셋. 우쥬 라익 투 톡?', '아임 어프레이드 아이 칸트 헬프 위드 댓', '위 니드 투 리브 순. 쿠쥬 겟 레디, 플리즈?', '아이더 이즈 파인 위드 미', '잇츠 낫 리얼리 마이 띵'];
// Part 2 hook: three of its blunt lines stamped on the board (Mark never says these, so no photo yet)
const HOOK2: [number, string, string][] = [[1.1, 'Calm down.', '진정해.'], [1.85, 'Hurry up.', '빨리 해.'], [2.6, "I don't care.", '상관없어.']]   // after the cover;

export const RudeRepeat: React.FC<{part?: number}> = ({part = 1}) => {
  useFonts();
  const IT = (part === 3 ? REP3 : part === 2 ? REP2 : REP1).items as It[]; const base = part === 2 ? 5 : 0; const N = part === 3 ? 10 : 5;
  const frame = useCurrentFrame(); const {fps} = useVideoConfig(); const t = frame / fps;
  const sp = (s: number, d = 12, st = 200) => spring({frame: Math.round((t - s) * fps), fps, config: {damping: d, stiffness: st, mass: .6}});
  const cur = IT.find((x) => t >= x.start && t < x.start + x.dur) ?? IT[IT.length - 1];
  const k = cur.k ?? -1; const phase = cur.kind;
  const ph = k >= 0 ? PH[k] : null;
  const first = (kind: string) => IT.find((x) => x.k === k && x.kind === kind)!;
  // Joy: no ping-pong idle clip (his face went back and forth). The title card has no photo; on each rude line the photo plays the real
  // second just before his polite line (muted), so it runs straight into him speaking.
  const tit = IT.find((x) => x.kind === 'title')!;
  const photo = part === 2 ? interpolate(t, [tit.start + tit.dur - .25, tit.start + tit.dur], [0, 1], clamp)
    : interpolate(t, [tit.start, tit.start + .25, tit.start + tit.dur - .25, tit.start + tit.dur], [1, 0, 0, 1], clamp);
  const fin = IT.find((x) => x.kind === 'end')!; const photoF = photo * interpolate(t, [fin.start, fin.start + .3], [1, 0], clamp);
  const lead = IT.filter((x) => x.kind === 'rude').map((x) => ({...x, clip: [IT.find((y) => y.k === x.k && y.kind === 'say')!.clip![0] - x.dur]}));

  return (
    <AbsoluteFill style={{overflow: 'hidden', background: '#2E4A3C'}}>
      <Board t={t} />
      {/* Mark's clips (video muted; clean voice from voice_clean.wav, same timeline) */}
      {IT.filter((x) => x.clip).map((x, i) => <Sequence key={i} from={Math.round(x.start * fps)} durationInFrames={Math.round(x.dur * fps)}>
        <Audio src={staticFile('rude/voice_clean.wav')} startFrom={Math.round(x.clip![0] * fps)} />
      </Sequence>)}
      <div style={{position: 'absolute', left: 215, width: 650, top: 1010, height: 720, opacity: photoF, transform: `rotate(-1.2deg) translateY(${Math.sin(t * 2.2) * 3 + (1 - photoF) * 60}px)`,
        borderRadius: 30, border: `10px solid ${phase === 'turn' ? YEL : '#FFFDF6'}`, boxShadow: '0 22px 44px rgba(0,0,0,.5)', overflow: 'hidden', background: '#e9dcc4'}}>
        {IT.filter((x) => x.clip).map((x, i) => <Sequence key={i} from={Math.round(x.start * fps)} durationInFrames={Math.round(x.dur * fps)}>
          <OffthreadVideo src={staticFile('rude/main.mp4')} muted startFrom={Math.round(x.clip![0] * fps)} style={{width: '100%', height: '100%', objectFit: 'cover', objectPosition: '50% 48%',
            transform: x.kind === 'again' ? 'scale(1.08)' : 'none', transformOrigin: '50% 45%'}} /></Sequence>)}
        {lead.map((x, i) => <Sequence key={'l' + i} from={Math.round(x.start * fps)} durationInFrames={Math.round(x.dur * fps)}>
          <OffthreadVideo src={staticFile('rude/main.mp4')} muted startFrom={Math.round(x.clip[0] * fps)} style={{width: '100%', height: '100%', objectFit: 'cover', objectPosition: '50% 48%'}} /></Sequence>)}
        {phase === 'again' && <div style={{position: 'absolute', left: 20, top: 20, fontFamily: CAP, fontSize: 40, color: INK, background: SKY, padding: '2px 16px', borderRadius: 8}}>👂 한 번 더</div>}
              </div>
      {[[195, 990, -28], [785, 985, 24]].map(([x, y, r], i) => <div key={i} style={{position: 'absolute', left: x, top: y, opacity: photoF, width: 120, height: 44, background: i ? 'rgba(255,201,228,.85)' : 'rgba(255,227,138,.85)',
        transform: `rotate(${r}deg)`, boxShadow: '0 3px 6px rgba(0,0,0,.2)'}} />)}

      {/* hook: the three blunt lines Mark says, one at a time */}
      {phase === 'hook' && !(part === 2 && t < 1.1) && (() => { const H: [number, string, string][] = part === 2 ? HOOK2 : [[0, 'I want coffee.', '커피 원해.'], [1.88, 'What?', '뭐?'], [2.62, 'Give me that.', '그거 줘.']];
        const i = t >= H[2][0] ? 2 : t >= H[1][0] ? 1 : 0; const [a, en, ko] = H[i]; const kk = sp(a, 9, 320);
        return <div style={{position: 'absolute', left: 90, right: 90, top: part === 2 ? 600 : 380, textAlign: 'center'}}>
          <div style={{fontFamily: CAP, fontSize: 44, color: INK, background: PINK, display: 'inline-block', padding: '2px 18px', borderRadius: 8}}>😬 이렇게 말하면 무례해요</div>
          <div key={i} style={{transform: `scale(${1.5 - .5 * kk}) rotate(${[-3, 2, -2][i]}deg)`, opacity: Math.min(1, kk * 2), marginTop: 26}}>
            <div style={{fontFamily: PAT, fontSize: en.length > 8 ? 150 : 190, color: CHALK, textShadow: chalk, lineHeight: .95}}>"{en}"</div>
            <div style={{fontFamily: GAEGU, fontWeight: 700, fontSize: 70, color: PINK, textShadow: chalk, marginTop: 6}}>{ko}</div></div></div>; })()}
      {/* cover over the first second */}
      {t < 1.1 && <div style={{position: 'absolute', left: 90, right: 90, top: 330, textAlign: 'center', background: '#2E4A3C', paddingBottom: 30, opacity: interpolate(t, [.9, 1.1], [1, 0], clamp)}}>
        <span style={{display: 'inline-block', fontFamily: CAP, fontSize: 52, color: INK, background: LILAC, padding: '2px 22px', borderRadius: 8}}>🇬🇧 공손한 영어{part === 3 ? ' 10문장' : ` · Part ${part}`}</span>
        <div style={{fontFamily: PAT, fontSize: 150, lineHeight: 1, color: YEL, textShadow: chalk, marginTop: 14}}>Rude English</div>
        <div style={{fontFamily: GAEGU, fontWeight: 700, fontSize: 92, lineHeight: 1.05, color: CHALK, textShadow: chalk}}>따라 말해 보세요 🎤</div>
        <div style={{fontFamily: CAP, fontSize: 52, color: INK, background: YEL, display: 'inline-block', padding: '2px 20px', borderRadius: 8, marginTop: 16}}>{part === 3 ? '공손한 표현 10가지 ✨' : `공손한 표현 ${base + 1}~${base + 5} ✨`}</div></div>}
      {/* title: how it works */}
      {phase === 'title' && (() => { const kk = sp(cur.start, 12, 220);
        return <div style={{position: 'absolute', left: 90, right: 90, top: 640, textAlign: 'center', transform: `scale(${.8 + .2 * kk})`, opacity: Math.min(1, kk * 2)}}>
          <div style={{fontFamily: GAEGU, fontWeight: 700, fontSize: fit('이렇게 말하지 말고', 124), color: CHALK, textShadow: chalk, whiteSpace: 'nowrap'}}>이렇게 말하지 말고</div>
          <div style={{fontFamily: GAEGU, fontWeight: 700, fontSize: fit('따라 말해 보세요 🎤', 124), color: YEL, textShadow: chalk, whiteSpace: 'nowrap'}}>따라 말해 보세요 🎤</div>
          <div style={{fontFamily: CAP, fontSize: 54, color: INK, background: MINT, display: 'inline-block', padding: '6px 24px', borderRadius: 12, marginTop: 30}}>두 번 듣고 👂👂 따라 말해 보세요 🎤</div></div>; })()}

      {/* progress for the five */}
      {k >= 0 && <div style={{position: 'absolute', left: N === 10 ? 150 : 230, right: N === 10 ? 150 : 230, top: 310, display: 'flex', gap: N === 10 ? 10 : 14}}>{Array.from({length: N}, (_, i) => i).map((i) =>
        <div key={i} style={{flex: 1, height: 12, borderRadius: 6, background: i < k - base ? MINT : i === k - base ? YEL : 'rgba(244,241,232,.22)'}} />)}</div>}

      {/* the phrase board */}
      {ph && (() => { const [rude, rko, pol, pko] = ph; const r0 = first('rude').start, s0 = first('say').start, a0 = first('again').start;
        const end = a0 + first('again').dur; const kr = sp(r0, 11, 260); const strike = interpolate(t, [s0 - .1, s0 + .2], [0, 1], clamp); const kp = sp(s0, 13, 220);
        const out = interpolate(t, [end - .15, end], [1, 0], clamp); const turn = false; const kt = 0;
        const sayDur = first('say').dur;
        return <div key={k} style={{position: 'absolute', left: 90, right: 90, top: 352, textAlign: 'center', opacity: out}}>
          <div style={{display: 'flex', justifyContent: 'center'}}>
            <span style={{fontFamily: CAP, fontSize: 44, color: INK, background: YEL, padding: '2px 16px', borderRadius: 8, transform: `scale(${kr})`}}>{k + 1}. {SIT[k]}</span></div>
          {/* rude line: big first, then small and crossed out */}
          <div style={{position: 'relative', display: 'inline-block', marginTop: 18, clipPath: `inset(-30% ${100 - 100 * interpolate(t, [r0, r0 + .4], [0, 1], clamp)}% -30% -5%)`,
            transform: `scale(${1 - .35 * strike})`, transformOrigin: '50% 0%', opacity: 1 - .5 * strike, height: 200 - 90 * strike}}>
            <div style={{fontFamily: PAT, fontSize: rude.length > 16 ? 88 : 124, lineHeight: 1, color: CHALK, textShadow: chalk, whiteSpace: 'nowrap'}}>"{rude}"</div>
            <div style={{fontFamily: GAEGU, fontWeight: 700, fontSize: fit('❌ ' + rko, 62), whiteSpace: 'nowrap', color: PINK, textShadow: chalk}}>❌ {rko}</div>
            <svg style={{position: 'absolute', left: -20, top: 0, width: 'calc(100% + 40px)', height: '60%', overflow: 'visible'}} viewBox="0 0 100 20" preserveAspectRatio="none">
              <path d="M2 14 Q 30 8, 50 11 T 98 6" stroke={RED} strokeWidth="2.6" fill="none" strokeLinecap="round" pathLength={1} strokeDasharray="1" strokeDashoffset={1 - strike} /></svg>
          </div>
          {/* polite line: lights up as he says it, again on the replay; stays for your turn */}
          {t >= s0 && <div style={{opacity: Math.min(1, kp * 1.6), transform: `translateY(${(1 - kp) * 20}px) scale(${turn ? 1 + .06 * kt : 1})`}}>
            <span style={{fontFamily: CAP, fontSize: 42, color: INK, background: phase === 'again' ? YEL : MINT, padding: '2px 16px', borderRadius: 8}}>{phase === 'again' ? '🎤 같이 따라 말해 보세요' : '⭕ 이렇게 말해요'}</span>
            <div style={{marginTop: 10}}><En s={phase === 'say' ? s0 : a0} e={(phase === 'say' ? s0 : a0) + sayDur - .4} text={pol} t={turn ? 999 : t} size={pol.length > 40 ? 66 : pol.length > 22 ? 74 : 90} base={CHALK} on={YEL} /></div>
            <div style={{fontFamily: GAEGU, fontWeight: 700, fontSize: fit(pko, 62), whiteSpace: 'nowrap', color: SKY, textShadow: chalk, marginTop: 2}}>{pko}</div>
            {t >= a0 && <div style={{display: 'inline-block', marginTop: 14, fontFamily: GAEGU, fontWeight: 700, fontSize: fit('🗣 ' + PRON[k], 58, 840), whiteSpace: 'nowrap', color: INK,
              background: 'rgba(255,253,246,.94)', padding: '4px 22px', borderRadius: 14, transform: `scale(${sp(a0, 11, 240)})`}}>🗣 {PRON[k]}</div>}
                      </div>}
        </div>; })()}

      {/* outro: Mark's real "Comment below", then Part 2 tease */}
      {(phase === 'outro' || phase === 'end') && (() => { const o = IT.find((x) => x.kind === 'outro')!; const kk = sp(o.start, 12, 220);
        return <div style={{position: 'absolute', left: 90, right: 90, top: 400, textAlign: 'center', opacity: Math.min(1, kk * 2)}}>
          <div style={{fontFamily: GAEGU, fontWeight: 700, fontSize: fit('따라 해 봤다면 댓글에 🎤', 88), color: CHALK, textShadow: chalk, whiteSpace: 'nowrap'}}>따라 해 봤다면 댓글에 🎤</div>
          <div style={{fontFamily: GAEGU, fontWeight: 700, fontSize: fit('궁금한 영어 표현도 남겨 주세요', 70), color: SKY, textShadow: chalk, whiteSpace: 'nowrap', marginTop: 6}}>궁금한 영어 표현도 남겨 주세요</div>
          {t >= o.start + 2.2 && <div style={{display: 'inline-block', marginTop: 30, fontFamily: CAP, fontSize: 56, color: INK, background: YEL, padding: '6px 26px', borderRadius: 14,
            whiteSpace: 'nowrap', transform: `rotate(-2deg) scale(${sp(o.start + 2.2, 9, 260)})`, boxShadow: '0 10px 24px rgba(0,0,0,.35)'}}>{part === 3 ? '📌 저장하고 매일 따라 해요! 팔로우 ✨' : part === 2 ? '📌 Part 1도 저장해 두세요! 팔로우 ✨' : '👉 Part 2: 나머지 5문장! 팔로우 ✨'}</div>}
        </div>; })()}
    </AbsoluteFill>
  );
};
