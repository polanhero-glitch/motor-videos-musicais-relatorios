// Fase principal (F0): cartela L0 em DOM/SVG/Canvas2D/WebGL2, sequência S (90 frames
// Canvas2D + WebGL2), carga L2 (30 frames cada) e falha alta.
// Uso: node scripts/02-main.mjs [main|repeat|f2check|stability]
import { writeFileSync, readFileSync, existsSync } from 'node:fs';
import path from 'node:path';
import { launchChrome, evaluate, screenshot, saveJson, savePng, sha256,
         statsR, round, ROOT, sleep } from './lib.mjs';
import { decodePng, pixel, diffStats, decodeMarker } from './png.mjs';

const phase = process.argv[2] || 'main';
const flagset = phase === 'f2check' ? 'F2' : 'F0';

const SAMPLES = [
  ['rect-vermelho', 90, 100, [255, 0, 0]], ['rect-verde', 270, 100, [0, 255, 0]],
  ['rect-azul', 450, 100, [0, 0, 255]], ['rect-cinza', 630, 100, [128, 128, 128]],
  ['rect-preto', 810, 100, [0, 0, 0]], ['rect-branco', 990, 100, [255, 255, 255]],
  ['gradiente-x10', 10, 300, [2, 2, 2]], ['gradiente-x270', 270, 300, [64, 64, 64]],
  ['gradiente-x540', 540, 300, [128, 128, 128]], ['gradiente-x810', 810, 300, [191, 191, 191]],
  ['gradiente-x1070', 1070, 300, [253, 253, 253]],
  ['circulo-centro', 270, 600, [255, 128, 0]], ['fundo', 800, 600, [221, 221, 221]],
  ['linha-h-1px', 200, 800, [0, 0, 0]], ['linha-v-1px', 540, 600, [0, 0, 0]],
  ['xadrez-alpha-sobre-branco', 25, 925, [255, 128, 128]],
  ['xadrez-vazio-sobre-branco', 75, 925, [255, 255, 255]],
  ['xadrez-alpha-sobre-preto', 625, 925, [128, 0, 0]],
  ['xadrez-vazio-sobre-preto', 675, 925, [0, 0, 0]],
];
function analyzeL0(img) {
  const samples = SAMPLES.map(([name, x, y, exp]) => {
    const got = pixel(img, x, y).slice(0, 3);
    const maxDelta = Math.max(...got.map((v, i) => Math.abs(v - exp[i])));
    return { name, x, y, expected: exp, got, maxDelta, within2: maxDelta <= 2 };
  });
  // texto: pixels escuros na caixa 60..1020 x 1150..1290
  let dark = 0, minX = 1e9, maxX = -1, minY = 1e9, maxY = -1;
  for (let y = 1150; y < 1290; y++) for (let x = 40; x < 1040; x++) {
    const [r, g, b] = pixel(img, x, y);
    if (r < 100 && g < 100 && b < 100) { dark++;
      if (x < minX) minX = x; if (x > maxX) maxX = x;
      if (y < minY) minY = y; if (y > maxY) maxY = y; }
  }
  return { size: [img.width, img.height], samples,
    samplesWithin2: samples.filter(s => s.within2).length, samplesTotal: samples.length,
    worstDelta: Math.max(...samples.map(s => s.maxDelta)),
    text: { darkPixels: dark, bbox: dark ? { minX, maxX, minY, maxY } : null },
    marker: decodeMarker(img) };
}

async function runL0(session, prefix) {
  const out = {};
  const images = {};
  for (const mode of ['dom', 'svg', 'canvas', 'webgl']) {
    const draw = await evaluate(session.cdp, session.sessionId, `window.__drawL0('${mode}',42)`);
    await sleep(150); // deixa compor antes do screenshot
    const entry = { draw };
    for (const [label, fromSurface] of [['surface', true], ['nosurface', false]]) {
      try {
        const shot = await screenshot(session.cdp, session.sessionId, fromSurface);
        savePng(`pngs/${prefix}-l0-${mode}-${label}.png`, shot.buf);
        const img = decodePng(shot.buf);
        images[`${mode}-${label}`] = img;
        entry[label] = { ms: round(shot.ms, 1), pngBytes: shot.buf.length,
          pngSha256: sha256(shot.buf), pixelSha256: sha256(img.rgba), ...analyzeL0(img) };
      } catch (e) { entry[label] = { error: String(e) }; }
    }
    if (mode === 'canvas' || mode === 'webgl') {
      const cap = await evaluate(session.cdp, session.sessionId, `window.__canvasDataUrl('${mode}')`);
      const buf = Buffer.from(cap.dataUrl.split(',')[1], 'base64');
      savePng(`pngs/${prefix}-l0-${mode}-direct.png`, buf);
      const img = decodePng(buf);
      images[`${mode}-direct`] = img;
      entry.direct = { captureMs: round(cap.captureMs, 1), pngBytes: buf.length,
        pngSha256: sha256(buf), pixelSha256: sha256(img.rgba), ...analyzeL0(img) };
      entry.readPixelsSample = await evaluate(session.cdp, session.sessionId,
        `window.__readPixelsSample('${mode}')`);
      entry.diffScreenshotVsDirect = diffStats(images[`${mode}-surface`], img);
    }
    entry.diffSurfaceVsNosurface = images[`${mode}-surface`] && images[`${mode}-nosurface`]
      ? diffStats(images[`${mode}-surface`], images[`${mode}-nosurface`]) : null;
    out[mode] = entry;
    console.log(`L0 ${mode}: draw=${round(draw.drawMs,1)}ms shot=${entry.surface.ms}ms ` +
      `amostras±2=${entry.surface.samplesWithin2}/${entry.surface.samplesTotal} ` +
      `piorDelta=${entry.surface.worstDelta} marcador=${entry.surface.marker.value}` +
      `(ok=${entry.surface.marker.ok}) textoDark=${entry.surface.text.darkPixels}`);
  }
  out._diffsVsCanvasScreenshot = {};
  for (const mode of ['dom', 'svg', 'webgl'])
    out._diffsVsCanvasScreenshot[mode] = diffStats(images['canvas-surface'], images[`${mode}-surface`]);
  console.log('diffs vs canvas:', JSON.stringify(out._diffsVsCanvasScreenshot));
  return out;
}

async function runSequence(session, mode, level, frames, { saveSamples = true, tag = '' } = {}) {
  // preparação/aquecimento (compila shader, cria texturas) fora da medição da sequência
  const w0 = performance.now();
  await evaluate(session.cdp, session.sessionId, `window.__frame('${mode}',0,${level})`);
  const warmupMs = performance.now() - w0;
  const rows = [];
  for (const i of frames) {
    if (session.monitor.abortReason) { console.log('ABORT memória:', session.monitor.abortReason); break; }
    const t0 = performance.now();
    const r = await evaluate(session.cdp, session.sessionId,
      `window.__frame('${mode}',${i},${level})`, 120000);
    const tEval = performance.now() - t0;
    const buf = Buffer.from(r.dataUrl.split(',')[1], 'base64');
    const td = performance.now();
    const img = decodePng(buf);
    const decodeMs = performance.now() - td;
    const marker = decodeMarker(img);
    // luminância média amostrada (detectar frame preto)
    let lum = 0, cnt = 0;
    for (let k = 0; k < img.rgba.length; k += 4 * 997) {
      lum += (img.rgba[k] + img.rgba[k+1] + img.rgba[k+2]) / 3; cnt++; }
    lum /= cnt;
    if (saveSamples && [0, 45, 89].includes(i))
      savePng(`pngs/${tag}${mode}-l${level}-frame${String(i).padStart(2, '0')}.png`, buf);
    rows.push({ frame: i, word: r.word, drawMs: round(r.drawMs, 2),
      captureMs: round(r.captureMs, 2),
      transferMs: round(Math.max(0, tEval - r.drawMs - r.captureMs), 2),
      evalTotalMs: round(tEval, 2), decodeMs: round(decodeMs, 2),
      pngBytes: buf.length, pngSha256: sha256(buf), pixelSha256: sha256(img.rgba),
      markerValue: marker.value, markerOk: marker.ok && marker.value === i,
      meanLuminance: round(lum, 1), size: [img.width, img.height] });
  }
  const timed = rows.filter(r => r.frame !== 0);
  const summary = { mode, level, framesRequested: frames.length, framesDone: rows.length,
    warmupMs: round(warmupMs, 1),
    markerOkCount: rows.filter(r => r.markerOk).length,
    blackFrames: rows.filter(r => r.meanLuminance < 5).length,
    distinctPixelHashes: new Set(rows.map(r => r.pixelSha256)).size,
    drawMs: statsR(timed.map(r => r.drawMs), 2), captureMs: statsR(timed.map(r => r.captureMs), 2),
    transferMs: statsR(timed.map(r => r.transferMs), 2),
    evalTotalMs: statsR(timed.map(r => r.evalTotalMs), 2),
    decodeMs: statsR(timed.map(r => r.decodeMs), 2),
    pngBytes: statsR(rows.map(r => r.pngBytes), 0) };
  console.log(`SEQ ${mode} L${level}: ${rows.length} frames, marcador ${summary.markerOkCount}/${rows.length}, ` +
    `hashes distintos ${summary.distinctPixelHashes}, draw med=${summary.drawMs?.median}ms ` +
    `capture med=${summary.captureMs?.median}ms transfer med=${summary.transferMs?.median}ms ` +
    `total med=${summary.evalTotalMs?.median}ms max=${summary.evalTotalMs?.max}ms warmup=${summary.warmupMs}ms`);
  return { summary, rows };
}

function writeCsv(rel, rows) {
  const cols = Object.keys(rows[0]).filter(c => c !== 'size');
  const lines = [cols.join(','), ...rows.map(r => cols.map(c => r[c]).join(','))];
  writeFileSync(path.join(ROOT, rel), lines.join('\n') + '\n');
}

if (phase === 'stability') {
  const runs = [];
  for (let k = 1; k <= 3; k++) {
    let s = null;
    try {
      s = await launchChrome('F0', { logName: `stability-${k}.log` });
      const renderer = await evaluate(s.cdp, s.sessionId,
        `(()=>{const c=document.createElement('canvas');const gl=c.getContext('webgl2');
          const d=gl.getExtension('WEBGL_debug_renderer_info');
          return d?gl.getParameter(d.UNMASKED_RENDERER_WEBGL):gl.getParameter(gl.RENDERER);})()`);
      runs.push({ run: k, ok: true, initMs: s.initMs, renderer });
      console.log(`stability ${k}: ok init=${JSON.stringify(s.initMs)}`);
    } catch (e) { runs.push({ run: k, ok: false, error: String(e) }); console.log(`stability ${k}: ERRO`, String(e)); }
    finally { if (s) runs[runs.length - 1].monitor = await s.close(); }
  }
  saveJson('data/stability.json', { flagset: 'F0', runs, success: runs.filter(r => r.ok).length, total: 3 });
  process.exit(0);
}

const session = await launchChrome(flagset, { logName: `${phase}-${flagset}.log` });
console.log(`fase=${phase} flagset=${flagset} init=${JSON.stringify(session.initMs)}`);
const result = { phase, flagset, flags: session.flags, initMs: session.initMs };
try {
  if (phase === 'main') {
    result.l0 = await runL0(session, 'main');
    const frames90 = Array.from({ length: 90 }, (_, i) => i);
    result.seqCanvasL1 = await runSequence(session, 'canvas', 1, frames90, { tag: 'main-' });
    writeCsv('data/seq-canvas-l1.csv', result.seqCanvasL1.rows);
    result.seqWebglL1 = await runSequence(session, 'webgl', 1, frames90, { tag: 'main-' });
    writeCsv('data/seq-webgl-l1.csv', result.seqWebglL1.rows);
    const frames30 = Array.from({ length: 30 }, (_, i) => i);
    result.seqCanvasL2 = await runSequence(session, 'canvas', 2, frames30, { tag: 'main-' });
    writeCsv('data/seq-canvas-l2.csv', result.seqCanvasL2.rows);
    result.seqWebglL2 = await runSequence(session, 'webgl', 2, frames30, { tag: 'main-' });
    writeCsv('data/seq-webgl-l2.csv', result.seqWebglL2.rows);
    // falha alta
    const evBefore = session.events.length;
    result.failure = await evaluate(session.cdp, session.sessionId, 'window.__failureTest()', 30000);
    await sleep(500);
    result.failureEvents = session.events.slice(evBefore)
      .filter(m => ['Runtime.consoleAPICalled', 'Log.entryAdded', 'Network.loadingFailed',
                    'Network.responseReceived', 'Runtime.exceptionThrown'].includes(m.method))
      .map(m => ({ method: m.method, params: JSON.stringify(m.params).slice(0, 600) }));
    console.log('falha alta:', JSON.stringify(result.failure));
    console.log('eventos falha:', JSON.stringify(result.failureEvents).slice(0, 1500));
  } else if (phase === 'webgltex') {
    // variante realista: fundo pré-renderizado como textura, composição por frame
    const frames90 = Array.from({ length: 90 }, (_, i) => i);
    result.seqWebglTexL1 = await runSequence(session, 'webgltex', 1, frames90, { tag: 'main-' });
    writeCsv('data/seq-webgltex-l1.csv', result.seqWebglTexL1.rows);
    const frames30 = Array.from({ length: 30 }, (_, i) => i);
    result.seqWebglTexL2 = await runSequence(session, 'webgltex', 2, frames30, { tag: 'main-' });
    writeCsv('data/seq-webgltex-l2.csv', result.seqWebglTexL2.rows);
  } else if (phase === 'repeat') {
    const main = JSON.parse(readFileSync(path.join(ROOT, 'data/main.json'), 'utf8'));
    const frames90 = Array.from({ length: 90 }, (_, i) => i);
    for (const [mode, key] of [['canvas', 'seqCanvasL1'], ['webgl', 'seqWebglL1']]) {
      const rep = await runSequence(session, mode, 1, frames90, { saveSamples: false, tag: 'repeat-' });
      const orig = new Map(main[key].rows.map(r => [r.frame, r]));
      const cmp = rep.rows.map(r => ({ frame: r.frame,
        pixelHashIdentical: orig.get(r.frame)?.pixelSha256 === r.pixelSha256,
        pngHashIdentical: orig.get(r.frame)?.pngSha256 === r.pngSha256 }));
      // fora de ordem (inclui trocas de palavra 22/23, 44/45, 67/68)
      const subset = [45, 0, 89, 23, 44, 1, 68, 22, 67];
      const ooo = await runSequence(session, mode, 1, subset, { saveSamples: false, tag: 'ooo-' });
      const cmpOoo = ooo.rows.map(r => ({ frame: r.frame,
        pixelHashIdentical: orig.get(r.frame)?.pixelSha256 === r.pixelSha256,
        markerOk: r.markerOk }));
      result[key] = { repeatSummary: rep.summary,
        repeatIdentical: cmp.filter(c => c.pixelHashIdentical).length, repeatTotal: cmp.length,
        repeatPngIdentical: cmp.filter(c => c.pngHashIdentical).length, cmp,
        outOfOrder: cmpOoo, outOfOrderIdentical: cmpOoo.filter(c => c.pixelHashIdentical).length };
      console.log(`REPEAT ${mode}: idênticos ${result[key].repeatIdentical}/${cmp.length} ` +
        `(PNG ${result[key].repeatPngIdentical}), fora-de-ordem ${result[key].outOfOrderIdentical}/${subset.length}`);
    }
  } else if (phase === 'f2check') {
    result.l0 = await runL0(session, 'f2');
    const main = JSON.parse(readFileSync(path.join(ROOT, 'data/main.json'), 'utf8'));
    result.l0HashVsF0 = {};
    for (const mode of ['canvas', 'webgl', 'dom', 'svg']) {
      result.l0HashVsF0[mode] = {
        screenshotPixelIdentical: main.l0[mode].surface.pixelSha256 === result.l0[mode].surface.pixelSha256,
        ...(mode === 'canvas' || mode === 'webgl' ? {
          directPixelIdentical: main.l0[mode].direct.pixelSha256 === result.l0[mode].direct.pixelSha256 } : {}) };
    }
    const subset = [0, 1, 44, 45, 89];
    for (const [mode, key] of [['canvas', 'seqCanvasL1'], ['webgl', 'seqWebglL1']]) {
      const sub = await runSequence(session, mode, 1, subset, { saveSamples: false, tag: 'f2-' });
      const orig = new Map(main[key].rows.map(r => [r.frame, r]));
      result[key] = { subset: sub.rows.map(r => ({ frame: r.frame,
        pixelHashIdenticalVsF0: orig.get(r.frame)?.pixelSha256 === r.pixelSha256 })) };
      console.log(`F2 vs F0 ${mode}:`, JSON.stringify(result[key].subset));
    }
    console.log('F2 L0 vs F0:', JSON.stringify(result.l0HashVsF0));
  }
} finally {
  result.monitor = await session.close();
  console.log('monitor:', JSON.stringify(result.monitor));
  saveJson(`data/${phase}.json`, result);
}
console.log('OK -> data/' + phase + '.json');
