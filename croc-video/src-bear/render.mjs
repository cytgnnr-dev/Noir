// usage: node render.mjs stills t1,t2,... outdir   |  node render.mjs video out.mp4 [fromFrame toFrame]
import pw from '/opt/node-tools/node_modules/playwright/index.js';
import { spawn, execSync } from 'child_process';
import http from 'http'; import fs from 'fs'; import path from 'path';
const ROOT = path.resolve('.');
const types = { '.html': 'text/html', '.js': 'text/javascript', '.json': 'application/json', '.woff2': 'font/woff2' };
const srv = http.createServer((q, r) => { const f = path.join(ROOT, decodeURIComponent(q.url.split('?')[0])); if (!fs.existsSync(f)) { r.writeHead(404); return r.end(); } r.writeHead(200, { 'content-type': types[path.extname(f)] || 'application/octet-stream' }); fs.createReadStream(f).pipe(r); }).listen(0);
const port = srv.address().port;
const browser = await pw.chromium.launch({ args: ['--use-angle=swiftshader', '--enable-unsafe-swiftshader', '--ignore-gpu-blocklist'] });
const page = await browser.newPage({ viewport: { width: 540, height: 960 } });
const logs = []; page.on('console', m => logs.push(m.text())); page.on('pageerror', e => logs.push('PAGEERR ' + e.message));
await page.goto(`http://localhost:${port}/web/index.html`);
await page.waitForFunction(() => window.READY || window.ERR, null, { timeout: 60000 }).catch(() => {});
const err = await page.evaluate(() => window.ERR);
if (err || !(await page.evaluate(() => window.READY))) { console.log('ERR', err, logs.join('\n')); process.exit(1); }
const mode = process.argv[2];
if (mode === 'stills') {
  const ts = process.argv[3].split(',').map(Number); const dir = process.argv[4]; fs.mkdirSync(dir, { recursive: true });
  for (const t of ts) { const id = await page.evaluate(t => window.renderAt(t), t); const d = await page.evaluate(() => window.grab(0.9)); fs.writeFileSync(`${dir}/t${t.toFixed(2).padStart(6,'0')}_${id}.jpg`, Buffer.from(d.split(',')[1], 'base64')); }
} else {
  const fps = 30; const total = await page.evaluate(() => window.TL.total);
  const N = Math.round(total * fps); const from = +(process.argv[4] || 0), to = +(process.argv[5] || N);
  const ff = spawn('ffmpeg', ['-v', 'error', '-y', '-f', 'image2pipe', '-framerate', String(fps), '-c:v', 'mjpeg', '-i', '-', '-c:v', 'libx264', '-preset', 'slow', '-crf', '16', '-pix_fmt', 'yuv420p', process.argv[3]], { stdio: ['pipe', 'inherit', 'inherit'] });
  const t0 = Date.now();
  for (let i = from; i < to; i++) {
    await page.evaluate(t => window.renderAt(t), (i + 0.5) / fps);
    const d = await page.evaluate(() => window.grab(0.95));
    if (!ff.stdin.write(Buffer.from(d.split(',')[1], 'base64'))) await new Promise(r => ff.stdin.once('drain', r));
    if (i % 100 === 0) console.log('frame', i, '/', to, ((Date.now() - t0) / 1000).toFixed(0) + 's');
  }
  ff.stdin.end(); await new Promise(r => ff.on('close', r));
}
if (logs.length) console.log(logs.slice(0, 20).join('\n'));
await browser.close(); srv.close();
