import { JsonAsset, resources } from 'cc';
import { DEFAULT_DEMO_A_CONFIG, DemoAConfig } from './DemoConfigTypes';

const CONFIG_RESOURCE_PATH = 'DemoA/DemoAConfig';

function isRecord(value: unknown): value is Record<string, unknown> {
    return typeof value === 'object' && value !== null && !Array.isArray(value);
}

/**
 * Merge untrusted JSON over the typed defaults. Only keys and primitive types
 * present in the defaults are accepted, so a malformed config degrades back to
 * known demo values instead of injecting unexpected shapes.
 */
function mergeOverDefaults<T>(defaults: T, raw: unknown): T {
    if (!isRecord(raw)) {
        if (typeof defaults !== 'object' || defaults === null) {
            return defaults;
        }
        return cloneDefaults(defaults);
    }

    if (Array.isArray(defaults) || typeof defaults !== 'object' || defaults === null) {
        return cloneDefaults(defaults);
    }

    const source = defaults as Record<string, unknown>;
    const target: Record<string, unknown> = {};
    for (const key of Object.keys(source)) {
        const defaultValue = source[key];
        if (!(key in raw)) {
            target[key] = cloneDefaults(defaultValue);
            continue;
        }
        const rawValue = raw[key];
        if (isRecord(defaultValue) && isRecord(rawValue)) {
            target[key] = mergeOverDefaults(defaultValue, rawValue);
        } else if (typeof rawValue === typeof defaultValue
            && (typeof rawValue !== 'number' || Number.isFinite(rawValue))) {
            target[key] = rawValue;
        } else {
            target[key] = cloneDefaults(defaultValue);
        }
    }
    return target as T;
}

function cloneDefaults<T>(value: T): T {
    if (Array.isArray(value)) {
        return value.map((entry) => cloneDefaults(entry)) as unknown as T;
    }
    if (typeof value === 'object' && value !== null) {
        const out: Record<string, unknown> = {};
        for (const key of Object.keys(value as Record<string, unknown>)) {
            out[key] = cloneDefaults((value as Record<string, unknown>)[key]);
        }
        return out as T;
    }
    return value;
}

function normalize(config: DemoAConfig): DemoAConfig {
    config.screen.designWidth = clamp(config.screen.designWidth, 320, 4096);
    config.screen.designHeight = clamp(config.screen.designHeight, 320, 4096);

    const camera = config.camera;
    camera.pitchDegrees = clamp(camera.pitchDegrees, 15, 80);
    camera.minYawDegrees = clamp(camera.minYawDegrees, 0, 90);
    camera.maxYawDegrees = clamp(camera.maxYawDegrees, camera.minYawDegrees, 90);
    camera.yawDegrees = clamp(camera.yawDegrees, camera.minYawDegrees, camera.maxYawDegrees);
    camera.yawStepDegrees = Math.max(1, camera.yawStepDegrees);
    camera.minOrthoHeight = Math.max(1, camera.minOrthoHeight);
    camera.maxOrthoHeight = Math.max(camera.minOrthoHeight, camera.maxOrthoHeight);
    camera.orthoHeight = clamp(camera.orthoHeight, camera.minOrthoHeight, camera.maxOrthoHeight);
    camera.zoomStep = Math.max(0.1, camera.zoomStep);
    camera.smoothing = Math.max(0.1, camera.smoothing);

    const character = config.character;
    character.scale = clamp(character.scale, 0.1, 10);
    character.patrolHalfWidth = Math.max(0, character.patrolHalfWidth);
    character.walkSpeed = Math.max(0, character.walkSpeed);
    character.runSpeed = Math.max(character.walkSpeed, character.runSpeed);
    character.turnSpeedDegrees = Math.max(1, character.turnSpeedDegrees);
    character.attackDuration = Math.max(0.1, character.attackDuration);
    character.hitDuration = Math.max(0.1, character.hitDuration);
    character.deathDuration = Math.max(0.1, character.deathDuration);

    const env = config.environment;
    env.groundSize = clamp(env.groundSize, 2, 100);
    env.groundThickness = clamp(env.groundThickness, 0.02, 5);
    env.gridCellSize = clamp(env.gridCellSize, 0.25, env.groundSize);
    return config;
}

function clamp(value: number, min: number, max: number): number {
    return Math.min(max, Math.max(min, value));
}

/**
 * Demo-only URL override used by the Blender GLB import smoke test.
 *
 * Example:
 *   /?demoView=glb&demoGlbPath=Characters/TestDummy/TestDummy_Game_v01
 *
 * This does not change the default placeholder view; it only lets the browser
 * test select an imported GLB prefab without editing DemoAConfig.json.
 */
function applyDemoUrlOverrides(config: DemoAConfig): DemoAConfig {
    const search = (globalThis as unknown as { location?: { search?: string } }).location?.search ?? '';
    if (!search) {
        return config;
    }
    const params = new URLSearchParams(search);
    if (params.get('demoView') === 'glb') {
        const glbPath = params.get('demoGlbPath');
        if (glbPath && glbPath.trim().length > 0) {
            config.character.view = 'glb';
            config.character.glbPrefabPath = glbPath.trim();
        }
    }
    return config;
}

/**
 * Load the demo config from assets/resources/DemoA/DemoAConfig.json.
 * Missing or malformed data falls back to DEFAULT_DEMO_A_CONFIG.
 */
export function loadDemoConfig(): Promise<DemoAConfig> {
    return new Promise((resolve) => {
        resources.load(CONFIG_RESOURCE_PATH, JsonAsset, (error, asset) => {
            if (error || !asset) {
                console.warn(`[DemoA] Config load failed (${CONFIG_RESOURCE_PATH}); using defaults.`, error);
                resolve(applyDemoUrlOverrides(normalize(mergeOverDefaults(DEFAULT_DEMO_A_CONFIG, null))));
                return;
            }
            const merged = mergeOverDefaults(DEFAULT_DEMO_A_CONFIG, asset.json);
            resolve(applyDemoUrlOverrides(normalize(merged)));
        });
    });
}
