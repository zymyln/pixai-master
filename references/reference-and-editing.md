# 参考图与编辑

参考图是条件，不是自动复制。先写清每张图负责什么，再写改什么、保留什么。

入口边界：

- 本文主要指 Tsubaki.3 `@图片`、Reference Pro 和 Edit Pro 的参考图流程。
- PixAI 画布「整图重绘」是单底图整体重画，不能默认使用 `@imageN`，见 [whole-image-redraw.md](whole-image-redraw.md)。
- Haruka v2 传统底图/Img2Img 也不使用 `@imageN`，见 [haruka-v2.md](haruka-v2.md)。

## 参考图职责表

每次编辑先建立映射。编号本身没有固定含义，用途完全以用户实际指定为准。

| 引用 | 用户指定用途 | 必须保留 | 允许改变 | 备注 |
| --- | --- | --- | --- | --- |
| `@image1` | 待用户指定 | 待用户指定 | 待用户指定 | 不能默认当作角色图 |
| `@image2` | 待用户指定 | 待用户指定 | 待用户指定 | 不能默认当作表情图 |
| `@image3` | 待用户指定 | 待用户指定 | 待用户指定 | 不能默认当作姿势图 |

规则：

- 用户说 `@image1` 是服装、`@image2` 是角色、`@image3` 是背景，就按这个顺序执行。
- 用户没有指定时，先问清楚；如果必须继续，明确写出假设，不能固定分配。
- 多图冲突时，以用户指定的主图为准。
- 两张图争夺同一属性时，明确哪张负责脸、哪张负责服装、哪张负责姿势或光线。

Tsubaki.3 参考图补充：

- 当前面板通过 `@` 引用上传图片；编号本身没有固定职责。
- 当前截图没有确认 Haruka 式参考图强度滑杆；不要把 SDXL 的 Strength 数值直接套到 Tsubaki.3。
- 参考图是生成条件，不是像素级复制；需要强局部控制时检查遮罩/编辑工具是否可用。

## 一句话编辑公式

```text
Change [target] to [desired state] while keeping [protected elements] unchanged.
```

以下示例只是用户已经指定了对应参考图职责时的写法：

```text
Change the @image1 character's hair color from white to pale pink.
```

```text
Replace the black sailor-style top with a white button-up shirt while keeping the red bow, jacket, skirt, and all other elements unchanged.
```

```text
Change the character's right-hand V-sign gesture to a thumbs-up while keeping the original art style, pose, and all other elements unchanged.
```

```text
Have the character in @image1 hold a cherry blossom branch.
```

```text
Have the character in @image1 hold a bouquet of flowers, smiling at the camera, generating a brand new image.
```

## CHANGE / PRESERVE

编辑任务先写：

```text
CHANGE:
- ...

PRESERVE:
- ...
```

英文提示词中再落成短句。用户强调“除此以外不要改变”时，最小修改优先。

## 工具选择

- 普通换色、换装、表情、动作：优先用 Tsubaki.3 的再次描述或编辑流程。
- 多图组合、换装、角色设定图、漫画分镜：Reference Pro，通常支持较多参考图，主要使用自然语言。
- 单图精修、长指令、图内文字修正：Edit Pro。
- 只改一块区域：遮罩重绘。
- 用颜色或涂鸦给 AI 提示：画笔模式。

Reference Pro / Edit Pro 通常不适用 LoRA 和负面提示词，具体以当前面板为准。

## 局部重绘

- 圈选范围略大于目标，边缘适当羽化。
- 强度越高，改动越大；强度越低，越接近原图。
- 重绘模式通常有多档，从“更具创意”到“更贴合原图”。
- 提示词最好描述整张图，而不是只写遮罩里的物体。
- “去掉水印”“把衬衫改成白色”这类语义修改，优先交给编辑模型。
- 文本指令不能保证像素级锁死；需要精确控制时用遮罩和局部编辑。

## 参考图强度

| 强度 | 结果 |
| --- | --- |
| 0.1–0.3 | 微调，接近原图 |
| 0.3–0.5 | 风格转换或局部优化 |
| 0.5–0.7 | 草稿转完成品，改动明显 |

角色一致性优先保留更多原图信息；风格重绘再提高强度。

## 参考图编辑检查

- 每张参考图的职责是否清楚
- 主角色是否始终来自同一张图
- 需要保留的脸、发型、服装、配色是否写明
- 允许改变的背景、光线、动作是否写明
- 是否出现两张图互相争夺同一属性
- 是否需要改用遮罩或 Edit Pro
