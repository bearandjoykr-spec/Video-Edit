// npx remotion render src/beginnerday1v2-index.ts BeginnerDay1v2 out.mp4 --public-dir <folder with plate.mp4, fonts, brand> --concurrency=8
import React from 'react';
import {Composition, registerRoot} from 'remotion';
import {BeginnerDay1v2, TOTAL} from './BeginnerDay1v2';
registerRoot(() => React.createElement(Composition, {id: 'BeginnerDay1v2', component: BeginnerDay1v2, durationInFrames: TOTAL, fps: 30, width: 1920, height: 1080}));
