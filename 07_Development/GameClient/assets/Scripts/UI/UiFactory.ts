import {
    Camera,
    Canvas,
    Color,
    Graphics,
    Label,
    Layers,
    Node,
    UITransform,
    Vec3,
} from 'cc';

export function hexColor(hex: string, alpha = 255): Color {
    const color = new Color().fromHEX(hex);
    color.a = alpha;
    return color;
}

export function createUiNode(parent: Node, name: string, width = 0, height = 0): Node {
    const node = new Node(name);
    node.layer = Layers.Enum.UI_2D;
    parent.addChild(node);
    const transform = node.addComponent(UITransform);
    if (width > 0 || height > 0) {
        transform.setContentSize(width, height);
    }
    return node;
}

export function createLabel(
    parent: Node,
    name: string,
    text: string,
    fontSize: number,
    color: Color,
    width: number,
    height: number,
    align: 'left' | 'center' | 'right' = 'center',
    bold = false,
): Label {
    const node = createUiNode(parent, name, width, height);
    const label = node.addComponent(Label);
    label.string = text;
    label.useSystemFont = true;
    label.fontFamily = 'Arial';
    label.fontSize = fontSize;
    label.lineHeight = Math.round(fontSize * 1.25);
    label.color = color;
    label.overflow = Label.Overflow.CLAMP;
    label.enableWrapText = false;
    label.verticalAlign = Label.VerticalAlign.CENTER;
    label.horizontalAlign = align === 'left'
        ? Label.HorizontalAlign.LEFT
        : align === 'right'
            ? Label.HorizontalAlign.RIGHT
            : Label.HorizontalAlign.CENTER;
    label.isBold = bold;
    return label;
}

export function createRoundedPanel(
    parent: Node,
    name: string,
    width: number,
    height: number,
    position: Vec3,
    fill: Color,
    radius = 12,
    stroke?: Color,
    lineWidth = 2,
): Graphics {
    const node = createUiNode(parent, name, width, height);
    node.setPosition(position);
    const graphics = node.addComponent(Graphics);
    drawRoundedPanel(graphics, width, height, radius, fill, stroke, lineWidth);
    return graphics;
}

export function drawRoundedPanel(
    graphics: Graphics,
    width: number,
    height: number,
    radius: number,
    fill: Color,
    stroke?: Color,
    lineWidth = 2,
): void {
    graphics.clear();
    graphics.fillColor = fill;
    graphics.roundRect(-width / 2, -height / 2, width, height, radius);
    graphics.fill();
    if (stroke) {
        graphics.lineWidth = lineWidth;
        graphics.strokeColor = stroke;
        graphics.roundRect(-width / 2, -height / 2, width, height, radius);
        graphics.stroke();
    }
}

export interface UiCanvas {
    canvasNode: Node;
    canvas: Canvas;
    camera: Camera;
}

/**
 * Runtime UI canvas for the demo overlay. Uses a dedicated orthographic camera
 * above the 3D camera so the test toolbar never affects world rendering.
 */
export function createUiCanvas(scene: Node, width: number, height: number): UiCanvas {
    const canvasNode = createUiNode(scene, 'UICanvas', width, height);
    canvasNode.setPosition(width / 2, height / 2, 0);

    const cameraNode = new Node('UICamera');
    cameraNode.layer = Layers.Enum.DEFAULT;
    canvasNode.addChild(cameraNode);
    cameraNode.setPosition(0, 0, 1000);

    const camera = cameraNode.addComponent(Camera);
    camera.projection = Camera.ProjectionType.ORTHO;
    camera.orthoHeight = height / 2;
    camera.near = 1;
    camera.far = 2000;
    camera.priority = 1;
    camera.clearFlags = Camera.ClearFlag.DEPTH_ONLY;
    camera.visibility = Layers.Enum.UI_2D | Layers.Enum.UI_3D;

    const canvas = canvasNode.addComponent(Canvas);
    canvas.cameraComponent = camera;
    canvas.alignCanvasWithScreen = true;

    return { canvasNode, canvas, camera };
}
