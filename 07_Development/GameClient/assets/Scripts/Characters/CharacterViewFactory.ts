import { Prefab, resources } from 'cc';
import { DemoCharacterConfig } from '../Config/DemoConfigTypes';
import { DemoMaterialFactory } from '../Scene/DemoMaterialFactory';
import { DemoPrimitiveFactory } from '../Scene/DemoPrimitiveFactory';
import { ICharacterView } from './CharacterTypes';
import { GlbCharacterView } from './GlbCharacterView';
import { PlaceholderCharacterView } from './PlaceholderCharacterView';

export interface CharacterViewDependencies {
    primitives: DemoPrimitiveFactory;
    materials: DemoMaterialFactory;
}

function loadPrefab(path: string): Promise<Prefab> {
    return new Promise((resolve, reject) => {
        resources.load(path, Prefab, (error, prefab) => {
            if (error || !prefab) {
                reject(error ?? new Error(`Prefab not found: ${path}`));
                return;
            }
            resolve(prefab);
        });
    });
}

/**
 * Chooses the character presentation implementation.
 *
 * To test the future Blender asset: import the prefab under
 * assets/resources/Characters/Spearman/, set `character.view` to "glb" and
 * `character.glbPrefabPath` to the path without extension in DemoAConfig.json.
 * A missing/invalid prefab falls back to the procedural placeholder so the
 * scene still runs and the failure is visible in the console.
 */
export async function createCharacterView(
    config: DemoCharacterConfig,
    dependencies: CharacterViewDependencies,
): Promise<ICharacterView> {
    if (config.view === 'glb' && config.glbPrefabPath.trim().length > 0) {
        try {
            const prefab = await loadPrefab(config.glbPrefabPath.trim());
            console.log(`[DemoA] Using GLB character prefab: ${config.glbPrefabPath}`);
            return new GlbCharacterView(prefab, config.animationClips);
        } catch (error) {
            console.warn('[DemoA] GLB character load failed; falling back to placeholder.', error);
        }
    }

    return new PlaceholderCharacterView(dependencies.primitives, dependencies.materials);
}
