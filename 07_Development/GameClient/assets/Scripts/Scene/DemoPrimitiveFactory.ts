import { Material, MeshRenderer, Mesh, Node, primitives, utils, Vec3 } from 'cc';
import { DemoMaterialFactory } from './DemoMaterialFactory';

export interface MeshNodeOptions {
    castShadow?: boolean;
    receiveShadow?: boolean;
    rotationEuler?: Vec3;
    scale?: Vec3;
}

/**
 * Small helper for the procedural gray-box scene. Meshes are cached by their
 * geometry signature so repeated rocks, grass blades and grid lines share data.
 */
export class DemoPrimitiveFactory {
    private readonly meshCache = new Map<string, Mesh>();

    constructor(private readonly materials: DemoMaterialFactory) {}

    boxNode(
        parent: Node,
        name: string,
        width: number,
        height: number,
        length: number,
        colorHex: string,
        position: Vec3,
        options: MeshNodeOptions = {},
    ): Node {
        const key = `box:${width}:${height}:${length}`;
        const mesh = this.getMesh(key, () => utils.createMesh(primitives.box({ width, height, length })));
        return this.createNode(parent, name, mesh, this.materials.getStandard(colorHex), position, options);
    }

    sphereNode(
        parent: Node,
        name: string,
        radius: number,
        colorHex: string,
        position: Vec3,
        options: MeshNodeOptions = {},
        segments = 12,
    ): Node {
        const key = `sphere:${radius}:${segments}`;
        const mesh = this.getMesh(key, () => utils.createMesh(primitives.sphere(radius, { segments })));
        return this.createNode(parent, name, mesh, this.materials.getStandard(colorHex), position, options);
    }

    cylinderNode(
        parent: Node,
        name: string,
        radius: number,
        height: number,
        colorHex: string,
        position: Vec3,
        options: MeshNodeOptions = {},
        radialSegments = 12,
    ): Node {
        const mesh = this.cylinderMesh(radius, height, radialSegments);
        return this.createNode(parent, name, mesh, this.materials.getStandard(colorHex), position, options);
    }

    cylinderMesh(radius: number, height: number, radialSegments = 12): Mesh {
        const key = `cylinder:${radius}:${height}:${radialSegments}`;
        return this.getMesh(key, () => utils.createMesh(primitives.cylinder(
            radius,
            radius,
            height,
            { radialSegments, heightSegments: 1, capped: true },
        )));
    }

    coneNode(
        parent: Node,
        name: string,
        radius: number,
        height: number,
        colorHex: string,
        position: Vec3,
        options: MeshNodeOptions = {},
        radialSegments = 8,
    ): Node {
        const key = `cone:${radius}:${height}:${radialSegments}`;
        const mesh = this.getMesh(key, () => utils.createMesh(primitives.cone(
            radius,
            height,
            { radialSegments, heightSegments: 1, capped: true },
        )));
        return this.createNode(parent, name, mesh, this.materials.getStandard(colorHex), position, options);
    }

    createNode(
        parent: Node,
        name: string,
        mesh: Mesh,
        material: Material,
        position: Vec3,
        options: MeshNodeOptions = {},
    ): Node {
        const node = new Node(name);
        parent.addChild(node);
        node.setPosition(position);
        if (options.rotationEuler) {
            node.setRotationFromEuler(options.rotationEuler);
        }
        if (options.scale) {
            node.setScale(options.scale);
        }

        const renderer = node.addComponent(MeshRenderer);
        renderer.mesh = mesh;
        renderer.setMaterial(material, 0);
        renderer.shadowCastingMode = options.castShadow === false
            ? MeshRenderer.ShadowCastingMode.OFF
            : MeshRenderer.ShadowCastingMode.ON;
        renderer.receiveShadow = options.receiveShadow === false
            ? MeshRenderer.ShadowReceivingMode.OFF
            : MeshRenderer.ShadowReceivingMode.ON;
        return node;
    }

    private getMesh(key: string, create: () => Mesh): Mesh {
        const cached = this.meshCache.get(key);
        if (cached) {
            return cached;
        }
        const mesh = create();
        this.meshCache.set(key, mesh);
        return mesh;
    }
}
