/**
 * Demo A browser smoke test.
 *
 * Local developer tooling only; it is not part of the Cocos build or runtime.
 * It serves no HTTP server itself: first start a static server for the built
 * web-mobile directory, then run this script.
 *
 * Requirements: Node.js 22+ (global WebSocket) and a Chromium/Chrome binary.
 *
 * Usage:
 *   DEMO_A_CHROME="/path/to/chrome" node 07_Development/tools/DemoASmokeTest.mjs \
 *     http://127.0.0.1:8123/ 09_Testing/Reports/DemoA
 *
 * The button coordinates below are tied to the Demo A 1280x720 layout. Update
 * them together with the HUD layout, or call the debug API directly.
 */

import { spawn } from 'node:child_process';
import fs from 'node:fs';

const CHROME = process.env.DEMO_A_CHROME
    || `${process.env.HOME}/Library/Caches/ms-playwright/chromium_headless_shell-1217/chrome-headless-shell-mac-x64/chrome-headless-shell`;
const URL_TO_OPEN = process.env.DEMO_A_URL || process.argv[2] || 'http://127.0.0.1:8123/';
const OUT_DIR = process.env.DEMO_A_OUT || process.argv[3] || '09_Testing/Reports/DemoA';
const PORT = Number(process.env.DEMO_A_CDP_PORT || 9334);
const PROFILE = process.env.DEMO_A_CHROME_PROFILE || `/tmp/demoa-smoke-profile-${process.pid}`;

if (typeof WebSocket === 'undefined') {
    console.error('Node.js 22+ is required (global WebSocket).');
    process.exit(2);
}
if (!fs.existsSync(CHROME)) {
    console.error(`Chromium binary not found: ${CHROME}\nSet DEMO_A_CHROME to a Chrome/Chromium executable.`);
    process.exit(2);
}
fs.mkdirSync(OUT_DIR, { recursive: true });
fs.rmSync(PROFILE, { recursive: true, force: true });
const chrome = spawn(CHROME, [
  '--headless', '--no-sandbox', '--disable-gpu-sandbox',
  '--use-angle=swiftshader', '--enable-unsafe-swiftshader',
  '--hide-scrollbars', '--mute-audio', '--window-size=1280,720',
  `--remote-debugging-port=${PORT}`,
  `--user-data-dir=${PROFILE}`,
  'about:blank',
], { stdio: 'ignore', detached: process.platform !== 'win32' });

function stopChrome() {
  try {
    if (process.platform === 'win32') {
      chrome.kill('SIGTERM');
    } else {
      process.kill(-chrome.pid, 'SIGTERM');
    }
  } catch {}
  try { chrome.kill('SIGTERM'); } catch {}
}

process.on('exit', () => {
  if (process.platform !== 'win32') {
    try { process.kill(-chrome.pid, 'SIGKILL'); } catch {}
  }
});

const sleep = (ms) => new Promise((r) => setTimeout(r, ms));
async function getJson(path) {
  for (let i = 0; i < 60; i++) {
    try { const res = await fetch(`http://127.0.0.1:${PORT}${path}`); if (res.ok) return await res.json(); } catch {}
    await sleep(250);
  }
  throw new Error('CDP did not start');
}
const targets = await getJson('/json/list');
const target = targets.find((t) => t.type === 'page');
const ws = new WebSocket(target.webSocketDebuggerUrl);
await new Promise((resolve, reject) => { ws.onopen = resolve; ws.onerror = reject; });

let nextId = 1;
const pending = new Map();
const logs = [];
ws.onmessage = (ev) => {
  const msg = JSON.parse(ev.data);
  if (msg.id && pending.has(msg.id)) {
    const { resolve, reject } = pending.get(msg.id);
    pending.delete(msg.id);
    if (msg.error) reject(new Error(JSON.stringify(msg.error)));
    else resolve(msg.result);
    return;
  }
  if (msg.method === 'Runtime.consoleAPICalled') {
    logs.push(`[console.${msg.params.type}] ${msg.params.args.map((a) => a.value ?? a.description ?? '').join(' ')}`);
  }
  if (msg.method === 'Runtime.exceptionThrown') {
    logs.push(`[exception] ${JSON.stringify(msg.params.exceptionDetails)}`);
  }
};
function send(method, params = {}) {
  const id = nextId++;
  return new Promise((resolve, reject) => {
    pending.set(id, { resolve, reject });
    ws.send(JSON.stringify({ id, method, params }));
  });
}
async function evalJs(expression) {
  const result = await send('Runtime.evaluate', { expression, returnByValue: true, awaitPromise: true });
  if (result.exceptionDetails) throw new Error(JSON.stringify(result.exceptionDetails));
  return result.result.value;
}
async function waitReady(timeoutMs = 20000) {
  const start = Date.now();
  while (Date.now() - start < timeoutMs) {
    try {
      const ready = await evalJs('Boolean(globalThis.__DEMO_A__ && globalThis.__DEMO_A__.ready)');
      if (ready) return;
    } catch {}
    await sleep(250);
  }
  throw new Error('Demo A did not become ready');
}
async function click(x, y, waitMs = 700) {
  await send('Input.dispatchMouseEvent', { type: 'mouseMoved', x, y, button: 'none' });
  await send('Input.dispatchMouseEvent', { type: 'mousePressed', x, y, button: 'left', clickCount: 1 });
  await sleep(60);
  await send('Input.dispatchMouseEvent', { type: 'mouseReleased', x, y, button: 'left', clickCount: 1 });
  await sleep(waitMs);
}
async function snapshot() {
  return evalJs('globalThis.__DEMO_A__.snapshot()');
}
async function shot(name) {
  const shot = await send('Page.captureScreenshot', { format: 'png' });
  const file = `${OUT_DIR}/${name}.png`;
  fs.writeFileSync(file, Buffer.from(shot.data, 'base64'));
  return file;
}

await send('Page.enable');
await send('Runtime.enable');
await send('Page.navigate', { url: URL_TO_OPEN });
await waitReady();
await sleep(1200);

const results = [];
const record = (name, pass, detail) => results.push({ name, pass, detail });

const initial = await snapshot();
record('initial ready', initial.ready === true, JSON.stringify(initial.character));
record('initial camera 45/45/8.2',
  Math.abs(initial.camera.yawDegrees - 45) < 0.5 && Math.abs(initial.camera.orthoHeight - 8.2) < 0.02,
  JSON.stringify(initial.camera));
const initialShot = await shot('DemoA_Initial_v01');

// Camera buttons (screen coordinates for the 1280x720 design canvas).
await click(78, 668); // Zoom In
let snap = await snapshot();
record('Zoom In decreases orthoHeight', snap.camera.orthoHeight < initial.camera.orthoHeight - 0.2,
  `ortho=${snap.camera.orthoHeight.toFixed(2)}`);
await click(202, 668); // Zoom Out
snap = await snapshot();
record('Zoom Out restores orthoHeight', Math.abs(snap.camera.orthoHeight - initial.camera.orthoHeight) < 0.1,
  `ortho=${snap.camera.orthoHeight.toFixed(2)}`);
await click(450, 668); // Rotate Right
snap = await snapshot();
record('Rotate Right increases yaw', snap.camera.yawDegrees > initial.camera.yawDegrees + 5,
  `yaw=${snap.camera.yawDegrees.toFixed(1)}`);
await click(326, 668); // Rotate Left
snap = await snapshot();
record('Rotate Left restores yaw', Math.abs(snap.camera.yawDegrees - initial.camera.yawDegrees) < 0.5,
  `yaw=${snap.camera.yawDegrees.toFixed(1)}`);
await click(574, 668); // Reset Camera
snap = await snapshot();
record('Reset Camera restores defaults',
  Math.abs(snap.camera.yawDegrees - 45) < 0.5 && Math.abs(snap.camera.orthoHeight - 8.2) < 0.1,
  JSON.stringify(snap.camera));

// Rotation must be clamped to the configured isometric yaw range.
for (let i = 0; i < 3; i++) await click(450, 668, 250);
snap = await snapshot();
record('Rotate Right clamps at max yaw 75', Math.abs(snap.camera.yawDegrees - 75) < 0.5,
  `yaw=${snap.camera.yawDegrees.toFixed(1)}`);
for (let i = 0; i < 5; i++) await click(326, 668, 250);
snap = await snapshot();
record('Rotate Left clamps at min yaw 15', Math.abs(snap.camera.yawDegrees - 15) < 0.5,
  `yaw=${snap.camera.yawDegrees.toFixed(1)}`);
await click(574, 668); // Reset again

// Character states. Reset position between timings so patrol bounds do not
// distort the speed comparison.
await evalJs('globalThis.__DEMO_A__.reset()');
await click(795, 668); // Walk
snap = await snapshot();
const walkX = Math.abs(snap.character.position.x);
record('Walk state activates', snap.character.state === 'walk', JSON.stringify(snap.character));
record('Walk moves character on X', walkX > 0.2, `x=${snap.character.position.x.toFixed(2)}`);
await sleep(500);
const walkShot = await shot('DemoA_Walk_v01');

await evalJs('globalThis.__DEMO_A__.reset()');
await click(899, 668); // Run
snap = await snapshot();
const runX = Math.abs(snap.character.position.x);
record('Run state activates', snap.character.state === 'run', JSON.stringify(snap.character));
record('Run moves faster than Walk', runX > walkX * 1.5, `walkX=${walkX.toFixed(2)} runX=${runX.toFixed(2)}`);
const runShot = await shot('DemoA_Run_v01');

await evalJs('globalThis.__DEMO_A__.reset()');
await click(1003, 668, 120); // Attack, capture early in the thrust
snap = await snapshot();
record('Attack state activates', snap.character.state === 'attack', JSON.stringify(snap.character));
await sleep(500);
const attackShot = await shot('DemoA_Attack_v01');
await sleep(900);
snap = await snapshot();
record('Attack auto-returns to idle', snap.character.state === 'idle', JSON.stringify(snap.character));

await click(691, 668); // Idle
snap = await snapshot();
record('Idle state activates', snap.character.state === 'idle', JSON.stringify(snap.character));

// Hit/Death are exposed as toolbar buttons and remain available via the
// debug API for exact-time sampling (sampleCharacterClip).
await click(1107, 668, 100); // Hit is 0.5 s; snapshot before its auto-return.
snap = await snapshot();
record('Hit button activates', snap.character.state === 'hit', JSON.stringify(snap.character));
await sleep(800);
snap = await snapshot();
record('Hit auto-returns to idle', snap.character.state === 'idle', JSON.stringify(snap.character));

await click(1211, 668); // Death
snap = await snapshot();
record('Death button activates', snap.character.state === 'death', JSON.stringify(snap.character));
await sleep(2300);
snap = await snapshot();
record('Death auto-returns to idle', snap.character.state === 'idle', JSON.stringify(snap.character));

// Visual camera combination for evidence.
await click(78, 668);
await click(450, 668);
const cameraShot = await shot('DemoA_Camera_ZoomRotate_v01');
await click(574, 668);

// Console must not contain runtime errors from the demo.
const errorLogs = logs.filter((line) => line.startsWith('[console.error]') || line.startsWith('[exception]'));
record('no runtime errors', errorLogs.length === 0, errorLogs.join('\n').slice(0, 1200));

const finalShot = await shot('DemoA_Final_v01');
console.log('=== RESULTS ===');
for (const item of results) {
  console.log(`${item.pass ? 'PASS' : 'FAIL'}  ${item.name}  ::  ${item.detail}`);
}
console.log('=== SCREENSHOTS ===');
console.log([initialShot, walkShot, runShot, attackShot, cameraShot, finalShot].join('\n'));
console.log('=== LOG ERRORS ===');
console.log(errorLogs.join('\n') || '(none)');
console.log('=== LAST SNAPSHOT ===');
console.log(JSON.stringify(await snapshot(), null, 2));

ws.close();
stopChrome();
await sleep(800);
if (process.platform !== 'win32') {
  try { process.kill(-chrome.pid, 'SIGKILL'); } catch {}
}
process.exit(results.every((r) => r.pass) ? 0 : 1);
