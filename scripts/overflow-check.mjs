#!/usr/bin/env node
// overflow-check.mjs — 响应式横向溢出实测（本地可选工具，不进 CI）
//
// 为什么要它：`msedge --headless --screenshot --window-size=390` 在 Windows 上会按「窗口最小宽度」排版再裁图，
// 截图看着像溢出、其实没有。这个脚本走 CDP 的 Emulation.setDeviceMetricsOverride 真改视口，量
// documentElement.scrollWidth vs clientWidth，并列出越界元素。
//
// 用法（先 `npm run build`，再起一个静态服务，如 `npx serve dist` 或 `python -m http.server -d dist 8765`）：
//   node scripts/overflow-check.mjs --base http://127.0.0.1:8765
//   node scripts/overflow-check.mjs --base http://127.0.0.1:8765 --widths 360,390,768,1280
//
// 零第三方依赖：Node >= 22（用内置 fetch 与 WebSocket）。自动找本机 Edge / Chrome（或用 BROWSER 环境变量指定）。
// 页面清单取自站点 sitemap.xml（+ /404.html）；任一页在任一宽度下溢出 → 退出码 1。
import { spawn } from 'node:child_process';
import { existsSync, mkdtempSync, rmSync } from 'node:fs';
import { tmpdir } from 'node:os';
import { join } from 'node:path';

const argv = process.argv.slice(2);
const arg = (name, fallback) => {
  const i = argv.indexOf(`--${name}`);
  return i >= 0 && argv[i + 1] ? argv[i + 1] : fallback;
};
const BASE = arg('base', process.env.BASE || 'http://127.0.0.1:8765').replace(/\/$/, '');
const WIDTHS = arg('widths', '360,390,768,1280').split(',').map(Number);
const PORT = Number(arg('port', 9333 + Math.floor(Math.random() * 400)));
const sleep = (ms) => new Promise((r) => setTimeout(r, ms));

const candidates = [
  process.env.BROWSER,
  'C:/Program Files (x86)/Microsoft/Edge/Application/msedge.exe',
  'C:/Program Files/Microsoft/Edge/Application/msedge.exe',
  'C:/Program Files/Google/Chrome/Application/chrome.exe',
  '/usr/bin/microsoft-edge',
  '/usr/bin/google-chrome',
  '/usr/bin/chromium',
  '/usr/bin/chromium-browser',
  '/Applications/Google Chrome.app/Contents/MacOS/Google Chrome',
].filter(Boolean);
const browser = candidates.find((p) => existsSync(p));
if (!browser) {
  console.error(`no Edge/Chrome found; set BROWSER=/path/to/browser (tried: ${candidates.join(', ')})`);
  process.exit(2);
}

// 页面清单：sitemap.xml + /404.html（sitemap 里没有 404）
async function pages() {
  const xml = await (await fetch(`${BASE}/sitemap.xml`)).text();
  const locs = [...xml.matchAll(/<loc>([^<]+)<\/loc>/g)].map((m) => new URL(m[1]).pathname);
  return [...locs, '/404.html'];
}

const profile = mkdtempSync(join(tmpdir(), 'overflow-check-'));
const proc = spawn(browser, ['--headless=new', '--disable-gpu', `--remote-debugging-port=${PORT}`, `--user-data-dir=${profile}`, 'about:blank'], { stdio: 'ignore' });

async function cdp(path) {
  for (let i = 0; i < 60; i++) {
    try {
      const r = await fetch(`http://127.0.0.1:${PORT}${path}`);
      if (r.ok) return await r.json();
    } catch { /* not up yet */ }
    await sleep(250);
  }
  throw new Error('CDP endpoint not ready');
}

const cleanup = (code) => {
  try { proc.kill(); } catch { /* ignore */ }
  try { rmSync(profile, { recursive: true, force: true }); } catch { /* ignore */ }
  process.exit(code);
};

let ws;
let seq = 0;
function makeSend(sessionId) {
  return (method, params = {}) =>
    new Promise((resolve, reject) => {
      const id = ++seq;
      const onMsg = (ev) => {
        const m = JSON.parse(ev.data);
        if (m.id !== id) return;
        ws.removeEventListener('message', onMsg);
        m.error ? reject(new Error(`${method}: ${JSON.stringify(m.error)}`)) : resolve(m.result);
      };
      ws.addEventListener('message', onMsg);
      ws.send(JSON.stringify({ id, method, params, ...(sessionId ? { sessionId } : {}) }));
    });
}

try {
  const list = await pages();
  const version = await cdp('/json/version');
  ws = new WebSocket(version.webSocketDebuggerUrl);
  await new Promise((resolve, reject) => {
    ws.addEventListener('open', resolve);
    ws.addEventListener('error', reject);
  });
  const rootSend = makeSend();
  const { targetId } = await rootSend('Target.createTarget', { url: 'about:blank' });
  const { sessionId } = await rootSend('Target.attachToTarget', { targetId, flatten: true });
  const send = makeSend(sessionId);
  await send('Page.enable');
  await send('Runtime.enable');

  const probe = `(() => {
    const de = document.documentElement;
    const vw = window.innerWidth;
    const bad = [];
    document.querySelectorAll('body *').forEach((el) => {
      const r = el.getBoundingClientRect();
      if (r.width > 0 && r.right > vw + 1) {
        bad.push(el.tagName.toLowerCase() + '.' + String(el.className || '').split(' ')[0].slice(0, 32) + '[' + Math.round(r.width) + '→' + Math.round(r.right) + ']');
      }
    });
    return { vw, scrollW: de.scrollWidth, clientW: de.clientWidth, bad: [...new Set(bad)].slice(0, 5) };
  })()`;

  const failures = [];
  let checked = 0;
  for (const width of WIDTHS) {
    await send('Emulation.setDeviceMetricsOverride', { width, height: 900, deviceScaleFactor: 1, mobile: false });
    for (const p of list) {
      await send('Page.navigate', { url: BASE + p });
      await sleep(450);
      const { result } = await send('Runtime.evaluate', { returnByValue: true, expression: probe });
      const v = result.value;
      checked++;
      const over = v.scrollW > v.clientW;
      if (over) failures.push({ width, p, ...v });
      console.log(`${over ? 'FAIL' : 'ok  '} ${String(width).padStart(4)}px ${p.padEnd(30)} scrollW=${v.scrollW} clientW=${v.clientW}${v.bad.length ? '  ' + v.bad.join(' ') : ''}`);
    }
  }
  console.log(`\n${checked} page×width combos · ${failures.length} overflow`);
  cleanup(failures.length ? 1 : 0);
} catch (e) {
  console.error('overflow-check failed:', e.message);
  cleanup(2);
}
