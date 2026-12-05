import { Node, Vec3 } from 'cc';
import { CharacterState, ICharacterView } from './CharacterTypes';
import { CharacterPaletteConfig, DemoCharacterConfig } from '../Config/DemoConfigTypes';
import { DemoMaterialFactory } from '../Scene/DemoMaterialFactory';
import { DemoPrimitiveFactory } from '../Scene/DemoPrimitiveFactory';

const DEG_TO_RAD = Math.PI / 180;

/**
 * Demo-only procedural character.
 *
 * It intentionally reads as a gray-box training dummy: simple primitives, a
 * placeholder palette and hand-authored procedural motion. It must never be
 * presented as final Spearman art. The node hierarchy mirrors the future GLB
 * mount so replacing it does not affect TestCharacterController.
 */
export class PlaceholderCharacterView implements ICharacterView {
    readonly kind = 'placeholder' as const;

    private readonly root = new Node('PlaceholderModel');
    private readonly groundRoot = new Node('PlaceholderGround');
    private readonly upperBody = new Node('UpperBody');
    private readonly leftLeg = new Node('LegL');
    private readonly rightLeg = new Node('LegR');
    private readonly leftArm = new Node('ArmL');
    private readonly rightArm = new Node('ArmR');
    private readonly spear = new Node('PlaceholderSpear');

    private palette!: CharacterPaletteConfig;
    private attackDuration = 0.9;
    private hitDuration = 0.5;
    private state: CharacterState = 'idle';
    private stateTime = 0;
    private activeClip: string | null = null;

    constructor(
        private readonly primitives: DemoPrimitiveFactory,
        private readonly materials: DemoMaterialFactory,
    ) {}

    build(parent: Node, config: DemoCharacterConfig): void {
        this.palette = config.palette;
        this.attackDuration = config.attackDuration;
        this.hitDuration = config.hitDuration;
        this.root.addChild(this.upperBody);
        this.leftLeg.name = 'LegL';
        this.rightLeg.name = 'LegR';
        this.leftArm.name = 'ArmL';
        this.rightArm.name = 'ArmR';
        this.root.addChild(this.leftLeg);
        this.root.addChild(this.rightLeg);

        this.buildBlobShadow();
        this.buildLegs();
        this.buildUpperBody();
        this.buildArms();
        this.buildSpear();
        parent.addChild(this.root);
        parent.addChild(this.groundRoot);
        this.applyPose();
    }

    play(state: CharacterState): void {
        this.state = state;
        this.stateTime = 0;
        this.activeClip = `procedural:${state}`;
    }

    tick(dt: number): void {
        this.stateTime += dt;
        this.applyPose();
    }

    getActiveClipName(): string | null {
        return this.activeClip;
    }

    dispose(): void {
        this.root.destroy();
        this.groundRoot.destroy();
    }

    private buildBlobShadow(): void {
        const material = this.materials.createBlobShadowMaterial(
            this.palette.blobShadowHex,
            this.palette.blobShadowAlpha,
        );
        const mesh = this.primitives.cylinderMesh(0.62, 0.012, 24);
        const node = this.primitives.createNode(
            this.groundRoot,
            'BlobShadow',
            mesh,
            material,
            new Vec3(0, 0.018, 0),
            { castShadow: false, receiveShadow: false },
        );
        node.setScale(new Vec3(0.95, 1, 0.72));
    }

    private buildLegs(): void {
        const hipY = 0.9;
        const legMaterial = this.palette.trousersHex;
        const bootMaterial = this.palette.bootsHex;

        this.leftLeg.setPosition(-0.2, hipY, 0);
        this.rightLeg.setPosition(0.2, hipY, 0);
        this.primitives.boxNode(this.leftLeg, 'ThighL', 0.22, 0.72, 0.25, legMaterial,
            new Vec3(0, -0.36, 0), { receiveShadow: true });
        this.primitives.boxNode(this.rightLeg, 'ThighR', 0.22, 0.72, 0.25, legMaterial,
            new Vec3(0, -0.36, 0), { receiveShadow: true });
        this.primitives.boxNode(this.leftLeg, 'BootL', 0.28, 0.18, 0.36, bootMaterial,
            new Vec3(0, -0.78, 0.05), { receiveShadow: true });
        this.primitives.boxNode(this.rightLeg, 'BootR', 0.28, 0.18, 0.36, bootMaterial,
            new Vec3(0, -0.78, 0.05), { receiveShadow: true });
    }

    private buildUpperBody(): void {
        this.upperBody.setPosition(0, 0.9, 0);

        this.primitives.boxNode(this.upperBody, 'Torso', 0.78, 0.82, 0.46, this.palette.tunicHex,
            new Vec3(0, 0.42, 0), { receiveShadow: true });
        this.primitives.boxNode(this.upperBody, 'Belt', 0.8, 0.12, 0.5, this.palette.woodHex,
            new Vec3(0, 0.05, 0), { receiveShadow: true });

        this.primitives.sphereNode(this.upperBody, 'Head', 0.3, this.palette.skinHex,
            new Vec3(0, 1.02, 0), { scale: new Vec3(0.95, 1, 0.92), receiveShadow: true }, 16);
        this.primitives.sphereNode(this.upperBody, 'Helmet', 0.34, this.palette.helmetHex,
            new Vec3(0, 1.12, -0.01), { scale: new Vec3(1, 0.6, 1), receiveShadow: true }, 14);
        this.primitives.boxNode(this.upperBody, 'HelmetCrest', 0.08, 0.26, 0.34, this.palette.woodHex,
            new Vec3(0, 1.34, -0.02), { receiveShadow: true });
        this.primitives.boxNode(this.upperBody, 'FaceMark', 0.26, 0.06, 0.02, '#3B3733',
            new Vec3(0, 1.0, 0.29), { castShadow: false, receiveShadow: false });
    }

    private buildArms(): void {
        this.upperBody.addChild(this.leftArm);
        this.upperBody.addChild(this.rightArm);
        this.leftArm.setPosition(-0.5, 0.72, 0);
        this.rightArm.setPosition(0.5, 0.72, 0);

        this.primitives.boxNode(this.leftArm, 'ArmL', 0.17, 0.62, 0.19, this.palette.skinHex,
            new Vec3(0, -0.28, 0), { receiveShadow: true });
        this.primitives.boxNode(this.rightArm, 'ArmR', 0.17, 0.62, 0.19, this.palette.skinHex,
            new Vec3(0, -0.28, 0), { receiveShadow: true });
        this.primitives.sphereNode(this.leftArm, 'HandL', 0.1, this.palette.skinHex,
            new Vec3(0, -0.61, 0), { receiveShadow: true }, 10);
        this.primitives.sphereNode(this.rightArm, 'HandR', 0.1, this.palette.skinHex,
            new Vec3(0, -0.61, 0), { receiveShadow: true }, 10);
    }

    private buildSpear(): void {
        this.upperBody.addChild(this.spear);
        this.spear.setPosition(0.56, 0.28, 0.18);
        this.spear.setRotationFromEuler(new Vec3(5, 0, -5));

        this.primitives.cylinderNode(this.spear, 'Shaft', 0.032, 2.15, this.palette.woodHex,
            new Vec3(0, 0.5, 0), { receiveShadow: true }, 8);
        this.primitives.coneNode(this.spear, 'Spearhead', 0.085, 0.28, this.palette.metalHex,
            new Vec3(0, 1.7, 0), { receiveShadow: true }, 6);
        this.primitives.boxNode(this.spear, 'Grip', 0.07, 0.22, 0.07, this.palette.helmetHex,
            new Vec3(0, 0.2, 0), { receiveShadow: true });
    }

    private applyPose(): void {
        // Reset all animated transforms before applying the current state.
        this.leftLeg.setRotationFromEuler(0, 0, 0);
        this.rightLeg.setRotationFromEuler(0, 0, 0);
        this.leftArm.setRotationFromEuler(0, 0, 0);
        this.rightArm.setRotationFromEuler(0, 0, 0);
        this.upperBody.setPosition(0, 0.9, 0);
        this.upperBody.setRotationFromEuler(0, 0, 0);
        this.spear.setPosition(0.56, 0.28, 0.18);
        this.spear.setRotationFromEuler(new Vec3(5, 0, -5));
        this.root.setPosition(0, 0, 0);
        this.root.setRotationFromEuler(0, 0, 0);
        this.groundRoot.setPosition(0, 0, 0);

        const t = this.stateTime;
        switch (this.state) {
            case 'idle':
                this.animateIdle(t);
                break;
            case 'walk':
                this.animateLocomotion(t, 1.6, 0.5, 0.3, 0.035);
                break;
            case 'run':
                this.animateLocomotion(t, 2.7, 0.8, 0.55, 0.075);
                this.upperBody.setRotationFromEuler(new Vec3(8, 0, 0));
                break;
            case 'attack':
                this.animateAttack(t);
                break;
            case 'hit':
                this.animateHit(t);
                break;
            case 'death':
                this.animateDeath(t);
                break;
            default:
                break;
        }
    }

    private animateIdle(t: number): void {
        this.upperBody.setPosition(0, 0.9 + Math.sin(t * 2.1) * 0.025, 0);
        const sway = Math.sin(t * 1.3) * 0.03;
        this.leftArm.setRotationFromEuler(new Vec3(sway, 0, 0));
        this.rightArm.setRotationFromEuler(new Vec3(-sway, 0, 0));
    }

    private animateLocomotion(t: number, frequency: number, legAmplitude: number, armAmplitude: number, bob: number): void {
        const cycle = t * Math.PI * 2 * frequency;
        const swing = Math.sin(cycle);
        this.leftLeg.setRotationFromEuler(new Vec3(swing * legAmplitude, 0, 0));
        this.rightLeg.setRotationFromEuler(new Vec3(-swing * legAmplitude, 0, 0));
        this.leftArm.setRotationFromEuler(new Vec3(-swing * armAmplitude, 0, 0));
        this.rightArm.setRotationFromEuler(new Vec3(swing * armAmplitude, 0, 0));
        this.upperBody.setPosition(0, 0.9 + Math.abs(Math.sin(cycle * 2)) * bob, 0);
    }

    private animateAttack(t: number): void {
        const progress = clamp01(t / this.attackDuration);
        const windup = smoothStep(0, 0.28, progress);
        const thrust = smoothStep(0.28, 0.5, progress);
        const recover = smoothStep(0.72, 1, progress);
        const lunge = thrust * (1 - recover);
        const pullback = windup * (1 - thrust);

        // A small root lunge makes the placeholder attack readable from the
        // 45° camera even though this is not a final animation.
        this.root.setPosition(0, 0, lunge * 0.42);
        this.groundRoot.setPosition(0, 0, lunge * 0.42);
        this.upperBody.setPosition(0, 0.9, -pullback * 0.12 + lunge * 0.2);
        this.upperBody.setRotationFromEuler(new Vec3(-pullback * 7 + lunge * 9, 0, 0));
        this.rightArm.setRotationFromEuler(new Vec3(-28 - pullback * 30 + lunge * 76, 0, -8));
        this.leftArm.setRotationFromEuler(new Vec3(-12 + lunge * 22, 0, 6));
        this.spear.setPosition(0.56, 0.3 + lunge * 0.06, 0.18 - pullback * 0.18 + lunge * 0.62);
        this.spear.setRotationFromEuler(new Vec3(5 - lunge * 80, 0, -5));
        this.leftLeg.setRotationFromEuler(new Vec3(-lunge * 12, 0, 0));
        this.rightLeg.setRotationFromEuler(new Vec3(lunge * 15, 0, 0));
    }

    private animateHit(t: number): void {
        const decay = Math.max(0, 1 - t / Math.max(0.1, this.hitDuration * 0.9));
        this.upperBody.setPosition(0, 0.9, -0.18 * decay);
        this.upperBody.setRotationFromEuler(new Vec3(-14 * decay, 8 * decay, 0));
        this.leftArm.setRotationFromEuler(new Vec3(12 * decay, 0, -10 * decay));
        this.rightArm.setRotationFromEuler(new Vec3(8 * decay, 0, 10 * decay));
    }

    private animateDeath(t: number): void {
        const fall = smoothStep(0, 0.65, t);
        this.root.setRotationFromEuler(new Vec3(fall * 88, 0, 0));
        this.root.setPosition(0, fall * 0.08, 0);
        this.leftArm.setRotationFromEuler(new Vec3(fall * 25, 0, 0));
        this.rightArm.setRotationFromEuler(new Vec3(fall * 35, 0, 0));
        const settled = smoothStep(0.65, 1, t);
        this.upperBody.setPosition(0, 0.9 - settled * 0.04, 0);
    }
}

function clamp01(value: number): number {
    return Math.min(1, Math.max(0, value));
}

function smoothStep(edge0: number, edge1: number, value: number): number {
    const t = clamp01((value - edge0) / Math.max(0.0001, edge1 - edge0));
    return t * t * (3 - 2 * t);
}
