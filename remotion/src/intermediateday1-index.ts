// npx remotion render src/intermediateday1-index.ts IntermediateDay1 out.mp4 --public-dir <folder with plate.mp4, fonts, brand> --concurrency=8
import React from 'react';
import {Composition, registerRoot} from 'remotion';
import {IntermediateDay1, TOTAL} from './IntermediateDay1';
registerRoot(() => React.createElement(Composition, {id: 'IntermediateDay1', component: IntermediateDay1, durationInFrames: TOTAL, fps: 30, width: 1920, height: 1080}));
