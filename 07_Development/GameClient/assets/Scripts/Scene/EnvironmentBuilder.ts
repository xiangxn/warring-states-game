import { Node, Vec3 } from 'cc';
import { DemoEnvironmentConfig } from '../Config/DemoConfigTypes';
import { DemoPrimitiveFactory } from './DemoPrimitiveFactory';

/**
 * Builds the temporary Demo A training field: a readable square grass platform,
 * a light grid for scale, a rim and a few deliberately quiet set-dressing props.
 * Everything here is gray-box/demo-only content, not approved game art.
 */
export class EnvironmentBuilder {
    constructor(
        private readonly primitives: DemoPrimitiveFactory,
        private readonly config: DemoEnvironmentConfig,
    ) {}

    build(scene: Node): Node {
        const root = new Node('Environment');
        scene.addChild(root);

        this.buildGround(root);
        this.buildRocks(root);
        this.buildGrass(root);
        this.buildBanner(root);

        return root;
    }

    private buildGround(root: Node): void {
        const { groundSize, groundThickness, grassColorHex, gridColorHex, borderColorHex } = this.config;

        this.primitives.boxNode(
            root,
            'GrassPlatform',
            groundSize,
            groundThickness,
            groundSize,
            grassColorHex,
            new Vec3(0, -groundThickness / 2, 0),
            { castShadow: false, receiveShadow: true },
        );

        const half = groundSize / 2;
        const cell = this.config.gridCellSize;
        const gridHeight = 0.012;
        for (let offset = cell; offset < half; offset += cell) {
            const lineLength = groundSize - 0.15;
            this.primitives.boxNode(
                root,
                `GridLineX_${offset}`,
                0.028,
                gridHeight,
                lineLength,
                gridColorHex,
                new Vec3(offset, 0.006, 0),
                { castShadow: false, receiveShadow: true },
            );
            this.primitives.boxNode(
                root,
                `GridLineX_${-offset}`,
                0.028,
                gridHeight,
                lineLength,
                gridColorHex,
                new Vec3(-offset, 0.006, 0),
                { castShadow: false, receiveShadow: true },
            );
            this.primitives.boxNode(
                root,
                `GridLineZ_${offset}`,
                lineLength,
                gridHeight,
                0.028,
                gridColorHex,
                new Vec3(0, 0.006, offset),
                { castShadow: false, receiveShadow: true },
            );
            this.primitives.boxNode(
                root,
                `GridLineZ_${-offset}`,
                lineLength,
                gridHeight,
                0.028,
                gridColorHex,
                new Vec3(0, 0.006, -offset),
                { castShadow: false, receiveShadow: true },
            );
        }

        const rim = 0.22;
        const rimHeight = 0.16;
        const rimY = 0.02;
        const span = groundSize + rim;
        this.primitives.boxNode(root, 'BorderNorth', span, rimHeight, rim, borderColorHex,
            new Vec3(0, rimY, half + rim / 2), { castShadow: false, receiveShadow: true });
        this.primitives.boxNode(root, 'BorderSouth', span, rimHeight, rim, borderColorHex,
            new Vec3(0, rimY, -half - rim / 2), { castShadow: false, receiveShadow: true });
        this.primitives.boxNode(root, 'BorderEast', rim, rimHeight, groundSize, borderColorHex,
            new Vec3(half + rim / 2, rimY, 0), { castShadow: false, receiveShadow: true });
        this.primitives.boxNode(root, 'BorderWest', rim, rimHeight, groundSize, borderColorHex,
            new Vec3(-half - rim / 2, rimY, 0), { castShadow: false, receiveShadow: true });
    }

    private buildRocks(root: Node): void {
        const rockClusters: Array<{ x: number; z: number; scale: number }> = [
            { x: -4.35, z: -2.9, scale: 1 },
            { x: 4.15, z: 3.15, scale: 0.85 },
            { x: 4.55, z: -3.55, scale: 0.7 },
        ];

        rockClusters.forEach((cluster, clusterIndex) => {
            const group = new Node(`RockCluster_${clusterIndex + 1}`);
            group.setPosition(cluster.x, 0, cluster.z);
            root.addChild(group);

            const stone = this.config.stoneColorHex;
            const stoneShade = this.config.stoneShadeColorHex;
            this.primitives.sphereNode(group, 'RockA', 0.48 * cluster.scale, stone,
                new Vec3(0, 0.2 * cluster.scale, 0),
                { scale: new Vec3(1.15, 0.58, 0.9), rotationEuler: new Vec3(0, 18, 0), receiveShadow: true },
                8);
            this.primitives.sphereNode(group, 'RockB', 0.3 * cluster.scale, stoneShade,
                new Vec3(0.48 * cluster.scale, 0.14 * cluster.scale, 0.2 * cluster.scale),
                { scale: new Vec3(0.95, 0.6, 1.05), rotationEuler: new Vec3(0, -25, 0), receiveShadow: true },
                7);
            this.primitives.sphereNode(group, 'RockC', 0.2 * cluster.scale, stone,
                new Vec3(-0.3 * cluster.scale, 0.11 * cluster.scale, 0.33 * cluster.scale),
                { scale: new Vec3(1, 0.65, 0.9), rotationEuler: new Vec3(0, 45, 0), receiveShadow: true },
                7);
        });

        const cornerStone = new Node('CornerStone');
        root.addChild(cornerStone);
        cornerStone.setPosition(-5.1, 0, 4.6);
        this.primitives.sphereNode(cornerStone, 'CornerRock', 0.34, this.config.stoneColorHex,
            new Vec3(0, 0.16, 0), { scale: new Vec3(1.2, 0.7, 1), receiveShadow: true }, 7);
    }

    private buildGrass(root: Node): void {
        const tufts: Array<{ x: number; z: number; scale: number }> = [
            { x: -3.5, z: 3.25, scale: 1 },
            { x: 3.35, z: -1.25, scale: 0.85 },
            { x: -5.1, z: 1.35, scale: 0.75 },
            { x: 1.15, z: 4.7, scale: 0.8 },
        ];

        tufts.forEach((tuft, index) => {
            const group = new Node(`GrassTuft_${index + 1}`);
            group.setPosition(tuft.x, 0, tuft.z);
            root.addChild(group);

            const bladeOffsets = [
                new Vec3(0, 0.22, 0),
                new Vec3(0.12, 0.18, 0.08),
                new Vec3(-0.1, 0.16, 0.11),
                new Vec3(0.02, 0.15, -0.12),
            ];
            bladeOffsets.forEach((offset, bladeIndex) => {
                const height = (0.38 - bladeIndex * 0.03) * tuft.scale;
                this.primitives.coneNode(
                    group,
                    `Blade_${bladeIndex + 1}`,
                    0.055 * tuft.scale,
                    height,
                    this.config.grassTuftColorHex,
                    new Vec3(offset.x * tuft.scale, height / 2 + offset.y * 0.2, offset.z * tuft.scale),
                    {
                        rotationEuler: new Vec3(bladeIndex % 2 === 0 ? 6 : -7, bladeIndex * 35, bladeIndex % 2 === 0 ? -4 : 5),
                        receiveShadow: true,
                    },
                    5,
                );
            });
        });
    }

    private buildBanner(root: Node): void {
        const group = new Node('TrainingBanner');
        group.setPosition(4.15, 0, -2.45);
        root.addChild(group);

        this.primitives.sphereNode(group, 'BannerBase', 0.3, this.config.stoneShadeColorHex,
            new Vec3(0, 0.1, 0), { scale: new Vec3(1.25, 0.45, 1.1), receiveShadow: true }, 7);
        this.primitives.cylinderNode(group, 'BannerPole', 0.045, 1.9, this.config.woodColorHex,
            new Vec3(0, 0.95, 0), { receiveShadow: true }, 8);
        this.primitives.boxNode(group, 'BannerCloth', 0.62, 0.38, 0.035, this.config.clothColorHex,
            new Vec3(0.34, 1.6, 0), { rotationEuler: new Vec3(0, 0, -4), receiveShadow: true });
        this.primitives.coneNode(group, 'BannerFinial', 0.075, 0.18, this.config.stoneColorHex,
            new Vec3(0, 1.98, 0), { receiveShadow: true }, 6);
    }
}
