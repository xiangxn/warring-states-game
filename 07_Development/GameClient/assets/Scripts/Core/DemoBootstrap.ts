import {
    _decorator,
    Color,
    Component,
    DirectionalLight,
    director,
    Material,
    Node,
    profiler,
    Scene,
    Vec3,
    Vec4,
} from 'cc';
import { CameraAction, IsometricCameraRig } from '../Camera/IsometricCameraRig';
import { createCharacterView } from '../Characters/CharacterViewFactory';
import { CharacterState } from '../Characters/CharacterTypes';
import { TestCharacterController } from '../Characters/TestCharacterController';
import { loadDemoConfig } from '../Config/DemoConfigLoader';
import { DemoAConfig, DemoLightingConfig } from '../Config/DemoConfigTypes';
import { EnvironmentBuilder } from '../Scene/EnvironmentBuilder';
import { DemoMaterialFactory } from '../Scene/DemoMaterialFactory';
import { DemoPrimitiveFactory } from '../Scene/DemoPrimitiveFactory';
import { DemoHud } from '../UI/DemoHud';

const { ccclass, property } = _decorator;

interface DemoDebugApi {
    ready: boolean;
    version: string;
    snapshot(): {
        ready: boolean;
        scene: string;
        configVersion: number;
        camera: ReturnType<IsometricCameraRig['getDebugState']>;
        character: ReturnType<TestCharacterController['getDebugState']>;
    };
    pressCamera(action: CameraAction): boolean;
    pressCharacter(state: CharacterState): boolean;
    sampleCharacterClip(clipName: string, timeSeconds: number): boolean;
    resumeCharacter(): void;
    setCameraOrtho(orthoHeight: number): boolean;
    reset(): void;
}

const CAMERA_ACTIONS: CameraAction[] = ['zoomIn', 'zoomOut', 'rotateLeft', 'rotateRight', 'reset'];
const CHARACTER_ACTIONS: CharacterState[] = ['idle', 'walk', 'run', 'attack', 'hit', 'death'];

function hexToVec4(hex: string): Vec4 {
    const color = new Color().fromHEX(hex);
    return new Vec4(color.r / 255, color.g / 255, color.b / 255, 1);
}

/**
 * Demo A entry point. The scene intentionally contains one bootstrap node; the
 * test field, camera rig, character, lights and HUD are assembled from code so
 * every reference stays explicit and replaceable while the art pipeline is
 * still being established.
 */
@ccclass('DemoBootstrap')
export class DemoBootstrap extends Component {
    @property({
        type: Material,
        tooltip: 'Demo-only base material. Keeps builtin-standard in the build so runtime material clones resolve.',
    })
    baseMaterial: Material | null = null;

    start(): void {
        void this.bootstrap();
    }

    private async bootstrap(): Promise<void> {
        try {
            const config = await loadDemoConfig();
            const scene = director.getScene();
            if (!scene) {
                throw new Error('No active scene.');
            }
            if (!this.baseMaterial) {
                throw new Error('DemoBootstrap.baseMaterial is not assigned.');
            }

            if (config.ui.showProfiler) {
                profiler.showStats();
            } else {
                profiler.hideStats();
            }

            this.configureSceneGlobals(scene, config);
            this.createMainLight(scene, config.lighting);

            const materials = new DemoMaterialFactory(this.baseMaterial);
            const primitives = new DemoPrimitiveFactory(materials);
            const environment = new EnvironmentBuilder(primitives, config.environment);
            environment.build(scene);

            const cameraNode = new Node('IsometricCameraRig');
            scene.addChild(cameraNode);
            const cameraRig = cameraNode.addComponent(IsometricCameraRig);
            cameraRig.initialize(config.camera);

            const characterNode = new Node('TestCharacter');
            scene.addChild(characterNode);
            const character = characterNode.addComponent(TestCharacterController);
            const view = await createCharacterView(config.character, { primitives, materials });
            character.initialize(view, config.character);

            DemoHud.create(
                scene,
                config.ui,
                {
                    onCameraAction: (action) => cameraRig.handleAction(action),
                    onCharacterState: (state) => character.play(state),
                },
                cameraRig,
                character,
                config.screen.designWidth,
                config.screen.designHeight,
            );

            if (config.ui.exposeTestApi) {
                this.exposeDebugApi(scene, config, cameraRig, character);
            }

            console.log(
                `[DemoA] READY · Cocos Creator 3.8.6 · ${config.screen.designWidth}x${config.screen.designHeight}`
                + ` · ortho=${config.camera.orthoHeight} · pitch=${config.camera.pitchDegrees}`
                + ` · yaw=${config.camera.yawDegrees} · view=${view.kind}`,
            );
        } catch (error) {
            console.error('[DemoA] Bootstrap failed:', error);
        }
    }

    private configureSceneGlobals(scene: Scene, config: DemoAConfig): void {
        const ambient = scene.globals.ambient;
        ambient.skyColor = hexToVec4(config.lighting.ambientSkyColorHex);
        ambient.groundAlbedo = hexToVec4(config.lighting.ambientGroundColorHex);
        ambient.skyIllum = config.lighting.ambientSkyIllum;
        scene.globals.skybox.enabled = false;
        scene.globals.fog.enabled = false;

        const shadows = scene.globals.shadows;
        const mode = config.lighting.shadowMode;
        shadows.enabled = mode !== 'off';
        const shadowColor = new Color().fromHEX(config.lighting.shadowColorHex);
        shadowColor.a = Math.round(config.lighting.shadowAlpha * 255);
        shadows.shadowColor = shadowColor;
        if (mode === 'planar') {
            shadows.type = 0;
            shadows.planeDirection = new Vec3(0, 1, 0);
            shadows.planeHeight = 0;
            shadows.planeBias = 0.001;
        } else if (mode === 'shadowMap') {
            shadows.type = 1;
            shadows.shadowMapSize = config.lighting.shadowMapSize;
            shadows.maxReceived = 4;
        }
    }

    private createMainLight(scene: Scene, config: DemoLightingConfig): Node {
        const node = new Node('MainDirectionalLight');
        scene.addChild(node);
        node.setPosition(new Vec3(
            config.mainLightPosition.x,
            config.mainLightPosition.y,
            config.mainLightPosition.z,
        ));
        node.lookAt(Vec3.ZERO);

        const light = node.addComponent(DirectionalLight);
        light.color = new Color().fromHEX(config.mainLightColorHex);
        light.illuminance = config.mainLightIlluminance;
        light.shadowEnabled = config.shadowMode === 'shadowMap';
        if (light.shadowEnabled) {
            light.shadowPcf = config.shadowPcf;
            light.shadowDistance = config.shadowDistance;
            light.shadowFixedArea = config.shadowFixedArea;
            light.shadowOrthoSize = config.shadowOrthoSize;
            light.shadowNear = 0.1;
            light.shadowFar = 50;
            light.shadowSaturation = config.shadowSaturation;
        }
        return node;
    }

    private exposeDebugApi(
        scene: Scene,
        config: DemoAConfig,
        cameraRig: IsometricCameraRig,
        character: TestCharacterController,
    ): void {
        const api: DemoDebugApi = {
            ready: false,
            version: 'demo-a-1',
            snapshot: () => ({
                ready: api.ready,
                scene: scene.name,
                configVersion: config.version,
                camera: cameraRig.getDebugState(),
                character: character.getDebugState(),
            }),
            pressCamera: (action: CameraAction) => {
                if (CAMERA_ACTIONS.indexOf(action) < 0) {
                    return false;
                }
                cameraRig.handleAction(action);
                return true;
            },
            pressCharacter: (state: CharacterState) => {
                if (CHARACTER_ACTIONS.indexOf(state) < 0) {
                    return false;
                }
                character.play(state);
                return true;
            },
            sampleCharacterClip: (clipName: string, timeSeconds: number) => {
                if (!clipName || !Number.isFinite(timeSeconds)) {
                    return false;
                }
                return character.debugSampleClip(clipName, timeSeconds);
            },
            resumeCharacter: () => {
                character.debugResume();
            },
            setCameraOrtho: (orthoHeight: number) => {
                if (!Number.isFinite(orthoHeight)) {
                    return false;
                }
                cameraRig.setDebugOrthoHeight(orthoHeight);
                return true;
            },
            reset: () => {
                cameraRig.handleAction('reset');
                character.reset();
            },
        };
        api.ready = true;
        (globalThis as unknown as { __DEMO_A__?: DemoDebugApi }).__DEMO_A__ = api;
    }
}
