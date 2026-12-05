/**
 * Blender GLB import smoke test for Demo A.
 *
 * Local developer tooling only. It complements DemoASmokeTest.mjs and checks
 * that the imported Blender GLB prefab is selected, its animation clips are
 * present, and the character states play the expected clips.
 *
 * Requirements: Node.js 22+ and a Chromium/Chrome binary.
 *
 * Usage:
 *   DEMO_A_CHROME="/path/to/chrome" node 07_Development/tools/BlenderImportSmokeTest.mjs \
 *     http://127.0.0.1:8123/ 09_Testing/Reports/BlenderImport
 */

import { spawn } from 'node:child_process';
import fs from 'node:fs';

const CHROME = process.env.DEMO_A_CHROME
    || `${process.env.HOME}/Library/Caches/ms-playwright/chromium_headless_shell-1217/chrome-headless-shell-mac-x64/chrome-headless-shell`;
const BASE_URL = process.env.DEMO_A_URL || process.argv[2] || 'http://127.0.0.1:8123/';
const OUT_DIR = process.env.DEMO_A_OUT || process.argv[3] || '09_Testing/Reports/BlenderImport';
const PORT = Number(process.env.DEMO_A_CDP_PORT || 9335);
const PROFILE = process.env.DEMO_A_CHROME_PROFILE || `/tmp/demo-glb-smoke-profile-${process.pid}`;
const GLB_PATH = process.env.DEMO_GLB_PATH || 'Characters/TestDummy/TestDummy_Game_v01/TestDummy_Game_v01';
const BAKED_MODE = process.env.DEMO_BAKED === '0' ? '0' : '1';
const URL_TO_OPEN = `${BASE_URL.replace(/\/$/, '')}/?demoView=glb&demoGlbPath=${encodeURIComponent(GLB_PATH)}&demoBaked=${BAKED_MODE}`;
const GPU_MODE = process.env.DEMO_A_GPU === '1';
const HEADLESS_FLAG = process.env.DEMO_A_HEADLESS || '--headless';
const HEADLESS_ARGS = HEADLESS_FLAG === 'none' ? [] : [HEADLESS_FLAG];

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
    ...HEADLESS_ARGS, '--no-sandbox', '--disable-gpu-sandbox',
    ...(GPU_MODE ? [] : ['--use-angle=swiftshader', '--enable-unsafe-swiftshader']),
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

const sleep = (ms) => new Promise((resolve) => setTimeout(resolve, ms));

async function getJson(path) {
    for (let i = 0; i < 60; i++) {
        try {
            const res = await fetch(`http://127.0.0.1:${PORT}${path}`);
            if (res.ok) return await res.json();
        } catch {}
        await sleep(250);
    }
    throw new Error('CDP did not start');
}

let target = null;
for (let attempt = 0; attempt < 40 && !target; attempt++) {
    const targets = await getJson('/json/list');
    target = targets.find((entry) => entry.type === 'page') ?? null;
    if (!target) await sleep(250);
}
if (!target) {
    throw new Error('No page target available for CDP');
}
const ws = new WebSocket(target.webSocketDebuggerUrl);
await new Promise((resolve, reject) => {
    ws.onopen = resolve;
    ws.onerror = reject;
});

let nextId = 1;
const pending = new Map();
const logs = [];
ws.onmessage = (event) => {
    const message = JSON.parse(event.data);
    if (message.id && pending.has(message.id)) {
        const { resolve, reject } = pending.get(message.id);
        pending.delete(message.id);
        if (message.error) reject(new Error(JSON.stringify(message.error)));
        else resolve(message.result);
        return;
    }
    if (message.method === 'Runtime.consoleAPICalled') {
        logs.push(`[console.${message.params.type}] ${message.params.args.map((arg) => arg.value ?? arg.description ?? '').join(' ')}`);
    }
    if (message.method === 'Runtime.exceptionThrown') {
        logs.push(`[exception] ${JSON.stringify(message.params.exceptionDetails)}`);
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

async function waitReady(timeoutMs = 25000) {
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

async function snapshot() {
    return evalJs('globalThis.__DEMO_A__.snapshot()');
}

async function shot(name) {
    const capture = await send('Page.captureScreenshot', { format: 'png' });
    const file = `${OUT_DIR}/${name}.png`;
    fs.writeFileSync(file, Buffer.from(capture.data, 'base64'));
    return file;
}

async function press(state, waitMs = 300) {
    const accepted = await evalJs(`globalThis.__DEMO_A__.pressCharacter(${JSON.stringify(state)})`);
    await sleep(waitMs);
    return accepted ? snapshot() : null;
}

const results = [];
function record(name, pass, detail) {
    results.push({ name, pass: Boolean(pass), detail });
}

await send('Page.enable');
await send('Runtime.enable');
await send('Page.navigate', { url: URL_TO_OPEN });
await waitReady();
await sleep(900);

let snap = await snapshot();
record('Demo ready', snap.ready === true, JSON.stringify(snap.character));
record('GLB view selected', snap.character.viewKind === 'glb', JSON.stringify(snap.character));
record('GLB initial clip Idle', snap.character.activeClip === 'Idle', JSON.stringify(snap.character));
record(
    'GLB prefab load log present',
    logs.some((line) => line.includes('Using GLB character prefab')),
    logs.filter((line) => line.includes('[DemoA]')).join('\n').slice(0, 800),
);
const initialShot = await shot('BlenderImport_Idle_v01');

snap = await press('walk', 350);
record('Walk clip plays', snap && snap.character.state === 'walk' && snap.character.activeClip === 'Walk', JSON.stringify(snap?.character));
const walkShot = await shot('BlenderImport_Walk_v01');

snap = await press('run', 350);
record('Run clip plays', snap && snap.character.state === 'run' && snap.character.activeClip === 'Run', JSON.stringify(snap?.character));
const runShot = await shot('BlenderImport_Run_v01');

await evalJs('globalThis.__DEMO_A__.reset()');
snap = await press('attack', 500);
record('Attack clip plays', snap && snap.character.state === 'attack' && snap.character.activeClip === 'Attack', JSON.stringify(snap?.character));
const attackShot = await shot('BlenderImport_Attack_v01');
await sleep(1200);
snap = await snapshot();
record('Attack returns to Idle', snap.character.state === 'idle', JSON.stringify(snap.character));

await evalJs('globalThis.__DEMO_A__.reset()');
snap = await press('hit', 250);
record('Hit clip plays', snap && snap.character.state === 'hit' && snap.character.activeClip === 'Hit', JSON.stringify(snap?.character));
const hitShot = await shot('BlenderImport_Hit_v01');
await sleep(650);
snap = await snapshot();
record('Hit returns to Idle', snap.character.state === 'idle', JSON.stringify(snap.character));

await evalJs('globalThis.__DEMO_A__.reset()');
snap = await press('death', 1400);
record('Death clip plays', snap && snap.character.state === 'death' && snap.character.activeClip === 'Death', JSON.stringify(snap?.character));
const deathShot = await shot('BlenderImport_Death_v01');
await sleep(1200);
snap = await snapshot();
record('Death returns to Idle', snap.character.state === 'idle', JSON.stringify(snap.character));

const missingClipLogs = logs.filter((line) => line.includes('GLB animation clip') || line.includes('no Animation/SkeletalAnimation') || line.includes('GLB character load failed'));
record('No missing GLB clip warnings', missingClipLogs.length === 0, missingClipLogs.join('\n').slice(0, 800));
const errorLogs = logs.filter((line) => line.startsWith('[console.error]') || line.startsWith('[exception]'));
record('No runtime errors', errorLogs.length === 0, errorLogs.join('\n').slice(0, 1200));

console.log('=== GLB IMPORT RESULTS ===');
for (const item of results) {
    console.log(`${item.pass ? 'PASS' : 'FAIL'}  ${item.name}  ::  ${item.detail}`);
}
console.log('=== SCREENSHOTS ===');
console.log([initialShot, walkShot, runShot, attackShot, hitShot, deathShot].join('\n'));
console.log('=== DEMO LOGS ===');
console.log(logs.filter((line) => line.includes('[DemoA]')).join('\n') || '(none)');
console.log('=== FINAL SNAPSHOT ===');
console.log(JSON.stringify(await snapshot(), null, 2));

ws.close();
stopChrome();
await sleep(800);
if (process.platform !== 'win32') {
    try { process.kill(-chrome.pid, 'SIGKILL'); } catch {}
}
process.exit(results.every((item) => item.pass) ? 0 : 1);
