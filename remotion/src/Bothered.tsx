// "귀찮아 영어로? I'm lazy?" reel (Mark, 17 Dec 2026). Mark is cut out (fix_matte) with a white sticker band and placed in a cosy
// Christmas living room (Mixkit 46407); "how we say it in Britain" jumps to Big Ben for the three levels, then back home.
// Captions: Mark's English line (Playfair italic, words light up sky blue as he says them) with the Korean underneath (Do Hyeon, 1기 style).
// When a card needs room (lazy vs 귀찮아, levels, the free list, the comment CTA) Mark shrinks toward the bottom so nothing covers his mouth.
// All text in y 300–1450, x 90–990.
import React, {useEffect, useState} from 'react';
import {AbsoluteFill, Easing, Img, Loop, OffthreadVideo, continueRender, delayRender, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';
import WORDS from './bothered_words.json';

export const BO_FRAMES = Math.round(69.5 * 30);
const CAP = "'Do Hyeon', 'Noto Color Emoji', sans-serif";
const SERIF = "'Playfair Display', 'Noto Color Emoji', serif";
const PAT = "'Patrick Hand', 'Noto Color Emoji', sans-serif";
const GAEGU = "'Gaegu', 'Noto Color Emoji', sans-serif";
const KEY = '#FFE38A', PINK = '#FFC9E4', LILAC = '#DCCBFF', MINT = '#C8F5C4', WHITE = '#FFFFFF', SKY = '#9FD3FF', INK = '#232036', RED = '#FF5A5F';
const SHADOW = '0 0 3px rgba(0,0,0,.95), 0 2px 6px rgba(0,0,0,.85), 0 4px 16px rgba(0,0,0,.45)';
const clamp = {extrapolateLeft: 'clamp' as const, extrapolateRight: 'clamp' as const};
const W = WORDS as [number, number, string][];
const useFonts = () => {
  const [h] = useState(() => delayRender('fonts'));
  useEffect(() => {
    const f = (n: string, file: string, d?: FontFaceDescriptors) => new FontFace(n, `url(${staticFile('fonts/' + file)})`, d).load();
    Promise.all([f('Do Hyeon', 'DoHyeon-Regular.ttf'), f('Patrick Hand', 'PatrickHand.ttf'), f('Gaegu', 'Gaegu-Bold.ttf', {weight: '700'}),
      f('Playfair Display', 'nuFRD-vYSZviVYUb_rj3ij__anPXDTnCjmHKM4nYO7KN_naUbtY.ttf', {style: 'italic', weight: '600'}),
      f('Noto Color Emoji', 'Yq6P-KqIXTD0t4D9z1ESnKM3-HpFab4.ttf')])
      .then((fs) => { fs.forEach((x) => document.fonts.add(x)); continueRender(h); }).catch(() => continueRender(h));
  }, [h]);
};

// [start, end, English, Korean ([..] = keyword), style]. chip = label box, cam = push-in.
type Sty = {chip?: [string, string]; cam?: 'in'};
const CAPS: [number, number, string, string, Sty?][] = [
  [2.3, 3.72, "There's one Korean word I hear every single day.", '매일 [꼭] 듣는 한국어가 하나 있어요'],
  [4.66, 8.7, 'Ask my students to say it in English, and I usually hear…', '학생들한테 영어로 말해 보라고 하면\n보통 이렇게 말해요'],
  [9.87, 11.8, "It's close, but not quite.", '비슷하지만… [딱 맞진 않아요]'],
  [11.84, 14.42, "I'm lazy is about who you are.", "I'm lazy는 [원래 게으른 사람]"],
  [14.48, 16.7, '귀찮아 is about right now.', '귀찮아는 [지금 이 순간] 기분이죠'],
  [16.76, 19.3, "So here's how we say it in Britain,", '그래서 [영국에서는] 이렇게 말해요', {chip: ['🇬🇧 영국 원어민 표현', LILAC]}],
  [19.38, 22.45, "depending on who you're with. Friends:", '누구랑 있느냐에 따라 달라요\n먼저 [친구]한테!'],
  [29.18, 31.22, 'Super polite:', '아주 [공손하게] 말하려면?', {cam: 'in'}],
  [35.57, 39.6, "After twenty years of teaching English, here's what I know.", '[20년] 영어를 가르치며 알게 된 건', {chip: ['Mark T 🇬🇧 20년 교육 경력', MINT]}],
  [39.67, 41.7, "You don't need more words.", '[더 많은 단어]가 필요한 게 아니에요'],
  [41.74, 43.85, 'You need your words.', '[내 단어]가 필요해요', {cam: 'in'}],
  [43.89, 46.9, 'The ones you say every day.', '[매일] 내가 하는 말들이요'],
  [46.98, 52.8, 'That\'s why my co-founder Joy, a former English kindergarten teacher,', '그래서 공동 창업자 [조이]와 함께'],
  [52.84, 57.3, 'and I made a list of the phrases you should actually use,', '[진짜 쓰는 표현]만 모아 리스트로!'],
  [57.32, 60.2, 'with Korean pronunciation guides.', '[한글 발음]까지 넣어서요!'],
  [60.24, 64.45, "Follow us and comment 귀찮아, and we'll send it to you.", '댓글에 [귀찮아] 남기면 보내 드려요'],
  [64.52, 66.82, "Right. Right now, I'm… 귀찮아.", '자… 저는 지금 [귀찮아요]'],
  [66.85, 68.3, 'So see you tomorrow.', '그럼 내일 봐요'],
  [68.32, 69.5, 'Bye!', '안녕! 👋'],
];
// the three levels: [from, to, badge, who, English, pronunciation, Korean]
const LEVELS: [number, number, string, string, string, string, string][] = [
  [22.55, 25.75, 'LEVEL 1', '👫 친구한테', "I don't feel like it.", '아이 돈 필 라이킷', '별로 안 내켜'],
  [25.78, 29.15, 'LEVEL 2', '👫 친구한테 · 찐 영국식 ⭐', "I can't be bothered.", '아이 칸트 비 바더드', '아~ 귀찮아서 못 하겠어'],
  [31.25, 35.5, 'LEVEL 3', '🙇 아주 공손하게', "Sorry, not right now, if that's okay.", '쏘리, 낫 라잇 나우, 이프 댓츠 오케이', '죄송한데 지금은 좀… 괜찮을까요?'],
];
const LONDON: [number, number] = [16.9, 35.52];
// Mark steps back (smaller, lower) while these cards are up
const SHRINK: [number, number][] = [[11.75, 16.72], [22.45, 35.5], [46.95, 64.45]];

// English line: each word lights up when he says it (whisper word times on the final cut; linear fallback)
const EnLine: React.FC<{s: number; e: number; text: string; t: number; size: number; color?: string}> = ({s, e, text, t, size, color = WHITE}) => {
  const toks = text.split(' ');
  const ws = W.filter(([a]) => a >= s - .15 && a < e);
  const at = (i: number) => ws.length === toks.length ? ws[i][0] : s + (Math.max(.3, e - s - .3) * i) / toks.length;
  return <div style={{fontFamily: SERIF, fontStyle: 'italic', fontWeight: 600, fontSize: size, lineHeight: 1.18, letterSpacing: -.5}}>
    {toks.map((w, i) => <span key={i} style={{color: t >= at(i) ? SKY : color, transition: 'none'}}>{w}{i < toks.length - 1 ? ' ' : ''}</span>)}</div>;
};
const KoLine: React.FC<{text: string; size: number}> = ({text, size}) => (
  <div style={{whiteSpace: 'nowrap'}}>{text.split(/(\[[^\]]+\])/).filter(Boolean).map((p, i) => p.startsWith('[')
    ? <span key={i} style={{color: KEY, fontSize: size * 1.25}}>{p.slice(1, -1)}</span> : <span key={i} style={{color: WHITE}}>{p}</span>)}</div>);

export const Bothered: React.FC = () => {
  useFonts();
  const frame = useCurrentFrame(); const {fps} = useVideoConfig(); const t = frame / fps;
  const sp = (s: number, d = 12, st = 200) => spring({frame: Math.round((t - s) * fps), fps, config: {damping: d, stiffness: st, mass: .6}});
  const ease = Easing.inOut(Easing.cubic);
  const win = (a: number, b: number, r = .35) => interpolate(t, [a, a + r, b - r, b], [0, 1, 1, 0], {...clamp, easing: ease});
  const shrink = Math.max(0, ...SHRINK.map(([a, b]) => win(a, b, .4)));
  let zoom = 1;
  CAPS.forEach(([s, e, , , st]) => { if (st?.cam) zoom = Math.max(zoom, 1 + .1 * win(s, e, .4)); });
  const cap = CAPS.find(([s, e]) => t >= s && t < e);
  const lv = LEVELS.findIndex(([a, b]) => t >= a && t < b);
  const london = win(LONDON[0], LONDON[1], .25);
  // little shake when the "not quite" buzzer hits
  const shake = t > 11.3 && t < 11.6 ? Math.sin(t * 90) * 10 * (11.6 - t) / .3 : 0;

  return (
    <AbsoluteFill style={{background: '#1c1410', overflow: 'hidden'}}>
      {/* backgrounds: cosy Christmas room, Big Ben for the levels */}
      <AbsoluteFill style={{transform: `scale(${1.04 + .03 * (zoom - 1) * 5})`}}>
        <Loop durationInFrames={Math.round(30.7 * fps)}><OffthreadVideo src={staticFile('bothered/bg_room.mp4')} muted style={{width: '100%', height: '100%', objectFit: 'cover'}} /></Loop>
      </AbsoluteFill>
      {london > 0 && <AbsoluteFill style={{opacity: london, clipPath: `circle(${london * 120}% at 50% 40%)`}}>
        <Loop durationInFrames={15 * fps}><OffthreadVideo src={staticFile('bothered/bg_london.mp4')} muted style={{width: '100%', height: '100%', objectFit: 'cover', filter: 'blur(3px) brightness(.92)'}} /></Loop>
      </AbsoluteFill>}

      {/* Mark, cut out, with a white sticker band */}
      <AbsoluteFill style={{transform: `translateX(${shake}px) scale(${(1 - .22 * shrink) * zoom})`, transformOrigin: '50% 100%'}}>
        <OffthreadVideo src={staticFile('bothered/mark_fixed.webm')} transparent muted style={{width: '100%', height: '100%',
          filter: 'drop-shadow(5px 0 0 #fff) drop-shadow(-5px 0 0 #fff) drop-shadow(0 5px 0 #fff) drop-shadow(0 -5px 0 #fff) drop-shadow(0 14px 30px rgba(0,0,0,.45))'}} />
      </AbsoluteFill>

      {/* "귀찮아." — the word itself, big (and again at the end) */}
      {[[3.72, 4.66], [65.6, 66.82]].map(([a, b]) => t >= a && t < b && (() => { const k = sp(a, 9, 260);
        return <div key={a} style={{position: 'absolute', left: 90, right: 90, top: 1080, textAlign: 'center', fontFamily: CAP, fontSize: 230, color: KEY, textShadow: SHADOW,
          transform: `scale(${.4 + .6 * k}) rotate(${(1 - k) * -8}deg)`, opacity: interpolate(t, [b - .15, b], [1, 0], clamp)}}>귀찮아 {a > 60 ? '😪' : '😩'}</div>; })())}

      {/* "I'm lazy." — the usual answer, then a near miss */}
      {t >= 8.7 && t < 11.82 && (() => { const k = sp(8.74, 10, 240); const x = sp(11.3, 8, 300);
        return <div style={{position: 'absolute', left: 90, right: 90, top: 1060, textAlign: 'center', opacity: interpolate(t, [11.6, 11.82], [1, 0], clamp)}}>
          <div style={{display: 'inline-block', position: 'relative', fontFamily: SERIF, fontStyle: 'italic', fontWeight: 600, fontSize: 150, color: WHITE, textShadow: SHADOW,
            transform: `scale(${.5 + .5 * k})`}}>"I'm lazy."
            {t >= 10.0 && <span style={{position: 'absolute', right: -40, top: -60, fontFamily: CAP, fontStyle: 'normal', fontSize: 56, color: INK, background: KEY, padding: '4px 18px',
              borderRadius: 10, textShadow: 'none', transform: `rotate(8deg) scale(${sp(10.06, 9, 260)})`}}>🤏 아깝다!</span>}
            {t >= 11.3 && <span style={{position: 'absolute', left: '50%', top: '50%', fontSize: 260, lineHeight: 1, color: RED, fontFamily: CAP, fontStyle: 'normal',
              textShadow: '0 6px 20px rgba(0,0,0,.5)', transform: `translate(-50%,-55%) scale(${1.8 - .8 * x})`, opacity: Math.min(1, x * 2)}}>✕</span>}
          </div></div>; })()}

      {/* lazy vs 귀찮아: who you are vs right now */}
      {t >= 11.75 && t < 16.72 && (() => { const o = win(11.75, 16.72, .3);
        const card = (a: number, em: string, head: string, sub: string, tag: string, bg: string, left: boolean) => { const k = sp(a, 12, 220);
          return <div style={{width: 430, background: '#FFFDF6', borderRadius: 28, padding: '22px 16px 20px', textAlign: 'center', boxShadow: '0 18px 36px rgba(0,0,0,.4)',
            opacity: t >= a ? Math.min(1, k * 1.6) : 0, transform: `translateY(${(1 - k) * 40}px) rotate(${(left ? -3 : 3) * k}deg)`}}>
            <div style={{fontSize: 70, lineHeight: 1.1}}>{em}</div>
            <div style={{fontFamily: head.startsWith('I') ? SERIF : CAP, fontStyle: head.startsWith('I') ? 'italic' : 'normal', fontWeight: 600, fontSize: 64, color: INK, lineHeight: 1.15}}>{head}</div>
            <div style={{fontFamily: CAP, fontSize: 40, color: '#5a5470', marginTop: 6}}>{sub}</div>
            <div style={{display: 'inline-block', marginTop: 12, fontFamily: CAP, fontSize: 38, color: INK, background: bg, padding: '2px 16px', borderRadius: 8}}>{tag}</div></div>; };
        return <div style={{position: 'absolute', left: 90, right: 90, top: 330, display: 'flex', justifyContent: 'space-between', opacity: o}}>
          {card(11.84, '🦥', "I'm lazy", '원래 게으른 사람', '성격 (늘 그래)', PINK, true)}
          {card(14.48, '⏰', '귀찮아', '지금 하기 싫은 기분', '지금 이 순간', KEY, false)}
          <div style={{position: 'absolute', left: '50%', top: 150, transform: `translateX(-50%) scale(${t >= 14.48 ? sp(14.48, 8, 300) : 0})`, fontFamily: CAP, fontSize: 60, color: WHITE,
            background: INK, borderRadius: 50, width: 96, height: 96, lineHeight: '96px', textAlign: 'center', boxShadow: '0 8px 20px rgba(0,0,0,.4)'}}>VS</div>
        </div>; })()}

      {/* level cards */}
      {t >= LEVELS[0][0] - .1 && t < 35.5 && (() => { const L = lv >= 0 ? LEVELS[lv] : null; const o = win(22.45, 35.5, .3);
        const dots = <div style={{display: 'flex', gap: 14, justifyContent: 'center', marginBottom: 16}}>{[0, 1, 2].map((i) => { const on = lv >= i || (lv < 0 && t > 29 && i < 2);
          return <div key={i} style={{width: 150, height: 22, borderRadius: 11, background: on ? [MINT, KEY, PINK][i] : 'rgba(255,255,255,.35)', boxShadow: '0 4px 10px rgba(0,0,0,.3)'}} />; })}</div>;
        if (!L) return <div style={{position: 'absolute', left: 90, right: 90, top: 340, opacity: o}}>{dots}
          <div style={{textAlign: 'center', fontFamily: CAP, fontSize: 90, color: WHITE, textShadow: SHADOW, transform: `scale(${sp(29.18, 10, 240)})`}}>LEVEL 3 ❓</div></div>;
        const [a, , badge, who, en, pron, ko] = L; const k = sp(a, 12, 220);
        return <div style={{position: 'absolute', left: 90, right: 90, top: 340, opacity: o}}>{dots}
          <div style={{background: '#FFFDF6', borderRadius: 30, padding: '20px 30px 24px', textAlign: 'center', boxShadow: '0 20px 40px rgba(0,0,0,.45)',
            transform: `translateY(${(1 - k) * 50}px) scale(${.85 + .15 * k})`, opacity: Math.min(1, k * 1.6)}}>
            <div style={{display: 'flex', justifyContent: 'space-between', alignItems: 'center', marginBottom: 8}}>
              <span style={{fontFamily: CAP, fontSize: 44, color: WHITE, background: INK, padding: '2px 18px', borderRadius: 10}}>{badge}</span>
              <span style={{fontFamily: CAP, fontSize: 38, color: INK, background: [MINT, KEY, PINK][lv], padding: '2px 14px', borderRadius: 8}}>{who}</span></div>
            <EnLine s={a} e={L[1]} text={en} t={t} size={en.length > 25 ? 50 : 84} color={INK} />
            <div style={{fontFamily: GAEGU, fontWeight: 700, fontSize: 44, color: '#4a7bb5', marginTop: 6}}>[{pron}]</div>
            <div style={{fontFamily: CAP, fontSize: 52, color: INK, marginTop: 4}}>{ko}</div>
          </div></div>; })()}

      {/* Joy, co-founder */}
      {t >= 47.6 && t < 52.8 && (() => { const k = sp(47.7, 11, 200) * interpolate(t, [52.5, 52.8], [1, 0], clamp);
        return <div style={{position: 'absolute', left: 0, right: 0, top: 340, display: 'flex', justifyContent: 'center', gap: 40, opacity: Math.min(1, k * 1.5), transform: `scale(${.6 + .4 * k})`}}>
          {[['bothered/mark-avatar.png', 'Mark T 🇬🇧', '20년 교육 경력'], ['bothered/joy-avatar.png', 'Joy 🇰🇷', '전 영유 선생님']].map(([src, n, d]) =>
            <div key={n} style={{textAlign: 'center', width: 260}}>
              <Img src={staticFile(src)} style={{width: 230, height: 230, borderRadius: '50%', border: '6px solid #fff', boxShadow: '0 14px 30px rgba(0,0,0,.4)', objectFit: 'cover'}} />
              <div style={{marginTop: -20, display: 'inline-block', background: INK, color: WHITE, fontFamily: CAP, fontSize: 40, padding: '6px 18px', borderRadius: 14, lineHeight: 1.1,
                position: 'relative', boxShadow: '0 8px 18px rgba(0,0,0,.35)'}}>{n}<div style={{fontSize: 28, color: MINT}}>{d}</div></div></div>)}
        </div>; })()}

      {/* the free list (what they get) */}
      {t >= 52.84 && t < 60.3 && (() => { const k = sp(52.9, 12, 200) * interpolate(t, [60.0, 60.3], [1, 0], clamp); const hi = t >= 57.6;
        const rows: [string, string][] = [["I don't feel like it.", '아이 돈 필 라이킷'], ["I can't be bothered.", '아이 칸트 비 바더드'], ["Not right now, if that's okay.", '낫 라잇 나우, 이프 댓츠 오케이']];
        return <div style={{position: 'absolute', left: 150, right: 150, top: 330, background: '#FFFDF6', borderRadius: 24, padding: '20px 30px', boxShadow: '0 22px 44px rgba(0,0,0,.45)',
          opacity: Math.min(1, k * 1.5), transform: `translateY(${(1 - k) * 120}px) rotate(${-2 * k}deg)`}}>
          <div style={{display: 'flex', gap: 10, marginBottom: 10}}>{['🎒 학생', '💼 직장인', '👶 부모'].map((x, i) => <span key={x} style={{fontFamily: CAP, fontSize: 30, color: INK,
            background: [MINT, SKY, PINK][i], padding: '2px 12px', borderRadius: 8}}>{x}</span>)}</div>
          <div style={{fontFamily: CAP, fontSize: 46, color: INK, marginBottom: 6}}>매일 쓰는 영어 표현 리스트 🇬🇧</div>
          {rows.map(([en, pr], i) => <div key={i} style={{borderTop: '2px dashed #d8d2c4', padding: '5px 0', opacity: Math.min(1, sp(53.3 + i * .35, 12, 220) * 1.5)}}>
            <div style={{fontFamily: PAT, fontSize: 40, color: INK, lineHeight: 1.05}}>{en}</div>
            <div style={{fontFamily: GAEGU, fontWeight: 700, fontSize: 30, color: '#4a7bb5', display: 'inline-block', padding: '0 6px', borderRadius: 6,
              background: hi ? `rgba(255,227,138,${Math.min(1, sp(57.6 + i * .2, 14, 220))})` : 'transparent'}}>[{pr}]</div></div>)}
        </div>; })()}

      {/* comment CTA: follow + type 귀찮아 */}
      {t >= 60.24 && t < 64.45 && (() => { const k = sp(60.3, 12, 220) * interpolate(t, [64.15, 64.45], [1, 0], clamp);
        const typed = Array.from('귀찮아').slice(0, Math.max(0, Math.floor((t - 61.7) / .18) + 1)).join(''); const sent = t >= 62.6; const fol = t >= 60.75;
        return <div style={{position: 'absolute', left: 90, right: 90, top: 340, opacity: Math.min(1, k * 1.5), transform: `translateY(${(1 - k) * 60}px)`}}>
          <div style={{display: 'flex', alignItems: 'center', gap: 18, background: '#fff', borderRadius: 26, padding: '16px 22px', boxShadow: '0 16px 34px rgba(0,0,0,.4)'}}>
            <Img src={staticFile('bothered/mark-avatar.png')} style={{width: 84, height: 84, borderRadius: '50%'}} />
            <div style={{flex: 1, fontFamily: CAP, fontSize: 42, color: INK}}>thebearandjoy</div>
            <div style={{fontFamily: CAP, fontSize: 38, color: fol ? INK : WHITE, background: fol ? '#EFEFEF' : '#0095F6', padding: '8px 24px', borderRadius: 14,
              transform: `scale(${t >= 60.75 && t < 61.0 ? .9 : 1})`}}>{fol ? '팔로잉 ✓' : '팔로우'}</div></div>
          <div style={{marginTop: 20, display: 'flex', alignItems: 'center', gap: 14, background: '#fff', borderRadius: 40, padding: '14px 26px', boxShadow: '0 16px 34px rgba(0,0,0,.4)'}}>
            <span style={{fontSize: 44}}>💬</span>
            <div style={{flex: 1, fontFamily: CAP, fontSize: 50, color: typed ? INK : '#9a9a9a'}}>{typed || '댓글 달기…'}{t >= 61.7 && !sent && Math.floor(t * 4) % 2 === 0 ? '|' : ''}</div>
            <span style={{fontFamily: CAP, fontSize: 40, color: '#0095F6', opacity: typed.length === 3 ? 1 : .4}}>게시</span></div>
          {sent && <div style={{marginTop: 18, textAlign: 'center', fontFamily: CAP, fontSize: 48, color: WHITE, textShadow: SHADOW, transform: `scale(${sp(62.6, 9, 260)})`}}>📩 리스트 바로 보내 드려요!</div>}
        </div>; })()}

      {/* cover / hook (Joy's title) */}
      {t < 2.35 && <div style={{position: 'absolute', left: 90, right: 90, top: 1010, textAlign: 'center', fontFamily: CAP, color: WHITE, textShadow: SHADOW, letterSpacing: -3,
        opacity: interpolate(t, [2.1, 2.35], [1, 0], clamp)}}>
        <span style={{display: 'inline-block', fontSize: 52, color: INK, background: LILAC, padding: '2px 22px', borderRadius: 8, textShadow: 'none', letterSpacing: -1}}>🇬🇧 영국 원어민이 알려주는</span>
        <div style={{fontSize: 150, lineHeight: 1.05, marginTop: 14}}><span style={{color: KEY}}>귀찮아</span> 영어로?</div>
        <div style={{fontFamily: SERIF, fontStyle: 'italic', fontWeight: 600, fontSize: 120, lineHeight: 1.1, letterSpacing: -1}}>I'm lazy? 🤔</div></div>}

      {/* captions: English (lights up) + Korean */}
      {cap && lv < 0 && !(t >= 65.6 && t < 66.82) && (() => { const [s, e, en, ko, st = {}] = cap; const kl = ko.split('\n'); const k = sp(s, 16, 260);
        const ksize = Math.min(64, 860 / (Math.max(...kl.map((l) => Array.from(l.replace(/[[\]]/g, '')).reduce((n, ch) => n + (/[ㄱ-힝]/.test(ch) ? 1 : .5), 0))) * 1.0));
        const esize = en.length > 48 ? 38 : 46;
        const h = kl.length * ksize * 1.3 + esize * 2.4 + (st.chip ? 74 : 0);
        return <div key={s} style={{position: 'absolute', left: 90, right: 90, top: 1445 - h, textAlign: 'center', fontFamily: CAP, letterSpacing: -1.5, textShadow: SHADOW,
          opacity: Math.min(1, k * 1.6), transform: `translateY(${(1 - k) * 8}px)`}}>
          {st.chip && <div style={{marginBottom: 12}}><span style={{display: 'inline-block', fontSize: 42, color: INK, background: st.chip[1], padding: '2px 18px', borderRadius: 6,
            textShadow: 'none', letterSpacing: -.5, transform: `scale(${sp(s, 10, 240)})`}}>{st.chip[0]}</span></div>}
          <div style={{marginBottom: 6}}><EnLine s={s} e={e} text={en} t={t} size={esize} /></div>
          {kl.map((l, i) => <div key={i} style={{fontSize: ksize, lineHeight: 1.22}}><KoLine text={l} size={ksize} /></div>)}
        </div>; })()}
    </AbsoluteFill>
  );
};

// ---- The free list sent to commenters (Joy, 17 Dec: one image to send) — same look as the list card in the reel. 1080×1350.
const LIST_LV: [string, string, string, string, string, string][] = [
  ['LEVEL 1', '👫 친구한테', "I don't feel like it.", '아이 돈 필 라이킷', '별로 안 내켜', MINT],
  ['LEVEL 2', '👫 친구한테 · 찐 영국식 ⭐', "I can't be bothered.", '아이 칸트 비 바더드', '아~ 귀찮아 (귀찮아서 못 하겠어)', KEY],
  ['LEVEL 3', '🙇 아주 공손하게', "Sorry, not right now, if that's okay.", '쏘리, 낫 라잇 나우, 이프 댓츠 오케이', '죄송한데 지금은 좀… 괜찮을까요?', PINK],
];
const LIST_USE: [string, string, string, string, string][] = [
  ['🎒 학생', "I can't be bothered to do my homework.", '아이 칸트 비 바더드 투 두 마이 홈웍', '숙제하기 너무 귀찮아', MINT],
  ['💼 직장인', "I don't feel like going out after work.", '아이 돈 필 라이크 고잉 아웃 아프터 웍', '퇴근하고 나가기 귀찮아', '#CFE3F5'],
  ['👶 부모', "I can't be bothered to cook tonight.", '아이 칸트 비 바더드 투 쿡 투나잇', '오늘 저녁은 요리하기 귀찮다~', PINK],
];
export const BotheredList: React.FC = () => {
  useFonts();
  const pr = (s: string) => <div style={{fontFamily: GAEGU, fontWeight: 700, fontSize: 30, letterSpacing: -3, color: '#4a7bb5', display: 'inline-block', background: 'rgba(255,227,138,.75)', padding: '0 8px', borderRadius: 6}}>[{s}]</div>;
  return <AbsoluteFill style={{background: '#F3EBDD', padding: 40, boxSizing: 'border-box', fontFamily: CAP, color: INK}}>
    <div style={{background: '#FFFDF6', borderRadius: 36, height: '100%', padding: '36px 50px', boxSizing: 'border-box', boxShadow: '0 16px 40px rgba(60,40,20,.15)', position: 'relative'}}>
      <div style={{display: 'flex', gap: 12, alignItems: 'center'}}>
        <span style={{fontSize: 32, background: LILAC, padding: '2px 16px', borderRadius: 8}}>🇬🇧 영국 원어민 Mark T × 전 영유 선생님 Joy</span></div>
      <div style={{fontSize: 74, lineHeight: 1.1, marginTop: 16, letterSpacing: -2}}>"<span style={{background: 'linear-gradient(transparent 55%, #FFE38A 55%)'}}>귀찮아</span>" 영어로 말하기</div>
      <div style={{fontSize: 34, color: '#5a5470', marginTop: 8}}><span style={{fontFamily: SERIF, fontStyle: 'italic', fontWeight: 600}}>I'm lazy</span> = 원래 게으른 사람 🦥 &nbsp;·&nbsp; 귀찮아 = 지금 하기 싫은 기분 ⏰</div>

      <div style={{fontSize: 38, marginTop: 18, marginBottom: 2}}>① 상황별 3단계</div>
      {LIST_LV.map(([b, who, en, p, ko, c]) => <div key={b} style={{borderTop: '2px dashed #d8d2c4', padding: '8px 0 6px'}}>
        <div style={{display: 'flex', gap: 10, alignItems: 'center', marginBottom: 2}}>
          <span style={{fontSize: 26, color: WHITE, background: INK, padding: '1px 12px', borderRadius: 7}}>{b}</span>
          <span style={{fontSize: 26, background: c, padding: '1px 12px', borderRadius: 7}}>{who}</span></div>
        <div style={{fontFamily: PAT, fontSize: 46, lineHeight: 1.1}}>{en}</div>
        <div style={{display: 'flex', gap: 14, alignItems: 'center', flexWrap: 'wrap'}}>{pr(p)}<span style={{fontSize: 32}}>{ko}</span></div></div>)}

      <div style={{fontSize: 38, marginTop: 12, marginBottom: 2}}>② 내 상황에 넣어 말해 보기</div>
      {LIST_USE.map(([tag, en, p, ko, c]) => <div key={tag} style={{borderTop: '2px dashed #d8d2c4', padding: '7px 0 5px', display: 'flex', gap: 16, alignItems: 'flex-start'}}>
        <span style={{fontSize: 28, background: c, padding: '2px 12px', borderRadius: 8, whiteSpace: 'nowrap', marginTop: 6}}>{tag}</span>
        <div><div style={{fontFamily: PAT, fontSize: 40, lineHeight: 1.1}}>{en}</div>
          <div style={{display: 'flex', gap: 12, alignItems: 'center', flexWrap: 'wrap'}}>{pr(p)}<span style={{fontSize: 30}}>{ko}</span></div></div></div>)}

      <div style={{position: 'absolute', left: 50, right: 50, bottom: 30, display: 'flex', alignItems: 'center', justifyContent: 'space-between', borderTop: '2px solid #ece4d4', paddingTop: 16}}>
        <div style={{fontSize: 30, color: '#5a5470'}}>매일 쓰는 <span style={{color: INK}}>내 말</span>부터 영어로 💬 &nbsp;@thebearandjoy</div>
        <Img src={staticFile('bothered/logo-full.png')} style={{height: 70}} /></div>
    </div>
  </AbsoluteFill>;
};
