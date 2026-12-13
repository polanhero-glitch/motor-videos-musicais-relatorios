// Experimento 1 — frente navegador. CDP mínimo via WebSocket nativo do Node 24.
// Sem dependências, sem rede (páginas file:// locais), perfil descartável.
import { spawn } from 'node:child_process';
import { readFileSync, readdirSync, mkdirSync, rmSync, writeFileSync, appendFileSync } from 'node:fs';
import { createHash } from 'node:crypto';
import path from 'node:path';
import { fileURLToPath } from 'node:url';

export const ROOT = path.resolve(path.dirname(fileURLToPath(import.meta.url)), '..');
export const CHROME = '/home/hatch/workspace/tools/mpb-tools/browsers/chrome/linux-158.0.8127.107/chrome-linux64/chrome';
export const PAGE = 'file://' + path.join(ROOT, 'scripts', 'page.html');

export const BASE_FLAGS = [
  '--headless',
  '--no-sandbox',           // justificado: uid=0; sem ele Chrome recusa (ver logs/nosandbox-stderr.txt)
  '--disable-setuid-sandbox',
  '--disable-dev-shm-usage',
  '--no-first-run',
  '--no-default-browser-check',
  '--disable-extensions',
  '--disable-background-networking',
  '--disable-component-update',
  '--disable-sync',
  '--mute-audio',
  '--hide-scrollbars',
  '--force-device-scale-factor=1',
  '--window-size=1080,1920',
  '--remote-debugging-port=0',
];

export const FLAGSETS = {
  F0: [],
  F1: ['--use-gl=angle', '--use-angle=swiftshader'],
  F2: ['--use-gl=angle', '--use-angle=swiftshader-webgl', '--enable-unsafe-swiftshader'],
  F3: ['--disable-gpu'],
  F4a: ['--enable-unsafe-webgpu'],
  F4b: ['--enable-unsafe-webgpu', '--use-vulkan=swiftshader'],
  F4c: ['--enable-unsafe-webgpu', '--use-vulkan=swiftshader', '--enable-features=Vulkan'],
};

export const sha256 = (buf) => createHash('sha256').update(buf).digest('hex');
export const sleep = (ms) => new Promise(r => setTimeout(r, ms));
export function stats(arr) {
  if (!arr.length) return null;
  const s = [...arr].sort((a, b) => a - b);
  const q = (p) => s[Math.min(s.length - 1, Math.floor(p * s.length))];
  return { n: s.length, min: s[0], median: q(0.5), p95: q(0.95), max: s[s.length - 1],
           mean: s.reduce((a, b) => a + b, 0) / s.length, sum: s.reduce((a, b) => a + b, 0) };
}
export const round = (x, d = 3) => x == null ? null : Math.round(x * 10 ** d) / 10 ** d;
export function statsR(arr, d = 4) { const s = stats(arr); if (!s) return null;
  for (const k of Object.keys(s)) if (k !== 'n') s[k] = round(s[k], d); return s; }

export function meminfo() {
  const t = readFileSync('/proc/meminfo', 'utf8');
  const get = (k) => { const m = t.match(new RegExp('^' + k + ':\\s+(\\d+) kB', 'm')); return m ? +m[1] * 1024 : null; };
  return { memTotal: get('MemTotal'), memAvailable: get('MemAvailable'),
           swapTotal: get('SwapTotal'), swapFree: get('SwapFree'),
           swapUsed: get('SwapTotal') - get('SwapFree') };
}

// RSS somado da árvore de processos a partir de rootPid (via /proc)
export function treeRss(rootPid) {
  const ppid = new Map(), rss = new Map();
  for (const name of readdirSync('/proc')) {
    if (!/^\d+$/.test(name)) continue;
    try {
      const stat = readFileSync(`/proc/${name}/stat`, 'utf8');
      const close = stat.lastIndexOf(')');
      const fields = stat.slice(close + 2).split(' ');
      ppid.set(+name, +fields[1]);           // ppid
      rss.set(+name, +fields[21] * 4096);    // rss em páginas (field 24 -> idx 21 após comm)
    } catch {}
  }
  let total = 0, count = 0, pss = 0;
  const stack = [rootPid];
  const children = new Map();
  for (const [pid, pp] of ppid) { if (!children.has(pp)) children.set(pp, []); children.get(pp).push(pid); }
  while (stack.length) {
    const pid = stack.pop();
    if (rss.has(pid)) { total += rss.get(pid); count++;
      try { const sm = readFileSync(`/proc/${pid}/smaps_rollup`, 'utf8');
        const m = sm.match(/^Pss:\s+(\d+) kB/m); if (m) pss += +m[1] * 1024; } catch {} }
    for (const c of children.get(pid) || []) stack.push(c);
  }
  return { rssBytes: total, pssBytes: pss, procs: count };
}

export class Monitor {
  constructor(rootPid, label) {
    this.rootPid = rootPid; this.label = label;
    this.peakRss = 0; this.peakPss = 0; this.peakProcs = 0; this.minAvail = Infinity; this.maxSwapUsed = 0;
    this.startSwap = meminfo().swapUsed; this.samples = 0; this.abortReason = null;
    this.timer = setInterval(() => this.sample(), 200);
    this.sample();
  }
  sample() {
    try {
      const { rssBytes, pssBytes, procs } = treeRss(this.rootPid);
      const m = meminfo();
      this.peakRss = Math.max(this.peakRss, rssBytes);
      this.peakPss = Math.max(this.peakPss, pssBytes);
      this.peakProcs = Math.max(this.peakProcs, procs);
      this.minAvail = Math.min(this.minAvail, m.memAvailable);
      this.maxSwapUsed = Math.max(this.maxSwapUsed, m.swapUsed);
      this.samples++;
      if (m.memAvailable < 60 * 1024 * 1024) this.abortReason = `MemAvailable ${(m.memAvailable/1048576).toFixed(0)}MiB < 60MiB`;
    } catch {}
  }
  stop() {
    clearInterval(this.timer); this.sample();
    const m = meminfo();
    return { label: this.label, peakChromeTreeRssMiB: round(this.peakRss / 1048576, 1),
      peakChromeTreePssMiB: round(this.peakPss / 1048576, 1),
      peakProcs: this.peakProcs, minMemAvailableMiB: round(this.minAvail / 1048576, 1),
      swapUsedStartMiB: round(this.startSwap / 1048576, 1),
      swapUsedPeakMiB: round(this.maxSwapUsed / 1048576, 1),
      swapUsedEndMiB: round(m.swapUsed / 1048576, 1),
      memAvailableEndMiB: round(m.memAvailable / 1048576, 1),
      samples: this.samples, abortReason: this.abortReason };
  }
}

class Cdp {
  constructor(ws) {
    this.ws = ws; this.id = 0; this.pending = new Map(); this.listeners = [];
    ws.addEventListener('message', (ev) => {
      const msg = JSON.parse(ev.data);
      if (msg.id != null && this.pending.has(msg.id)) {
        const { resolve, reject } = this.pending.get(msg.id);
        this.pending.delete(msg.id);
        if (msg.error) reject(new Error(JSON.stringify(msg.error))); else resolve(msg.result);
      } else if (msg.method) {
        for (const fn of this.listeners) fn(msg);
      }
    });
  }
  on(fn) { this.listeners.push(fn); }
  send(method, params = {}, sessionId = undefined, timeoutMs = 60000) {
    const id = ++this.id;
    return new Promise((resolve, reject) => {
      const to = setTimeout(() => { this.pending.delete(id); reject(new Error(`CDP timeout ${method} ${timeoutMs}ms`)); }, timeoutMs);
      this.pending.set(id, { resolve: (v) => { clearTimeout(to); resolve(v); },
                             reject: (e) => { clearTimeout(to); reject(e); } });
      this.ws.send(JSON.stringify({ id, method, params, ...(sessionId ? { sessionId } : {}) }));
    });
  }
}

export async function launchChrome(flagsetName, { logName, url = PAGE } = {}) {
  const extra = FLAGSETS[flagsetName];
  if (!extra) throw new Error('flagset desconhecido ' + flagsetName);
  const profile = path.join('/tmp', `exp1-profile-${flagsetName}-${process.pid}-${Date.now()}`);
  mkdirSync(profile, { recursive: true });
  const flags = [...BASE_FLAGS, ...extra, `--user-data-dir=${profile}`];
  const logPath = path.join(ROOT, 'logs', logName || `chrome-${flagsetName}.log`);
  writeFileSync(logPath, `flags: ${flags.join(' ')}\nurl: ${url}\n--- stderr ---\n`);
  const t0 = performance.now();
  const proc = spawn(CHROME, [...flags, url], { stdio: ['ignore', 'pipe', 'pipe'] });
  let stderrBuf = '';
  const wsUrl = await new Promise((resolve, reject) => {
    const to = setTimeout(() => reject(new Error('timeout esperando DevTools listening; stderr=' + stderrBuf.slice(-2000))), 45000);
    proc.stderr.on('data', (d) => {
      const s = d.toString(); stderrBuf += s; appendFileSync(logPath, s);
      const m = stderrBuf.match(/DevTools listening on (ws:\/\/\S+)/);
      if (m) { clearTimeout(to); resolve(m[1]); }
    });
    proc.stdout.on('data', (d) => appendFileSync(logPath, '[stdout] ' + d.toString()));
    proc.on('exit', (code) => { clearTimeout(to); reject(new Error(`chrome saiu code=${code} antes do DevTools; stderr=${stderrBuf.slice(-2000)}`)); });
  });
  const tDevtools = performance.now() - t0;
  const ws = new WebSocket(wsUrl);
  await new Promise((resolve, reject) => { ws.addEventListener('open', resolve, { once: true });
    ws.addEventListener('error', reject, { once: true }); });
  const cdp = new Cdp(ws);
  // acha/cria target da página e anexa (flatten)
  let targets = (await cdp.send('Target.getTargets')).targetInfos.filter(t => t.type === 'page');
  if (!targets.length) {
    const { targetId } = await cdp.send('Target.createTarget', { url });
    targets = [{ targetId }];
  }
  const { sessionId } = await cdp.send('Target.attachToTarget', { targetId: targets[0].targetId, flatten: true });
  const events = [];
  cdp.on((msg) => { if (msg.sessionId === sessionId) events.push(msg); });
  await cdp.send('Page.enable', {}, sessionId);
  await cdp.send('Runtime.enable', {}, sessionId);
  await cdp.send('Log.enable', {}, sessionId).catch(() => {});
  await cdp.send('Network.enable', {}, sessionId).catch(() => {});
  await cdp.send('Emulation.setDeviceMetricsOverride',
    { width: 1080, height: 1920, deviceScaleFactor: 1, mobile: false }, sessionId);
  // espera a página carregar (readyState complete + __ready)
  const tLoad0 = performance.now();
  for (let i = 0; i < 200; i++) {
    try {
      const r = await evaluate(cdp, sessionId, 'document.readyState + "|" + (window.__ready===true)');
      if (String(r).startsWith('complete|true')) break;
    } catch {}
    await sleep(100);
  }
  const tReady = performance.now() - t0;
  const monitor = new Monitor(proc.pid, flagsetName);
  return { proc, cdp, sessionId, flags, profile, logPath, events, monitor,
    initMs: { spawnToDevtools: round(tDevtools, 1), spawnToPageReady: round(tReady, 1) },
    async close() {
      const mon = monitor.stop();
      try { await cdp.send('Browser.close', {}, undefined, 5000); } catch {}
      await sleep(300);
      try { proc.kill('SIGKILL'); } catch {}
      await sleep(200);
      try { ws.close(); } catch {}
      try { rmSync(profile, { recursive: true, force: true }); } catch {}
      return mon;
    } };
}

export async function evaluate(cdp, sessionId, expression, timeoutMs = 120000) {
  const r = await cdp.send('Runtime.evaluate',
    { expression, awaitPromise: true, returnByValue: true }, sessionId, timeoutMs);
  if (r.exceptionDetails) {
    const d = r.exceptionDetails;
    throw new Error('exceção na página: ' + (d.exception?.description || d.text || JSON.stringify(d)));
  }
  return r.result.value;
}

export async function screenshot(cdp, sessionId, fromSurface) {
  const t0 = performance.now();
  const r = await cdp.send('Page.captureScreenshot',
    { format: 'png', fromSurface, captureBeyondViewport: false }, sessionId, 60000);
  const buf = Buffer.from(r.data, 'base64');
  return { buf, ms: performance.now() - t0 };
}

export function saveJson(rel, obj) {
  const p = path.join(ROOT, rel);
  mkdirSync(path.dirname(p), { recursive: true });
  writeFileSync(p, JSON.stringify(obj, null, 2));
  return p;
}
export function savePng(rel, buf) {
  const p = path.join(ROOT, rel);
  mkdirSync(path.dirname(p), { recursive: true });
  writeFileSync(p, buf);
  return p;
}
