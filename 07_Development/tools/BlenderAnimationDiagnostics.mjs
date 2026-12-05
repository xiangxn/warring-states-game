/**
 * Deterministic GLB animation diagnostics for Demo A.
 *
 * Samples Attack/Death at fixed clip times, pauses the animation state, and
 * captures close-up screenshots. Run once with baked animation and once with
 * demoBaked=0 (non-baked) to compare Cocos playback paths.
 *
 * Usage:
 *   node 07_Development/tools/BlenderAnimationDiagnostics.mjs \
 *     http://127.0.0.1:8123/ 09_Testing/Reports/BlenderAnimationDiagnostics
 *
 * Env:
 *   DEMO_BAKED=1|0       default 1
 *   DEMO_PLAYBACK=1      play clips at normal speed instead of exact-time sampling
 *   DEMO_A_CHROME=...    Chromium executable
 *   DEMO_A_GPU=1         omit SwiftShader flags
 *   DEMO_A_HEADLESS=none omit --headless
 *   DEMO_GLB_PATH=...    prefab resource path
 */

import { spawn } from 'node:child_process';
import fs from 'node:fs';

const CHROME = process.env.DEMO_A_CHROME
    || `${process.env.HOME}/Library/Caches/ms-playwright/chromium_headless_shell-1217/chrome-headless-shell-mac-x64/chrome-headless-shell`;
const BASE_URL = process.env.DEMO_A_URL || process.argv[2] || 'http://127.0.0.1:8123/';
const OUT_ROOT = process.env.DEMO_A_OUT || process.argv[3] || '09_Testing/Reports/BlenderAnimationDiagnostics';
const MODE = process.env.DEMO_BAKED === '0' ? 'nonbaked' : 'baked';
const PLAYBACK = process.env.DEMO_PLAYBACK === '1';
const CAPTURE_PREFIX = PLAYBACK ? `play-${MODE}` : MODE;
const OUT_DIR = `${OUT_ROOT}/${PLAYBACK ? `playback-${MODE}` : MODE}`;
const PORT = Number(process.env.DEMO_A_CDP_PORT || 9339);
const PROFILE = process.env.DEMO_A_CHROME_PROFILE || `/tmp/demo-anim-diag-${process.pid}`;
const GLB_PATH = process.env.DEMO_GLB_PATH || 'Characters/TestDummy/TestDummy_Game_v01/TestDummy_Game_v01';
const GPU_MODE = process.env.DEMO_A_GPU === '1';
const HEADLESS_FLAG = process.env.DEMO_A_HEADLESS || '--headless';
const HEADLESS_ARGS = HEADLESS_FLAG === 'none' ? [] : [HEADLESS_FLAG];
const URL_TO_OPEN = `${BASE_URL.replace(/\/$/, '')}/?demoView=glb&demoGlbPath=${encodeURIComponent(GLB_PATH)}&demoBaked=${MODE === 'nonbaked' ? '0' : '1'}`;

const DEFAULT_CLIPS = {
    Attack: { duration: 1.0, fractions: [0, 0.25, 0.5, 0.75, 1.0] },
    Death: { duration: 1.5, fractions: [0, 0.25, 0.5, 0.75, 1.0] },
};
const CLIPS = process.env.DEMO_CLIPS ? JSON.parse(process.env.DEMO_CLIPS) : DEFAULT_CLIPS;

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

await send('Page.enable');
await send('Runtime.enable');
await send('Page.navigate', { url: URL_TO_OPEN });
await waitReady();
await sleep(800);

const captures = [];
const records = [];

async function capture(clipName, fraction, timeSeconds) {
    const accepted = await evalJs(
        `globalThis.__DEMO_A__.sampleCharacterClip(${JSON.stringify(clipName)}, ${timeSeconds})`,
    );
    await sleep(250);
    const snap = await snapshot();
    const pct = String(Math.round(fraction * 100)).padStart(3, '0');
    const file = await shot(`${CAPTURE_PREFIX}_${clipName}_${pct}pct_t${timeSeconds.toFixed(3)}`);
    const record = {
        mode: MODE,
        playback: false,
        clip: clipName,
        fraction,
        requestedTime: timeSeconds,
        accepted,
        activeClip: snap.character.activeClip,
        state: snap.character.state,
        viewDebug: snap.character.viewDebug,
        file,
    };
    captures.push(file);
    records.push(record);
    console.log(`CAPTURE ${MODE} ${clipName} ${pct}% t=${timeSeconds.toFixed(3)} accepted=${accepted} active=${snap.character.activeClip}`);
}

// Close-up camera for readable poses.
await evalJs('globalThis.__DEMO_A__.setCameraOrtho(2.2)');
await sleep(1200);

if (PLAYBACK) {
    for (const [clipName, entry] of Object.entries(CLIPS)) {
        const stateName = clipName.toLowerCase();
        const accepted = await evalJs(`globalThis.__DEMO_A__.pressCharacter(${JSON.stringify(stateName)})`);
        const startedAt = Date.now();
        for (const fraction of entry.fractions) {
            const targetMs = fraction * entry.duration * 1000;
            const waitMs = targetMs - (Date.now() - startedAt);
            if (waitMs > 0) {
                await sleep(waitMs);
            }
            const snap = await snapshot();
            const pct = String(Math.round(fraction * 100)).padStart(3, '0');
            const file = await shot(`${CAPTURE_PREFIX}_${clipName}_${pct}pct_play`);
            records.push({
                mode: MODE,
                playback: true,
                clip: clipName,
                fraction,
                accepted,
                activeClip: snap.character.activeClip,
                state: snap.character.state,
                viewDebug: snap.character.viewDebug,
                file,
            });
            captures.push(file);
            console.log(`CAPTURE PLAY ${MODE} ${clipName} ${pct}% accepted=${accepted} state=${snap.character.state} active=${snap.character.activeClip}`);
        }
        await evalJs('globalThis.__DEMO_A__.resumeCharacter()');
        await sleep(400);
    }
} else {
    for (const [clipName, entry] of Object.entries(CLIPS)) {
        for (const fraction of entry.fractions) {
            await capture(clipName, fraction, entry.duration * fraction);
        }
    }
}

await evalJs('globalThis.__DEMO_A__.resumeCharacter()');
const manifest = {
    mode: MODE,
    url: URL_TO_OPEN,
    generatedAt: new Date().toISOString(),
    clips: CLIPS,
    captures,
    records,
    logs: logs.filter((line) => line.includes('[DemoA]') || line.startsWith('[exception]')),
};
fs.writeFileSync(`${OUT_DIR}/diagnostics_${PLAYBACK ? 'playback-' : ''}${MODE}.json`, JSON.stringify(manifest, null, 2));

console.log('=== DIAGNOSTICS DONE ===');
console.log(JSON.stringify({ mode: MODE, captures: captures.length, outDir: OUT_DIR }, null, 2));

ws.close();
stopChrome();
await sleep(800);
if (process.platform !== 'win32') {
    try { process.kill(-chrome.pid, 'SIGKILL'); } catch {}
}
process.exit(0);
