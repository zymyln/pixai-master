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

## 结构化分段语法（针对 DiT/Tsubaki.3 大模型编码器）

当场景、服装或姿势复杂度较高时，纯逗号标签长串容易发生注意力串位（如背景颜色渗透到衣服上，或镜头词被动作吞噬）。实测证实采用结构化分段标题（Structured Headers）能极大幅度提高大模型的语义隔离与执行准确率：

```text
[IP与角色前缀], [LoRA触发词], [外貌与标志性服装],

Character Pose:
[景别], [身体与头部朝向], [面部微表情与眼神], [手部动作与接触物锚点], [神态气质].

Background Environment:
[具体场景定义], [指定方位的前景装饰物], [远景与景深元素], [环境主光线与氛围].

Camera Shot:
[机位高度与构图方式], [光源方向与特效词（如 side-backlighting, rim light, bokeh）], [色彩基调与质感].

[解剖保障词], [风格强化词], High quality, high detail, clear image quality.
```

### 物理接触点锚定（消除悬空手与骨骼漂移）

- **手部指令**：只要画面中出现双手，必须为手指指定具体的物理接触物或归宿。
  - 例：`fingers lightly gripping the bag strap`（手指握住背包带）
  - 例：`holding Little Ica with both hands against their chest`（双手抱在胸前）
  - 例：`left arm resting along the sofa armrest, fingers relaxed`（手臂沿沙发扶手搭放）
  - 例（透视互动）：`hand extended forward in a dramatic foreshortened perspective, palm facing up, five slender fingers naturally spread and softly curved, hovering intimately as if about to cup the viewer's face`（前伸透视捧脸）
  - 例（内敛情绪）：`right gloved hand is raised gently near her collarbone, fingers softly relaxed in a natural and understated posture`（轻抚锁骨/领口，低张力自然松弛）
- **发丝遮单眼与复杂情绪表达**：
  - 避免生成畸形独眼的自然遮蔽法：`subtle melancholic breeze sweeps her bangs across her face, naturally covering and shadowing her left eye, leaving only her right eye visible`（通过微风与厚重发丝在面部投下阴影遮盖单眼，符合物理规律）。
  - 虚无/空茫/哀伤的情绪层次：`single exposed eye gazes directly at the viewer with a distant, gentle, and sorrowful expression of emptiness and fading memories; lips slightly parted in a quiet, bittersweet calm`（结合下颌微扬 `head tilts gently back`，营造深邃电影感）。
- **镜头透视与景深分离**：当手部处于极近前景时，在 `Camera Shot:` 补充 `Cinematic depth of field with the reaching hand in the immediate foreground, transitioning into sharp, crisp focus on her captivating face and alluring eyes`，避免前景手部与脸部焦点争抢或比例失衡。
- **机位与坐姿防漂移**：
  - 避免盲目使用 `medium-wide shot`（容易诱发俯视监控视角与滑躺）。
  - 沙发等坐姿场景若要展示全身坐姿与二郎腿，优先使用 `cowboy shot` 配合 `strictly horizontal eye-level camera shot`（严格水平平视）与 `seated upright`（坐正立脊）。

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
