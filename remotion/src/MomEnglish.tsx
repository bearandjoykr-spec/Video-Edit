// "내 하루 영어" reel (Joy, 15 Dec 2026). Same caption editing as the 2027 성인 영유 1기 reel (AdultYeongyu.tsx: Do Hyeon, white with a
// soft shadow, bigger keywords, small (aside) lines, label boxes, push-ins, one pull-back, a line's second half appears when spoken),
// in new colours: pastel yellow keywords, pastel lilac / pink / mint boxes, pink rounded-gothic asides.
// Inserts: kids' English in handwriting left and right; her "내 하루 영어" screen recording on a phone while she talks about the material;
// Mom's KakaoTalk screenshot small, then yellow and white Kakao bubbles where Mom says English is fun. Text kept in y 300–1450, x 90–990.
import React, {useEffect, useState} from 'react';
import {AbsoluteFill, Easing, Img, OffthreadVideo, Sequence, continueRender, delayRender, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';

export const ME_FRAMES = Math.round(78.6 * 30);
const CAP = "'Do Hyeon', 'Noto Color Emoji', sans-serif";
const PAT = "'Patrick Hand', 'Noto Color Emoji', sans-serif";
const DODUM = "'Gowun Dodum', 'Noto Color Emoji', sans-serif";
const KAKAO = "'Pretendard', 'Apple SD Gothic Neo', 'Noto Color Emoji', sans-serif";
const KEY = '#FFE38A', PINK = '#FFC9E4', LILAC = '#DCCBFF', MINT = '#C8F5C4', WHITE = '#FFFFFF', SKY = '#CFE3F5', INK = '#232036';
const SHADOW = '0 0 3px rgba(0,0,0,.95), 0 2px 6px rgba(0,0,0,.85), 0 4px 16px rgba(0,0,0,.45)';
const clamp = {extrapolateLeft: 'clamp' as const, extrapolateRight: 'clamp' as const};
const useFonts = () => {
  const [h] = useState(() => delayRender('fonts'));
  useEffect(() => {
    const f = (n: string, file: string, d?: FontFaceDescriptors) => new FontFace(n, `url(${staticFile('fonts/' + file)})`, d).load();
    Promise.all([f('Do Hyeon', 'DoHyeon-Regular.ttf'), f('Patrick Hand', 'PatrickHand.ttf'), f('Gowun Dodum', 'GowunDodum-Regular.ttf'),
      f('Pretendard', 'Pretendard-SemiBold.woff2'), f('Noto Color Emoji', 'Yq6P-KqIXTD0t4D9z1ESnKM3-HpFab4.ttf')])
      .then((fs) => { fs.forEach((x) => document.fonts.add(x)); continueRender(h); }).catch(() => continueRender(h));
  }, [h]);
};

// [start, end, text, second-line start?, style]. [..] keyword. chip = label box; aside = small pink line above; cam in/out; big = hook size.
type Sty = {chip?: [string, string]; aside?: string; cam?: 'in' | 'out'; big?: boolean};
const CAPS: [number, number, string, number | null, Sty?][] = [
  [0, 2.5, '', null],   // cover title drawn separately, big (Joy, 15 Dec: readable at a glance from the profile grid)
  [2.8, 5.3, '영어로 말하고 싶다면\n[끝까지] 보세요!', 4.06, {cam: 'in'}],
  [5.8, 8.2, '"영어 공부 어떻게 해요?"\n[정말 정말] 많이 받은 질문이에요', 6.51],
  [8.8, 11.7, '해외여행 가서, 아니면\n우리 아이한테 [영어로] 말해 주고 싶은데', 9.52],
  [11.72, 13.8, '입이 잘 안 떨어져서\n[답답하시죠?]', 12.63, {aside: '(맞아요, 저도 알아요)'}],
  [14.08, 18.2, '제가 영유에서 일할 때 처음 온 아이들은\n대부분 [알파벳]도 잘 몰랐어요', 16.18, {chip: ['영유 강사 시절 👩‍🏫', PINK]}],
  [18.38, 20.4, '그런데 [몇 달] 지나면\n[영어로] 말해요', 19.04, {cam: 'in'}],
  [20.6, 22.9, '매일 같은 상황에서\n[같은 말]을 듣거든요', 21.1],
  [23.12, 25.85, '점심 전에\n["Wash your hands before lunch."]', 23.74, {chip: ['영유 선생님', MINT]}],
  [25.92, 29.0, 'wash, hands를 몰라도\n아이들은 [손 씻으러] 가요', 27.4, {aside: '(🫧 쓱쓱)'}],
  [29.18, 31.3, '상황을 보고\n[스스로 알아내죠]', 29.49],
  [31.5, 33.7, '그런데 우리는 하루 종일\n영어를 [들을 수 없잖아요]', 32.03, {aside: '(출근도 해야 하고…)', cam: 'out'}],
  [33.94, 35.7, '그 대신\n[순서]를 바꾸면 돼요', 34.18],
  [35.94, 37.9, '내가 [매일 하는 말]부터\n영어로!', 36.99],
  [38.04, 40.0, '[내 하루]를\n교재로 만드는 거예요', 38.32, {chip: ['내 하루 = 교재', KEY], cam: 'in'}],
  [40.24, 41.9, '그럼 또 이런 질문을 받아요', null],
  [42.06, 44.3, '"영어로 [말 자체]를\n못하는데요?"', 42.89, {aside: '(현실 고민)'}],
  [44.5, 48.3, '그래서 [영국인 원어민] 선생님과\n함께 이 자료를 만들었어요', 45.76],
  [48.48, 50.75, '[학생] 버전, [부모님] 버전,\n[직장인] 버전', 50.06],
  [50.78, 52.8, '가장 [많이 쓰는 말]만\n모았어요', 51.2],
  [53.02, 56.95, '[한글 발음]도 넣어서\n영어를 못 읽어도 말할 수 있게!', 54.42],
  [57.12, 60.0, '저희 [엄마]도 지금\n이렇게 영어로 말하는 중인데요', 58.02, {chip: ['영어 왕초보 엄마 🔰', PINK]}],
  [60.16, 61.0, '이렇게 말씀하시더라고요', null],
  [65.22, 68.6, '엄마가 [직접 효과]를 보셔서\n여러분께도 공유하는 거예요', 66.8],
  [68.86, 72.4, '댓글에 ["내 하루"] 남겨 주시면\n[버전별로] 보내 드릴게요', 70.78, {chip: ['댓글 이벤트 💬', PINK]}],
  [72.52, 74.6, '대신 [딱 3일]만\n공유합니다', 72.66, {chip: ['⏰ 3일 한정', KEY], cam: 'in'}],
  [75.04, 76.7, '우리 함께 [말해 봐요!]', null],
  [76.82, 77.6, '그럼 내일 봐요', null],
  [77.62, 78.6, '안녕! 👋', null],
];
// the kids' English, handwritten, left and right of her head
const KIDS: [number, string, string][] = [[18.5, "I'm finished!", '#FF9EB5'], [19.15, 'Can I go to\nthe bathroom?', '#9ED7FF'], [19.8, "I don't\nunderstand.", '#FFD36E'],
  [20.45, 'Can you help me,\nplease?', '#B8F2A6'], [21.1, 'What does\nthis mean?', '#D7B8FF'], [21.75, 'Have we got any\nhomework?', '#FFB98A']];
// Kakao chat: [time, from (me = yellow, mom = white), text]
const CHAT: [number, 'me' | 'mom', string][] = [[60.2, 'me', '엄마, 영어 해 보니까 어때?'], [61.12, 'mom', '하니까 정말 늘어 👍'], [62.58, 'mom', '이해가 되니까 재밌어서\n계속 말하게 돼 ㅎㅎ']];
const PHONE: [number, number, number][] = [[44.5, 57.0, .33], [68.86, 72.45, .9]];   // [from, to, playback rate] for her screen recording
const KAKAO_IMG: [number, number] = [57.12, 64.9];

const Line: React.FC<{text: string; size: number}> = ({text, size}) => (
  <div style={{whiteSpace: 'nowrap'}}>{text.split(/(\[[^\]]+\])/).filter(Boolean).map((p, i) => p.startsWith('[')
    ? <span key={i} style={{color: KEY, fontSize: size * 1.3}}>{p.slice(1, -1)}</span> : <span key={i} style={{color: WHITE}}>{p}</span>)}</div>);

export const MomEnglish: React.FC = () => {
  useFonts();
  const frame = useCurrentFrame(); const {fps} = useVideoConfig(); const t = frame / fps;
  const sp = (s: number, d = 12, st = 200) => spring({frame: Math.round((t - s) * fps), fps, config: {damping: d, stiffness: st, mass: .6}});
  const ease = Easing.inOut(Easing.cubic);
  let zoom = 1, pull = 0;
  CAPS.forEach(([s, e, , , st]) => { if (!st?.cam) return; const a = Math.min(.45, (e - s) / 3);
    const k = interpolate(t, [s, s + a, e - a, e], [0, 1, 1, 0], {...clamp, easing: ease}); if (st.cam === 'in') zoom = Math.max(zoom, 1 + .12 * k); else pull = Math.max(pull, k); });
  const ci = CAPS.findIndex(([s, e]) => t >= s && t < e); const cap = ci >= 0 ? CAPS[ci] : null;
  const ph = PHONE.find(([a, b]) => t >= a - .1 && t < b + .3);
  const chatOn = t >= CHAT[0][0] - .1 && t < 65.0;

  return (
    <AbsoluteFill style={{background: SKY, overflow: 'hidden'}}>
      <AbsoluteFill style={{transform: `scale(${(1 - .16 * pull) * zoom})`, transformOrigin: '50% 42%', borderRadius: 34 * pull, overflow: 'hidden',
        boxShadow: pull > .01 ? `0 30px 60px rgba(0,0,0,${.3 * pull})` : undefined}}>
        <OffthreadVideo src={staticFile('momeng/main.mp4')} muted style={{width: '100%', height: '100%', objectFit: 'cover'}} />
      </AbsoluteFill>

      {/* kids' English, handwritten, alternating left / right */}
      {t >= KIDS[0][0] - .05 && t < 23.0 && KIDS.map(([a, txt, col], i) => { if (t < a) return null; const k = sp(a, 11, 220); const left = i % 2 === 0; const row = Math.floor(i / 2);
        return <div key={i} style={{position: 'absolute', top: 330 + row * 175, [left ? 'left' : 'right']: 90, width: 340, textAlign: left ? 'left' : 'right',
          fontFamily: PAT, fontSize: 52, lineHeight: .98, color: col, whiteSpace: 'pre-line',
          textShadow: '0 0 2px #2a2233, 0 0 2px #2a2233, 0 3px 0 #2a2233, 0 6px 14px rgba(0,0,0,.45)', opacity: Math.min(1, k * 1.6) * interpolate(t, [22.7, 23.0], [1, 0], clamp),
          transform: `translateY(${(1 - k) * 24}px) rotate(${(left ? -1 : 1) * (3 + (i % 3))}deg) scale(${.8 + .2 * k})`, transformOrigin: left ? '0% 50%' : '100% 50%'}}>
          {txt}</div>; })}

      {/* her "내 하루 영어" material, playing on a phone */}
      {ph && (() => { const [a, b, rate] = ph; const k = sp(a, 13, 190) * interpolate(t, [b, b + .3], [1, 0], clamp);
        return <div style={{position: 'absolute', left: 650, top: 690, width: 330, height: 718, borderRadius: 44, background: '#111', padding: 9, boxSizing: 'border-box',
          boxShadow: '0 22px 46px rgba(0,0,0,.45)', opacity: Math.min(1, k * 1.5), transform: `translateY(${(1 - k) * 160}px) rotate(${3 * k}deg)`}}>
          <div style={{width: '100%', height: '100%', borderRadius: 36, overflow: 'hidden', background: '#F6F1E7'}}>
            <Sequence from={Math.round(a * fps)} layout="none"><OffthreadVideo src={staticFile('momeng/myday.mp4')} muted playbackRate={rate} style={{width: '100%', height: '100%', objectFit: 'cover', objectPosition: '50% 0%'}} /></Sequence>
          </div></div>; })()}

      {/* Mom's KakaoTalk screenshot, small */}
      {t >= KAKAO_IMG[0] && t < KAKAO_IMG[1] && (() => { const k = sp(KAKAO_IMG[0] + .1, 12, 200) * interpolate(t, [KAKAO_IMG[1] - .3, KAKAO_IMG[1]], [1, 0], clamp);
        return <Img src={staticFile('momeng/kakao.jpg')} style={{position: 'absolute', left: 90, top: 330, width: 250, borderRadius: 18, border: '5px solid #fff',
          boxShadow: '0 14px 30px rgba(0,0,0,.4)', opacity: Math.min(1, k * 1.5), transform: `rotate(${-5 * k}deg) scale(${.7 + .3 * k})`, transformOrigin: '0% 0%'}} />; })()}

      {/* Kakao bubbles arriving like real messages */}
      {chatOn && <div style={{position: 'absolute', left: 90, right: 90, bottom: 470, display: 'flex', flexDirection: 'column', gap: 16,
        opacity: interpolate(t, [64.7, 65.0], [1, 0], clamp)}}>
        {CHAT.filter(([a]) => t >= a).map(([a, who, txt], i) => { const k = sp(a, 13, 260); const me = who === 'me';
          return <div key={i} style={{display: 'flex', flexDirection: 'column', alignItems: me ? 'flex-end' : 'flex-start', opacity: Math.min(1, k * 1.8),
            transform: `translateY(${(1 - k) * 40}px) scale(${.85 + .15 * k})`, transformOrigin: me ? '100% 100%' : '0% 100%'}}>
            {!me && <div style={{fontFamily: KAKAO, fontSize: 30, color: WHITE, textShadow: SHADOW, margin: '0 0 6px 8px'}}>사랑하는 엄마 💗</div>}
            <div style={{maxWidth: 720, fontFamily: KAKAO, fontSize: 46, lineHeight: 1.3, color: '#191919', whiteSpace: 'pre-line', background: me ? '#FEE500' : '#FFFFFF',
              padding: '18px 28px', borderRadius: 30, [me ? 'borderTopRightRadius' : 'borderTopLeftRadius']: 6, boxShadow: '0 10px 24px rgba(0,0,0,.3)'}}>{txt}</div>
          </div>; })}
      </div>}

      {/* cover / hook title: as big as the 3:4 profile crop allows */}
      {t < 2.55 && <div style={{position: 'absolute', left: 90, right: 90, top: 820, textAlign: 'center', fontFamily: CAP, color: WHITE, textShadow: SHADOW, letterSpacing: -3,
        opacity: interpolate(t, [2.3, 2.55], [1, 0], clamp)}}>
        <span style={{display: 'inline-block', fontSize: 60, color: INK, background: LILAC, padding: '2px 22px', borderRadius: 8, textShadow: 'none'}}>🇬🇧 무료 자료 제공 🎁</span>
        <div style={{fontSize: 104, lineHeight: 1.1, marginTop: 18}}>영어로 말하고 싶은데</div>
        <div style={{fontSize: 150, lineHeight: 1.02}}>막상 <span style={{color: KEY}}>말이</span></div>
        <div style={{fontSize: 150, lineHeight: 1.02, color: KEY}}>안 나오나요?</div></div>}

      {/* Mark's photo with his name (Joy, 15 Dec) */}
      {t >= 44.6 && t < 48.6 && (() => { const k = sp(44.7, 11, 200) * interpolate(t, [48.3, 48.6], [1, 0], clamp);
        return <div style={{position: 'absolute', left: 90, top: 360, width: 250, textAlign: 'center', opacity: Math.min(1, k * 1.5), transform: `scale(${.6 + .4 * k}) rotate(${-4 * k}deg)`, transformOrigin: '20% 20%'}}>
          <Img src={staticFile('momeng/mark.png')} style={{width: 250, height: 250, borderRadius: '50%', boxShadow: '0 14px 30px rgba(0,0,0,.4)'}} />
          <div style={{marginTop: -18, display: 'inline-block', background: INK, color: WHITE, fontFamily: CAP, fontSize: 40, padding: '6px 18px', borderRadius: 14, lineHeight: 1.1,
            boxShadow: '0 8px 18px rgba(0,0,0,.35)', position: 'relative'}}>Mark T 🇬🇧<div style={{fontSize: 26, color: MINT}}>20년 교육 경력</div></div></div>; })()}

      {/* captions (1기 style) */}
      {cap && cap[2] && !chatOn && (() => { const [s, , text, l2, st = {}] = cap; const lines = text.split('\n'); const narrow = !!ph;
        const avail = narrow ? 650 - 30 - 90 : 1080 - 180;
        const units = (l: string) => l.split(/(\[[^\]]+\])/).filter(Boolean).reduce((u, p) => { const w = Array.from(p.replace(/[[\]]/g, '')).reduce((n, ch) => n + (/[ㄱ-힝]/.test(ch) ? 1 : .5), 0); return u + (p.startsWith('[') ? w * 1.3 : w); }, 0);
        const size = Math.min(st.big ? 80 : narrow ? 54 : 64, avail / (Math.max(...lines.map(units)) * .86)); const k = sp(s, 16, 260);
        const h = lines.length * size * 1.45 + (st.aside ? 54 : 0) + (st.chip ? 76 : 0);
        return <div key={s} style={{position: 'absolute', left: 90, right: narrow ? 460 : 90, top: Math.min(1440 - h, st.big ? 900 : 1060), textAlign: 'center', fontFamily: CAP,
          letterSpacing: -1.5, textShadow: SHADOW, opacity: Math.min(1, k * 1.6), transform: `translateY(${(1 - k) * 8}px)`}}>
          {st.chip && <div style={{marginBottom: 14}}><span style={{display: 'inline-block', fontFamily: CAP, fontSize: st.big ? 52 : 44, color: INK, background: st.chip[1], padding: '2px 18px',
            borderRadius: 6, textShadow: 'none', transform: `scale(${sp(s, 10, 240)})`}}>{st.chip[0]}</span></div>}
          {st.aside && <div style={{fontFamily: DODUM, fontSize: Math.min(40, size * .7), color: PINK, WebkitTextStroke: '.6px currentColor', marginBottom: 6, whiteSpace: 'nowrap'}}>{st.aside}</div>}
          {lines.map((l, i) => { const show = i === 0 || !l2 || t >= l2; const lk = i > 0 && l2 ? sp(l2, 14, 260) : 1;
            return <div key={i} style={{fontSize: size, lineHeight: 1.22, visibility: show ? 'visible' : 'hidden', opacity: Math.min(1, lk * 1.6), transform: `translateY(${(1 - lk) * 10}px)`}}>
              <Line text={l} size={size} /></div>; })}
        </div>; })()}
    </AbsoluteFill>
  );
};
