import { _decorator, Color, Component, Graphics, Label, Node, UITransform } from 'cc';
import { createLabel, createUiNode, drawRoundedPanel, hexColor } from './UiFactory';

const { ccclass } = _decorator;

export interface DemoButtonOptions {
    label: string;
    width: number;
    height: number;
    fontSize?: number;
    onClick: () => void;
}

const COLORS = {
    normalFill: hexColor('#F2E4C8'),
    pressedFill: hexColor('#D8C29C'),
    selectedFill: hexColor('#B87A42'),
    normalText: hexColor('#3E342A'),
    selectedText: hexColor('#FFF9EC'),
    border: hexColor('#B9976B'),
    selectedBorder: hexColor('#745033'),
};

/**
 * Minimal runtime button made from Graphics + Label, so the demo needs no
 * image assets. Touch-size is deliberately generous for mobile testing.
 */
@ccclass('DemoButton')
export class DemoButton extends Component {
    private graphics: Graphics | null = null;
    private label: Label | null = null;
    private onClick: (() => void) | null = null;
    private pressed = false;
    private selected = false;
    private width = 100;
    private height = 50;
    private radius = 9;

    static create(parent: Node, options: DemoButtonOptions): DemoButton {
        const node = createUiNode(parent, `Button_${options.label.replace(/\s+/g, '')}`, options.width, options.height);
        node.active = false;
        const button = node.addComponent(DemoButton);
        button.setup(options);
        node.active = true;
        return button;
    }

    setup(options: DemoButtonOptions): void {
        this.width = options.width;
        this.height = options.height;
        this.onClick = options.onClick;

        const transform = this.node.getComponent(UITransform);
        transform?.setContentSize(this.width, this.height);

        this.graphics = this.node.getComponent(Graphics) ?? this.node.addComponent(Graphics);
        this.label = createLabel(
            this.node,
            'Label',
            options.label,
            options.fontSize ?? 16,
            COLORS.normalText,
            this.width - 10,
            this.height,
            'center',
            true,
        );
        this.redraw();
    }

    setSelected(selected: boolean): void {
        if (this.selected === selected) {
            return;
        }
        this.selected = selected;
        this.redraw();
    }

    onLoad(): void {
        this.node.on(Node.EventType.TOUCH_START, this.handleTouchStart, this);
        this.node.on(Node.EventType.TOUCH_END, this.handleTouchEnd, this);
        this.node.on(Node.EventType.TOUCH_CANCEL, this.handleTouchCancel, this);
    }

    onDestroy(): void {
        this.node.off(Node.EventType.TOUCH_START, this.handleTouchStart, this);
        this.node.off(Node.EventType.TOUCH_END, this.handleTouchEnd, this);
        this.node.off(Node.EventType.TOUCH_CANCEL, this.handleTouchCancel, this);
        this.onClick = null;
    }

    private handleTouchStart(): void {
        this.pressed = true;
        this.redraw();
    }

    private handleTouchEnd(): void {
        if (!this.pressed) {
            return;
        }
        this.pressed = false;
        this.redraw();
        this.onClick?.();
    }

    private handleTouchCancel(): void {
        this.pressed = false;
        this.redraw();
    }

    private redraw(): void {
        if (!this.graphics) {
            return;
        }
        let fill: Color;
        if (this.selected) {
            fill = this.pressed ? COLORS.pressedFill : COLORS.selectedFill;
        } else {
            fill = this.pressed ? COLORS.pressedFill : COLORS.normalFill;
        }
        drawRoundedPanel(
            this.graphics,
            this.width,
            this.height,
            this.radius,
            fill,
            this.selected ? COLORS.selectedBorder : COLORS.border,
            this.selected ? 2 : 1,
        );
        if (this.label) {
            this.label.color = this.selected ? COLORS.selectedText : COLORS.normalText;
        }
    }
}
