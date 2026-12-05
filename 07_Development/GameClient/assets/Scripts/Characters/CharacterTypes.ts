import { Node } from 'cc';
import { CharacterViewKind, DemoCharacterConfig } from '../Config/DemoConfigTypes';

export const CHARACTER_STATES = ['idle', 'walk', 'run', 'attack', 'hit', 'death'] as const;
export type CharacterState = typeof CHARACTER_STATES[number];

/** States exposed by the demo test toolbar. */
export const DEMO_UI_CHARACTER_STATES: CharacterState[] = ['idle', 'walk', 'run', 'attack', 'hit', 'death'];

export interface CharacterDebugState {
    state: CharacterState;
    position: { x: number; y: number; z: number };
    facingYawDegrees: number;
    viewKind: CharacterViewKind;
    activeClip: string | null;
    viewDebug?: Record<string, unknown> | null;
}

/**
 * Presentation-side character contract.
 *
 * Gameplay/controller code owns position, facing and state decisions. A view
 * only builds visual content and plays the requested animation state. Replacing
 * the placeholder with a Blender-authored GLB means supplying a new
 * implementation of this interface, not rewriting the scene or controller.
 */
export interface ICharacterView {
    readonly kind: CharacterViewKind;
    build(parent: Node, config: DemoCharacterConfig): void;
    play(state: CharacterState): void;
    tick(dt: number): void;
    getActiveClipName(): string | null;
    getDebugInfo?(): Record<string, unknown>;
    debugSampleClip?(clipName: string, timeSeconds: number): boolean;
    dispose(): void;
}
