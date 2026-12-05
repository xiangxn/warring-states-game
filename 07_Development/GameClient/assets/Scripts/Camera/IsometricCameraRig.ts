import { _decorator, Camera, Color, Component, Layers, Vec3 } from 'cc';
import { DemoCameraConfig } from '../Config/DemoConfigTypes';

const { ccclass } = _decorator;

export type CameraAction = 'zoomIn' | 'zoomOut' | 'rotateLeft' | 'rotateRight' | 'reset';

export interface CameraDebugState {
    pitchDegrees: number;
    yawDegrees: number;
    targetYawDegrees: number;
    orthoHeight: number;
    targetOrthoHeight: number;
    position: { x: number; y: number; z: number };
}

const DEG_TO_RAD = Math.PI / 180;

/**
 * Fixed-pitch orthographic isometric camera.
 *
 * Pitch stays at the configured isometric elevation. Yaw is restricted around
 * the default 45° composition so rotating never turns the demo into a flat
 * front/side view. All tuning values come from DemoAConfig.
 */
@ccclass('IsometricCameraRig')
export class IsometricCameraRig extends Component {
    private config!: DemoCameraConfig;
    private camera: Camera | null = null;
    private yaw = 45;
    private yawTarget = 45;
    private orthoHeight = 7.8;
    private orthoHeightTarget = 7.8;

    initialize(config: DemoCameraConfig): void {
        this.config = config;
        this.yaw = config.yawDegrees;
        this.yawTarget = config.yawDegrees;
        this.orthoHeight = config.orthoHeight;
        this.orthoHeightTarget = config.orthoHeight;

        const camera = this.node.addComponent(Camera);
        camera.projection = Camera.ProjectionType.ORTHO;
        camera.priority = 0;
        camera.near = config.near;
        camera.far = config.far;
        camera.orthoHeight = config.orthoHeight;
        camera.clearFlags = Camera.ClearFlag.SOLID_COLOR;
        camera.clearColor = new Color().fromHEX(config.clearColorHex);
        camera.visibility = Layers.Enum.DEFAULT;
        this.camera = camera;

        this.applyCameraPose();
    }

    handleAction(action: CameraAction): void {
        switch (action) {
            case 'zoomIn':
                this.orthoHeightTarget = Math.max(
                    this.config.minOrthoHeight,
                    this.orthoHeightTarget - this.config.zoomStep,
                );
                break;
            case 'zoomOut':
                this.orthoHeightTarget = Math.min(
                    this.config.maxOrthoHeight,
                    this.orthoHeightTarget + this.config.zoomStep,
                );
                break;
            case 'rotateLeft':
                this.yawTarget = Math.max(
                    this.config.minYawDegrees,
                    this.yawTarget - this.config.yawStepDegrees,
                );
                break;
            case 'rotateRight':
                this.yawTarget = Math.min(
                    this.config.maxYawDegrees,
                    this.yawTarget + this.config.yawStepDegrees,
                );
                break;
            case 'reset':
                this.yawTarget = this.config.yawDegrees;
                this.orthoHeightTarget = this.config.orthoHeight;
                break;
            default:
                break;
        }
    }

    update(dt: number): void {
        if (!this.camera) {
            return;
        }
        const blend = 1 - Math.exp(-this.config.smoothing * dt);
        this.yaw += (this.yawTarget - this.yaw) * blend;
        this.orthoHeight += (this.orthoHeightTarget - this.orthoHeight) * blend;

        if (Math.abs(this.yawTarget - this.yaw) < 0.01) {
            this.yaw = this.yawTarget;
        }
        if (Math.abs(this.orthoHeightTarget - this.orthoHeight) < 0.001) {
            this.orthoHeight = this.orthoHeightTarget;
        }
        this.applyCameraPose();
    }

    setDebugOrthoHeight(value: number): void {
        if (!Number.isFinite(value)) {
            return;
        }
        this.orthoHeightTarget = Math.max(1, Math.min(20, value));
    }

    getDebugState(): CameraDebugState {
        const position = this.node.position;
        return {
            pitchDegrees: this.config.pitchDegrees,
            yawDegrees: this.yaw,
            targetYawDegrees: this.yawTarget,
            orthoHeight: this.orthoHeight,
            targetOrthoHeight: this.orthoHeightTarget,
            position: { x: position.x, y: position.y, z: position.z },
        };
    }

    private applyCameraPose(): void {
        if (!this.camera) {
            return;
        }
        const yaw = this.yaw * DEG_TO_RAD;
        const pitch = this.config.pitchDegrees * DEG_TO_RAD;
        const target = this.config.target;
        const horizontal = this.config.distance * Math.cos(pitch);
        this.node.setPosition(
            target.x + horizontal * Math.sin(yaw),
            target.y + this.config.distance * Math.sin(pitch),
            target.z + horizontal * Math.cos(yaw),
        );
        this.node.lookAt(new Vec3(target.x, target.y, target.z));
        this.camera.orthoHeight = this.orthoHeight;
    }
}
