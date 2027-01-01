// npx remotion render src/intermediateday3-index.ts IntermediateDay3 out.mp4 --public-dir <folder with plate.mp4, fonts, brand> --concurrency=8
import React from 'react';
import {Composition, registerRoot} from 'remotion';
import {IntermediateDay3, TOTAL} from './IntermediateDay3';
registerRoot(() => React.createElement(Composition, {id: 'IntermediateDay3', component: IntermediateDay3, durationInFrames: TOTAL, fps: 30, width: 1920, height: 1080}));
