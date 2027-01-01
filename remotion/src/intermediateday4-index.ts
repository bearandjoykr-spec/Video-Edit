// npx remotion render src/intermediateday4-index.ts IntermediateDay4 out.mp4 --public-dir <folder with plate.mp4, fonts, brand> --concurrency=8
import React from 'react';
import {Composition, registerRoot} from 'remotion';
import {IntermediateDay4, TOTAL} from './IntermediateDay4';
registerRoot(() => React.createElement(Composition, {id: 'IntermediateDay4', component: IntermediateDay4, durationInFrames: TOTAL, fps: 30, width: 1920, height: 1080}));
