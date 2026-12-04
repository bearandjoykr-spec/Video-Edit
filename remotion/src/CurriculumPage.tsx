// Renders one artboard of Joy's curriculum canvas (static HTML copied to public/adult/html/) as a still, for the 성인 영유 reel.
import React from 'react';
import {AbsoluteFill, IFrame, staticFile} from 'remotion';
export const CurriculumPage: React.FC<{name: string}> = ({name}) => (
  <AbsoluteFill style={{background: '#fff'}}><IFrame src={staticFile(`adult/html/${name}.html`)} style={{width: 1080, height: 1350, border: 'none'}} /></AbsoluteFill>
);
