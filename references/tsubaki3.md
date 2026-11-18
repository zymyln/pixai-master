# Tsubaki.3 使用指南

本文把 Tsubaki.3 的已知规则、当前面板事实和项目实验方案分开记录。证据标记：

- `[S]`：既有 Skill/资料已经写明。
- `[U]`：用户面板截图或明确使用反馈确认；各条注明日期与适用入口。
- `[H]`：工作假设或待验证测试建议。
- `[V]`：多次实验或明确用户确认后可晋升的已验证规则。

面板与版本变化时，以当前界面为准，并在实验记录中写明日期、模型名称和模式。

## 一、模型边界

Tsubaki.3 与 Haruka v2/SDXL 不是同一套参数逻辑：

| 项目 | Tsubaki.3 | Haruka v2 / SDXL |
| --- | --- | --- |
| 提示词 | 自然语言、标签或混合 | 通常标签更直接 |
| Steps / CFG / Sampler / VAE | 一般不对用户开放；以面板为准 | 常用可调参数 |
| Seed | 支持；当前截图可见入口 | 支持 |
| LoRA | 必须检查当前模型兼容列表 | SDXL LoRA 生态 |
| 参考图 | 通过 `@` 引用参与生成或编辑 | 单张底图 + 强度滑杆 |

不要向 Tsubaki.3 推荐 `Euler a`、`Steps=32`、`CFG=5` 等 SDXL 参数，除非当前面板实际显示这些设置。

### Flash 与其他版本

当前截图不能量化 Flash 与非 Flash 在成本、质量、速度、画师标签响应和功能上的差异。需要比较时，记录实际模型名称、可用功能、同条件提示词和结果；不要把一次体验写成通用规格。`[H]`

## 二、当前面板事实

以下是 2026-10-18 用户截图可见的项目，不是永久通用配置。`[U]`

| 项目 | 当前所见 | 使用建议 |
| --- | --- | --- |
| 提示词助手 | 说明为“仅翻译你的提示词，不会进行额外改写或优化”；当前关闭 | 英文提示词先关闭；不要声称它会自动润色 |
| 品质标签 | 独立开关；当前关闭 | 基线先关闭；后续单独 A/B |
| 自动补全 | 独立开关；当前关闭 | 需要稳定输入时关闭 |
| Recipe | 有推荐 Recipe 和“查看全部” | 基线先不用；一次只测一个 |
| LoRA | 上限显示 `0/5` | “最多 5 个”不等于适合叠满 5 个 |
| LoRA 兼容列表 | `Pony XL - Elaina`、`Detailed anime style - SDXL pony` 显示为与当前模型不兼容 | 不得推荐给当前 Tsubaki 设置 |
| 生成张数 | 单张 / 多张 x4 | 单变量测试先用单张 |
| 宽高比 | 横版 5:3、1:1、16:9、4:3（2026-10-18）；竖版 3:5、1:1、9:16、3:4（2026-10-23）；两组数值互为横竖翻转 | 横版风景 CG 可用 16:9；竖版立绘常用 3:5，全身可用 9:16 |
| 尺寸 | 由长宽比决定，支持自定义具体像素 | 先定长宽比，再填目标像素；不要从 M/L/XL 推尺寸 |
| 品质档 | M / L / XL | 只影响品质，不决定尺寸（2026-10-23 用户纠正）；构图初测用 M，定稿再试 L/XL |
| 图片引用 | 上传区提示可用 `@` 提及参考图 | 使用界面实际生成的 `@imageN` |
| 高级设置 | 截图只见 `Seed` 标题，其他未展开 | 不猜测负向提示词、强度滑杆或 HiRes |

未在截图中确认的参考图强度、面部修复等入口，不要写成固定功能。**2026-11-16 用户明确确认：`Tsubaki.3` 模型本身没有高清放大（HiRes）功能。** `[U]` 负面提示词按以下最新用户面板反馈处理。

### 2026-10-23 修正：M/L/XL 是品质档，尺寸由长宽比决定

- 用户明确纠正：“M 代表品质，不会顶下尺寸哦。尺寸是上面几个，还可以自定义。” `[U]`
- M / L / XL 是**品质档位**，不是尺寸选项，也不是分辨率档位。不得从 M/L/XL 推算或倒推像素尺寸。
- 尺寸由长宽比按钮决定，并支持自定义填写具体像素。
- 竖版长宽比按钮：3:5、1:1、9:16、3:4；另有 2 个图标未识别（疑似横竖方向切换，未确认）。这两组数值与 2026-10-18 记录的横版组互为翻转。`[U]`／`[H]`
- 交付规则：每次给 Tsubaki.3 提示词，必须同时给出**长宽比、具体像素尺寸、品质档**三项，缺一不可。
- 据此作废的旧写法：本文此前记录的「16:9 分辨率 M 1280×720；L 1632×912；XL 1888×1056」把 M/L/XL 当成解析度档位，已改为上方表格中的「尺寸 / 品质档」两行。`workflows/character-portrait.md` 与 `characters/elaina.md` 中的同类偏好描述同步修正。

### 2026-10-19 最新修正：当前面板无独立负面词选项

- 用户随后修正：“我搞错了，tsubaki3好像根本没有负面提示词选项。”保留“好像”的证据强度：用户当前面板未见该项，未独立核验所有版本与模式。
- 当前会话及该用户后续 Tsubaki.3／Flash 任务，无图生成和图片引用均不提供独立负面词块，不再输出“若有负面词框”条件分支。只把本轮必要限制简洁放进正文。
- 此规则优先于下方较早的“只有引用模式不支持”范围判断；不因此改变 Haruka 的完整负面词交付方式。
- 同日用户另反馈当前 LoRA 功能不能与 `@imageN` 一起使用。该用户当前方案二选一，不推荐同时开启；这是用户当前界面反馈，不冒称所有模式的永久限制。

### 2026-10-19 用户确认：图片引用与负面提示词

- 用户明确反馈：“使用 @image 时，无法使用负面提示词功能……这是 tsubaki3 的使用特性。” `[U]`
- 适用范围：Tsubaki.3 的 `@imageN` 图片引用生成/编辑；当前项目包括 Tsubaki.3 Flash。此证据为用户明确使用反馈，不冒称官方文档或截图核验。
- 该入口不交付独立负面提示词，不要求粘贴默认负面词，也不再给“若面板提供负面词框”的分支说明。
- 必要限制按本轮目标写入正文，例如保留双侧发饰、只生成一人、不要引入画风参考角色的帽子/发色。不要把整个 SDXL 默认负面词串搬到正面正文。
- 较早只确认引用模式；后续范围已由上方最新用户反馈修正。不外推到 Haruka v2、Reference Pro 或画布整图重绘。
- 本项目先前交付过的迁移负面词文件属于历史建议文本，不代表用户实际能填写或提交。

## 三、提示词格式

Tsubaki.3 接受三种格式：

### 标签式

```text
elaina (majo no tabitabi), 1girl, solo, silver hair, purple eyes, witch hat, riding a broom, blue sky, vast grassland
```

### 自然语言式

```text
Elaina from Wandering Witch is sitting sideways on a flying broom above an expansive green valley on a sunny summer day. Her silver hair and purple cloak flow gently in the breeze as she looks toward the distant mountains.
```

### 混合式

```text
elaina (majo no tabitabi), 1girl, solo, silver hair, purple eyes, witch hat, purple cloak, white blouse, yellow ribbon.

Elaina sits sideways on her broom several meters above the rolling green meadows. She looks toward the horizon with a gentle smile. The wide 16:9 landscape shows the valley, distant mountains, white cumulus clouds, and bright summer sunlight.
```

项目策略：需要角色识别时，可先用“身份标签 + 姿势/构图自然语言”的混合式，再测试纯自然语言和纯标签。不要把某一种格式写成 Tsubaki.3 唯一正确写法。`[H]`

## 四、提示词组织

官方精确顺序：

```text
Style and effects -> Content summary -> Character description -> Text design -> Layout
```

无文字剧情 CG 也可以用：

```text
[整体画风、光影]
[一句话说明场景与目的]
[角色身份、外观、服装]
[姿态、视线、手脚、与道具的接触关系]
[前景、中景、背景和主体占比]
[氛围与必要的约束]
```

重点是可见空间关系，而不是抽象形容词：

- `Elaina sitting sideways on a flying broom`
- `looking toward the distant horizon`
- `full body, wide landscape composition`
- `green meadow beneath her`
- `rolling hills and a winding path`
- `layered distant mountains beneath a blue sky`
- `her feet clearly suspended above the grass`

### 镜头词要克制

本项目在 Haruka 阶段多次使用 `side tracking shot`、`camera follows her`、`viewfinder` 等词，出现人物转向观众、异常动作或摄影 UI 叠层的风险。迁移到 Tsubaki.3 时，先测试更直接的 `side view`、`profile`、`wide landscape composition`，不要默认照搬过度电影化的拍摄词。`[H]`

## 五、参考图与 `@图片`

- 当前截图明确支持图片上传和 `@` 提及参考图。`[U]`
- 每张图的职责由用户指定，编号没有固定含义。
- 参考图是条件，不是像素级复制或刚性构图锁定。
- 当前截图没有证明 Tsubaki.3 有 Haruka 式强度滑杆；不要把 SDXL 的 Strength 数值直接套用。`[U]`

### 2026-11-10 截图实证：输入框 @ 提及与官方示例 `[U]`

- **官方原生引导文案**：提示词输入框占位符实证确认——“試試使用 `@` 來提及參考圖片，把它帶入你的提示詞中，這樣就能保留參考圖片裡你喜歡的部分，同時依照你的想法做調整——例如：讓 `@image1` 中的角色手持一束花，對著鏡頭微笑，生成一張全新的圖片。”
- **输入方式**：在提示词框中键入 `@` 符号，系统会按已上传的图片卡片顺序调出或自动匹配 `@image1`、`@image2` 等代号。
- **书写规范**：
  - 必须写成纯英文字符 `@image1`（小写、紧凑无空格），严禁写成 `@ image1` 或 `@image 1`；
  - 交付给用户的提示词必须保持为纯文本 `@image1`，严禁在英文提示词内部包裹 Markdown 反引号（如 `` `@image1` `` 会干扰底层 token 解析）；
  - `@image` 引用时面板不支持独立负面提示词，必要约束一律写在正面提示词中；
  - 当前面板下，使用 `@image` 时不要挂载外置画风 LoRA，避免引起图源冲突。
- **两种典型写法**：
  1. **自然语言句式（适合单图轻量修改）**：
     - `Have the character in @image1 hold a bouquet of flowers, smiling at the camera, generating a brand new image.`
     - `Change the @image1 character's expression to an angry questioning glare while keeping everything else unchanged.`
  2. **结构化分块句式（适合大幅换动作、多图控制或复杂剧情场景）**：
     - 先声明 `REFERENCE ROLES`，再分别声明 `PRESERVE FROM @image1` 与 `CHANGE POSE AND EXPRESSION`，最后定义环境与机位，确保复杂动态下角色特征与服装细节不发生严重漂移。

参考图编辑结构化范例：

```text
Use @image1 as the composition reference.

PRESERVE:
- the character's sideways sitting pose on the broom
- approximate scale and position in the frame
- grassland, valley, distant mountains, open sky

CHANGE:
- refine linework, shading and illustration finish
- make the light softer and more delicate

Do not add new characters or change the broom-riding action.
```

需要强局部约束时，检查当前模式是否提供遮罩或编辑工具；不要假设纯文本能锁住像素。

## 六、画风工具

### Recipe

- 基线先关闭。
- A/B 时固定提示词、模型、画幅和其他功能，只换一个 Recipe。
- 不凭缩略图承诺它一定适合目标画风。

### 画师标签

语法：

```text
artist: yoneyama mai
```

规则：

- `artist:` 后留空格。
- 格式支持不等于能识别任意画师。
- 先测一个画师，再讨论组合。
- 有效拼写、别名、模型版本和观察结果要写入实验记录。

《魔女之旅》目标插画师为 **あずーる（Azure）**。**2026-11-18 A/B 单变量对照已实测确认：唯一权威有效标签为 `artist: azuuru`（双 u）** `[V]`；旧候选拼写 `artist: azuru` 在 `Tsubaki.3 Flash` 上几乎不被识别，仅保留于历史案例溯源，不再作为现行写法（见 [PX-20261118-AZURU-VS-AZUURU-AB](../experiments/cases/PX-20261118-AZURU-VS-AZUURU-AB.md)）。

#### 已实测有效的画师标签（2026-11-15）`[V]`

以下两位画师已在 `Tsubaki.3` 无 LoRA 单变量测试中确认有效，风格鲜明且无需叠加额外画风 LoRA：

1. **`artist: tomose shunsaku`**（トモセシュンサク，《欢迎来到实力至上主义的教室》插画师）
   - **风格特征**：轻小说封面级光影、发丝成片彩虹/柔顺高光、细腻面部红晕与锐利精致眼型。
   - **实战边界**：人物还原度极高，但单靠画师标签在 `M` 档下对复杂室内家具与背景材质偏柔焦；建议 **`M` 档验证构图与神态后切 `XL` 档定稿**，并避免悬空拨头发、小棋盘等易穿帮道具（见 [PX-20261115-110619-48F6](../experiments/cases/PX-20261115-110619-48F6.md)）。
2. **`artist: eufoniuz`**
   - **风格特征**：搭配 `anime style, cel shading, clean lineart` 时呈现清澈标准的 TV 动画番剧赛璐璐质感，线条干净、情绪与肢体表现力强。
   - **实战边界**：配合明确物理接触点（如坐在椅沿、并膝、膝上交握双手）可零穿帮表达日常/社恐等细腻神态（见 [PX-20261115-110621-4554](../experiments/cases/PX-20261115-110621-4554.md)）。

### LoRA

- 只使用当前 Tsubaki 模型兼容列表中的 LoRA（必须为 DiT.3 架构）。
- 当前截图中的 `Pony XL - Elaina` 和 `Detailed anime style - SDXL pony` 与所选 Tsubaki 不兼容，不得推荐加载。`[U]`
- 通用“0.7 起调”不能覆盖具体 LoRA 模型卡；优先遵循作者推荐值和触发词。
- 不同时测试多个 LoRA、Recipe、画师标签和参考图。

#### 实测验证的 DiT.3 风格 LoRA（星穹铁道系列，作者：蜉蝣）

2026-11-07 实测验证两款基于 100 张官方原画训练的 DiT.3 原生风格 LoRA：

1. **`Honkai : Star Rail Eidolon screen illustration Style`**
   - 触发词：`honkai : star rail eidolon screen illustration style, honkai : star rail eidolon screen illustration art`
   - 推荐权重：`0.7 ~ 0.9`（0.8 最佳）
   - 风格特长：暗调电影感（Low-Key）、纯色/深灰蓝暗底、强轮廓光与发丝侧逆光、沉静微光眼眸，极度适合单人半身、近景特写与严肃/警戒情绪。
2. **`Honkai : Star Rail Art`**
   - 触发词：`honkai star rail art, honkai star rail game cg`
   - 推荐权重：`0.7 ~ 0.9`（中远景环境需降至 `0.6 ~ 0.7`）
   - 风格特长：明亮高调（High-Key）、鲜艳色彩、水润渐变高光眼瞳（Glossy eyes）、倾斜运镜（Dutch angle），二游官方宣传画质感。
3. **`aes_Stylemix`（作者：Pyxis，271万次使用）**
   - 触发词：`sketchy linework,`
   - 风格特长：顶流手绘草线质感（Sketchy Linework）。打破常规 AI 平涂的死板，赋予发丝、衣物边缘极具张力的艺术铅笔/墨水线条，与二重影赛璐璐技术词相性极佳，适合极具冲击力的高级日漫立绘。
4. **`Beautiful Eyes - Anime / Douyin Eyes, Eye enhancement`（作者：Toki，591万次使用）**
   - 架构：`DiT.3 / DiT.2 / XL`
   - 官方触发词：`anime eyes, douyin eyes, detailed eyes, high detail eyes, multicolored iris, detailed iris, full lashes, dark lashes,`
   - 推荐权重：`0.3 ~ 0.5`（最佳推荐 `0.4` 作为局部细节增强器 Detailer 叠加）
   - 风格特长：眼眸器官级特化、多层彩色虹膜（Multicolored iris）、水晶通透反光（Crystal Eyes）、浓密深邃睫毛。低权（0.4）与主画风 LoRA 堆叠时不抢占面部或衣物线稿，实现眼部细节质变跃升。
5. **模型版本实测经验（`Tsubaki.3 Flash`）**：
   - 实测已完全兼容多 LoRA 叠加（如 `aes_Stylemix 0.7` + `Beautiful Eyes 0.4`）与 `864×1152` 分辨率。
   - 生成响应速度极快，且在眼部微细节、手部复杂短缩透视与硬边二重影上无精度衰减，适合高频实战生产。
6. **能力边界与偏科提示**：
   - 官方立绘 LoRA 训练集通常侧重角色本身，**缺乏现代室内写实家具数据**。
   - 在中远景客厅/大面积复杂家具场景中，易导致背景发糊或坐姿漂移（后滑瘫倒）。
   - **解法**：中远景需将 LoRA 权重降至 0.6，或叠加细节 LoRA（如 `*Ultimate Detailer*` 0.4 权重）；由于 `Tsubaki.3` 本身无内置高清放大（HiRes）功能，大画幅远景的精细衣物纹理可改由网页 GPT 单轮 3 句话局部精修补足。
7. **`Detailed Anime style`（作者：イオ，176k 使用，2026-11-16 春日野穹案例实测）** `[U]`/`[V]`：
   - **架构与卡片信息**：顶部标签含 `DiT.3 / DiT.2 / XL`（基础模型标注 `Illustrious-XL-v1.0`），可用于 `Tsubaki.3`。
   - **触发词避坑**：作者卡片写 `(anime coloring:2.0), (anime screencap:2.0), (official art:1.5), smooth skin, sharp focus, (clean lines:1.2)`；在 `Tsubaki.3` 中应**去掉 `:2.0` 的极端加权**，改为 `anime coloring, anime screencap, official art, smooth skin, sharp focus, (clean lines:1.1~1.15)`，LoRA 权重取 **`0.6`**，可在提锐线稿与明暗层次的同时保住柔和手绘感。
   - **画幅细节预算律（2026-11-16 实证）**：同一配置下，竖版 `3:4` 正面全身（人物占比高）原生衣物蕾丝与褶皱细节明显高于 `16:9` 宽屏远景；宽屏大场景需要更强衣物材质时，推荐配合网页 GPT 单轮局部衣物精修（见 [PX-20261116-KASUGANO-SORA-WORKFLOW](../experiments/cases/PX-20261116-KASUGANO-SORA-WORKFLOW.md)）。

### Palette

当前截图没有展示 Palette 入口。`[U]` 使用前先确认当前模式是否提供。Palette 不能替代光线、材质和阴影描述。

## 七、推荐实验顺序

1. **原生基准**：无 LoRA、Recipe、品质标签、自动补全；英文提示词关闭翻译助手。记录模型全名、模式、16:9 M、Seed（如可获取）。
2. **画师标签 A/B**：只新增一个候选画师标签；比较脸型、发丝、线稿、设色、笔触和背景层次。
3. **Recipe A/B**：只换一个 Recipe；同时观察构图是否退化。
4. **兼容 LoRA**：从裸模型基准开始，只加一个兼容 LoRA，记录触发词和权重。
5. **参考图**：明确 `@imageN` 职责、PRESERVE 和 CHANGE。
6. **品质档**：风格和构图正确后，再测品质标签开关和 M/L/XL。M/L/XL 只改品质，不改尺寸；尺寸由长宽比决定，可自定义。

每轮只改一个主要变量。Seed 在模型、模式、参考图或提示词改变后不保证同一结果。

## 八、伊蕾娜草原飞行 CG 项目记录

这是项目专用资料，不是角色通用设定。`[H]`

- 目标：晴朗白天，横版草原飞行剧情 CG。
- 画面：伊蕾娜自然侧坐在飞行扫帚上，双脚悬空，银发与紫色披风随风飘动，看向前方；蓝天、积云、草原、远山。
- 已选构图：Haruka v2 的 V4.2 左下图，用户认可其骑乘姿态和风景层次。
- Haruka V5.0–V5.3 实验：提高重绘强度、更换/关闭 SDXL LoRA 后，未出现用户期望的明显画风转变。这是本项目条件下的观察，不代表所有图生图无效。
- Tsubaki.3 第一轮提示词尚未验证。不要在未生成前把它写成稳定配方。
- Azure 画师标签候选未验证。

Tsubaki.3 第一轮待验证模板：

```text
elaina (majo no tabitabi), 1girl, solo, silver hair, purple eyes, witch hat, purple cloak, white blouse, yellow ribbon.

A beautiful anime illustration of Elaina peacefully flying several meters above a vast green grassland on her broomstick. She sits sideways on the broom in midair, with her legs naturally hanging down, looking ahead toward the distant horizon and wearing a gentle smile. Her long silver hair and purple cloak flow in the breeze.

Wide 16:9 landscape composition, a balanced view of the character and the expansive countryside, rolling green meadows beneath her, distant layered mountains, a vivid blue summer sky, large soft white clouds, bright daylight, and a peaceful sense of freedom and adventure.
```

如果使用 Haruka 的 V4.2 左下图作为参考，必须先让用户指定 `@imageN` 的用途，再写 PRESERVE 和 CHANGE。不要默认 `@image1` 是构图图。

## 九、常见错误

| 错误 | 纠正 |
| --- | --- |
| 给 Tsubaki.3 推荐 Euler a、Steps、CFG | 先检查面板；通常改为模式、文本、参考图和画风工具 |
| 把 Pony XL 或 SDXL Pony LoRA 加到 Tsubaki | 当前截图判为不兼容；只选兼容列表中的 LoRA |
| 认为 `artist:` 语法支持就等于 Azure 已识别 | 一次只测一个候选拼写，记录结果 |
| 同时加 Recipe、LoRA、画师标签和参考图 | 无法归因；按实验顺序逐层加 |
| 默认 `@image1` 是角色参考 | 编号没有固定职责，以用户指定为准 |
| 把参考图当作像素级锁构图 | 需要强局部控制时用遮罩/编辑工具，并说明能力边界 |
| 认为提示词助手会自动优化英文 | 当前截图说明它只翻译；英文精确实验先关闭 |
| 把更锐利等同于更接近目标画师 | 画风、细节、人设分开评分 |
| 把 M/L/XL 当成分辨率档位并据此推尺寸 | M/L/XL 是品质档；尺寸由长宽比决定并支持自定义 |
| 只给长宽比不给具体尺寸 | 交付必须同时给出长宽比、具体像素尺寸和品质档 |

## 十、待验证

- Tsubaki.3 Flash 与其他版本的实际差异。
- 高级设置展开后的完整项目、Seed 随机机制。
- 其他子模式是否提供负向提示词、参考图强度或面部修复（`Tsubaki.3` 已于 2026-11-16 由用户确认无内置高清放大 / HiRes 功能）。
- 品质标签的具体选项和增益。
- Color Palette 当前入口。
- Azure 的有效标签拼写：已于 2026-11-18 A/B 实测解决，确认为 `artist: azuuru`（`azuru` 无效）。`[V]`
- 参考图对构图和画风的实际约束程度、支持数量。
- 兼容 Tsubaki LoRA 的模型卡、推荐权重和触发词。
- Recipe 与画师标签的叠加结果。
- M/L/XL 在本项目中的质量、速度和画风差异。
- 长宽比栏两个未识别图标的作用（疑似横竖切换 `[H]`）与自定义尺寸的具体输入方式。
