// Matriz de flags F0..F4c: inicialização, backend efetivo, memória. Um Chrome por vez.
import { launchChrome, evaluate, saveJson, FLAGSETS, BASE_FLAGS, round, meminfo } from './lib.mjs';

const sets = process.argv[2] ? process.argv[2].split(',') : Object.keys(FLAGSETS);
let results = {};
try { results = JSON.parse((await import('node:fs')).readFileSync(
  new URL('../data/matrix.json', import.meta.url), 'utf8')).results || {}; } catch {}
for (const name of sets) {
  console.log(`\n=== ${name}: ${FLAGSETS[name].join(' ') || '(sem flag gráfica)'} ===`);
  console.log('mem antes:', JSON.stringify(Object.fromEntries(
    Object.entries(meminfo()).map(([k, v]) => [k, round(v / 1048576, 0) + 'MiB']))));
  let session = null;
  try {
    session = await launchChrome(name, { logName: `matrix-${name}.log` });
    const version = await session.cdp.send('Browser.getVersion').catch(e => ({ error: String(e) }));
    const sysinfo = await session.cdp.send('SystemInfo.getInfo').catch(e => ({ error: String(e) }));
    const probe = await evaluate(session.cdp, session.sessionId, 'window.__probe()', 90000);
    const consoleEvents = session.events
      .filter(m => ['Runtime.consoleAPICalled', 'Log.entryAdded', 'Runtime.exceptionThrown'].includes(m.method))
      .map(m => JSON.stringify(m.params).slice(0, 500));
    results[name] = { flags: session.flags, extraFlags: FLAGSETS[name], initMs: session.initMs,
      browserVersion: version, gpu: sysinfo.gpu ?? sysinfo, probe, consoleEvents };
    console.log('init ms:', JSON.stringify(session.initMs));
    console.log('webgl2:', JSON.stringify(probe.webgl2).slice(0, 400));
    console.log('webgpu:', JSON.stringify(probe.webgpu).slice(0, 400));
    console.log('offscreen:', JSON.stringify(probe.offscreenWorker));
  } catch (e) {
    results[name] = { extraFlags: FLAGSETS[name], error: String(e.stack || e) };
    console.log('ERRO:', String(e).slice(0, 1000));
  } finally {
    if (session) {
      results[name].monitor = await session.close();
      console.log('monitor:', JSON.stringify(results[name].monitor));
    }
  }
  saveJson('data/matrix.json', { baseFlags: BASE_FLAGS, results });
}
console.log('\nOK -> data/matrix.json');
