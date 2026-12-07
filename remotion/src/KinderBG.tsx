// Kindergarten backgrounds for 성인 영유 모집 3 (Joy, 7 Dec 2026: "배경은 유치원 교실 배경 혹은 노란 버스 앞", "진짜 유치원 느낌 나게").
// Drawn, not stock: Classroom (ABC bunting, chalkboard, window, crayon drawings, cubbies with name tags, weather chart, clock,
// rainbow rug, little chairs) and BusStop (big yellow 어른이 영유 bus at the kindergarten gate). 1080×1920; the subject matte stands
// in front (her head covers the centre from about y 250, her body the bottom half), so the detail sits at the top and on both sides.
import React from 'react';
import {Img, staticFile} from 'remotion';

const JUA = "'Jua', 'Apple Color Emoji', 'Noto Color Emoji', sans-serif";
const EMO = "'Apple Color Emoji', 'Noto Color Emoji', sans-serif";
const INK = '#2F3B2E';
const COL = ['#EF8A92', '#F2B935', '#6CC07A', '#5B97E8', '#B58CE8', '#F59A5B'];

const Bunting: React.FC<{y: number; letters: string}> = ({y, letters}) => {
  const n = letters.length, w = 1080 / n;
  return <svg width={1080} height={200} style={{position: 'absolute', left: 0, top: y}}>
    <path d={`M -10 20 Q 540 90 1090 20`} stroke="#8B6B4A" strokeWidth={4} fill="none" />
    {[...letters].map((l, i) => { const cx = w * (i + .5), sag = 20 + 70 * (1 - Math.pow((cx - 540) / 550, 2)) * 1; const yy = sag - 2;
      return <g key={i} transform={`translate(${cx} ${yy}) rotate(${(i % 2 ? 3 : -3)})`}>
        <path d={`M ${-w * .42} 0 L ${w * .42} 0 L 0 ${w * 1.05} Z`} fill={COL[i % COL.length]} stroke="rgba(0,0,0,.08)" strokeWidth={2} />
        <text x={0} y={w * .45} textAnchor="middle" fontFamily="Jua" fontSize={w * .44} fill="#fff">{l}</text></g>; })}
  </svg>;
};

const Cubbies: React.FC<{x: number; y: number; cols: number; rows: number; cell?: number; names?: string[]}> = ({x, y, cols, rows, cell = 118, names = []}) =>
  <div style={{position: 'absolute', left: x, top: y, width: cols * cell + 24, background: '#D9A870', borderRadius: 16, padding: 12, boxShadow: '0 10px 0 #B88650, 0 18px 30px rgba(0,0,0,.15)',
    display: 'grid', gridTemplateColumns: `repeat(${cols}, 1fr)`, gap: 10}}>
    {Array.from({length: cols * rows}, (_, i) => <div key={i} style={{height: cell * .9, background: '#F6E3C4', borderRadius: 10, position: 'relative', overflow: 'hidden'}}>
      <div style={{position: 'absolute', left: 8, right: 8, bottom: 0, height: cell * .55, background: COL[(i * 7 + 2) % COL.length], borderRadius: '10px 10px 0 0'}} />
      {names[i] && <div style={{position: 'absolute', left: 10, right: 10, top: 6, background: '#fff', borderRadius: 6, fontFamily: JUA, fontSize: 19, color: INK, textAlign: 'center', padding: '2px 0'}}>{names[i]}</div>}
    </div>)}
  </div>;

const Drawing: React.FC<{x: number; y: number; r: number; bg: string; children: React.ReactNode; w?: number}> = ({x, y, r, bg, children, w = 190}) =>
  <div style={{position: 'absolute', left: x, top: y, width: w, height: w * .78, background: bg, transform: `rotate(${r}deg)`, boxShadow: '0 6px 14px rgba(0,0,0,.14)',
    display: 'flex', alignItems: 'center', justifyContent: 'center', fontFamily: EMO, fontSize: w * .38, border: '6px solid #fff'}}>
    <div style={{position: 'absolute', top: -14, left: '50%', width: 22, height: 22, marginLeft: -11, borderRadius: '50%', background: '#E35D5D', boxShadow: '0 2px 3px rgba(0,0,0,.3)'}} />
    {children}</div>;

export const Classroom: React.FC = () =>
  <div style={{position: 'absolute', inset: 0, overflow: 'hidden', background: 'linear-gradient(#FFF6DC, #FDEBC4 65%)'}}>
    {/* wallpaper dots */}
    <div style={{position: 'absolute', inset: 0, backgroundImage: 'radial-gradient(rgba(242,185,53,.18) 5px, transparent 6px)', backgroundSize: '64px 64px'}} />
    {/* wainscot + chair rail */}
    <div style={{position: 'absolute', left: 0, right: 0, top: 1180, bottom: 0, background: 'repeating-linear-gradient(90deg, #BFE4FF 0 70px, #B2DBF8 70px 74px)'}} />
    <div style={{position: 'absolute', left: 0, right: 0, top: 1166, height: 26, background: '#fff', boxShadow: '0 4px 0 rgba(0,0,0,.06)'}} />
    {/* floor + rainbow rug */}
    <div style={{position: 'absolute', left: 0, right: 0, top: 1600, bottom: 0, background: 'repeating-linear-gradient(90deg, #E2BC8C 0 150px, #D8B07E 150px 154px)'}} />
    <div style={{position: 'absolute', left: 90, right: 90, top: 1650, height: 330, borderRadius: '50%',
      background: 'radial-gradient(ellipse at 50% 100%, #fff 0 22%, #B58CE8 22% 34%, #5B97E8 34% 46%, #6CC07A 46% 58%, #F2B935 58% 70%, #EF8A92 70% 82%, transparent 82%)'}} />

    {/* chalkboard (top peeks above her head) */}
    <div style={{position: 'absolute', left: 250, top: 190, width: 580, height: 420, background: '#3F6B52', border: '18px solid #B88650', borderRadius: 14, boxShadow: '0 12px 24px rgba(0,0,0,.2)'}}>
      <div style={{fontFamily: JUA, color: '#F8F4E6', fontSize: 50, textAlign: 'center', marginTop: 18, opacity: .92}}>Good morning! <span style={{fontFamily: EMO}}>☀️</span></div>
      <div style={{fontFamily: JUA, color: '#FFE7A3', fontSize: 34, textAlign: 'center', marginTop: 6, opacity: .9}}>오늘도 영어로 놀아요</div>
      <div style={{position: 'absolute', bottom: -6, left: 40, width: 90, height: 14, background: '#fff', borderRadius: 4}} />
    </div>
    <Bunting y={40} letters="ABCDEFGHIJ" />

    {/* left: window with sky, sun and a tree */}
    <div style={{position: 'absolute', left: -20, top: 300, width: 290, height: 420, background: 'linear-gradient(#9FD6FF, #D9F0FF)', border: '16px solid #fff', borderRadius: 18, overflow: 'hidden',
      boxShadow: '0 10px 20px rgba(0,0,0,.12)'}}>
      <div style={{position: 'absolute', right: 30, top: 30, fontFamily: EMO, fontSize: 70}}>☀️</div>
      <div style={{position: 'absolute', left: 20, top: 100, fontFamily: EMO, fontSize: 60}}>☁️</div>
      <div style={{position: 'absolute', left: 60, bottom: -20, fontFamily: EMO, fontSize: 170}}>🌳</div>
      <div style={{position: 'absolute', left: '50%', top: 0, bottom: 0, width: 12, background: '#fff'}} />
      <div style={{position: 'absolute', top: '50%', left: 0, right: 0, height: 12, background: '#fff'}} />
    </div>
    <div style={{position: 'absolute', left: -30, top: 280, width: 70, height: 470, background: 'repeating-linear-gradient(#FFD3E2 0 30px, #FFC2D6 30px 34px)', borderRadius: '0 0 30px 0'}} />
    {/* left: weather chart + cubbies + chairs */}
    <div style={{position: 'absolute', left: 24, top: 760, width: 230, background: '#fff', borderRadius: 16, padding: '12px 14px', boxShadow: '0 6px 14px rgba(0,0,0,.12)', transform: 'rotate(-2deg)'}}>
      <div style={{fontFamily: JUA, fontSize: 26, color: INK, textAlign: 'center'}}>How's the weather?</div>
      <div style={{display: 'flex', justifyContent: 'space-around', fontFamily: EMO, fontSize: 40, marginTop: 6}}><span style={{background: '#FFE7A3', borderRadius: 12, padding: '0 4px'}}>☀️</span><span>🌧️</span><span>⛄</span></div>
    </div>
    <Cubbies x={-14} y={1000} cols={2} rows={2} cell={124} names={['Amy', 'Ben', 'Coco', 'Dan']} />

    {/* right: clock, crayon drawings, alphabet card, cubbies, plant */}
    <div style={{position: 'absolute', right: 40, top: 200, width: 120, height: 120, borderRadius: '50%', background: '#fff', border: '10px solid #EF8A92', boxShadow: '0 6px 12px rgba(0,0,0,.15)'}}>
      <div style={{position: 'absolute', left: 50, top: 18, width: 6, height: 36, background: INK, borderRadius: 3}} />
      <div style={{position: 'absolute', left: 50, top: 48, width: 34, height: 6, background: INK, borderRadius: 3, transformOrigin: '3px 3px', transform: 'rotate(20deg)'}} />
    </div>
    <Drawing x={845} y={380} r={5} bg="#FFF2B8">🐻</Drawing>
    <Drawing x={860} y={570} r={-4} bg="#D8F1D2" w={180}>🌈</Drawing>
    <Drawing x={835} y={745} r={3} bg="#E5DBFF" w={185}>🏠</Drawing>
    <div style={{position: 'absolute', right: 26, top: 940, width: 200, background: '#fff', borderRadius: 14, padding: '10px 12px', boxShadow: '0 6px 12px rgba(0,0,0,.12)', transform: 'rotate(2deg)',
      fontFamily: JUA, fontSize: 30, color: INK, lineHeight: 1.3, textAlign: 'center'}}>
      <span style={{color: COL[0]}}>A</span>a <span style={{fontFamily: EMO}}>🍎</span><br /><span style={{color: COL[3]}}>B</span>b <span style={{fontFamily: EMO}}>🐻</span>
    </div>
    <Cubbies x={820} y={1120} cols={2} rows={2} cell={124} names={['Eve', 'Finn', 'Gina', 'Hugo']} />
    <div style={{position: 'absolute', right: 30, top: 1420, fontFamily: EMO, fontSize: 110}}>🪴</div>
    {/* little chairs */}
    {[[40, 1500, '#EF8A92'], [180, 1540, '#6CC07A'], [870, 1520, '#5B97E8']].map(([x, y, c], i) =>
      <div key={i} style={{position: 'absolute', left: x as number, top: y as number, width: 120, height: 170}}>
        <div style={{position: 'absolute', left: 10, top: 0, width: 100, height: 70, background: c as string, borderRadius: 14}} />
        <div style={{position: 'absolute', left: 0, top: 80, width: 120, height: 26, background: c as string, borderRadius: 8, filter: 'brightness(.92)'}} />
        <div style={{position: 'absolute', left: 10, top: 106, width: 12, height: 64, background: '#8B6B4A'}} />
        <div style={{position: 'absolute', right: 10, top: 106, width: 12, height: 64, background: '#8B6B4A'}} />
      </div>)}
    {/* toy blocks on the rug */}
    <div style={{position: 'absolute', left: 300, top: 1760, display: 'flex', gap: 8}}>
      {['A', 'B', 'C'].map((l, i) => <div key={l} style={{width: 70, height: 70, borderRadius: 12, background: COL[i + 2], color: '#fff', fontFamily: JUA, fontSize: 46, display: 'flex',
        alignItems: 'center', justifyContent: 'center', transform: `rotate(${[-6, 4, -2][i]}deg)`}}>{l}</div>)}
    </div>
    <Img src={staticFile('brand/bear-butterfly.png')} style={{position: 'absolute', right: 150, top: 1400, width: 170, transform: 'rotate(6deg)'}} />
  </div>;

export const BusStop: React.FC<{t?: number}> = ({t = 0}) => {
  const seats = Array.from({length: 12}, (_, i) => i + 1);
  return <div style={{position: 'absolute', inset: 0, overflow: 'hidden', background: 'linear-gradient(#8FD0FF, #D6F0FF 55%)'}}>
    <div style={{position: 'absolute', right: 60, top: 70, fontFamily: EMO, fontSize: 120}}>☀️</div>
    <div style={{position: 'absolute', left: 60 + (t * 12) % 80, top: 140, fontFamily: EMO, fontSize: 90}}>☁️</div>
    {/* kindergarten building behind */}
    <div style={{position: 'absolute', left: 0, right: 0, top: 230, height: 400, background: '#FFE7A3', borderTop: '0'}}>
      <div style={{position: 'absolute', left: -40, right: -40, top: -90, height: 110, background: '#EF8A92', clipPath: 'polygon(0 100%, 8% 0, 92% 0, 100% 100%)'}} />
      <div style={{position: 'absolute', left: 0, right: 0, top: 40, textAlign: 'center', fontFamily: JUA, fontSize: 64, color: INK}}>
        <span style={{background: '#fff', padding: '4px 30px', borderRadius: 24, border: `5px solid ${INK}`}}><span style={{fontFamily: EMO}}>🐻</span> Cub Class</span></div>
      {[40, 230, 700, 890].map((x, i) => <div key={i} style={{position: 'absolute', left: x, top: 150, width: 150, height: 130, background: '#BFE4FF', border: '10px solid #fff', borderRadius: 14}} />)}
    </div>
    {/* fence + trees */}
    <div style={{position: 'absolute', left: 0, right: 0, top: 560, height: 90, background: 'repeating-linear-gradient(90deg, #fff 0 26px, transparent 26px 60px)'}} />
    <div style={{position: 'absolute', left: -30, top: 380, fontFamily: EMO, fontSize: 230}}>🌳</div>
    <div style={{position: 'absolute', right: -40, top: 400, fontFamily: EMO, fontSize: 210}}>🌳</div>
    {/* road */}
    <div style={{position: 'absolute', left: 0, right: 0, top: 1380, bottom: 0, background: '#9AA3A8'}} />
    <div style={{position: 'absolute', left: 0, right: 0, top: 1360, height: 40, background: '#D6D6D0'}} />
    {/* the yellow bus, side on, behind her */}
    <div style={{position: 'absolute', left: -60, top: 640, width: 1200, height: 700, background: '#FFC928', borderRadius: '40px 60px 30px 30px', boxShadow: 'inset 0 -30px 0 #F2B11E, 0 20px 40px rgba(0,0,0,.2)'}}>
      <div style={{position: 'absolute', left: 40, right: 40, top: 40, height: 240, display: 'grid', gridTemplateColumns: 'repeat(6, 1fr)', gap: 18}}>
        {Array.from({length: 6}, (_, w) => <div key={w} style={{background: '#CFEBFF', borderRadius: 18, border: `6px solid ${INK}`, display: 'flex', alignItems: 'flex-end', justifyContent: 'center', gap: 6, paddingBottom: 18}}>
          {seats.slice(w * 2, w * 2 + 2).map((s) => <div key={s} style={{width: 54, height: 54, borderRadius: '50%', background: COL[(s - 1) % COL.length], color: '#fff', fontFamily: JUA, fontSize: 30,
            display: 'flex', alignItems: 'center', justifyContent: 'center', border: '4px solid #fff'}}>{s}</div>)}
        </div>)}
      </div>
      <div style={{position: 'absolute', left: 0, right: 0, top: 310, height: 26, background: INK}} />
      <div style={{position: 'absolute', left: 90, top: 380, fontFamily: JUA, fontSize: 96, color: INK}}>어른이</div>
      <div style={{position: 'absolute', right: 110, top: 380, fontFamily: JUA, fontSize: 96, color: INK}}>영유</div>
      <div style={{position: 'absolute', right: 70, top: 300, width: 64, height: 64, borderRadius: 10, background: '#E35D5D', color: '#fff', fontFamily: JUA, fontSize: 22,
        display: 'flex', alignItems: 'center', justifyContent: 'center', border: '4px solid #fff'}}>STOP</div>
    </div>
    {[150, 860].map((x) => <div key={x} style={{position: 'absolute', left: x, top: 1240, width: 190, height: 190, borderRadius: '50%', background: INK, border: '22px solid #444'}}>
      <div style={{position: 'absolute', inset: 40, borderRadius: '50%', background: '#C9CED1'}} /></div>)}
  </div>;
};
