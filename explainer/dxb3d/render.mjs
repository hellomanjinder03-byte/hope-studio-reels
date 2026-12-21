// node render.mjs <ep> <outdir> [t0,t1,... | all] [scale]
// Renders background frames of the 3D Dubai world for an episode; writes <outdir>/%05d.jpg and anchors.json.
import { spawn } from 'node:child_process'; import fs from 'node:fs'; import os from 'node:os'; import path from 'node:path'; import { pathToFileURL, fileURLToPath } from 'node:url';
const HERE = path.dirname(fileURLToPath(import.meta.url));
const [ep, out, which = 'all', scale = '1', part = '0/1'] = process.argv.slice(2);
const timing = JSON.parse(fs.readFileSync(`/tmp/${ep}_timing.json`, 'utf8'));
const html = path.join(HERE, `_${ep}.html`);
fs.writeFileSync(html, `<!doctype html><html><body style="margin:0;background:#000"><script>window.TIMING=${JSON.stringify(timing)};</script><script src="three.js"></script><script src="gulf.js"></script><script src="eps/common.js"></script><script src="eps/${ep}.js"></script><script src="${process.env.WORLD || "world.js"}"></script></body></html>`);
fs.mkdirSync(out, { recursive: true });
const tmp = fs.mkdtempSync(path.join(os.tmpdir(), 'dxb3d-'));
const p = spawn('google-chrome', ['--headless=new', '--remote-debugging-pipe', `--user-data-dir=${tmp}`, '--no-first-run', '--hide-scrollbars', '--mute-audio', '--force-color-profile=srgb', '--enable-gpu', '--ignore-gpu-blocklist', '--enable-unsafe-swiftshader', '--use-angle=swiftshader', '--allow-file-access-from-files', '--no-sandbox', 'about:blank'], { stdio: ['ignore', 'ignore', 'ignore', 'pipe', 'pipe'] });
let id = 0, left = ''; const wait = new Map(); const errs = [];
p.stdio[4].setEncoding('utf8').on('data', (d) => { left += d; let i; while ((i = left.indexOf('\0')) >= 0) { const m = JSON.parse(left.slice(0, i)); left = left.slice(i + 1); if (m.id) { const w = wait.get(m.id); wait.delete(m.id); m.error ? w[1](Error(m.error.message)) : w[0](m.result); } else if (m.method === 'Runtime.exceptionThrown') errs.push(m.params.exceptionDetails.exception?.description || m.params.exceptionDetails.text); } });
const send = (method, params = {}, sessionId) => new Promise((ok, no) => { wait.set(++id, [ok, no]); p.stdio[3].write(JSON.stringify({ id, method, params, sessionId }) + '\0'); });
const { targetId } = await send('Target.createTarget', { url: 'about:blank' }), { sessionId } = await send('Target.attachToTarget', { targetId, flatten: true });
await send('Runtime.enable', {}, sessionId); await send('Page.enable', {}, sessionId);
await send('Page.navigate', { url: pathToFileURL(html).href + `?scale=${scale}` }, sessionId);
const ev = async (e) => { const r = await send('Runtime.evaluate', { expression: e, awaitPromise: true, returnByValue: true }, sessionId); if (r.exceptionDetails) throw Error(r.exceptionDetails.exception?.description || r.exceptionDetails.text); return r.result.value; };
const t0 = Date.now(); while (!(await ev('!!(window.DXB&&DXB.ready)'))) { if (errs.length) { console.error(errs.join('\n')); process.exit(1); } if (Date.now() - t0 > 120000) { console.error('timeout', errs); process.exit(1); } await new Promise((r) => setTimeout(r, 200)); }
const FPS = 30, N = Math.ceil(timing.total * FPS);
const SKIP = JSON.parse(process.env.SKIP || '[]'); const skip = (i) => SKIP.some(([a, b]) => i / FPS >= a - 0.1 && i / FPS <= b + 0.1);
let frames; if (which === 'all') { const [k, n] = part.split('/').map(Number); frames = []; for (let i = k; i < N; i += n) if (!skip(i)) frames.push(i); } else frames = which.split(',').map((s) => Math.round(+s * FPS));
const anchors = {}; const ts = Date.now();
for (const [j, i] of frames.entries()) {
  const r = await ev(`DXB.frame(${(i / FPS).toFixed(5)})`);
  fs.writeFileSync(path.join(out, String(i).padStart(5, '0') + '.jpg'), Buffer.from(r.j, 'base64')); anchors[i] = r.a;
  if (j && j % 30 === 0) console.log(`frame ${j}/${frames.length} ${((Date.now() - ts) / j / 1000).toFixed(2)} s each`);
}
fs.writeFileSync(path.join(out, `anchors_${part.replace('/', 'of')}.json`), JSON.stringify(anchors));
console.log('done', frames.length, ((Date.now() - ts) / 1000).toFixed(0) + 's', errs.join('\n'));
p.kill('SIGKILL'); setTimeout(() => { try { fs.rmSync(tmp, { recursive: true, force: true }); } catch {} }, 500);
