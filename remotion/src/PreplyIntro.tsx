// Mark's Preply tutor intro (owner, 30 Nov 2026). Premium, landscape 1920x1080, NOT Bear & Joy branded.
// Oxford blue / cream / muted gold, Playfair Display titles + Pretendard text, slow eased motion, fine line icons.
// Mark's take is the base; for Oxford, the globe and the three countries his AI matte stands over a new background.
// Info panels sit on the right third over a soft navy gradient; subtitles at the bottom with the spoken word in gold.
// Plan: projects/2026-11-preply-intro/build_plan.py -> src/preplyintro.json. Cut: cut.py. Audio: mix.py.
import React, {useEffect, useMemo, useState} from 'react';
import {
  AbsoluteFill, Img, OffthreadVideo, Sequence, continueRender, delayRender, interpolate, staticFile,
  useCurrentFrame, useVideoConfig, Easing,
} from 'remotion';
import {geoOrthographic, geoPath, geoInterpolate, geoGraticule10} from 'd3-geo';
import {feature} from 'topojson-client';
import land110 from 'world-atlas/land-110m.json';

type Scene = {
  kind: string; a: number; b: number; bg: string; title?: string; sub?: string; coord?: string; line?: string; caps?: string; n?: number;
  cue?: number; cue2?: number; cue3?: number; cue4?: number; cues?: number[];
};
type Sub = {a: number; b: number; w: [number, number, string][]};
export type PreplyPlan = {fps: number; frames: number; duration: number; cuts: number[]; scenes: Scene[]; subtitles: Sub[]};

const NAVY = '#0A1E3C', OXF = '#002147', GOLD = '#D9B872', GOLD2 = '#F0D9A0', CREAM = '#F7F2E8';
const SERIF = 'Playfair Display', SANS = 'Pretendard';
const FONTS: [string, string, string, string?][] = [
  [SERIF, '600', 'nuFvD-vYSZviVYUb_rj3ij__anPXJzDwcbmjWBN2PKebukDQ.ttf'],
  [SERIF, '700', 'nuFvD-vYSZviVYUb_rj3ij__anPXJzDwcbmjWBN2PKeiukDQ.ttf'],
  [SERIF, '400', 'nuFRD-vYSZviVYUb_rj3ij__anPXDTnCjmHKM4nYO7KN_qiTbtY.ttf', 'italic'],
  [SERIF, '600', 'nuFRD-vYSZviVYUb_rj3ij__anPXDTnCjmHKM4nYO7KN_naUbtY.ttf', 'italic'],
  [SANS, '600', 'Pretendard-SemiBold.woff2'], [SANS, '700', 'Pretendard-Bold.woff2'], [SANS, '800', 'Pretendard-ExtraBold.woff2'],
];
const useFonts = () => {
  const [h] = useState(() => delayRender('fonts'));
  useEffect(() => {
    Promise.all(FONTS.map(([f, w, file, style]) => new FontFace(f, `url(${staticFile('fonts/' + file)})`, {weight: w, style: style ?? 'normal'}).load().then((x) => document.fonts.add(x))))
      .then(() => continueRender(h)).catch((e) => { console.error(e); continueRender(h); });
  }, [h]);
};

const clamp = {extrapolateLeft: 'clamp' as const, extrapolateRight: 'clamp' as const};
const EASE = Easing.bezier(0.22, 1, 0.36, 1);
const EASE_IO = Easing.bezier(0.65, 0, 0.35, 1);
/** 0→1 eased reveal that starts at time t (seconds, scene-local) */
const rv = (f: number, fps: number, t: number, dur = 0.7) => interpolate(f, [t * fps, (t + dur) * fps], [0, 1], {...clamp, easing: EASE});
const SHADOW = '0 2px 24px rgba(0,10,30,.55)';

// ── text atoms ──
const Caps: React.FC<{p: number; children: React.ReactNode; color?: string; size?: number}> = ({p, children, color = GOLD, size = 19}) => (
  <div style={{fontFamily: SANS, fontWeight: 700, fontSize: size, letterSpacing: '0.32em', textTransform: 'uppercase', color,
    opacity: p, transform: `translateY(${(1 - p) * 14}px)`, textShadow: SHADOW}}>{children}</div>
);
/** a line that rises out of a mask */
const Rise: React.FC<{p: number; children: React.ReactNode; style?: React.CSSProperties}> = ({p, children, style}) => (
  <div style={{overflow: 'hidden', paddingBottom: '0.12em', marginBottom: '-0.12em'}}>
    <div style={{transform: `translateY(${(1 - p) * 105}%)`, opacity: 0.2 + 0.8 * p, ...style}}>{children}</div>
  </div>
);
const Hair: React.FC<{p: number; w?: number}> = ({p, w = 120}) => (
  <div style={{height: 2, width: w * p, background: `linear-gradient(90deg, ${GOLD}, ${GOLD2})`, margin: '26px 0', boxShadow: '0 0 12px rgba(217,184,114,.5)'}} />
);
const Title: React.FC<{p: number; size?: number; italic?: boolean; color?: string; children: React.ReactNode}> = ({p, size = 96, italic, color = CREAM, children}) => (
  <Rise p={p} style={{fontFamily: SERIF, fontWeight: italic ? 400 : 600, fontStyle: italic ? 'italic' : 'normal', fontSize: size, lineHeight: 1.08, color, textShadow: SHADOW, letterSpacing: '-0.01em'}}>{children}</Rise>
);
const Body: React.FC<{p: number; size?: number; children: React.ReactNode; style?: React.CSSProperties}> = ({p, size = 30, children, style}) => (
  <div style={{fontFamily: SANS, fontWeight: 600, fontSize: size, color: 'rgba(247,242,232,.86)', lineHeight: 1.4, opacity: p, transform: `translateY(${(1 - p) * 12}px)`, textShadow: SHADOW, ...style}}>{children}</div>
);

// ── fine line icons (stroke = gold) ──
const Icon: React.FC<{d: string[]; size?: number; p?: number}> = ({d, size = 54, p = 1}) => (
  <svg width={size} height={size} viewBox="0 0 48 48" fill="none" stroke={GOLD} strokeWidth={2} strokeLinecap="round" strokeLinejoin="round" style={{filter: 'drop-shadow(0 0 6px rgba(217,184,114,.35))', flexShrink: 0}}>
    {d.map((x, i) => <path key={i} d={x} pathLength={1} strokeDasharray={1} strokeDashoffset={1 - p} />)}
  </svg>
);
const IC = {
  cap: ['M4 18 L24 9 L44 18 L24 27 Z', 'M12 22 V32 C16 36 32 36 36 32 V22', 'M44 18 V30'],
  cert: ['M8 8 H40 V32 H8 Z', 'M14 16 H34', 'M14 22 H28', 'M30 30 m-5 0 a5 5 0 1 0 10 0 a5 5 0 1 0 -10 0', 'M27 34 L25 42 L30 39 L35 42 L33 34'],
  pin: ['M24 44 C24 44 10 28 10 19 A14 14 0 0 1 38 19 C38 28 24 44 24 44 Z', 'M24 19 m-5 0 a5 5 0 1 0 10 0 a5 5 0 1 0 -10 0'],
  ball: ['M24 24 m-18 0 a18 18 0 1 0 36 0 a18 18 0 1 0 -36 0', 'M24 15 L32 21 L29 31 L19 31 L16 21 Z', 'M24 6 V15 M32 21 L41 18 M29 31 L35 39 M19 31 L13 39 M16 21 L7 18'],
  paw: ['M24 40 C16 40 13 34 17 30 C20 27 22 25 24 25 C26 25 28 27 31 30 C35 34 32 40 24 40 Z', 'M14 22 m-4 0 a4 5 0 1 0 8 0 a4 5 0 1 0 -8 0', 'M34 22 m-4 0 a4 5 0 1 0 8 0 a4 5 0 1 0 -8 0', 'M20 13 m-4 0 a4 5 0 1 0 8 0 a4 5 0 1 0 -8 0', 'M28 13 m-4 0 a4 5 0 1 0 8 0 a4 5 0 1 0 -8 0'],
};

// ── right-hand panel: navy gradient + content column ──
const PANEL_X = 1190;
const END_CARD = {x: 110, y: 150, w: 860, h: 740, r: 26}; // Mark's video shrinks into this card for the end CTA
const Panel: React.FC<{p: number; children: React.ReactNode; top?: number; strength?: number}> = ({p, children, top = 0, strength = 0.9}) => (
  <>
    <AbsoluteFill style={{background: `linear-gradient(270deg, rgba(4,16,36,${strength}) 0%, rgba(4,16,36,${strength * 0.8}) 28%, rgba(4,16,36,0) 58%)`, opacity: p}} />
    <div style={{position: 'absolute', left: PANEL_X, top: 0, bottom: 0, width: 660, display: 'flex', flexDirection: 'column', justifyContent: 'center', marginTop: top - 40}}>{children}</div>
  </>
);
/** scene-level fade so panels leave as gracefully as they arrive */
const useOut = (s: Scene, fps: number, f: number) => interpolate(f, [(s.b - s.a) * fps - 10, (s.b - s.a) * fps], [1, 0], clamp);

// ── globe ──
const LAND = feature(land110 as any, (land110 as any).objects.land) as any;
const OXFORD: [number, number] = [-1.2577, 51.752], TOKYO: [number, number] = [139.69, 35.69], SEOUL: [number, number] = [126.98, 37.57], BANGKOK: [number, number] = [100.5, 13.75];
const Globe: React.FC<{f: number; fps: number; len: number}> = ({f, fps, len}) => {
  const t = f / fps;
  const k = interpolate(t, [0.2, len * 0.75], [0, 1], {...clamp, easing: EASE_IO});
  const lon = interpolate(k, [0, 1], [-OXFORD[0] + 10, -115]), lat = interpolate(k, [0, 1], [-OXFORD[1] + 12, -28]);
  const R = 380, CX = 1440, CY = 540;
  const proj = geoOrthographic().scale(R).translate([CX, CY]).rotate([lon, lat]).clipAngle(90);
  const path = geoPath(proj);
  const grat = path(geoGraticule10()) || '';
  const arcs = [TOKYO, SEOUL, BANGKOK].map((dst, i) => {
    const ip = geoInterpolate(OXFORD, dst);
    const p = interpolate(t, [0.9 + i * 0.45, 2.0 + i * 0.45], [0, 1], {...clamp, easing: EASE_IO});
    const pts = Array.from({length: 48}).map((_, j) => ip((j / 47) * p));
    return {d: path({type: 'LineString', coordinates: pts} as any) || '', p, dst};
  });
  const vis = (c: [number, number]) => {
    const r = proj.rotate(); const d = Math.acos(Math.sin(c[1] * Math.PI / 180) * Math.sin(-r[1] * Math.PI / 180) + Math.cos(c[1] * Math.PI / 180) * Math.cos(-r[1] * Math.PI / 180) * Math.cos((c[0] + r[0]) * Math.PI / 180));
    return d < Math.PI / 2 - 0.05;
  };
  const dot = (c: [number, number], p: number, label: string, key: string, dx = 16, dy = -14) => {
    if (!vis(c) || p <= 0) return null;
    const [x, y] = proj(c)!;
    const ring = (t * 1.2) % 1;
    return (
      <g key={key} opacity={p}>
        <circle cx={x} cy={y} r={6 + ring * 22} fill="none" stroke={GOLD} strokeWidth={1.5} opacity={1 - ring} />
        <circle cx={x} cy={y} r={6} fill={GOLD2} />
        <text x={x + dx} y={y + dy} fill={CREAM} fontFamily={SANS} fontWeight={700} fontSize={19} letterSpacing="0.22em">{label}</text>
      </g>
    );
  };
  return (
    <svg width={1920} height={1080} style={{position: 'absolute', inset: 0}}>
      <defs>
        <radialGradient id="gl" cx="38%" cy="32%" r="75%">
          <stop offset="0%" stopColor="#1B3A66" /><stop offset="60%" stopColor="#0C2448" /><stop offset="100%" stopColor="#06142C" />
        </radialGradient>
        <radialGradient id="halo" cx="50%" cy="50%" r="50%">
          <stop offset="70%" stopColor="rgba(217,184,114,0)" /><stop offset="86%" stopColor="rgba(217,184,114,.18)" /><stop offset="100%" stopColor="rgba(217,184,114,0)" />
        </radialGradient>
      </defs>
      <circle cx={CX} cy={CY} r={R * 1.18} fill="url(#halo)" />
      <circle cx={CX} cy={CY} r={R} fill="url(#gl)" stroke="rgba(217,184,114,.55)" strokeWidth={1.5} />
      <path d={grat} fill="none" stroke="rgba(247,242,232,.08)" strokeWidth={1} />
      <path d={path(LAND) || ''} fill="rgba(247,242,232,.16)" stroke="rgba(240,217,160,.55)" strokeWidth={1} />
      {arcs.map((a, i) => <path key={i} d={a.d} fill="none" stroke={GOLD2} strokeWidth={2.5} strokeLinecap="round" style={{filter: 'drop-shadow(0 0 6px rgba(240,217,160,.8))'}} />)}
      {dot(OXFORD, 1, 'OXFORD', 'o', -126, -14)}
      {dot(TOKYO, arcs[0].p >= 1 ? 1 : 0, 'JAPAN', 't', 16, -6)}
      {dot(SEOUL, arcs[1].p >= 1 ? 1 : 0, 'KOREA', 's', -112, -16)}
      {dot(BANGKOK, arcs[2].p >= 1 ? 1 : 0, 'THAILAND', 'b', -150, 6)}
    </svg>
  );
};

// ── backgrounds behind the cut-out ──
const PhotoBg: React.FC<{src: string; len: number; fps: number; dir?: number}> = ({src, len, fps, dir = 1}) => {
  const f = useCurrentFrame();
  const z = interpolate(f, [0, len * fps], [1.06, 1.14]);
  const x = interpolate(f, [0, len * fps], [0, -30 * dir]);
  return (
    <AbsoluteFill style={{overflow: 'hidden', background: NAVY}}>
      <Img src={staticFile('preply/' + src)} style={{position: 'absolute', inset: 0, width: 1920, height: 1080, objectFit: 'cover', transform: `translateX(${x}px) scale(${z})`, filter: 'blur(1.5px) brightness(.78) saturate(1.05) contrast(1.04)'}} />
      <AbsoluteFill style={{background: 'radial-gradient(ellipse at 35% 60%, rgba(0,0,0,0) 30%, rgba(4,14,32,.55) 100%)'}} />
    </AbsoluteFill>
  );
};

// ── the scenes' foreground content ──
const SceneFx: React.FC<{s: Scene}> = ({s}) => {
  const f = useCurrentFrame(), {fps} = useVideoConfig();
  const out = useOut(s, fps, f);
  const L = (t?: number) => (t ?? s.a) - s.a; // absolute cue -> scene-local seconds
  const len = s.b - s.a;
  const R = (t: number, d = 0.7) => rv(f, fps, t, d);
  switch (s.kind) {
    case 'title': {
      const p0 = R(0.25);
      return (
        <div style={{opacity: out}}>
          <Panel p={p0}>
            <Caps p={R(0.3)}>British English Tutor</Caps>
            <div style={{height: 18}} />
            <Title p={R(0.45, 0.9)} size={132}>Mark T.</Title>
            <Hair p={R(0.9, 0.9)} w={140} />
            <Body p={R(1.2)}>Oxford-born · 15+ years teaching</Body>
            <Body p={R(1.45)}>Beginners to advanced</Body>
          </Panel>
        </div>
      );
    }
    case 'place': {
      return (
        <div style={{opacity: out}}>
          <Panel p={R(0)} strength={0.75}>
            <div style={{transform: `translateY(${(1 - R(L(s.cue) - 0.6, 0.6)) * -30}px)`, opacity: R(L(s.cue) - 0.6, 0.4)}}><Icon d={IC.pin} size={64} p={R(L(s.cue) - 0.4, 0.9)} /></div>
            <div style={{height: 18}} />
            <Caps p={R(L(s.cue2) - 0.2)}>{s.sub}</Caps>
            <div style={{height: 10}} />
            <Title p={R(L(s.cue) - 0.1, 0.9)} size={128}>{s.title}</Title>
            <Hair p={R(L(s.cue) + 0.3, 1)} w={140} />
            <Body p={R(L(s.cue) + 0.5)} size={22} style={{letterSpacing: '0.18em', color: 'rgba(240,217,160,.85)'}}>{s.coord}</Body>
          </Panel>
        </div>
      );
    }
    case 'years': {
      const c = L(s.cue);
      const n = Math.round(interpolate(f, [(c - 1.6) * fps, (c + 0.1) * fps], [0, 15], {...clamp, easing: Easing.out(Easing.cubic)}));
      return (
        <div style={{opacity: out}}>
          <Panel p={R(0)}>
            <Caps p={R(0.2)}>Teaching English</Caps>
            <div style={{fontFamily: SERIF, fontWeight: 600, fontSize: 250, lineHeight: 1, color: GOLD2, textShadow: '0 4px 40px rgba(217,184,114,.35)', opacity: R(0.3), fontVariantNumeric: 'tabular-nums', marginTop: 10}}>
              {n}<span style={{opacity: R(c, 0.4), color: GOLD}}>+</span>
            </div>
            <Title p={R(c + 0.1)} size={64} italic>years of passion</Title>
          </Panel>
        </div>
      );
    }
    case 'globe': {
      const p = R(0, 0.6);
      return (
        <AbsoluteFill style={{opacity: Math.min(p, 1)}}>
          <div style={{position: 'absolute', left: PANEL_X + 30, top: 70}}><Caps p={R(0.3)}>The journey</Caps></div>
        </AbsoluteFill>
      );
    }
    case 'country': {
      return (
        <div style={{position: 'absolute', right: 110, bottom: 210, textAlign: 'right', opacity: out}}>
          <Caps p={R(0, 0.5)}>{`0${s.n} / 03 · Taught in`}</Caps>
          <div style={{height: 10}} />
          <Title p={R(0.05, 0.6)} size={112}>{s.title}</Title>
          <div style={{display: 'flex', justifyContent: 'flex-end'}}><Hair p={R(0.2, 0.7)} w={120} /></div>
        </div>
      );
    }
    case 'creds': {
      const card = (p: number, icon: string[], t: string, sub: string) => (
        <div style={{display: 'flex', gap: 26, alignItems: 'center', padding: '28px 34px', borderRadius: 18, background: 'rgba(6,20,44,.74)', border: '1px solid rgba(217,184,114,.55)',
          boxShadow: '0 20px 50px rgba(0,0,0,.35)', opacity: p, transform: `translateX(${(1 - p) * 60}px)`, width: 600}}>
          <Icon d={icon} size={64} p={p} />
          <div>
            <div style={{fontFamily: SERIF, fontWeight: 600, fontSize: 40, color: CREAM, lineHeight: 1.12}}>{t}</div>
            <div style={{fontFamily: SANS, fontWeight: 600, fontSize: 22, color: 'rgba(247,242,232,.74)', marginTop: 6}}>{sub}</div>
          </div>
        </div>
      );
      return (
        <div style={{opacity: out}}>
          <Panel p={R(0)}>
            <Caps p={R(0.1)}>Qualifications</Caps>
            <div style={{height: 30}} />
            {card(R(L(s.cue), 0.8), IC.cap, "Bachelor's Degree", 'English & Drama')}
            <div style={{height: 24}} />
            {card(R(L(s.cue2), 0.8), IC.cert, 'TEFL Certified', 'Teaching English as a Foreign Language')}
          </Panel>
        </div>
      );
    }
    case 'approach': {
      const [a, b, c] = s.cues!.map(L);
      return (
        <div style={{opacity: out}}>
          <Panel p={R(0)}>
            <Caps p={R(0.2)}>My approach</Caps>
            <div style={{height: 22}} />
            <Title p={R(a - 0.1)} size={92}>Dynamic.</Title>
            <Title p={R(b - 0.1)} size={92}>Interactive.</Title>
            <Title p={R(c - 0.1, 0.9)} size={92} italic color={GOLD2}>Tailored to you.</Title>
          </Panel>
        </div>
      );
    }
    case 'levels': {
      const [a, b, g] = [L(s.cue), L(s.cue2), L(s.cue3)];
      const lv = ['A1', 'A2', 'B1', 'B2', 'C1', 'C2'];
      return (
        <div style={{opacity: out}}>
          <Panel p={R(0)}>
            <Caps p={R(0.2)}>Every level welcome</Caps>
            <div style={{height: 34}} />
            <div style={{display: 'flex', gap: 10}}>
              {lv.map((x, i) => {
                const on = R(a - 0.3 + (b + 0.3 - a) * (i / 5), 0.45);
                const base = R(0.4 + i * 0.06, 0.5);
                return (
                  <div key={x} style={{width: 90, height: 60 + i * 22, alignSelf: 'flex-end', borderRadius: 10, border: `1px solid rgba(217,184,114,${0.35 + 0.65 * on})`,
                    background: `linear-gradient(180deg, rgba(240,217,160,${0.9 * on}), rgba(217,184,114,${0.75 * on}))`, opacity: base, transform: `translateY(${(1 - base) * 20}px)`,
                    display: 'flex', alignItems: 'flex-end', justifyContent: 'center', paddingBottom: 10, boxShadow: on > 0.5 ? '0 0 24px rgba(217,184,114,.35)' : 'none'}}>
                    <span style={{fontFamily: SANS, fontWeight: 800, fontSize: 22, color: on > 0.5 ? NAVY : CREAM, letterSpacing: '0.05em'}}>{x}</span>
                  </div>
                );
              })}
            </div>
            <div style={{display: 'flex', justifyContent: 'space-between', width: 590, marginTop: 14}}>
              <Body p={R(a)} size={22}>Beginner</Body><Body p={R(b)} size={22}>Advanced</Body>
            </div>
            <div style={{height: 34}} />
            <Title p={R(g - 0.1, 0.9)} size={58} italic color={GOLD2}>Whatever your goals.</Title>
          </Panel>
        </div>
      );
    }
    case 'pair': {
      const [a, b] = s.cues!.map(L);
      return (
        <div style={{opacity: out}}>
          <Panel p={R(a - 0.6)} strength={0.7}>
            <Title p={R(a - 0.15)} size={96}>Enjoyable</Title>
            <Title p={R(b - 0.25)} size={70} italic color={GOLD2}>&amp; effective.</Title>
          </Panel>
        </div>
      );
    }
    case 'method': {
      const [a, b] = s.cues!.map(L);
      const m = R(b + 0.4, 1.1);
      const cx = 1500, r = 172, gap = interpolate(m, [0, 1], [196, 140]);
      const circ = (x: number, p: number, l1: string, l2: string) => (
        <div style={{position: 'absolute', left: x - r, top: 560 - r, width: r * 2, height: r * 2, borderRadius: '50%', border: `2px solid ${GOLD}`, opacity: p,
          transform: `scale(${0.85 + 0.15 * p})`, background: 'rgba(6,20,44,.45)', display: 'flex', alignItems: 'center', justifyContent: 'center', textAlign: 'center',
          boxShadow: '0 0 30px rgba(217,184,114,.18)'}}>
          <div style={{fontFamily: SERIF, fontWeight: 600, fontSize: 27, color: CREAM, lineHeight: 1.15, textShadow: SHADOW}}>{l1}<br />{l2}</div>
        </div>
      );
      return (
        <div style={{opacity: out}}>
          <Panel p={R(0)}>{null}</Panel>
          <div style={{position: 'absolute', left: PANEL_X, top: 250}}><Caps p={R(0.3)}>My teaching method</Caps></div>
          {circ(cx - gap, R(a - 0.2, 0.8), 'Practical', 'communication')}
          {circ(cx + gap, R(b - 0.2, 0.8), 'Cultural', 'insight')}
          <div style={{position: 'absolute', left: cx - 30, top: 530, width: 60, height: 60, borderRadius: '50%', background: `radial-gradient(circle, ${GOLD2}, rgba(217,184,114,0) 70%)`, opacity: m * 0.9}} />
          <div style={{position: 'absolute', left: PANEL_X, top: 790, width: 600, textAlign: 'center'}}><Title p={R(b + 0.25, 0.7)} size={46} italic color={GOLD2}>English for real life</Title></div>
        </div>
      );
    }
    case 'life': {
      const [a, b, c] = s.cues!.map(L);
      const chip = (p: number, icon: string[], t: string) => (
        <div style={{display: 'inline-flex', alignItems: 'center', gap: 16, padding: '12px 26px 12px 16px', borderRadius: 999, border: '1px solid rgba(217,184,114,.6)',
          background: 'rgba(6,20,44,.55)', opacity: p, transform: `translateY(${(1 - p) * 16}px)`, marginRight: 14}}>
          <Icon d={icon} size={40} p={p} /><span style={{fontFamily: SANS, fontWeight: 700, fontSize: 24, color: CREAM, letterSpacing: '0.04em'}}>{t}</span>
        </div>
      );
      const ph = R(b - 0.2, 0.9);
      return (
        <div style={{opacity: out}}>
          <Panel p={R(0)}>
            <Caps p={R(0.2)}>Outside the classroom</Caps>
            <div style={{height: 26}} />
            <div>{chip(R(a - 0.2), IC.ball, 'Sports')}{chip(R(b - 0.2), IC.paw, 'Dog walks')}</div>
            <div style={{height: 34}} />
            <div style={{width: 520, height: 330, padding: 10, background: CREAM, borderRadius: 6, boxShadow: '0 30px 60px rgba(0,0,0,.45)',
              transform: `rotate(${-2.5 + (1 - ph) * -6}deg) translateY(${(1 - ph) * 50}px)`, opacity: ph}}>
              <Img src={staticFile('preply/photos/dog.jpg')} style={{width: '100%', height: '100%', objectFit: 'cover', objectPosition: '50% 35%', borderRadius: 3}} />
            </div>
            <div style={{height: 26}} />
            <Title p={R(c - 0.1)} size={50} italic color={GOLD2}>Two golden retrievers</Title>
          </Panel>
        </div>
      );
    }
    case 'plain': {
      const c = L(s.cue);
      return (
        <div style={{opacity: out}}>
          <Panel p={R(c - 0.5)} strength={0.7}>
            <Caps p={R(c - 0.2)}>{s.caps}</Caps>
            <div style={{height: 18}} />
            <Title p={R(c, 0.9)} size={72} italic>{s.line!.split('|')[0]}</Title>
            <Title p={R(c + 0.25, 0.9)} size={72} italic color={GOLD2}>{s.line!.split('|')[1]}</Title>
          </Panel>
        </div>
      );
    }
    case 'checklist': {
      const items = ['Pronunciation', 'Grammar', 'Exam preparation'];
      return (
        <div style={{opacity: out}}>
          <Panel p={R(0)}>
            <Caps p={R(0.3)}>Whatever you need</Caps>
            <div style={{height: 30}} />
            {items.map((t, i) => {
              const p = R(L(s.cues![i]) - 0.15, 0.7);
              return (
                <div key={t} style={{display: 'flex', alignItems: 'center', gap: 24, marginBottom: 26, opacity: 0.25 + 0.75 * p}}>
                  <svg width={52} height={52} viewBox="0 0 52 52">
                    <circle cx={26} cy={26} r={24} fill={`rgba(217,184,114,${0.95 * p})`} stroke={GOLD} strokeWidth={2} />
                    <path d="M15 27 L23 35 L38 18" fill="none" stroke={NAVY} strokeWidth={4} strokeLinecap="round" strokeLinejoin="round" pathLength={1} strokeDasharray={1} strokeDashoffset={1 - R(L(s.cues![i]) + 0.1, 0.5)} />
                  </svg>
                  <div style={{fontFamily: SERIF, fontWeight: 600, fontSize: 60, color: CREAM, textShadow: SHADOW, transform: `translateX(${(1 - p) * 20}px)`}}>{t}</div>
                </div>
              );
            })}
            <div style={{height: 8}} />
            <Title p={R(L(s.cue4) - 0.2, 0.9)} size={50} italic color={GOLD2}>I&apos;ve got you covered.</Title>
          </Panel>
        </div>
      );
    }
    case 'steps': {
      const a = L(s.cue), b = L(s.cue2);
      const N = 5, W = 110, H = 64, X0 = PANEL_X + 20, Y0 = 760;
      const pts: string[] = [];
      for (let i = 0; i < N; i++) pts.push(`L ${X0 + i * W} ${Y0 - i * H} L ${X0 + (i + 1) * W} ${Y0 - i * H}`);
      const d = `M ${X0} ${Y0 + 2} ` + pts.join(' ').slice(1);
      const draw = interpolate(f, [(a - 1.2) * fps, (a + 1.6) * fps], [0, 1], {...clamp, easing: EASE_IO});
      const step = Math.min(N - 1, Math.floor(draw * N));
      const dotX = X0 + step * W + W / 2, dotY = Y0 - step * H - 16;
      return (
        <div style={{opacity: out}}>
          <Panel p={R(0)}>{null}</Panel>
          <div style={{position: 'absolute', left: PANEL_X, top: 200}}>
            <Caps p={R(0.2)}>Together</Caps><div style={{height: 14}} />
            <Title p={R(a - 0.2, 0.9)} size={84}>Step by step.</Title>
          </div>
          <svg width={1920} height={1080} style={{position: 'absolute', inset: 0}}>
            <path d={d} fill="none" stroke={GOLD} strokeWidth={3} strokeLinecap="round" strokeLinejoin="round" pathLength={1} strokeDasharray={1} strokeDashoffset={1 - draw} style={{filter: 'drop-shadow(0 0 8px rgba(217,184,114,.5))'}} />
            {draw > 0.02 && <circle cx={dotX} cy={dotY} r={11} fill={GOLD2} style={{filter: 'drop-shadow(0 0 10px rgba(240,217,160,.9))'}} />}
          </svg>
          <div style={{position: 'absolute', left: PANEL_X, top: 820, width: 640}}><Body p={R(b - 0.2)} size={30}>Tools &amp; strategies to succeed</Body></div>
        </div>
      );
    }
    case 'cta': {
      const a = L(s.cue), b = L(s.cue2);
      const bounce = f / fps > b ? Math.abs(Math.sin((f / fps - b) * Math.PI * 2.2)) * 18 : 0;
      const pulse = f / fps > b ? ((f / fps - b) * 1.1) % 1 : 0;
      const p = R(a - 0.3, 0.9);
      return (
        <div style={{opacity: out}}>
          <Panel p={p}>
            <Caps p={R(a - 0.2)}>Ready when you are</Caps>
            <div style={{height: 18}} />
            <Title p={R(a, 0.9)} size={92}>Book a</Title>
            <Title p={R(a + 0.2, 0.9)} size={92} italic color={GOLD2}>trial lesson.</Title>
            <div style={{height: 46}} />
            <div style={{position: 'relative', width: 96, height: 96, opacity: R(b - 0.4, 0.6), transform: `translateY(${bounce}px)`}}>
              <div style={{position: 'absolute', inset: 0, borderRadius: '50%', border: `2px solid ${GOLD}`, transform: `scale(${1 + pulse * 0.7})`, opacity: f / fps > b ? 1 - pulse : 0}} />
              <div style={{position: 'absolute', inset: 0, borderRadius: '50%', background: `linear-gradient(180deg, ${GOLD2}, ${GOLD})`, display: 'flex', alignItems: 'center', justifyContent: 'center', boxShadow: '0 10px 30px rgba(217,184,114,.4)'}}>
                <svg width={44} height={44} viewBox="0 0 44 44"><path d="M22 8 V34 M10 23 L22 35 L34 23" fill="none" stroke={NAVY} strokeWidth={4} strokeLinecap="round" strokeLinejoin="round" /></svg>
              </div>
            </div>
          </Panel>
        </div>
      );
    }
    case 'outro': {
      const c = L(s.cue);
      return (
        <>
          <Panel p={R(c - 0.8)} strength={0.8}>
            <Title p={R(c - 0.5, 0.9)} size={96} italic>See you</Title>
            <Title p={R(c - 0.3, 0.9)} size={96} italic color={GOLD2}>in class.</Title>
            <Hair p={R(c, 0.9)} w={140} />
            <Caps p={R(c + 0.2)}>Mark T. · British English Tutor</Caps>
          </Panel>
        </>
      );
    }
    case 'endcard': {
      const b = L(s.cue);
      const bounce = f / fps > b ? Math.abs(Math.sin((f / fps - b) * Math.PI * 1.6)) * 16 : 0;
      const pulse = f / fps > b ? ((f / fps - b) * 0.9) % 1 : 0;
      const chip = (p: number, t: string) => (
        <div style={{display: 'inline-block', padding: '10px 20px', borderRadius: 999, border: '1px solid rgba(217,184,114,.7)', background: 'rgba(217,184,114,.08)',
          fontFamily: SANS, fontWeight: 700, fontSize: 22, color: CREAM, letterSpacing: '0.02em', marginRight: 10, whiteSpace: 'nowrap',
          opacity: p, transform: `translateY(${(1 - p) * 14}px)`}}>{t}</div>
      );
      return (
        <>
          <div style={{position: 'absolute', left: END_CARD.x + 28, top: END_CARD.y + END_CARD.h - 74, opacity: R(0.9)}}>
            <div style={{fontFamily: SERIF, fontWeight: 600, fontSize: 30, color: CREAM, textShadow: SHADOW}}>Mark T. <span style={{fontFamily: SANS, fontWeight: 700, fontSize: 15, letterSpacing: '0.28em', color: GOLD, marginLeft: 10}}>BRITISH ENGLISH TUTOR</span></div>
          </div>
          <div style={{position: 'absolute', left: 1040, top: 0, bottom: 0, width: 800, display: 'flex', flexDirection: 'column', justifyContent: 'center', marginTop: -50}}>
            <Caps p={R(0.5)}>Ready when you are</Caps>
            <div style={{height: 18}} />
            <Title p={R(0.65, 0.9)} size={80}>Book a 25-minute</Title>
            <Title p={R(0.85, 0.9)} size={80} italic color={GOLD2}>trial lesson.</Title>
            <div style={{height: 20}} />
            <Body p={R(1.4)} size={32}>Let&apos;s see how I can help you.</Body>
            <Hair p={R(1.6, 0.9)} w={140} />
            <div style={{whiteSpace: 'nowrap'}}>{chip(R(2.0), 'IELTS preparation')}{chip(R(2.2), 'Business English')}{chip(R(2.4), 'Accent coaching')}</div>
            <div style={{height: 26}} />
            <div style={{display: 'flex', alignItems: 'center', gap: 22, opacity: R(Math.min(b, 2.6) - 0.3, 0.6)}}>
              <div style={{position: 'relative', width: 78, height: 78, transform: `translateY(${bounce}px)`}}>
                <div style={{position: 'absolute', inset: 0, borderRadius: '50%', border: `2px solid ${GOLD}`, transform: `scale(${1 + pulse * 0.7})`, opacity: f / fps > b ? 1 - pulse : 0}} />
                <div style={{position: 'absolute', inset: 0, borderRadius: '50%', background: `linear-gradient(180deg, ${GOLD2}, ${GOLD})`, display: 'flex', alignItems: 'center', justifyContent: 'center', boxShadow: '0 10px 30px rgba(217,184,114,.4)'}}>
                  <svg width={36} height={36} viewBox="0 0 44 44"><path d="M22 8 V34 M10 23 L22 35 L34 23" fill="none" stroke={NAVY} strokeWidth={4} strokeLinecap="round" strokeLinejoin="round" /></svg>
                </div>
              </div>
              <div style={{fontFamily: SANS, fontWeight: 700, fontSize: 24, color: 'rgba(247,242,232,.9)', letterSpacing: '0.04em'}}>Book with the button below</div>
            </div>
          </div>
        </>
      );
    }
    default:
      return null;
  }
};

// ── subtitles: one phrase at a time, spoken word in gold ──
const Subtitles: React.FC<{subs: Sub[]}> = ({subs}) => {
  const f = useCurrentFrame(), {fps} = useVideoConfig(), t = f / fps;
  const s = subs.find((x) => t >= x.a && t < x.b);
  if (!s) return null;
  const o = interpolate(t, [s.a, s.a + 0.12, s.b - 0.1, s.b], [0, 1, 1, 0], clamp);
  return (
    <div style={{position: 'absolute', left: 0, right: 0, bottom: 64, display: 'flex', justifyContent: 'center', opacity: o}}>
      <div style={{maxWidth: 1240, textAlign: 'center', fontFamily: SANS, fontWeight: 700, fontSize: 40, lineHeight: 1.3, padding: '10px 26px', borderRadius: 12,
        background: 'rgba(4,14,32,.46)', letterSpacing: '0.005em'}}>
        {s.w.map(([a, , w], i) => {
          const cur = s.w.reduce((k, x, j) => (t >= x[0] - 0.04 ? j : k), -1);
          const on = i === cur;
          return <span key={i} style={{color: on ? GOLD2 : CREAM, textShadow: '0 2px 10px rgba(0,0,0,.6)'}}>{w}{i < s.w.length - 1 ? ' ' : ''}</span>;
        })}
      </div>
    </div>
  );
};

export const PreplyIntro: React.FC<{plan: PreplyPlan; subtitles?: boolean}> = ({plan, subtitles = true}) => {
  useFonts();
  const f = useCurrentFrame(), {fps} = useVideoConfig(), t = f / fps;

  // cut-out amount: 1 while a non-footage background is showing (merged runs, 12-frame ramps)
  const runs = useMemo(() => {
    const r: [number, number][] = [];
    for (const s of plan.scenes) {
      if (s.bg === 'porch') continue;
      if (r.length && Math.abs(r[r.length - 1][1] - s.a) < 0.05) r[r.length - 1][1] = s.b; else r.push([s.a, s.b]);
    }
    return r;
  }, [plan]);
  const cut = Math.max(0, ...runs.map(([a, b]) => interpolate(t, [a - 0.2, a + 0.2, b - 0.2, b + 0.2], [0, 1, 1, 0], clamp)));

  // jump-cut framing: alternate 100% / 105% per cut segment, plus a very slow drift
  let seg = 0;
  for (let i = 0; i < plan.cuts.length; i++) if (t >= plan.cuts[i]) seg = i;
  const zoom = (seg % 2 ? 1.05 : 1.0) + 0.012 * Math.sin(t / 7);
  const camera: React.CSSProperties = {position: 'absolute', inset: 0, transform: `scale(${zoom})`, transformOrigin: '36% 30%'};
  // end card: the footage frame morphs into a rounded card on the left over Oxford blue
  const endS = plan.scenes.find((x) => x.kind === 'endcard');
  const ek = endS ? interpolate(t, [endS.a, endS.a + 0.8], [0, 1], {...clamp, easing: EASE_IO}) : 0;
  const C = END_CARD, vs = 0.72;                       // video scale inside the card (1382x778), face centred
  const box = {left: C.x * ek, top: C.y * ek, width: 1920 + (C.w - 1920) * ek, height: 1080 + (C.h - 1080) * ek};
  const inner = {x: (C.w / 2 - 0.40 * 1920 * vs) * ek, y: ((C.h - 1080 * vs) / 2) * ek, s: 1 + (vs - 1) * ek};
  const GRADE = 'contrast(1.06) saturate(0.94) brightness(1.02)';

  return (
    <AbsoluteFill style={{background: NAVY}}>
      {ek > 0 && <AbsoluteFill style={{background: `radial-gradient(ellipse at 70% 45%, #10305C 0%, ${OXF} 45%, #020D20 100%)`, opacity: ek}} />}
      <div style={{position: 'absolute', ...box, overflow: 'hidden', borderRadius: C.r * ek, boxShadow: ek > 0 ? `0 30px 80px rgba(0,0,0,${0.5 * ek})` : 'none',
        outline: ek > 0 ? `1px solid rgba(217,184,114,${0.7 * ek})` : 'none'}}>
        <div style={{position: 'absolute', left: inner.x, top: inner.y, width: 1920, height: 1080, transform: `scale(${inner.s})`, transformOrigin: '0 0'}}>
          <div style={camera}>
            <OffthreadVideo src={staticFile('preply/cut.mp4')} muted style={{width: 1920, height: 1080, filter: GRADE}} />
          </div>
        </div>
        {ek > 0 && <AbsoluteFill style={{background: 'linear-gradient(180deg, rgba(0,0,0,0) 70%, rgba(2,10,26,.75) 100%)', opacity: ek}} />}
      </div>
      {plan.scenes.map((s, i) => s.bg === 'porch' ? null : (
        <Sequence key={'bg' + i} from={Math.round((s.a - 0.25) * fps)} durationInFrames={Math.round((s.b - s.a + 0.5) * fps)}>
          <BgLayer s={s} cut={cut} />
        </Sequence>
      ))}
      {cut > 0.001 && (
        <div style={camera}>
          <OffthreadVideo src={staticFile('preply/matte.webm')} transparent muted style={{width: 1920, height: 1080, filter: `${GRADE} drop-shadow(0 18px 40px rgba(0,0,0,.45))`}} />
        </div>
      )}
      <AbsoluteFill style={{background: 'radial-gradient(ellipse at 40% 45%, rgba(0,0,0,0) 55%, rgba(2,10,26,.42) 100%)', pointerEvents: 'none', opacity: 1 - ek}} />
      {plan.scenes.map((s, i) => (
        <Sequence key={'fx' + i} from={Math.round(s.a * fps)} durationInFrames={Math.max(1, Math.round((s.b - s.a) * fps))}>
          <SceneFx s={s} />
        </Sequence>
      ))}
      {subtitles && <Subtitles subs={plan.subtitles} />}
    </AbsoluteFill>
  );
};

const BgLayer: React.FC<{s: Scene; cut: number}> = ({s, cut}) => {
  const f = useCurrentFrame(), {fps} = useVideoConfig();
  const fin = interpolate(f, [0, 0.4 * fps], [0, 1], {...clamp, easing: EASE_IO});
  const o = Math.min(fin, cut);
  return (
    <AbsoluteFill style={{opacity: o}}>
      {s.bg === 'navy'
        ? <AbsoluteFill style={{background: `radial-gradient(ellipse at 70% 50%, #10305C 0%, ${OXF} 45%, #020D20 100%)`}}><Globe f={Math.max(0, f - 0.25 * fps)} fps={fps} len={s.b - s.a} /></AbsoluteFill>
        : <PhotoBg src={s.bg} len={s.b - s.a + 0.5} fps={fps} dir={s.n ? (s.n % 2 ? 1 : -1) : 1} />}
    </AbsoluteFill>
  );
};
