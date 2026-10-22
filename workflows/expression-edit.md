# 表情与眼神编辑工作流

## 目标

只修改表情、眼神、嘴巴或情绪强度，尽量不改发型、服装、背景、视角和整体画风。

## 先拆解情绪

把抽象情绪拆成可观察结构：

- 视线方向：看向观者、向下、侧方、失焦、越过镜头
- 眼睛开合：正常、微睁、睁大、半闭
- 上眼睑：抬起、下垂、紧绷
- 下眼睑：放松、收紧、泪水反光
- 虹膜：大小、颜色、高光位置、反光强弱
- 瞳孔：正常、放大、缩小、失焦
- 眉毛：内侧上扬、下压、平直、紧皱
- 嘴角：平、下垂、轻颤、微张
- 面部肌肉：下颌是否放松、脸颊是否紧绷
- 泪液：眼角湿润、单滴、泪痕、无泪

## 情绪方案

以下为用户项目中的不同方案，不是角色永久设定。

### 悲伤绝望型

- 视线向下或失焦
- 上眼睑轻微下垂
- 内侧眉毛上扬或收紧
- 眼角湿润但不夸张
- 嘴角轻微下垂或紧绷
- 表情克制，情绪来自眼神和呼吸感

### 精神崩溃型

- 瞳孔明显放大或失焦
- 双眼不对称地睁大
- 上眼睑紧绷，下眼睑发红或湿润
- 视线不聚焦，像穿过镜头
- 下颌略放松，嘴唇微张
- 发丝和姿态可以轻微失衡

重点：心理性绝望，不是怪物恐怖。除非用户明确要求，避免血浆、扭曲骨骼、夸张獠牙、完全非人化。

## CHANGE / PRESERVE

```text
CHANGE:
- eye aperture
- iris highlights
- gaze direction
- mouth corners
- emotional intensity

PRESERVE:
- face shape
- hairstyle and hair color
- outfit
- camera angle
- background
- lighting direction
- art style
```

## 英文编辑提示词

```text
Change only the character's expression from [current state] to [target state].
Keep the exact same face shape, hairstyle, hair color, outfit, pose, camera angle,
background, lighting direction and art style.
[Specific eye, eyebrow, pupil, mouth and tear description.]
No change to body, clothing, background or composition.
```

示例：

```text
Change only the character's expression to quiet despair.
Keep the exact same face shape, hairstyle, hair color, outfit, pose, camera angle,
background, lighting direction and art style.
Her gaze drops slightly away from the viewer, upper eyelids relax, inner eyebrows
tighten, violet irises keep soft highlights but lose some sparkle, eyes become
slightly wet without heavy tears, lips press together and tremble faintly.
No change to body, clothing, background or composition.
```

## 工具选择

- 只改眼部或嘴巴：优先局部遮罩/局部重绘。
- 语义修改且需要保持整体一致：优先 Tsubaki.3 再次描述或 Edit Pro。
- 纯文本全局重生成容易漂移，必须提醒用户能力边界。
- 参考表情时，按用户指定的图号写职责；不要让表情参考覆盖用户指定的角色身份参考。

## 检查

- 眼睛大小是否只改到目标范围
- 紫色虹膜和高光是否符合用户偏好
- 眉毛、嘴角和泪液是否共同支持同一情绪
- 脸型、发型、服装、背景是否保持
- 是否出现恐怖化或非人化外溢
- 是否需要局部遮罩而不是整张重绘

## 莉迪娅微表情接续案例

继续该角色时读取[LoRA 与表情回顾](../experiments/cases/PX-20261022-LYDIA-EXPRESSIONS.md)。
- 平静目标避免混入 faint smile 等相反要求；本项目去微笑批次第 2 张已获认可。
- 微惊讶的睁大眼方案造成眼型漂移；严格锁眼型、仅张嘴的方案也被否决。不要把任一方案直接当作已验证配方。
- 用户最终用 GPT 自然语言生成的候选不能归功于未执行的 PixAI 提示词。
- 用户对警戒/沉思的选图解释优先于助手解读。具体批次编号与证据见案例。
- 五官结构说明按需要选用，不必全部堆入每轮提示词；仍需判断整体神态。
