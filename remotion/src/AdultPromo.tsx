// 성인 영유 follow-up promo (Joy, 5 Dec 2026): the 모집 reel brought about 150 "저요" comments and messages in under 24 h.
// No voice (Joy adds music in CapCut). The proven caption style from the 모집 reel (Do Hyeon, mint keywords, (aside) lines, label
// chips, sky-blue paper), built from her real material: the comment screen recording (IDs and profile photos mosaicked), Mark's
// and her footage, and the pages of her curriculum canvas (입학 안내서, 12월 예습 키트, 수강생용; public/adult/pages).
// Text in y 300–1450, 90 px side margins.
import React, {useEffect, useState} from 'react';
import {AbsoluteFill, Freeze, Img, OffthreadVideo, Sequence, continueRender, delayRender, interpolate, spring, staticFile, useCurrentFrame, useVideoConfig} from 'remotion';

const CAP = "'Do Hyeon', 'Noto Color Emoji', sans-serif";
const HEAD = "'Black Han Sans', 'Do Hyeon', 'Noto Color Emoji', sans-serif";
const MINT = '#C8F5C4', PINK = '#F8C8E6', SKY = '#AECCE6', NAVY = '#173B5C';
const PAL = ['#F28B82', '#FBBC04', '#81C995', '#78A9FF', '#C58AF9'];
const SHADOW = '0 0 3px rgba(0,0,0,.95), 0 2px 6px rgba(0,0,0,.85), 0 4px 16px rgba(0,0,0,.45)';
const clamp = {extrapolateLeft: 'clamp' as const, extrapolateRight: 'clamp' as const};
const useFonts = () => {
  const [h] = useState(() => delayRender('fonts'));
  useEffect(() => {
    Promise.all([new FontFace('Do Hyeon', `url(${staticFile('fonts/DoHyeon-Regular.ttf')})`).load(), new FontFace('Black Han Sans', `url(${staticFile('fonts/BlackHanSans-Regular.ttf')})`).load(),
      new FontFace('Noto Color Emoji', `url(${staticFile('fonts/Yq6P-KqIXTD0t4D9z1ESnKM3-HpFab4.ttf')})`).load()])
      .then((fs) => { fs.forEach((x) => document.fonts.add(x)); continueRender(h); }).catch(() => continueRender(h));
  }, [h]);
};

// scenes (seconds)
import P from './promo.json';
export const PR = P;   // scene times (s), shared with projects/2026-12-adult-yeongyu/mix_promo.py
const inS = (t: number, s: number[]) => t >= s[0] && t < s[1];

// a caption: [..] keyword (mint, bigger)
const Line: React.FC<{text: string; size: number}> = ({text, size}) => <div style={{whiteSpace: 'nowrap'}}>
  {text.split(/(\[[^\]]+\])/).filter(Boolean).map((p, i) => p.startsWith('[') ? <span key={i} style={{color: MINT, fontSize: size * 1.38}}>{p.slice(1, -1)}</span> : <span key={i}>{p}</span>)}</div>;
const Caption: React.FC<{t: number; at: number; text: string; top: number; size?: number; aside?: string; chip?: [string, string]; l2?: number; out?: number}> = ({t, at, text, top, size = 66, aside, chip, l2, out}) => {
  const {fps} = useVideoConfig(); if (t < at || (out !== undefined && t >= out)) return null;
  const k = spring({frame: Math.round((t - at) * fps), fps, config: {damping: 16, stiffness: 260}});
  const lines = text.split('\n');
  return <div style={{position: 'absolute', left: 90, right: 90, top, textAlign: 'center', fontFamily: CAP, color: '#fff', letterSpacing: -1.5, textShadow: SHADOW,
    opacity: Math.min(1, k * 1.6), transform: `translateY(${(1 - k) * 10}px)`}}>
    {chip && <div style={{marginBottom: 14}}><span style={{display: 'inline-block', fontSize: 44, color: '#1E2A22', background: chip[1], padding: '2px 16px', textShadow: 'none',
      transform: `scale(${spring({frame: Math.round((t - at) * fps), fps, config: {damping: 10, stiffness: 240}})})`}}>{chip[0]}</span></div>}
    {aside && <div style={{fontSize: 40, color: MINT, marginBottom: 4}}>{aside}</div>}
    {lines.map((l, i) => { const a2 = i > 0 && l2 ? l2 : at; if (t < a2) return <div key={i} style={{fontSize: size, lineHeight: 1.22, visibility: 'hidden'}}><Line text={l} size={size} /></div>;
      const lk = spring({frame: Math.round((t - a2) * fps), fps, config: {damping: 14, stiffness: 260}});
      return <div key={i} style={{fontSize: size, lineHeight: 1.22, opacity: Math.min(1, lk * 1.6), transform: `translateY(${(1 - lk) * 10}px)`}}><Line text={l} size={size} /></div>; })}
  </div>;
};
// one of her curriculum pages as a card (1080x1350 artboard)
const Page: React.FC<{t: number; at: number; name: string; x?: number; y?: number; w?: number; rot?: number; out?: number}> = ({t, at, name, x = 220, y = 640, w = 640, rot = 0, out}) => {
  const {fps} = useVideoConfig(); if (t < at || (out !== undefined && t >= out)) return null;
  const k = spring({frame: Math.round((t - at) * fps), fps, config: {damping: 14, stiffness: 170, mass: .7}});
  const o = out !== undefined ? interpolate(t, [out - .18, out], [1, 0], clamp) : 1;
  return <Img src={staticFile(`adult/pages/${name}.png`)} style={{position: 'absolute', left: x, top: y, width: w, height: w * 1.25, borderRadius: 16, border: '5px solid #fff',
    boxShadow: '0 22px 44px rgba(20,40,70,.35)', opacity: Math.min(1, k * 1.5) * o, transform: `translateY(${(1 - k) * 160}px) rotate(${rot * k}deg) scale(${.88 + .12 * k})`}} />;
};
const Paper: React.FC = () => <AbsoluteFill style={{background: SKY}}>
  <AbsoluteFill style={{backgroundImage: `url(${staticFile('paper/tex-mulberry.png')})`, backgroundSize: '1080px', opacity: .35, mixBlendMode: 'multiply'}} /></AbsoluteFill>;
const Logo: React.FC<{y?: number}> = ({y = 1500}) => <Img src={staticFile('brand/wordmark-navy.png')} style={{position: 'absolute', left: 390, top: y, width: 300, opacity: .9}} />;

export const AdultPromo: React.FC = () => {
  useFonts();
  const frame = useCurrentFrame(); const {fps} = useVideoConfig(); const t = frame / fps;
  const sp = (s: number, d = 14, st = 170) => spring({frame: Math.round((t - s) * fps), fps, config: {damping: d, stiffness: st, mass: .7}});
  const f = (s: number) => Math.round(s * fps);
  return (
    <AbsoluteFill style={{background: SKY, overflow: 'hidden'}}>
      {/* 1. hook (Joy, 5 Dec: cleaner, "성인 영유 모집" big for the thumbnail, no head count): her blurred comment flood behind one title */}
      {inS(t, PR.hook) && <AbsoluteFill>
        <OffthreadVideo src={staticFile('promo/comments.mp4')} muted style={{width: '100%', height: '100%', objectFit: 'cover', filter: 'blur(7px)', transform: 'scale(1.04)'}} />
        <AbsoluteFill style={{background: 'rgba(23,59,92,.6)'}} />
        {(() => { const k = sp(0, 12, 200); const k2 = sp(.25, 11, 220);
          return <div style={{position: 'absolute', left: 90, right: 90, top: 520, textAlign: 'center', fontFamily: CAP, color: '#fff', textShadow: SHADOW}}>
            <div style={{display: 'inline-block', fontSize: 46, color: '#1E2A22', background: PINK, padding: '2px 18px', textShadow: 'none', transform: `scale(${k})`}}>2027 · 1기</div>
            <div style={{fontFamily: HEAD, fontSize: 196, lineHeight: 1.08, color: '#FFD23F', WebkitTextStroke: '6px #173B5C', paintOrder: 'stroke fill', textShadow: '0 10px 0 #173B5C, 0 18px 30px rgba(0,0,0,.45)', marginTop: 18, transform: `scale(${.8 + .2 * k2})`, opacity: Math.min(1, k2 * 1.6)}}>성인 영유</div>
            <div style={{fontFamily: HEAD, fontSize: 150, lineHeight: 1.05, transform: `scale(${.8 + .2 * k2})`, opacity: Math.min(1, k2 * 1.6)}}>모집</div></div>; })()}
        {/* three tidy "저요" comments rising in under the title */}
        {['저요 🙋', '저요!! 🙌', '저요 ❤️'].map((c, i) => { const at = 1.0 + i * .45; if (t < at) return null; const k = sp(at, 13, 220);
          return <div key={i} style={{position: 'absolute', left: [170, 380, 590][i], top: 1150 + [0, 90, 0][i], fontFamily: CAP, fontSize: 48, background: '#fff', color: NAVY,
            borderRadius: 28, padding: '8px 26px', boxShadow: '0 8px 18px rgba(0,0,0,.25)', opacity: Math.min(1, k * 1.5), transform: `translateY(${(1 - k) * 40}px)`}}>{c}</div>; })}
        <Caption t={t} at={2.6} top={1340} size={56} text={"하루 만에 ['저요']가 쏟아진 수업"} />
      </AbsoluteFill>}
      {/* 2. every one of them got the admissions guide by DM */}
      {inS(t, PR.dm) && <AbsoluteFill>
        <Paper />
        <Page t={t} at={PR.dm[0] + .25} name="Guide01" x={250} y={660} w={600} rot={-3} />
        {(() => { const k = sp(PR.dm[0] + .9, 12, 220); return <div style={{position: 'absolute', left: 130, top: 1240, width: 820, transform: `scale(${k})`, transformOrigin: '20% 50%',
          background: '#fff', borderRadius: 30, padding: '20px 30px', boxShadow: '0 14px 30px rgba(0,0,0,.25)', fontFamily: CAP, fontSize: 44, color: NAVY}}>
          <span style={{color: '#6B7C93', fontSize: 34}}>thebearandjoy · Author</span><br />DM 보내드렸어요! 📩 See you at 성인 영유! 🎒✨</div>; })()}
        <Caption t={t} at={PR.dm[0] + .1} top={330} text={'감사합니다!\n[입학 안내서] 모두 보내 드렸어요 💌'} l2={PR.dm[0] + .7} />
      </AbsoluteFill>}

      {/* 3. Joy (with her voice): "그래서 만들었습니다. 어른이들을 위한 영유!" — the 어른이 영유 blocks drop as she says it */}
      {inS(t, PR.show) && <AbsoluteFill>
        <Sequence from={f(PR.show[0])} layout="none">
          <OffthreadVideo src={staticFile('promo/joy-made.mp4')} muted style={{width: '100%', height: '100%', objectFit: 'cover', transform: `scale(${1 + (t - PR.show[0]) * .02})`}} /></Sequence>
        <div style={{position: 'absolute', top: 1080, left: 0, right: 0, display: 'flex', justifyContent: 'center', gap: 14}}>
          {Array.from('어른이영유').map((ch, i) => { const k = sp(PR.show[0] + 1.8 + .08 * i, 9, 220); if (t < PR.show[0] + 1.8) return null;
            return <div key={i} style={{width: 150, height: 150, borderRadius: 24, background: PAL[i], display: 'flex', alignItems: 'center', justifyContent: 'center', fontFamily: HEAD, fontSize: 104,
              color: '#fff', textShadow: '0 4px 0 rgba(0,0,0,.18)', boxShadow: '0 12px 24px rgba(0,0,0,.3)', marginLeft: i === 3 ? 26 : 0, opacity: Math.min(1, k * 2),
              transform: `translateY(${(1 - k) * -220 + Math.sin(t * 2 + i) * 3}px) rotate(${[-6, 4, -3, 5, -4][i] * k}deg)`}}>{ch}</div>; })}</div>
        <Caption t={t} at={PR.show[0] + .12} top={1290} size={66} text={'그래서 [만들었습니다]'} out={PR.show[0] + 1.76} />
        <Caption t={t} at={PR.show[0] + 1.76} top={1290} size={66} text={'[어른이들을] 위한 영유!'} />
      </AbsoluteFill>}

      {/* 4. the two teachers, each in their own voice: Mark ("Hello everyone, my name is Mark…"), then Joy ("그리고 영유 강사 출신인 제가…") */}
      {inS(t, PR.teach) && <AbsoluteFill>
        <Paper />
        {(() => { const k = sp(PR.teach[0], 13); const on = t < PR.joyAt; const lift = on ? 1 : 0;
          return <div style={{position: 'absolute', left: 70, top: 330, width: 460, height: 640, borderRadius: 28, overflow: 'hidden', border: '6px solid #fff', background: '#F5F0E6',
            boxShadow: '0 18px 36px rgba(0,0,0,.3)', opacity: Math.min(1, k * 1.5) * (on ? 1 : .55), transform: `translateY(${(1 - k) * 200 - lift * 16}px) rotate(${-3 * k}deg) scale(${on ? 1.04 : .96})`}}>
          {on ? <Sequence from={f(PR.teach[0])} layout="none"><OffthreadVideo src={staticFile('promo/mark-hello.webm')} transparent muted style={{position: 'absolute', left: -200, top: -440, width: 920}} /></Sequence>
            : <Freeze frame={f(PR.joyAt - PR.teach[0]) - 2}><OffthreadVideo src={staticFile('promo/mark-hello.webm')} transparent muted style={{position: 'absolute', left: -200, top: -440, width: 920}} /></Freeze>}</div>; })()}
        {(() => { const k = sp(PR.teach[0] + .35, 13); const on = t >= PR.joyAt;
          const v = <OffthreadVideo src={staticFile('promo/joy-teacher.mp4')} muted style={{position: 'absolute', left: -150, top: -160, width: 760}} />;
          return <div style={{position: 'absolute', left: 550, top: 380, width: 460, height: 640, borderRadius: 28, overflow: 'hidden', border: '6px solid #fff',
            boxShadow: '0 18px 36px rgba(0,0,0,.3)', opacity: Math.min(1, k * 1.5) * (on ? 1 : .55), transform: `translateY(${(1 - k) * 200 - (on ? 16 : 0)}px) rotate(${3 * k}deg) scale(${on ? 1.04 : .96})`}}>
            {on ? <Sequence from={f(PR.joyAt)} layout="none">{v}</Sequence> : <Freeze frame={0}>{v}</Freeze>}</div>; })()}
        <Caption t={t} at={PR.teach[0] + .2} top={1040} size={48} chip={['Mark 🇬🇧 교육 경력 20년', MINT]} text={'Hello everyone, my name is Mark,\nI\'m a [British teacher]\nbased here in Seoul.'} l2={PR.teach[0] + 2.2} out={PR.joyAt} />
        <Caption t={t} at={PR.teach[0] + .2} top={1335} size={44} text={'안녕하세요, 마크예요.\n서울에 사는 [영국인] 선생님이에요.'} l2={PR.teach[0] + 2.2} out={PR.joyAt} />
        <Caption t={t} at={PR.joyAt + .12} top={1040} size={64} chip={['Joy 🇰🇷', PINK]} text={'그리고 [영유 강사] 출신인 제가\n여러분의 [담임]이 될 거예요'} l2={PR.joyAt + 2.3} />
      </AbsoluteFill>}

      {/* 5. the goal: one minute about yourself in 4 weeks */}
      {inS(t, PR.goal) && <AbsoluteFill>
        <Paper />
        <Page t={t} at={PR.goal[0] + .1} name="Guide01" x={110} y={640} w={520} rot={-4} />
        <Page t={t} at={PR.goal[0] + 1.6} name="Guide04" x={450} y={700} w={520} rot={4} />
        <Page t={t} at={PR.goal[0] + 2.8} name="Guide04a" x={250} y={660} w={580} rot={-1} />
        <Caption t={t} at={PR.goal[0] + .1} top={330} text={'4주 뒤,\n영어로 [1분] 동안 내 이야기'} l2={PR.goal[0] + .6} aside="(알파벳만 알아도 OK)" />
      </AbsoluteFill>}

      {/* 6. 30 minutes a day, fitted into the day; homework gets a reply */}
      {inS(t, PR.day) && <AbsoluteFill>
        <Paper />
        <Page t={t} at={PR.day[0] + .1} name="Guide07" x={220} y={650} w={640} rot={-2} out={PR.day[0] + 2.1} />
        <Page t={t} at={PR.day[0] + 1.95} name="Guide08" x={220} y={650} w={640} rot={2} />
        <Caption t={t} at={PR.day[0] + .1} top={330} text={'따로 시간 안 내도 돼요\n평일 하루 [30분]'} l2={PR.day[0] + .6} out={PR.day[0] + 2.1} />
        <Caption t={t} at={PR.day[0] + 2.1} top={330} text={'숙제를 보내면\n[답장]이 와요 📩'} l2={PR.day[0] + 2.5} aside="(혼자 두지 않아요)" />
      </AbsoluteFill>}

      {/* 7. the December pre-study kit: 22 pages fan out */}
      {inS(t, PR.prep) && <AbsoluteFill>
        <Paper />
        {Array.from({length: 22}, (_, i) => { const at = PR.prep[0] + .15 + i * .1; if (t < at) return null; const k = sp(at, 13, 220);
          const last = i === 21; const col = i % 6, row = Math.floor(i / 6);
          const x = last ? 300 : 70 + col * 150 + (row % 2) * 40, y = last ? 690 : 640 + row * 150, w = last ? 480 : 300, r = last ? -2 : [-8, 5, -4, 7, -6, 3][col];
          const n = String(i + 1).padStart(2, '0');
          return <Img key={i} src={staticFile(`adult/pages/Prep${n}.png`)} style={{position: 'absolute', left: x, top: y, width: w, height: w * 1.25, borderRadius: 10, border: '4px solid #fff',
            boxShadow: '0 12px 24px rgba(20,40,70,.3)', opacity: Math.min(1, k * 1.5), transform: `translateY(${(1 - k) * 140}px) rotate(${r * k}deg) scale(${.8 + .2 * k})`}} />; })}
        {/* the cover on top once all are down */}
        <Page t={t} at={PR.prep[0] + 2.5} name="Prep01" x={250} y={680} w={580} rot={-2} />
        <Caption t={t} at={PR.prep[0] + .1} top={330} text={'첫 등원 전부터\n[12월 예습 키트] 22장 🎁'} l2={PR.prep[0] + .7} />
      </AbsoluteFill>}

      {/* 8. price as "a cup of coffee a day" (Joy: no 99,000원), then the yellow 영유 bus with 12 seats (Joy: 반은 최대 12명) */}
      {inS(t, PR.price) && <AbsoluteFill>
        <Paper />
        {t < PR.price[0] + 2.4 && (() => { const k = sp(PR.price[0] + .15, 9, 200); const o = interpolate(t, [PR.price[0] + 2.2, PR.price[0] + 2.4], [1, 0], clamp);
          return <div style={{position: 'absolute', left: 0, right: 0, top: 720, textAlign: 'center', opacity: o}}>
            {[0, 1, 2].map((j) => { const ph = ((t - PR.price[0]) * .8 + j / 3) % 1;
              return <div key={j} style={{position: 'absolute', left: 500 + (j - 1) * 50 + Math.sin(ph * 6 + j) * 12, top: 40 - ph * 140, width: 26, height: 70, borderRadius: 20,
                background: 'rgba(255,255,255,.75)', filter: 'blur(6px)', opacity: Math.sin(ph * Math.PI) * k}} />; })}
            <div style={{fontSize: 330, lineHeight: 1, fontFamily: CAP, transform: `scale(${k}) rotate(${-6 + 6 * k}deg)`}}>☕</div></div>; })()}
        <Caption t={t} at={PR.price[0] + .1} top={360} size={74} text={'하루 [커피 한 잔] 값으로\n다니는 영유'} l2={PR.price[0] + .7} out={PR.price[0] + 2.4} />
        {t >= PR.price[0] + 2.4 && (() => { const T0 = PR.price[0] + 2.4; const d = spring({frame: Math.round((t - T0) * fps), fps, config: {damping: 18, stiffness: 90, mass: 1}});
          const x = (1 - d) * -1150; const spin = x * .9;
          const wheel = (cx: number) => <g transform={`translate(${cx} 352) rotate(${spin})`}><circle r={58} fill="#2B2F36" /><circle r={30} fill="#C9CED6" />
            {[0, 60, 120].map((a) => <rect key={a} x={-4} y={-28} width={8} height={56} fill="#7D8590" transform={`rotate(${a})`} />)}</g>;
          const wins = [80, 190, 300, 410, 520, 630];
          return <>
            <Caption t={t} at={T0 + .1} top={330} size={70} text={'[150명]이 좋아한 성인 영유\n반은 [최대 12명]만'} l2={T0 + .7} />
            <svg viewBox="0 0 920 430" style={{position: 'absolute', left: 80, top: 760, width: 920, height: 430, transform: `translateX(${x}px) translateY(${Math.sin(t * 18) * (1 - d) * 4}px)`}}>
              <ellipse cx={450} cy={410} rx={420} ry={16} fill="rgba(20,40,70,.18)" />
              <rect x={20} y={40} width={800} height={300} rx={40} fill="#FFC929" />
              <path d="M820 120 Q890 130 895 200 L895 300 Q895 340 860 340 L820 340 Z" fill="#FFC929" />
              <rect x={20} y={206} width={875} height={14} fill="#2B2F36" opacity={.85} />
              <rect x={745} y={70} width={60} height={240} rx={10} fill="#FFE07A" stroke="#E0A800" strokeWidth={4} />
              <path d="M830 140 Q880 148 884 200 L830 200 Z" fill="#BFE3F7" />
              <circle cx={880} cy={275} r={13} fill="#FFF6C8" />
              {wins.map((wx) => <rect key={wx} x={wx - 30} y={70} width={100} height={110} rx={14} fill="#BFE3F7" stroke="#fff" strokeWidth={6} />)}
              {Array.from({length: 12}, (_, i) => { const wx = wins[Math.floor(i / 2)] - 30; const cx = wx + (i % 2 ? 75 : 25); const k = sp(T0 + 1.0 + i * .09, 9, 260);
                return <g key={i} transform={`translate(${cx} 142) scale(${k})`}><circle r={27} fill={PAL[i % 5]} stroke="#fff" strokeWidth={4} />
                  <text y={11} textAnchor="middle" fontFamily="Black Han Sans" fontSize={i > 8 ? 26 : 32} fill="#fff">{i + 1}</text></g>; })}
              <text x={380} y={300} textAnchor="middle" fontFamily="Black Han Sans" fontSize={68} fill={NAVY}>어른이 영유</text>
              {wheel(190)}{wheel(660)}
            </svg>
            <Caption t={t} at={T0 + 2.3} top={1300} size={50} text={'(신청이 많으면 [반을 더] 열어요)'} />
          </>; })()}
      </AbsoluteFill>}

      {/* 9. CTA over Joy's goodbye wave */}
      {inS(t, PR.cta) && <AbsoluteFill>
        {/* Joy (with her voice): "입학 안내서 보내 드릴게요! 안녕!" and her wave end the video; held on its first frame until then */}
        {(() => { const W0 = PR.cta[1] - PR.ctaClip; const v = <OffthreadVideo src={staticFile('promo/joy-cta.mp4')} muted style={{width: '100%', height: '100%', objectFit: 'cover'}} />;
          return t < W0 ? <Freeze frame={0}>{v}</Freeze> : <Sequence from={f(W0)} layout="none">{v}</Sequence>; })()}
        <Page t={t} at={PR.cta[0] + .2} name="Guide12" x={720} y={380} w={300} rot={5} out={PR.cta[1] - PR.ctaClip + 2.3} />
        <Caption t={t} at={PR.cta[0] + .1} top={1000} size={64} text={'아직 못 받으셨다면\n댓글에 ["저요"]'} l2={PR.cta[0] + .7} chip={['입학 안내서', PINK]} out={PR.cta[1] - PR.ctaClip + 2.3} />
        <Caption t={t} at={PR.cta[1] - PR.ctaClip + .06} top={1340} size={54} text={'[입학 안내서] 보내 드릴게요! 💌'} out={PR.cta[1] - PR.ctaClip + 2.3} />
        <Caption t={t} at={PR.cta[1] - PR.ctaClip + 2.36} top={1200} size={80} text={'안녕! 👋'} />
      </AbsoluteFill>}
    </AbsoluteFill>
  );
};
