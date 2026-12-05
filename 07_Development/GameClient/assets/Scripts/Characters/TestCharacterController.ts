import { _decorator, Component, Node, Vec3 } from 'cc';
import { CharacterState, CharacterDebugState, ICharacterView } from './CharacterTypes';
import { DemoCharacterConfig } from '../Config/DemoConfigTypes';

const { ccclass } = _decorator;

/**
 * Demo-only character harness.
 *
 * Owns root position/rotation and state timers, while ICharacterView owns the
 * visual implementation. Replacing the placeholder therefore never requires
 * editing movement, camera or UI code.
 */
@ccclass('TestCharacterController')
export class TestCharacterController extends Component {
    private view: ICharacterView | null = null;
    private config!: DemoCharacterConfig;
    private mount: Node | null = null;
    private state: CharacterState = 'idle';
    private stateTime = 0;
    private facingYaw = 45;
    private patrolDirection = 1;
    private debugFrozen = false;

    initialize(view: ICharacterView, config: DemoCharacterConfig): void {
        this.view = view;
        this.config = config;
        this.facingYaw = config.initialYawDegrees;

        this.mount = new Node('ModelMount');
        this.mount.setScale(new Vec3(config.scale, config.scale, config.scale));
        this.mount.setPosition(new Vec3(config.modelOffset.x, config.modelOffset.y, config.modelOffset.z));
        this.mount.setRotationFromEuler(0, config.yawOffsetDegrees, 0);
        this.node.addChild(this.mount);

        view.build(this.mount, config);
        this.reset();
    }

    play(state: CharacterState): void {
        this.state = state;
        this.stateTime = 0;
        this.view?.play(state);
    }

    update(dt: number): void {
        if (!this.view || !this.config || this.debugFrozen) {
            return;
        }

        this.stateTime += dt;
        this.updateOneShotTimeout();
        this.updateMovement(dt);
        this.view.tick(dt);
    }

    reset(): void {
        this.state = 'idle';
        this.stateTime = 0;
        this.patrolDirection = 1;
        this.facingYaw = this.config.initialYawDegrees;
        this.node.setPosition(new Vec3(
            this.config.spawn.x,
            this.config.spawn.y,
            this.config.spawn.z,
        ));
        this.node.setRotationFromEuler(0, this.facingYaw, 0);
        this.view?.play('idle');
    }

    debugSampleClip(clipName: string, timeSeconds: number): boolean {
        this.debugFrozen = true;
        this.stateTime = 0;
        return this.view?.debugSampleClip?.(clipName, timeSeconds) ?? false;
    }

    debugResume(): void {
        this.debugFrozen = false;
        this.reset();
    }

    getDebugState(): CharacterDebugState {
        const position = this.node.position;
        return {
            state: this.state,
            position: { x: position.x, y: position.y, z: position.z },
            facingYawDegrees: this.facingYaw,
            viewKind: this.view?.kind ?? 'placeholder',
            activeClip: this.view?.getActiveClipName() ?? null,
            viewDebug: this.view?.getDebugInfo?.() ?? null,
        };
    }

    onDestroy(): void {
        this.view?.dispose();
        this.view = null;
    }

    private updateOneShotTimeout(): void {
        let duration = 0;
        switch (this.state) {
            case 'attack':
                duration = this.config.attackDuration;
                break;
            case 'hit':
                duration = this.config.hitDuration;
                break;
            case 'death':
                duration = this.config.deathDuration;
                break;
            default:
                return;
        }
        if (this.stateTime >= duration) {
            this.play('idle');
        }
    }

    private updateMovement(dt: number): void {
        if (this.state !== 'walk' && this.state !== 'run') {
            return;
        }

        const speed = this.state === 'run' ? this.config.runSpeed : this.config.walkSpeed;
        const halfWidth = this.config.patrolHalfWidth;
        let x = this.node.position.x + this.patrolDirection * speed * dt;
        if (x > this.config.spawn.x + halfWidth) {
            x = this.config.spawn.x + halfWidth;
            this.patrolDirection = -1;
        } else if (x < this.config.spawn.x - halfWidth) {
            x = this.config.spawn.x - halfWidth;
            this.patrolDirection = 1;
        }
        this.node.setPosition(x, this.config.spawn.y, this.config.spawn.z);

        // Placeholder/GLB content is authored facing +Z; moving along X is ±90°.
        const targetYaw = this.patrolDirection > 0 ? 90 : -90;
        this.turnToward(targetYaw, dt);
    }

    private turnToward(targetYaw: number, dt: number): void {
        let delta = ((targetYaw - this.facingYaw + 540) % 360) - 180;
        const maxStep = this.config.turnSpeedDegrees * dt;
        if (Math.abs(delta) > maxStep) {
            delta = Math.sign(delta) * maxStep;
        }
        this.facingYaw += delta;
        this.node.setRotationFromEuler(0, this.facingYaw, 0);
    }
}
