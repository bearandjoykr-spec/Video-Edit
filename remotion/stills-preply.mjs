// renders storyboard stills of PreplyIntro at the given seconds: node stills-preply.mjs outdir t1 t2 ...
import {bundle} from '@remotion/bundler';
import {renderStill, selectComposition} from '@remotion/renderer';
import path from 'path';
const [out, ...ts] = process.argv.slice(2);
const serveUrl = await bundle({entryPoint: path.resolve('src/index.ts')});
const browserExecutable = process.platform === 'darwin' ? undefined : '/opt/pw-browsers/chromium';
const comp = await selectComposition({serveUrl, id: 'PreplyIntro', browserExecutable});
for (const t of ts) {
  const frame = Math.round(parseFloat(t) * 30);
  await renderStill({serveUrl, composition: comp, frame, output: `${out}/s_${String(t).padStart(6, '0')}.jpg`, imageFormat: 'jpeg', jpegQuality: 88, browserExecutable});
  console.log('still', t);
}
