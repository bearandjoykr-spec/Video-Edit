// npx remotion render src/beginnerday3-index.ts BeginnerDay3 out.mp4 --public-dir <folder with plate.mp4, fonts, brand> --concurrency=8
import React from 'react';
import {Composition, registerRoot} from 'remotion';
import {BeginnerDay3, TOTAL} from './BeginnerDay3';
registerRoot(() => React.createElement(Composition, {id: 'BeginnerDay3', component: BeginnerDay3, durationInFrames: TOTAL, fps: 30, width: 1920, height: 1080}));
