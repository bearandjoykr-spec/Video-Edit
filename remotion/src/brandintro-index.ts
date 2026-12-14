// Separate entry for the brand-intro reel (so it renders without touching Root.tsx).
// npx remotion render src/brandintro-index.ts BrandIntro out/brandintro.mp4 --concurrency=8
import React from 'react';
import {Composition, registerRoot} from 'remotion';
import {BrandIntro} from './BrandIntro';
import plan from './brandintro.json';
const R: React.FC = () => React.createElement(Composition, {id: 'BrandIntro', component: BrandIntro, durationInFrames: plan.frames, fps: 30, width: 1080, height: 1920});
registerRoot(R);
