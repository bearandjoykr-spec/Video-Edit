// npx remotion render src/beginnerday2-index.ts BeginnerDay2 out.mp4 --public-dir <folder with plate.mp4, fonts, brand> --concurrency=8
import React from 'react';
import {Composition, registerRoot} from 'remotion';
import {BeginnerDay2, TOTAL} from './BeginnerDay2';
registerRoot(() => React.createElement(Composition, {id: 'BeginnerDay2', component: BeginnerDay2, durationInFrames: TOTAL, fps: 30, width: 1920, height: 1080}));
