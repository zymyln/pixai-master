# 参考图编辑工作流

## 目标

用参考图控制角色、服装、表情、姿势、构图或风格，同时把改动范围限制在用户要求内。

入口区分：

- 这里是 Tsubaki.3 `@图片` / Reference Pro / Edit Pro 的参考图流程，可有多图职责。
- PixAI 画布「整图重绘」是单底图整体重画，不能默认使用 `@imageN`，见 [whole-image-redraw.md](whole-image-redraw.md)。
- Haruka v2 传统底图/Img2Img 也不使用 `@imageN`，见 [haruka-v2.md](../references/haruka-v2.md)。

## 第一步：建立参考图职责

编号没有固定含义。用途必须来自用户实际指定。

| 引用 | 用户指定用途 | 必须保留 | 允许改变 | 备注 |
| --- | --- | --- | --- | --- |
| `@image1` | 待用户指定 | 待用户指定 | 待用户指定 | 不能默认当作角色图 |
| `@image2` | 待用户指定 | 待用户指定 | 待用户指定 | 不能默认当作表情图 |
| `@image3` | 待用户指定 | 待用户指定 | 待用户指定 | 不能默认当作姿势图 |

如果用户没有指定每张图的职责，先确认；如果必须继续，明确写出假设，不得擅自固定分配。

在中文说明中写清职责；英文提示词里保持 `@imageN` 字面量。

## 第二步：写 CHANGE / PRESERVE

```text
CHANGE:
- hair color
- outerwear
- background

PRESERVE:
- face and identity
- hairstyle
- eye color
- outfit layers not mentioned
- camera angle
- art style
```

用户强调“除此以外不要改变”时，最小修改优先。

## 第三步：选择工具

- 单图语义修改：Tsubaki.3 再次描述或 Edit Pro。
- 多图组合：Reference Pro。
- 只改局部：遮罩重绘。
- 换装但保留角色：角色图 + 服装图，明确主图身份优先。
- 换姿势但保留构图：姿势图负责身体，角色图负责设计。

不假设当前面板一定开放某个工具；必要时写“若当前面板支持”。

## 英文提示词骨架

```text
Use @image1 as [the user-specified role].
Use @image2 as [the user-specified role].
Use @image3 as [the user-specified role].
Change [target] to [desired state].
Preserve [face, hairstyle, eye color, outfit layers, camera angle, background, lighting, art style].
Do not redesign the character or add new characters.
```

## 多图冲突

如果用户要同一游戏的跨角色画风一致，转到[画风一致性工作流](style-consistency.md)。此时可以保留角色识别信息、允许重画线条与阴影；不能把普通局部编辑的“所有细节都不变”原样套入。

- 用户指定主图时，主图优先。
- 两张图争夺同一属性时，明确哪张提供脸、哪张提供服装、哪张提供姿势。
- 不要让用户指定的辅助参考覆盖主图的身份信息。
- 不要同时要求两种画风；选一个主风格。

## 检查

- 参考图职责是否清楚
- 改动范围是否最小
- 角色身份是否稳定
- 服装、姿势、背景是否被意外改写
- 是否需要改用遮罩/Edit Pro
- 是否明确哪些结果未验证
