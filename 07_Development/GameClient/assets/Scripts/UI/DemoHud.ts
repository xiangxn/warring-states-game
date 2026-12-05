import { _decorator, Component, Label, Node, Vec3 } from 'cc';
import { CameraAction, IsometricCameraRig } from '../Camera/IsometricCameraRig';
import { CharacterState, DEMO_UI_CHARACTER_STATES } from '../Characters/CharacterTypes';
import { TestCharacterController } from '../Characters/TestCharacterController';
import { DemoUiConfig } from '../Config/DemoConfigTypes';
import { DemoButton } from './DemoButton';
import { createLabel, createRoundedPanel, createUiCanvas, createUiNode, hexColor } from './UiFactory';

const { ccclass } = _decorator;

export interface DemoHudCallbacks {
    onCameraAction: (action: CameraAction) => void;
    onCharacterState: (state: CharacterState) => void;
}

interface CameraButtonSpec {
    label: string;
    action: CameraAction;
}

const CAMERA_BUTTONS: CameraButtonSpec[] = [
    { label: 'Zoom In', action: 'zoomIn' },
    { label: 'Zoom Out', action: 'zoomOut' },
    { label: 'Rotate Left', action: 'rotateLeft' },
    { label: 'Rotate Right', action: 'rotateRight' },
    { label: 'Reset Camera', action: 'reset' },
];

const CHARACTER_BUTTON_LABELS: Record<string, string> = {
    idle: 'Idle',
    walk: 'Walk',
    run: 'Run',
    attack: 'Attack',
    hit: 'Hit',
    death: 'Death',
};

/**
 * Demo-only test HUD. Layout is intentionally a technical toolbar, not a
 * proposal for the final game UI. It stays on the bottom/edges so the 45°
 * play area remains readable.
 */
@ccclass('DemoHud')
export class DemoHud extends Component {
    private config!: DemoUiConfig;
    private callbacks!: DemoHudCallbacks;
    private rig!: IsometricCameraRig;
    private character!: TestCharacterController;

    private statusCamera: Label | null = null;
    private statusCharacter: Label | null = null;
    private characterButtons = new Map<CharacterState, DemoButton>();
    private refreshTimer = 0;
    private lastSelectedState: CharacterState | null = null;

    static create(
        scene: Node,
        config: DemoUiConfig,
        callbacks: DemoHudCallbacks,
        rig: IsometricCameraRig,
        character: TestCharacterController,
        designWidth: number,
        designHeight: number,
    ): DemoHud {
        const ui = createUiCanvas(scene, designWidth, designHeight);
        const hudNode = createUiNode(ui.canvasNode, 'DemoHud', designWidth, designHeight);
        const hud = hudNode.addComponent(DemoHud);
        hud.config = config;
        hud.callbacks = callbacks;
        hud.rig = rig;
        hud.character = character;
        hud.build();
        return hud;
    }

    update(dt: number): void {
        this.refreshTimer += dt;
        if (this.refreshTimer < 0.12) {
            return;
        }
        this.refreshTimer = 0;
        this.refreshStatus();
    }

    private build(): void {
        const panelFill = hexColor('#22352C', 242);
        const panelStroke = hexColor('#B9976B', 150);
        const cardFill = hexColor('#22352C', 220);
        const cardStroke = hexColor('#B9976B', 110);
        const titleColor = hexColor('#FFF9EC');
        const subtitleColor = hexColor('#D8CBAE');
        const statusColor = hexColor('#F2E4C8');
        const badgeColor = hexColor('#D8CBAE', 175);
        const groupColor = hexColor('#D8CBAE', 225);

        // Status card, top-left. Kept compact so it does not cover the field.
        const card = createRoundedPanel(
            this.node,
            'StatusCard',
            448,
            136,
            new Vec3(-392, 270, 0),
            cardFill,
            12,
            cardStroke,
            1.5,
        );
        const cardNode = card.node;
        createLabel(cardNode, 'Title', this.config.title, 20, titleColor, 416, 30, 'left', true)
            .node.setPosition(new Vec3(0, 40, 0));
        createLabel(cardNode, 'Subtitle', this.config.subtitle, 12, subtitleColor, 416, 22, 'left')
            .node.setPosition(new Vec3(0, 17, 0));

        this.statusCamera = createLabel(cardNode, 'CameraStatus', '', 15, statusColor, 416, 24, 'left');
        this.statusCamera.node.setPosition(new Vec3(0, -14, 0));
        this.statusCharacter = createLabel(cardNode, 'CharacterStatus', '', 15, statusColor, 416, 24, 'left');
        this.statusCharacter.node.setPosition(new Vec3(0, -40, 0));

        // Bottom toolbar panel.
        createRoundedPanel(this.node, 'BottomBar', 1280, 132, new Vec3(0, -294, 0), panelFill, 0, panelStroke, 1);

        createLabel(this.node, 'CameraGroupLabel', 'CAMERA', 13, groupColor, 300, 20, 'left', true)
            .node.setPosition(new Vec3(-470, -252, 0));
        createLabel(this.node, 'CharacterGroupLabel', 'TEST CHARACTER', 13, groupColor, 300, 20, 'right', true)
            .node.setPosition(new Vec3(470, -252, 0));

        const buttonWidth = 116;
        const buttonHeight = 52;
        const gap = 8;
        const cameraStart = -620 + buttonWidth / 2;
        CAMERA_BUTTONS.forEach((spec, index) => {
            const button = DemoButton.create(this.node, {
                label: spec.label,
                width: buttonWidth,
                height: buttonHeight,
                fontSize: 16,
                onClick: () => this.callbacks.onCameraAction(spec.action),
            });
            button.node.setPosition(new Vec3(cameraStart + index * (buttonWidth + gap), -308, 0));
        });

        // Six character states must share the right half of the bottom bar.
        // Camera buttons keep their width; character buttons use a compact size
        // so Hit/Death remain reachable without a second row.
        const characterButtonWidth = 98;
        const characterGap = 6;
        const characterTotalWidth = DEMO_UI_CHARACTER_STATES.length * characterButtonWidth
            + (DEMO_UI_CHARACTER_STATES.length - 1) * characterGap;
        const characterStart = 620 - characterTotalWidth + characterButtonWidth / 2;
        DEMO_UI_CHARACTER_STATES.forEach((state, index) => {
            const button = DemoButton.create(this.node, {
                label: CHARACTER_BUTTON_LABELS[state] ?? state,
                width: characterButtonWidth,
                height: buttonHeight,
                fontSize: 16,
                onClick: () => this.callbacks.onCharacterState(state),
            });
            button.node.setPosition(new Vec3(characterStart + index * (characterButtonWidth + characterGap), -308, 0));
            this.characterButtons.set(state, button);
        });

        createRoundedPanel(this.node, 'BuildBadgePanel', 304, 28, new Vec3(468, 330, 0),
            hexColor('#22352C', 210), 8, hexColor('#B9976B', 90), 1);
        createLabel(this.node, 'BuildBadge', 'TEST BUILD · DEMO ASSET', 11, badgeColor,
            288, 20, 'center').node.setPosition(new Vec3(468, 330, 0));

        this.refreshStatus(true);
    }

    private refreshStatus(force = false): void {
        const camera = this.rig.getDebugState();
        const character = this.character.getDebugState();
        if (this.statusCamera) {
            this.statusCamera.string = `YAW ${camera.yawDegrees.toFixed(0)}°   ·   ORTHO ${camera.orthoHeight.toFixed(2)}   ·   PITCH ${camera.pitchDegrees.toFixed(0)}°`;
        }
        if (this.statusCharacter) {
            this.statusCharacter.string = `STATE ${character.state.toUpperCase()}   ·   VIEW ${character.viewKind.toUpperCase()}   ·   FACING ${character.facingYawDegrees.toFixed(0)}°`;
        }
        if (force || this.lastSelectedState !== character.state) {
            this.lastSelectedState = character.state;
            this.characterButtons.forEach((button, state) => button.setSelected(state === character.state));
        }
    }
}
