import { Animation, instantiate, isValid, Mat4, Node, Prefab, SkinnedMeshRenderer } from 'cc';
import { CharacterState, ICharacterView } from './CharacterTypes';
import { DemoCharacterConfig } from '../Config/DemoConfigTypes';

function findNodeByName(root: Node, name: string): Node | null {
    if (root.name === name) {
        return root;
    }
    for (const child of root.children) {
        const found = findNodeByName(child, name);
        if (found) {
            return found;
        }
    }
    return null;
}

function findNodeByPath(root: Node, path: string): Node | null {
    return root.getChildByPath(path);
}

function matSummary(mat: Mat4 | null | undefined): number[] | null {
    if (!mat) {
        return null;
    }
    return [
        mat.m00, mat.m01, mat.m02, mat.m03,
        mat.m04, mat.m05, mat.m06, mat.m07,
        mat.m08, mat.m09, mat.m10, mat.m11,
    ];
}

/**
 * Adapter for a Blender-authored GLB/FBX prefab imported by Cocos Creator.
 *
 * The prefab is expected to expose an Animation/SkeletalAnimation component
 * with clips named by DemoAConfig.character.animationClips. This class is not
 * used by Demo A yet; CharacterViewFactory selects it when the config switches
 * to `view: "glb"` and points at an imported prefab under assets/resources.
 */
export class GlbCharacterView implements ICharacterView {
    readonly kind = 'glb' as const;

    private model: Node | null = null;
    private animation: Animation | null = null;
    private activeClip: string | null = null;
    private readonly warnedClips = new Set<string>();

    constructor(
        private readonly prefab: Prefab,
        private readonly clipByState: Record<string, string>,
    ) {}

    build(parent: Node, _config: DemoCharacterConfig): void {
        this.model = instantiate(this.prefab);
        parent.addChild(this.model);

        this.animation = this.model.getComponent(Animation) ?? this.model.getComponentInChildren(Animation);
        if (!this.animation) {
            console.warn('[DemoA] GLB prefab has no Animation/SkeletalAnimation component.');
        } else {
            const search = (globalThis as unknown as { location?: { search?: string } }).location?.search ?? '';
            if (search.includes('demoBaked=0')) {
                const skeletal = this.animation as unknown as { useBakedAnimation?: boolean };
                if (typeof skeletal.useBakedAnimation === 'boolean') {
                    skeletal.useBakedAnimation = false;
                }
            }
        }
    }

    play(state: CharacterState): void {
        const clipName = this.clipByState[state];
        if (!clipName) {
            this.warnOnce(`no-clip-mapping:${state}`, `[DemoA] No animation clip mapping for state "${state}".`);
            return;
        }
        if (!this.animation) {
            return;
        }
        if (!this.animation.clips.some((clip) => clip !== null && clip.name === clipName)) {
            this.warnOnce(`missing-clip:${clipName}`, `[DemoA] GLB animation clip "${clipName}" was not found.`);
            return;
        }
        this.activeClip = clipName;
        this.animation.stop();
        this.animation.play(clipName);
        const animState = this.animation.getState(clipName);
        if (animState) {
            animState.speed = 1;
        }
    }

    tick(_dt: number): void {
        // Skeletal animation is advanced by the engine's Animation component.
    }

    getActiveClipName(): string | null {
        return this.activeClip;
    }

    debugSampleClip(clipName: string, timeSeconds: number): boolean {
        if (!this.animation) {
            return false;
        }
        this.animation.stop();
        this.animation.play(clipName);
        const state = this.animation.getState(clipName);
        if (!state) {
            return false;
        }
        const duration = state.duration;
        state.time = Math.max(0, Math.min(timeSeconds, duration));
        // Keep the state updating at a fixed time so baked skeletal animation
        // uploads the sampled joint transforms on the next component update.
        state.speed = 0;
        state.sample();
        this.activeClip = clipName;
        return true;
    }

    getDebugInfo(): Record<string, unknown> {
        const clipNames = (this.animation?.clips ?? [])
            .map((clip) => clip?.name ?? null)
            .filter((name): name is string => Boolean(name));
        const state = this.activeClip && this.animation
            ? this.animation.getState(this.activeClip)
            : null;
        const clip = state?.clip as unknown as {
            tracks?: Array<{ path?: string }>;
            duration?: number;
            _tracks?: unknown[];
            _exoticAnimation?: Record<string, unknown>;
        } | null;
        const trackPaths = (clip?.tracks ?? [])
            .map((track) => track?.path ?? null)
            .filter((path): path is string => Boolean(path));
        const exotic = clip?._exoticAnimation;
        const exoticSummary: Record<string, number | string> = {};
        if (exotic) {
            for (const key of Object.keys(exotic)) {
                const value = exotic[key];
                exoticSummary[key] = Array.isArray(value) ? value.length : typeof value;
            }
        }
        const nodeAnimations = (exotic?._nodeAnimations ?? []) as Array<Record<string, unknown>>;
        const nodeAnimationKeys = nodeAnimations[0] ? Object.keys(nodeAnimations[0]) : [];
        const rotationInfo = (suffix: string) => {
            const animation = nodeAnimations.find((entry) => String(entry._path ?? '').endsWith(suffix));
            const track = animation?._rotation as unknown as {
                times?: number[];
                values?: { _values?: number[] };
            } | null;
            return track
                ? {
                    path: animation?._path ?? null,
                    times: track.times?.length ?? null,
                    values: track.values?._values?.length ?? null,
                    first: track.values?._values?.slice(0, 4) ?? null,
                    last: track.values?._values?.slice(-4) ?? null,
                }
                : null;
        };
        const hipsRotationInfo = rotationInfo('/Hips');
        const spineRotationInfo = rotationInfo('/Spine');
        const nodeAnimationTargets = nodeAnimations.map((entry) => {
            const path = entry._path ?? entry._nodePath ?? entry.nodePath ?? entry._name ?? null;
            const animated = [
                entry._position ? 'T' : '',
                entry._rotation ? 'R' : '',
                entry._scale ? 'S' : '',
            ].join('');
            return `${String(path)}:${animated}`;
        });
        const hips = this.model ? findNodeByName(this.model, 'Hips') : null;
        const chest = this.model ? findNodeByName(this.model, 'Chest') : null;
        const upperLeg = this.model ? findNodeByName(this.model, 'UpperLeg.L') : null;
        const firstTargetPath = nodeAnimationTargets[0]?.split(':')[0] ?? null;
        const firstAnimatedNode = this.model && firstTargetPath
            ? findNodeByPath(this.model, firstTargetPath)
            : null;
        const renderers = this.model ? this.model.getComponentsInChildren(SkinnedMeshRenderer) : [];
        const rendererInfo = renderers.map((renderer) => ({
            node: renderer.node.name,
            skinningRoot: renderer.skinningRoot?.name ?? null,
            bound: Boolean((renderer as unknown as { associatedAnimation?: unknown }).associatedAnimation),
            useBaked: (renderer as unknown as { _useBakedAnimation?: boolean })._useBakedAnimation ?? null,
        }));
        // Demo-only diagnostics: Cocos 3.8.6 stores per-joint global matrices for
        // the whole clip in the joint texture handle. Reading them back separates
        // "baking produced no motion" from "the wrong frame was sampled". This
        // depends on engine internals and must not be used in production code.
        const firstRenderer = renderers[0] ?? null;
        const bakedModel = (firstRenderer?.model ?? null) as unknown as {
            _jointsMedium?: {
                animInfo?: {
                    data?: Float32Array;
                    currentClip?: { name?: string } | null;
                    dirty?: boolean;
                };
                texture?: {
                    animInfos?: Array<{
                        curveData?: Mat4[];
                        downstream?: Mat4;
                        bindposeIdx?: number;
                    }>;
                } | null;
                boundsInfo?: unknown[] | null;
            };
        } | null;
        const bakedMedium = bakedModel?._jointsMedium;
        const bakedAnimInfo = bakedMedium?.animInfo;
        const bakedTexture = bakedMedium?.texture;
        const skeleton = (firstRenderer?.skeleton ?? null) as unknown as {
            joints?: string[];
            bindposes?: Mat4[];
            inverseBindposes?: Mat4[];
        } | null;
        const jointPaths = skeleton?.joints ?? [];
        const bakedFrameIndex = bakedAnimInfo?.data ? Math.round(bakedAnimInfo.data[0]) : null;
        const jointCurve = (path: string) => {
            const index = jointPaths.indexOf(path);
            const info = index >= 0 ? bakedTexture?.animInfos?.[index] : undefined;
            const data = info?.curveData;
            if (!info) {
                return { path, index, hasInfo: false };
            }
            const at = (frame: number) => (data && data.length > 0
                ? matSummary(data[Math.max(0, Math.min(frame, data.length - 1))])
                : null);
            return {
                path,
                index,
                hasInfo: true,
                frames: data?.length ?? 0,
                bindposeIdx: info.bindposeIdx ?? null,
                downstream: Boolean(info.downstream),
                frame0: at(0),
                frameMid: data ? at(Math.floor(data.length / 2)) : null,
                frameLast: data ? at(data.length - 1) : null,
                frameCurrent: bakedFrameIndex === null ? null : at(bakedFrameIndex),
            };
        };
        const skeletalAny = this.animation as unknown as {
            _useBakedEffectively?: boolean;
            _currentBakedState?: { clip?: { name?: string }; time?: number } | null;
        } | null;
        return {
            clipNames,
            trackPaths,
            rawTrackCount: clip?._tracks?.length ?? null,
            exoticSummary,
            nodeAnimationKeys,
            nodeAnimationTargets,
            hipsRotationInfo,
            spineRotationInfo,
            clipDuration: clip?.duration ?? null,
            clipKeys: clip ? Object.keys(clip) : [],
            componentType: this.animation?.constructor?.name ?? null,
            baked: (this.animation as unknown as { useBakedAnimation?: boolean })?.useBakedAnimation ?? null,
            animationEnabled: this.animation?.enabled ?? null,
            animationEnabledInHierarchy: this.animation?.enabledInHierarchy ?? null,
            animationUsers: (this.animation as unknown as { _users?: Set<unknown> })?._users?.size ?? null,
            useBakedEffectively: skeletalAny?._useBakedEffectively ?? null,
            currentBakedState: skeletalAny?._currentBakedState
                ? {
                    clip: skeletalAny._currentBakedState.clip?.name ?? null,
                    time: skeletalAny._currentBakedState.time ?? null,
                }
                : null,
            rendererInfo,
            bakedModel: {
                hasModel: Boolean(bakedModel),
                infoClip: bakedAnimInfo?.currentClip?.name ?? null,
                infoFrame: bakedFrameIndex,
                infoDirty: bakedAnimInfo?.dirty ?? null,
                skeletonJointCount: jointPaths.length,
                boundsFrames: bakedMedium?.boundsInfo?.length ?? null,
                hipsCurve: jointCurve('Root/Hips'),
                spineCurve: jointCurve('Root/Hips/Spine'),
                chestCurve: jointCurve('Root/Hips/Spine/Chest'),
                upperArmRCurve: jointCurve('Root/Hips/Spine/Chest/Shoulder.R/UpperArm.R'),
            },
            stateTime: state?.time ?? null,
            stateWeight: state?.weight ?? null,
            statePlaying: state?.isPlaying ?? null,
            hipsRotation: hips
                ? {
                    x: hips.eulerAngles.x,
                    y: hips.eulerAngles.y,
                    z: hips.eulerAngles.z,
                }
                : null,
            chestRotation: chest
                ? {
                    x: chest.eulerAngles.x,
                    y: chest.eulerAngles.y,
                    z: chest.eulerAngles.z,
                }
                : null,
            upperLegRotation: upperLeg
                ? {
                    x: upperLeg.eulerAngles.x,
                    y: upperLeg.eulerAngles.y,
                    z: upperLeg.eulerAngles.z,
                }
                : null,
            firstAnimatedTarget: firstTargetPath,
            firstAnimatedRotation: firstAnimatedNode
                ? {
                    x: firstAnimatedNode.eulerAngles.x,
                    y: firstAnimatedNode.eulerAngles.y,
                    z: firstAnimatedNode.eulerAngles.z,
                }
                : null,
        };
    }

    dispose(): void {
        if (this.model && isValid(this.model)) {
            this.model.destroy();
        }
        this.model = null;
        this.animation = null;
    }

    private warnOnce(key: string, message: string): void {
        if (this.warnedClips.has(key)) {
            return;
        }
        this.warnedClips.add(key);
        console.warn(message);
    }
}
