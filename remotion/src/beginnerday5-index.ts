// npx remotion render src/beginnerday5-index.ts BeginnerDay5 out.mp4 --public-dir <folder with plate.mp4, fonts, brand> --concurrency=8
import React from 'react';
import {Composition, registerRoot} from 'remotion';
import {BeginnerDay5, TOTAL} from './BeginnerDay5';
registerRoot(() => React.createElement(Composition, {id: 'BeginnerDay5', component: BeginnerDay5, durationInFrames: TOTAL, fps: 30, width: 1920, height: 1080}));
