# 整图重绘工作流

用于 PixAI 画布编辑器的「整圖重繪」。完整证据、参数假设和项目观察见 [references/whole-image-redraw.md](../references/whole-image-redraw.md)。

## 先确认入口

不要混用：

| 入口 | 能否使用 `@imageN` | 主要控制 | 当前定位 |
| --- | --- | --- | --- |
| PixAI 画布 → 整圖重繪 | 不能默认使用多图 `@` | 底图、预设/自定义、强度、创意影响、结构保留、色彩匹配 | 单底图整画重绘 |
| Tsubaki.3 生成页 → `@图片` | 可以按界面实际引用 | 文字说明每张图的职责 | 多参考生成，职责需实测 |
| Haruka v2 传统 Img2Img | 不使用 `@` | 单底图 + SDXL 参数/强度 | 传统图生图 |

如果用户没有说明入口，先问或明确写出假设，不能把整图重绘当作 Tsubaki.3 `@` 双参考。

## 操作步骤

1. 选结构正确的原始底图，不要默认用上一轮结果接力。
2. 明确目标：轻度润色、保构图改画风、或大幅重构。
3. 写 PRESERVE：角色身份、姿势、视线、扫帚朝向、主体位置、画幅和大布局。
4. 写 CHANGE：线条、上色、笔触、光影、材质、空气透视和整体绘画语言。
5. 选择预设或自定义。选择预设后不要再手动改其下参数；一旦手动改，最终模式记录为「自訂」。
6. 记录所有最终参数。未显示的参数写 `unknown` 或 `null`，不补猜。
7. 生成后分别评价结构、角色、画风、细节、背景和人工痕迹。
8. 下一轮只改一个主要变量，例如先关闭色彩匹配，再改提示词。
9. 保存原底图、最佳图、完整提示词和参数，写入 `experiments/whole-redraw/`。

## 提示词骨架

```text
Redraw the entire image as [target visual language].

PRESERVE:
- character identity and outfit anchors
- pose, gaze, prop orientation and subject position
- composition, aspect ratio and major background layout

CHANGE:
- linework
- color transitions
- lighting and atmosphere
- material rendering
- background and character cohesion

Do not introduce:
- new outfit designs
- new camera angle
- extra characters or props
- camera UI or lettering
```

## 证据边界

- `[UI]`：入口存在、预设切换、选择预设后手动改参数会进入「自訂」。
- `[OBS]`：用户项目中的整图重绘可以明显改变画风、背景和服装；单次结果不能归因到某一个滑杆。
- `[HEURISTIC]`：强度、创意影响、结构保留程度、保留时长、色彩匹配的具体作用方向只是实验起点。
- `[UNKNOWN]`：整图重绘底层模型、滑杆内部机制、是否支持多图画风参考。

不要把 `[HEURISTIC]` 或 `[UNKNOWN]` 写成官方规则。

## 与 Tsubaki.3 `@图片` 的分流

如果用户需要“结构图 A + 风格图 B”：

- 不能直接在整图重绘提示词里假定 `@image2` 会引用风格图。
- 在 Tsubaki.3 生成页测试 `@imageN` 双参考，并逐张写职责。
- 对结构保持和风格相似度分别评分。
- 整图重绘仍主要基于一张底图。

如果只需要修脸、手或局部细节，优先局部重绘，不要整图重绘。

## 记录

使用 [experiments/whole-redraw/_case-template.md](../experiments/whole-redraw/_case-template.md)。索引仍写入 `experiments/experiment-log.csv`，不改变现有 CSV 结构。
