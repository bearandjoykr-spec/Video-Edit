// npx remotion render src/beginnerday4-index.ts BeginnerDay4 out.mp4 --public-dir <folder with plate.mp4, fonts, brand> --concurrency=8
import React from 'react';
import {Composition, registerRoot} from 'remotion';
import {BeginnerDay4, TOTAL} from './BeginnerDay4';
registerRoot(() => React.createElement(Composition, {id: 'BeginnerDay4', component: BeginnerDay4, durationInFrames: TOTAL, fps: 30, width: 1920, height: 1080}));
