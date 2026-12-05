/**
 * Demo A configuration types and demo-only defaults.
 *
 * These values are scene/technical test inputs, not approved game balance,
 * camera specifications or final art direction. They live in a JSON asset so
 * the camera, scene and placeholder-character setup can be tuned without
 * touching component logic.
 */

export interface Vec3Config {
    x: number;
    y: number;
    z: number;
}

export type CharacterViewKind = 'placeholder' | 'glb';
export type ShadowMode = 'shadowMap' | 'planar' | 'off';

export interface DemoCameraConfig {
    pitchDegrees: number;
    yawDegrees: number;
    minYawDegrees: number;
    maxYawDegrees: number;
    yawStepDegrees: number;
    distance: number;
    target: Vec3Config;
    orthoHeight: number;
    minOrthoHeight: number;
    maxOrthoHeight: number;
    zoomStep: number;
    smoothing: number;
    near: number;
    far: number;
    clearColorHex: string;
}

export interface DemoLightingConfig {
    mainLightColorHex: string;
    mainLightIlluminance: number;
    mainLightPosition: Vec3Config;
    ambientSkyColorHex: string;
    ambientGroundColorHex: string;
    ambientSkyIllum: number;
    shadowMode: ShadowMode;
    shadowColorHex: string;
    shadowAlpha: number;
    shadowMapSize: number;
    shadowPcf: number;
    shadowDistance: number;
    shadowFixedArea: boolean;
    shadowOrthoSize: number;
    shadowSaturation: number;
}

export interface DemoEnvironmentConfig {
    groundSize: number;
    groundThickness: number;
    gridCellSize: number;
    grassColorHex: string;
    gridColorHex: string;
    borderColorHex: string;
    stoneColorHex: string;
    stoneShadeColorHex: string;
    grassTuftColorHex: string;
    woodColorHex: string;
    clothColorHex: string;
}

export interface CharacterPaletteConfig {
    tunicHex: string;
    trousersHex: string;
    skinHex: string;
    helmetHex: string;
    metalHex: string;
    woodHex: string;
    bootsHex: string;
    blobShadowHex: string;
    blobShadowAlpha: number;
}

export interface DemoCharacterConfig {
    view: CharacterViewKind;
    glbPrefabPath: string;
    scale: number;
    yawOffsetDegrees: number;
    modelOffset: Vec3Config;
    spawn: Vec3Config;
    initialYawDegrees: number;
    walkSpeed: number;
    runSpeed: number;
    patrolHalfWidth: number;
    turnSpeedDegrees: number;
    attackDuration: number;
    hitDuration: number;
    deathDuration: number;
    animationClips: Record<string, string>;
    palette: CharacterPaletteConfig;
}

export interface DemoUiConfig {
    title: string;
    subtitle: string;
    showProfiler: boolean;
    exposeTestApi: boolean;
}

export interface DemoScreenConfig {
    designWidth: number;
    designHeight: number;
}

export interface DemoAConfig {
    version: number;
    demoOnly: boolean;
    screen: DemoScreenConfig;
    camera: DemoCameraConfig;
    lighting: DemoLightingConfig;
    environment: DemoEnvironmentConfig;
    character: DemoCharacterConfig;
    ui: DemoUiConfig;
}

export const DEFAULT_DEMO_A_CONFIG: DemoAConfig = {
    version: 1,
    demoOnly: true,
    screen: {
        designWidth: 1280,
        designHeight: 720,
    },
    camera: {
        pitchDegrees: 45,
        yawDegrees: 45,
        minYawDegrees: 15,
        maxYawDegrees: 75,
        yawStepDegrees: 15,
        distance: 26,
        target: { x: 0, y: 0.95, z: 0 },
        orthoHeight: 8.2,
        minOrthoHeight: 5.2,
        maxOrthoHeight: 12,
        zoomStep: 0.9,
        smoothing: 10,
        near: 0.1,
        far: 200,
        clearColorHex: '#BEE4F3',
    },
    lighting: {
        mainLightColorHex: '#FFF4DE',
        mainLightIlluminance: 80000,
        mainLightPosition: { x: 8, y: 12, z: 6 },
        ambientSkyColorHex: '#75A3CC',
        ambientGroundColorHex: '#3D3629',
        ambientSkyIllum: 22000,
        shadowMode: 'shadowMap',
        shadowColorHex: '#2D372D',
        shadowAlpha: 0.45,
        shadowMapSize: 1024,
        shadowPcf: 2,
        shadowDistance: 30,
        shadowFixedArea: true,
        shadowOrthoSize: 15,
        shadowSaturation: 0.65,
    },
    environment: {
        groundSize: 12,
        groundThickness: 0.3,
        gridCellSize: 2,
        grassColorHex: '#88B85F',
        gridColorHex: '#6F9C4B',
        borderColorHex: '#C9AD85',
        stoneColorHex: '#A7A195',
        stoneShadeColorHex: '#8C877C',
        grassTuftColorHex: '#5F8F43',
        woodColorHex: '#8A6544',
        clothColorHex: '#C94F43',
    },
    character: {
        view: 'placeholder',
        glbPrefabPath: '',
        scale: 1,
        yawOffsetDegrees: 0,
        modelOffset: { x: 0, y: 0, z: 0 },
        spawn: { x: 0, y: 0, z: 0 },
        initialYawDegrees: 45,
        walkSpeed: 1.1,
        runSpeed: 2.6,
        patrolHalfWidth: 2.4,
        turnSpeedDegrees: 540,
        attackDuration: 1.2,
        hitDuration: 0.5,
        deathDuration: 2,
        animationClips: {
            idle: 'Idle',
            walk: 'Walk',
            run: 'Run',
            attack: 'Attack',
            hit: 'Hit',
            death: 'Death',
        },
        palette: {
            tunicHex: '#C9543F',
            trousersHex: '#4A4038',
            skinHex: '#F1C9A5',
            helmetHex: '#B87A42',
            metalHex: '#8FA1A8',
            woodHex: '#8A6544',
            bootsHex: '#3B3733',
            blobShadowHex: '#26311F',
            blobShadowAlpha: 0.26,
        },
    },
    ui: {
        title: 'DEMO A · 45° 等距场景验证',
        subtitle: 'Cocos Creator 3.8.6 · TypeScript · 微信小游戏前置验证',
        showProfiler: false,
        exposeTestApi: true,
    },
};
