// npx remotion render src/intermediateday5-index.ts IntermediateDay5 out.mp4 --public-dir <folder with plate.mp4, fonts, brand> --concurrency=8
import React from 'react';
import {Composition, registerRoot} from 'remotion';
import {IntermediateDay5, TOTAL} from './IntermediateDay5';
registerRoot(() => React.createElement(Composition, {id: 'IntermediateDay5', component: IntermediateDay5, durationInFrames: TOTAL, fps: 30, width: 1920, height: 1080}));
