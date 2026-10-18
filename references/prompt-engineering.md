# 提示词工程

提示词是画面说明书，不是形容词仓库。优先写清主体、动作、空间、光线和版式，再补风格与质量。

## 三个公式

### 基础

```text
Subject + Action + Scene
```

### 完整

```text
Subject + Action + Scene + Mood + Style
```

### Tsubaki.3 精确顺序

```text
Style and effects
-> Content summary
-> Character description
-> Text design
-> Layout
```

## 单图模板

```text
[style, lighting, lens, contrast, aspect ratio]
[one-sentence content summary]
[character: body, face, hair, eyes, ears/tail, outfit, accessories]
[pose, gaze, hands, feet, contact points]
[foreground, midground, background]
[light source, direction, color temperature, shadow, reflection]
[mood]
[quality and consistency constraints]
```

## 角色档案模板

```text
Name:
Body type / age impression:
Face shape / skin:
Hair: color, length, texture, bangs, ahoge, sidelocks
Eyes: color, shape, highlights
Ears / tail / horns / markings:
Outfit: top, bottom, shoes, materials, layers, asymmetry
Accessories: exactly one or two countable details
Personality:
Signature pose or prop:
```

角色跨图复用时，只改场景、动作、服装或光线，不要无意改动识别信息。

## 景别与机位

景别：

```text
extreme close-up, close-up, portrait, upper body, cowboy shot,
full body, wide shot, very wide shot
```

机位：

```text
from above, from below, from side, from behind, straight-on,
dutch angle, overhead top-down, pov
```

一张图只选一个主景别和一个主机位。特写不要同时要求完整鞋子；全身必须解决脚、鞋和地面接触。

## 构图层次

写清：

- 前景是什么，是否虚化
- 中景是谁，是否主体
- 背景是什么，是否建立空间
- 谁在中心，谁在边缘
- 人物占画面多少
- 哪些元素被裁切
- 有哪些留白、引导线和遮挡

多角色模板：

```text
[style and content summary]
Character A: [name, design, outfit, action, position, scale, focus]
Character B: [name, design, outfit, action, position, scale, focus]
Character C: [name, design, outfit, action, position, scale, focus]
Interaction: [contact points, gaze, overlap, who is in front]
Lighting and background:
```

每个人必须命名，并写位置、裁切和焦点。

## 光线因果

至少写清：

- 光源在哪里
- 方向、色温和强弱
- 照到哪些表面
- 暗部在哪里
- 有没有投影、反射、体积光或雾气

可用词：

```text
soft diffused light, hard directional light, backlight, rim light,
golden hour, moonlight, neon practical light, volumetric light,
deep shadow, cast shadow, wet reflection, shallow depth of field,
bokeh, lens flare, film grain
```

不要只写 `beautiful lighting`。

## 空间关系与接触点

用动词句子写：

- 手放在哪里
- 身体压着什么
- 谁靠着谁
- 谁遮挡谁
- 衣摆和头发受什么力
- 脚是否落地
- 道具与手指如何接触

漂浮角色则明确“没有接触、没有投影”。

## 文字设计

适合海报、封面、漫画对白和图内标题。

- 能用英文优先英文。
- 固定使用 `title:「...」`、`subtitle:「...」`、`caption:「...」`。
- 标签语言和内容语言不要相同，避免标签被画进图里。
- 写清字体气质、层级、位置、载体和前后遮挡。

PixAI 生成图内的文字可能出现错字，修正时优先用编辑模型只改文字。

## 负面提示词

先用默认：

```text
lowres, bad anatomy, bad hands, text, error, missing fingers,
extra digit, fewer digits, cropped, worst quality, low quality,
jpeg artifacts, signature, watermark, blurry
```

按问题补一两条，不要无限追加。负面词只约束正面没有提到的内容；正面和负面冲突时正面通常优先。

## 冲突排查

| 冲突 | 表现 | 处理 |
| --- | --- | --- |
| 景别冲突 | 既要脸部特写又要全身鞋履 | 改半身/牛仔镜头，删掉脚部要求 |
| 动作冲突 | standing 和 sitting 同时出现 | 只保留一个，或写清先后关系 |
| 属性残留 | 红裙子和蓝裙子同时存在 | 删除旧属性 |
| 视角冲突 | 侧面又要完整正脸 | 改 3/4 侧脸或正面 |
| 光线冲突 | 无影平光和强方向光同时要求 | 选一个主光源 |
| 风格冲突 | 平涂、3D、厚涂、写实同时当主风格 | 只保留一个主风格 |

调整顺序：

```text
定基调 -> 找冲突 -> 改表达 -> 加细节
```

## 质量词

`masterpiece, best quality, highres, sharp focus` 只能做保底。真正决定质量的是：

- 主体是否清楚
- 构图是否有中心
- 光线是否有来源
- 接触点是否正确
- 角色是否一致
- 画面是否有明确风格

不要用一长串质量词掩盖结构问题。
