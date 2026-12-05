import { Color, Material, Vec4 } from 'cc';

function hexToVec4(hex: string, alpha = 1): Vec4 {
    const color = new Color().fromHEX(hex);
    // Material properties flagged `linear` expect sRGB input in 0..1; the engine
    // performs the sRGB-to-linear conversion when uploading the uniform.
    return new Vec4(color.r / 255, color.g / 255, color.b / 255, alpha);
}

/**
 * Creates and caches demo-only materials.
 *
 * A material asset (assets/Materials/DemoBase.mtl) is assigned to DemoBootstrap
 * so the build includes builtin-standard; runtime-created materials clone that
 * effect instead of relying on `effectName` being present by accident.
 */
export class DemoMaterialFactory {
    private readonly standardCache = new Map<string, Material>();

    constructor(private readonly baseMaterial: Material) {}

    getStandard(hex: string): Material {
        const cached = this.standardCache.get(hex);
        if (cached) {
            return cached;
        }

        const material = new Material();
        material.copy(this.baseMaterial);
        material.setProperty('mainColor', hexToVec4(hex));
        material.setProperty('roughness', 0.92);
        material.setProperty('metallic', 0);
        material.setProperty('specularIntensity', 0.08);
        this.standardCache.set(hex, material);
        return material;
    }

    /**
     * Semi-transparent unlit material used for the placeholder character's
     * grounding blob. This is a demo-only readability aid, not final VFX.
     */
    createBlobShadowMaterial(hex: string, alpha: number): Material {
        const material = new Material();
        material.initialize({
            effectName: 'builtin-unlit',
            technique: 1,
            defines: { USE_TEXTURE: false },
        });
        material.setProperty('mainColor', hexToVec4(hex, alpha));
        return material;
    }
}
