// npx remotion render src/adultday1sample-index.ts AdultDay1Sample out/day1sample.mp4 --concurrency=8
import React from 'react';
import {Composition, registerRoot} from 'remotion';
import {AdultDay1Sample, TOTAL} from './AdultDay1Sample';
registerRoot(() => React.createElement(Composition, {id: 'AdultDay1Sample', component: AdultDay1Sample, durationInFrames: TOTAL, fps: 30, width: 1920, height: 1080}));
