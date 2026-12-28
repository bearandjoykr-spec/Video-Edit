// npx remotion render src/beginnerday1-index.ts BeginnerDay1 out.mp4 --public-dir <folder with plate.mp4, fonts, brand> --concurrency=8
import React from 'react';
import {Composition, registerRoot} from 'remotion';
import {BeginnerDay1, TOTAL} from './BeginnerDay1';
registerRoot(() => React.createElement(Composition, {id: 'BeginnerDay1', component: BeginnerDay1, durationInFrames: TOTAL, fps: 30, width: 1920, height: 1080}));
