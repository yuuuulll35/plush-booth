import {execFile} from 'child_process';
import {createRequire} from 'module';
import fs from 'fs';
import path from 'path';
import os from 'os';
process.chdir(new URL('..', import.meta.url).pathname);
const cli = createRequire(import.meta.url).resolve('gltfpack/cli.js'), src = 'blender/plush-booth', all = process.argv.includes('--all');
const jobs = ['accessories', 'characters', 'clothes', 'hoods', 'faces'].flatMap(d => fs.readdirSync(`${src}/${d}`).map(f => `${d}/${f}`)).concat('thumbs.webp').filter(f => /\.(glb|png|webp)$/.test(f));
for (const d of fs.existsSync('models') ? fs.readdirSync('models', {recursive: true}) : []) if (/\.\w+$/.test(d) && !jobs.includes(d)) fs.unlinkSync(`models/${d}`);
const old = jobs.filter(f => all || !fs.existsSync(`models/${f}`) || fs.statSync(`models/${f}`).mtimeMs < fs.statSync(`${src}/${f}`).mtimeMs);
const run = f => new Promise((ok, no) => {
  const to = `models/${f}`; fs.mkdirSync(path.dirname(to), {recursive: true});
  if (!f.endsWith('.glb')) { fs.copyFileSync(`${src}/${f}`, to); return ok(); }
  const thin = f.startsWith('characters') ? [] : ['-si', '0.55', '-se', '0.0015'];
  execFile('node', [cli, '-i', `${src}/${f}`, '-o', to, '-cc', '-kn', '-km', '-ke', '-vpf', '-vtf', ...thin], (e, _, err) => e ? no(new Error(f + ' ' + err)) : ok());
});
await Promise.all(Array.from({length: os.cpus().length}, async () => { while (old.length) await run(old.pop()); }));
const size = jobs.reduce((n, f) => n + fs.statSync(`models/${f}`).size, 0);
console.log('models', jobs.length, 'files', (size / 1048576).toFixed(1), 'MB');
