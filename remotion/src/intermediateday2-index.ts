// npx remotion render src/intermediateday2-index.ts IntermediateDay2 out.mp4 --public-dir <folder with plate.mp4, fonts, brand> --concurrency=8
import React from 'react';
import {Composition, registerRoot} from 'remotion';
import {IntermediateDay2, TOTAL} from './IntermediateDay2';
registerRoot(() => React.createElement(Composition, {id: 'IntermediateDay2', component: IntermediateDay2, durationInFrames: TOTAL, fps: 30, width: 1920, height: 1080}));
