# PixAI 高质量图像创作完整手册

> 适用范围：PixAI 图像生成、提示词设计、模型与参数调校、参考图编辑、角色一致性、海报/设定图/漫画等复杂画面。
>
> 本文不涉及注册、积分、会员、活动价格和账号权限。界面、模型名称和功能入口会随版本变化，实际操作以当前生成面板为准。

## 怎么读这份手册

- **第一次系统学习**：读第 0–3 节，先建立模型、提示词和构图的基本判断。
- **准备实际出图**：重点看第 4–6 节，里面是模板、画风积木和参数。
- **想让画面更复杂**：看第 7–8 节，学习高密度扩写、海报、设定图、漫画和参考图改图。
- **遇到问题**：直接查第 9 节排查表和第 13 节速查。

## 0. 先记住六条核心结论

1. **先选模型，再谈参数。** Tsubaki.3 和 Haruka v2 不是同一套参数逻辑。
2. **提示词首先是画面说明书。** 主体、动作、场景、镜头、光线、版式要能被执行，而不是形容词越多越好。
3. **复杂画面按固定顺序写。** 风格与效果 → 内容概述 → 角色 → 文字 → 版式。
4. **一次只改一个变量。** 否则无法判断变化来自提示词、模型、Seed 还是参数。
5. **Seed 不是角色身份证。** 只有模型、提示词和全部设定完全一致时，它才能复现结果。
6. **质量来自结构。** 构图、光线、接触点、材质和一致性，通常比堆“masterpiece, best quality”更重要。

## 1. 最快上手流程

### 1.1 十步工作流

1. 用一句话写清目标：这张图要让观众看到什么？
2. 选择模型：Tsubaki.3、Tsubaki.2、Haruka v2、Hoshino v2 或编辑模型。
3. 选择画幅：人物优先竖图，场景优先横图，头像和半身可用方图。
4. 写基础提示词：主体 + 动作 + 场景。
5. 先生成 4 张，只看构图、主体和动作，不急着抠细节。
6. 选最接近目标的一张，固定 Seed，作为后续对照基线。
7. 修正构图：景别、机位、人物位置、前景/中景/背景。
8. 增加氛围和画风：光线、色温、材质、风格积木、Recipe 或 LoRA。
9. 处理局部问题：参考图、角色 LoRA、局部重绘、面部/细节增强或编辑模型。
10. 保存完整配方：模型、模式、提示词、负面提示词、Seed、参数、LoRA、画幅和参考图。

### 1.2 什么时候该换模型

| 目标 | 优先模型 | 原因 |
| --- | --- | --- |
| 综合质量、自然语言、写实到动漫、复杂构图、文字与编辑 | Tsubaki.3 | 当前旗舰，覆盖面最广 |
| 多角色场景、快速切换预设画风 | Tsubaki.2 | 多角色稳定，风格预设丰富 |
| 经典日系动漫、精致眼睛和手、SDXL LoRA 生态 | Haruka v2 | SDXL 架构，传统参数完整 |
| 复古动漫、简单提示词出效果 | Hoshino v2 | 风格明确，上手成本低 |
| 多图组合、换装、角色设定图、漫画分镜 | Reference Pro | 多参考图理解与组合 |
| 单图精修、图内文字修正、长指令编辑 | Edit Pro | 局部修改和文字处理更稳 |

## 2. PixAI 面板怎么用

### 2.1 页面结构

新版面板通常分为三块：

- **左侧导航**：图片生成、图生视频、图片编辑、Studio、Mio.2 等入口。
- **中间创作区**：提示词输入框、参考图入口、生成结果和历史记录。
- **右侧参数面板**：模型、风格、设定三个标签。

右侧通常能完成这些选择：

- 模型与生成模式
- Recipe、LoRA
- 长宽比、分辨率、生成数量
- 负面提示词、Seed
- 参考图、强度、重绘模式
- 部分模型的面部修复、细节增强、采样器、CFG、VAE

### 2.2 提示词助手和自动补全

**提示词助手（Prompt Helper）**

- 中文、日文、韩文或很短的提示词，建议开启。
- 它会把输入扩写成更完整的英文描述，补上镜头、光线、服装和氛围。
- 需要精确控制文字、版式或每个词时，建议写纯英文并关闭助手。
- 扩写后的提示词可以在任务详情里查看，方便学习和复用。

**自动补全**

- 输入标签时会提示候选词，按 Tab 插入。
- 适合不熟悉英文标签的人，也适合快速查角色名、服装和动作词。

**Quality Tags**

- 可以自动在提示词前后加入质量标签。
- 如果正文已经写了大量质量词，不要重复堆叠；质量标签只作为保底，不负责构图。

### 2.3 参考图入口

参考图通常通过提示词里的 `@image1`、`@image2`、`@image3` 引用。常见用法：

```text
把 @image1 这个角色做成 PVC 手办，表面有光滑的塑料高光。
```

```text
保留 @image1 的角色脸型、发色和服装，把背景换成雨夜便利店门口。
```

```text
用 @image1 的角色、@image2 的姿势、@image3 的服装，生成一张角色设定图。
```

参考图不是“自动复制”，而是给模型一个条件。你要在提示词里说清楚：参考哪张图、参考什么、保留什么、改变什么。

## 3. 提示词基础

### 3.1 两种写法

**自然语言**

适合复杂场景、人物关系、动作和叙事。Tsubaki.3 尤其适合这种方式。

```text
A young woman in a flowing white summer dress turns back as the wind catches her skirt. She stands in a sunflower field under warm afternoon light, with the petals stretching toward the horizon.
```

**标签**

适合快速控制角色、服装、构图、镜头和风格，也方便做 A/B。

```text
1girl, solo, white summer dress, turning back, wind, sunflower field, golden hour, cinematic lighting, upper body, looking at viewer
```

Tsubaki.3 可以混用两者。一个实用的结构是：

```text
[结构化标签] + [完整英文场景段落] + [明确的风格与质量约束]
```

### 3.2 三个公式

**基础公式**

```text
主体 + 动作 + 场景
```

**完整公式**

```text
主体 + 动作 + 场景 + 氛围 + 风格
```

**Tsubaki.3 精确顺序**

```text
1. 风格与效果：画风、光线、对比、镜头、景深
2. 内容概述：这是什么图、用在哪里、画面里有谁
3. 角色描述：每个角色的外观、服装、动作、位置
4. 文字设计：标题、标语、需要嵌入图里的文字
5. 版式布局：背景、留白、装饰线、模块和层级
```

### 3.3 先写“画面目标”

开始写之前，先回答三个问题：

1. 这张图的主体是谁或什么？
2. 画面正在发生什么动作或变化？
3. 观众应该看到多少环境、多少人物、多少细节？

如果一张图同时要求“脸部特写、全身服装、复杂背景、多个角色、完整文字”，模型通常会在信息量上打架。先把目标缩小，再逐层加。

### 3.4 景别与画幅

| 景别 | 英文 | 适合 |
| --- | --- | --- |
| 中景 | Medium shot | 腰部以上，日常叙事，人物与环境平衡 |
| 牛仔镜头 | Cowboy shot | 大腿以上，保留身体动作和姿态 |
| 宽景 | Wide shot | 环境为主，人物较小，适合建立场景 |
| 近景 | Close up | 表情、眼神、脸部情绪 |
| 特写 | Choker shot | 只保留脸部或局部，情绪最强 |

画幅选择：

- **竖图**：单人立绘、全身角色、服装展示、海报。
- **横图**：场景、多人、环境叙事、电影感构图。
- **方图**：头像、半身、社交媒体封面。

### 3.5 用光线建立画面

写光线时，至少回答：

- 光从哪里来？
- 光是什么颜色和质感？
- 哪些表面被照亮？
- 暗部在哪里？
- 有没有反射、阴影、雾气或体积光？

可用词汇：

```text
soft diffused light, hard directional light, backlight, rim light,
golden hour, cool moonlight, warm practical light, volumetric light,
deep shadows, cast shadow, subsurface glow, wet reflection,
shallow depth of field, bokeh, lens flare, film grain
```

避免只写“beautiful lighting”。要说清楚光源和结果。

### 3.6 用构图控制信息量

常见构图条件：

- 前景、中景、背景各有什么
- 谁在画面中心，谁在边缘
- 人物占画面多大比例
- 哪些元素被裁切
- 有没有留白
- 镜头是平视、俯视、仰视、侧面还是背面
- 是否使用鱼眼、广角、长焦、浅景深或夸张透视

多人场景必须写清：

```text
Character A is in the center foreground, full body.
Character B stands behind on the left, upper body visible.
Character C is in the lower-right, slightly farther back.
```

只写“三个人站在一起”，模型很难稳定分配造型和位置。

### 3.7 角色档案

一个可复用的角色档案至少包含：

```text
Name:
Age / body type:
Hair: color, length, texture, bangs, ahoge
Eyes: color, shape, highlights
Ears / tail / horns:
Face: shape, skin, expression
Outfit: top, bottom, shoes, accessories, materials
Signature details: exactly one countable accessory or marking
Personality:
```

“white hair, purple eyes, cat ears”只能算最低限度。高质量角色档案要具体到发型结构、服装层次、材质和可数细节。

### 3.8 文字渲染

Tsubaki.3 可以生成中、英、日、韩文字，适合海报、封面、漫画对白和标题。

实用规则：

1. 能用英文就优先英文，识别更稳。
2. 需要嵌入的文字用固定格式。
3. 标签语言和文字内容不要混用同一种语言，否则标签本身可能被画进图里。
4. 先写文字层级，再写版式位置。

示例：

```text
title:「NOISE / BEAUTY」
subtitle:「IDOL BAND SPECIAL」
chara name:「Mio-A」
caption:「ISSUE 02 - AUTUMN 2026」
```

如果文字出现错字，优先用编辑模型只修文字，不要整张重抽。

### 3.9 负面提示词

负面提示词告诉模型“不要什么”，但它只约束正面提示词没有提到的内容。正面和负面同时出现同一个词时，正面通常优先。

官方常用负面词：

```text
lowres, bad anatomy, bad hands, text, error, missing fingers,
extra digit, fewer digits, cropped, worst quality, low quality,
jpeg artifacts, signature, watermark, blurry
```

按场景补充：

| 场景 | 可补充 |
| --- | --- |
| 人物 | bad anatomy, bad hands, missing fingers, extra limbs, deformed |
| 脸部特写 | bad face, ugly face, deformed eyes, asymmetric eyes |
| 纯风景 | human, person, text, watermark |
| 想要动漫 | photorealistic, 3d render, photo |
| 想要写实 | anime, cartoon, illustration, drawing |

负面词不是越多越好。堆太多会让画面僵硬、缺少自然变化。先保留默认负面词，再针对当前问题加一两条。

### 3.10 提示词冲突排查

画面不理想时，先找冲突，不要急着加参数。

| 冲突 | 例子 | 处理 |
| --- | --- | --- |
| 景别冲突 | 既要脸部特写又要完整高跟鞋 | 改成半身或牛仔镜头，或删掉脚部要求 |
| 动作冲突 | 同时写 standing 和 sitting | 只保留一个动作，或明确先后关系 |
| 属性残留 | 换成红裙子却没删蓝裙子 | 删除旧属性 |
| 视角冲突 | 侧面视角又要完整正脸表情 | 改成 3/4 侧脸，或改为正面 |
| 光线冲突 | 同时写无影平光和强方向光 | 选一个主光源，其他写成辅助光 |
| 风格冲突 | 平涂、3D、厚涂、写实同时出现 | 只保留一个主风格，其他降为质感修饰 |

调整顺序：

```text
定基调 → 找冲突 → 改表达 → 加细节
```

## 4. Tsubaki.3 高质量工作流

### 4.1 单张插画模板

```text
[Style and effects]
[One-sentence content summary: image type, aspect ratio, who is in it]
[Character name: appearance, outfit, pose, position in frame]
[Environment: foreground, midground, background]
[Lighting: source, direction, color, shadows]
[Mood and atmosphere]
[Quality constraints]
```

示例骨架：

```text
soft painterly anime illustration, warm late-afternoon light, cinematic depth of field, 3:4 vertical composition.
A quiet character portrait of a young woman resting by a train window.
Character: ... [hair, eyes, face, outfit, accessories, pose, gaze].
The window glass reflects the interior lights; outside, the landscape blurs into warm green and gold.
The light comes from the left window, striking her cheek and the edge of her sleeve, leaving the right side of her face in soft shadow.
Quiet, wistful, nostalgic.
```

### 4.2 多角色模板

```text
[Style and effects]
[Content summary: scene, purpose, number of characters]
Character A: [name, appearance, outfit, pose, position, scale, focus]
Character B: [name, appearance, outfit, pose, position, scale, focus]
Character C: [name, appearance, outfit, pose, position, scale, focus]
[Interaction and contact points]
[Lighting and background]
[Text or layout if needed]
```

关键点：

- 每个角色单独起名，如 Mio-A、Mio-B、Mio-C。
- 每个角色单独写位置和裁切。
- 说明谁在前景、谁在背景、谁清晰、谁虚化。
- 写清角色之间的接触点：手放在哪里、谁靠着谁、谁看向谁。

### 4.3 角色设定图

设定图不是一张“角色插画”，而是一张包含多个模块的制作参考页。

```text
[Style: flat color, clean lineart, no dramatic lighting]
[Content summary: character design sheet, wide 2:1 layout, white background, single character]
MANDATORY PAGE CONTENT:
1 large full-body hero illustration,
3 full-body turnaround views: FRONT, SIDE, BACK,
6 facial-expression busts,
4 head-angle studies,
6 costume / accessory / prop detail boxes,
small color palette.
CHARACTER:
[name, body type, face, hair, eyes, ears, tail, personality]
COSTUME:
[top, bottom, shoes, materials, layers, asymmetry, accessories]
MAIN PROP:
[weapon, instrument, bag, book, etc.]
TURNAROUND:
same scale and baseline, neutral technical stance, consistent design.
EXPRESSION GRID:
[list each expression]
DETAIL GRID:
[list each accessory or construction detail]
PALETTE:
[main colors and accent colors]
```

设定图最适合使用平涂积木，不要让高对比、强逆光和厚涂破坏结构可读性。

### 4.4 杂志封面和海报

```text
[Style: editorial, lighting, lens, contrast]
[Content summary: magazine cover, 3:4 portrait, three characters, black background]
[Character A: position, crop, outfit, pose, expression]
[Character B: position, crop, outfit, pose, expression]
[Character C: position, crop, outfit, pose, expression]
TYPOGRAPHY:
large serif title:「...」
subtitle:「...」
small captions:「...」
Graphic design:
[background, rules, negative space, color accents, layer order]
```

海报不是“人物图加几行字”。要写清：

- 标题、副标题、说明文字的层级
- 文字在画面中的位置
- 字体气质：衬线、无衬线、手写、印刷体
- 哪些文字在人物前面，哪些在人物后面
- 哪些元素允许突破边框

### 4.5 漫画页

先写脚本，再写提示词。顺序不能反过来。

```text
[Style: monochrome manga / color webtoon, linework, screentone]
[Content summary: one manga page, reading direction, genre, tone]
[Character: consistent design, outfit, hairstyle]
[Setting: location, time, continuity from previous page]
PAGE LAYOUT:
Panel 1: [position, size]
Panel 2: [position, size]
Panel 3: [position, size]
PANEL CONTENT:
Panel 1: [shot, action, expression, dialogue, SFX]
Panel 2: [shot, action, expression, dialogue, SFX]
Panel 3: [shot, action, expression, dialogue, SFX]
CONTINUITY:
same outfit, same hairstyle, same location, same time progression.
```

漫画提示词的重点是“页面逻辑”，不是把几张插画拼在一起。每格都要有镜头、动作、表情和文字功能。

### 4.6 参考图改图

一句话改图的通用公式：

```text
Change [what] to [what], while keeping [what] unchanged.
```

示例：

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

写清楚“改什么”和“保留什么”，比只写“改一下”稳定得多。

编辑模型怎么选：

- **Tsubaki.3 的再次描述**：适合大多数角色、服装、发色、表情和局部内容修改。
- **Reference Pro**：多图组合，最多可上传 10 张参考图，适合换装、角色设定图和漫画分镜；主要使用自然语言。
- **Edit Pro**：单图精修，适合长指令、细节修正和图内文字修正；主要使用自然语言。
- Reference Pro 和 Edit Pro 通常不使用 LoRA 和负面提示词，具体以面板为准。

### 4.7 角色一致性

保持同一角色，按优先级使用：

1. 角色参考图或角色设定图
2. 角色 LoRA
3. 固定的角色档案文字
4. 固定的 Color Palette
5. 相同的模型和风格设置

Seed 只能用于复现同一张图或做小幅参数对照，不能单独保证跨场景角色一致。

## 5. 画风控制

### 5.1 13 组画风积木

用法：把积木接在你自己的提示词后面。一次只加一组，观察变化后再决定是否叠加。不同积木可能互相冲突，尤其是平涂、3D、高对比和写实背景。

**1. 光效与镜头**

```text
ultra complexity, (chromatic aberration, film_grain, bloom, overexposure, 3D, shiny skin :1.3), Crisp solid linework, flat color fills, and high-gloss specular highlights define the plastic-like surfaces.
```

适合：需要镜头感、光晕、色差、塑料高光和精致完成度的商业插画。

**2. 细节丰富度**

```text
Hyper-detailed anime illustration in 8K, vivid anime coloring, gradation eyes, official art style, sharp focus, anime screencap and game CG style, clean lineart and cel shading, cinematic depth, stylish lighting with highlights and contrasts, rich outfit, extremely detailed background, meticulously rendered environment with abundant fine details, highly intricate elements throughout the entire scene, complex and rich textures in every visible part, ultra precise linework and shading on all background object,
```

适合：背景复杂、服装层次多、需要高信息量的插画。不要和“极简、留白、平涂”同时使用。

**3. 高对比**

```text
Extreme chiaroscuro lighting, crushingly deep blacks, searing bright highlights, ultra-high contrast, harsh directional light, blinding blown-out specular highlights, near-pure-black shadow, almost no midtones, sharp blades of piercing brightness against absolute darkness,
```

适合：夜景、舞台、悬疑、戏剧性强的画面。容易压掉暗部细节。

**4. 平涂**

```text
pure flat coloring, no shading, no shadows, no highlights, no gradients, no lighting effects, no rim light, no glow, solid color fills, uniform local colors, clean anime lineart, character design sheet style. faintly colored, lightly tinted, barely saturated colors, soft washed-out palette, pale translucent-looking local colors, very weak chroma, extremely subtle color filling, almost-white pastel tones.
```

适合：角色设定图、服装展示、极简海报、需要结构清晰的设计页。

**5. 加强线条**

```text
crisp clean lineart, sharp outlines, flat cel-shading, defined anatomy, clean constructive lines, visible form,
```

适合：动漫线稿、赛璐璐、角色轮廓清晰的画面。

**6. 漫画线条**

```text
Classic monochrome manga style consisting of black ink lines, white highlights, and gray screen tones. Modern Japanese digital doujinshi style with smooth lines, expressive facial rendering, prominent sound effects. Black-and-white manga, glossy white highlights, deep black room background, gentle radiating lines, crisp clean lineart, sharp outlines, flat cel-shading, defined anatomy, clean constructive lines, visible form,
```

适合：黑白漫画、同人志、网点阴影、强调音效字的页面。

**7. 细腻漫画线**

```text
Color and art style * Color: Black-and-white monochrome line art. Only simple diagonal hatching is applied to shadows and parts of the tights; otherwise a minimal composition. * Art style: Clean, modern anime-manga style. High draftsmanship; simplified lines that accurately capture the characters' three-dimensionality and subtle emotional nuances.
```

适合：极简、留白多、以线条和情绪为主的漫画。

**8. 赛璐璐**

```text
masterpiece, best quality, amazing quality, Anime Screencap, anime coloring, sl_rr,
```

适合：动画截图感、平涂阴影、清晰的轮廓和色块。

**9. 背景偏写实**

```text
background has blurred depth of field, scene details lean toward a slightly 3D and realistic look. Hyper-detailed anime illustration, sophisticated 2D anime / web-manga style, sharp delicate lineart, clean coloring, restrained cel shading, cinematic depth, subtle realistic texture, slightly realistic facial rendering, sharp focus.
```

适合：人物保持动漫风、背景需要真实空间感的混合风格。

**10. 3D 建模感**

```text
3d, blender (medium), game cg, official art, game screenshot, delicate facial features, smooth skin, masterpiece, best quality, very aesthetic, highres, best illustration, novel illustration, soft shadow, soft lighting, low contrast, rim lighting, cinematic lighting, volumetric light,
```

适合：游戏 CG、手办、3D 角色、柔和体积光。

**11. 浮世绘版画**

```text
Japanese ukiyo-e woodblock print, bold contour lines, flat color areas, traditional Japanese composition,
```

适合：传统日式、版画、平面装饰、复古海报。

**12. Galgame**

```text
visual novel CG style, Japanese bishoujo illustration, soft cel shading, romantic lighting, polished character rendering
```

适合：视觉小说 CG、柔和美少女插画、浪漫氛围。

**13. 像素风**

```text
8-bit pixel art, extremely limited palette, retro console graphics, blocky sprites
```

适合：复古游戏、像素角色、低分辨率风格。不要同时要求高精度 8K 细节。

### 5.2 Recipe

Recipe 是一键套用的风格配方，适合快速改变整体画风。

- 可以和提示词、LoRA 叠加。
- 关联的模型和类别通常会在面板中标注。
- 一次不要启用太多，优先保留一个主 Recipe。
- 做 A/B 时，固定提示词、Seed 和画幅，只换 Recipe。

### 5.3 LoRA

LoRA 是挂在主模型上的轻量小模型，用来补角色、画风、服装、姿势或概念。

使用顺序：

1. 先不加 LoRA 裸跑几张，观察基础模型的强项和短板。
2. 只加一个 LoRA，确认触发词和权重。
3. 默认权重从 0.7 开始，每次调整 0.1。
4. 效果不足时升到 0.8–0.9；画面损坏时降到 0.5–0.6。
5. 多个 LoRA 叠加时，总权重尽量控制在 1.2 以下。
6. 角色 LoRA + 画风 LoRA、角色 LoRA + 姿势 LoRA 通常较稳。
7. 两个角色 LoRA 同时使用容易混脸，不建议。
8. 不同架构的 LoRA 不能混用，先确认模型卡上的架构标注。

如果 LoRA 没反应，检查顺序：

```text
触发词 → 权重 → 提示词冲突 → LoRA 架构 → 参考图/模型是否匹配
```

### 5.4 Color Palette

Tsubaki.3 的调色盘可以直接控制主色和点缀色，适合统一系列图的色调。

- 先选主色，再选点缀色。
- 用色数量越少，画面越统一。
- 同一角色换一组 Palette，可以快速得到不同氛围。
- 调色盘不能替代提示词里的具体材质和光源描述。

### 5.5 画师串

Tsubaki.3 的写法：

```text
artist: 92M, artist: yoneyama mai, artist: mika pikazo, artist: nanoka-san
```

规则：

- 每位画师写成 `artist: 画师名`，冒号后留一个空格。
- 一位画师用于定基调，两三位用于混合风格。
- 一次只换一位画师或只动一个权重。
- 从 NAI 迁移时，把花括号和双冒号权重改成圆括号数值写法。

常见转换：

| NAI | PixAI |
| --- | --- |
| `{tag}` | `(tag:1.05)` |
| `{{tag}}` | `(tag:1.1)` |
| `[tag]` | `(tag:0.95)` |
| `0.8::a, b::` | `(a:0.8), (b:0.8)` |
| 负权重内容 | 移到负面提示词 |

画师串的效果高度依赖模型，不要假设两个平台完全一致。

### 5.6 风格组合顺序

推荐顺序：

```text
基础模型 → 提示词构图 → Recipe/风格积木 → LoRA → Palette → 画师串 → 后期编辑
```

每加一层都要重新看：主体是否还在、构图是否被破坏、风格是否过度、画面是否变脏。

## 6. 参数调校

### 6.1 先确认模型支持什么

| 参数 | Tsubaki.3 | Tsubaki.2 | Haruka v2 / SDXL |
| --- | --- | --- | --- |
| 自然语言提示词 | 强 | 强 | 可用，但更偏标签 |
| 标签提示词 | 支持 | 支持 | 强 |
| Steps | 通常不开放 | 不开放 | 支持 |
| CFG | 通常不开放 | 不开放 | 支持 |
| Sampler | 通常不开放 | 不开放 | 支持 |
| VAE | 通常不开放 | 不开放 | 支持 |
| Seed | 支持 | 支持 | 支持 |
| 负面提示词 | 面板提供 | 通常仅部分模式可改 | 支持 |
| LoRA | 看架构和面板 | 支持 | 支持 SDXL LoRA |
| Face Fix / HiRes | 看模型支持 | 多数不支持 | 支持 |

上表是工作判断，不是永久规格。换模型后先看面板，实际以当前版本为准。

### 6.2 Tsubaki.3 怎么调

Tsubaki.3 的核心不是步数，而是：

- 提示词结构是否完整
- 模式是否适合当前目标
- Seed 是否固定
- 负面提示词是否过强
- 参考图是否清楚
- Palette、Recipe、LoRA 是否互相冲突
- 画幅和分辨率是否适合主体

**模式**

- 专业模式适合日常出图和构图测试。
- 极致模式偏向更细的完成度，适合最终图；是否可用以面板为准。
- 先用较低成本的方式确认构图，再考虑更高质量模式。

**Seed**

- 用来复现和做单变量对照。
- 修改提示词后，不要期待同一角色原样保留。
- 喜欢某张图的构图时，先记下 Seed，再决定是否只改一个小参数。

**负面提示词**

- 先用默认，再针对问题加词。
- 不要因为“想更高质量”就无限追加。

### 6.3 Haruka v2 / SDXL 怎么调

**Steps**

| 范围 | 用途 |
| --- | --- |
| 15–20 | 快速探索构图 |
| 28 左右 | 日常稳定出图 |
| 35–40 | 最终细化 |
| 40 以上 | 收益递减，通常不值得作为默认 |
| 低于 12 | 容易残缺、变形、糊 |

**CFG**

| 范围 | 倾向 |
| --- | --- |
| 3–4 | 更自由，适合探索 |
| 5 | 平衡起点 |
| 6–7 | 更严格遵循具体设定 |
| 8 以上 | 容易过饱和、发硬、过度处理 |

**Sampler**

| 采样器 | 特点 |
| --- | --- |
| Euler a | 默认、快速、变化较多，适合探索 |
| DPM++ 2M Karras | 细节和锐度较好，常用于成品 |
| DDIM | 收敛快、稳定，适合批量或局部重绘 |
| DPM++ SDE Karras | 随机性和流动感更强，适合动态姿势 |

不同模型对采样器的支持不同，社区模型先看作者推荐值。

**VAE**

VAE 主要影响最终色彩和对比度，不负责构图。拿不准时用默认。

- 想要鲜艳：可选高饱和 VAE。
- 想要干净动漫：选偏干净的 VAE。
- 想要锐利高对比：选锐利型 VAE。
- 写实或综合场景：优先默认。

### 6.4 参考图强度

| Strength | 效果 |
| --- | --- |
| 0.1–0.3 | 微调，几乎保留原图 |
| 0.3–0.5 | 风格转换、局部优化 |
| 0.5–0.7 | 草稿转完成品，改动更明显 |

强度不是越高越好。想做角色一致性时，先保留更多原图信息；想做风格重绘时再提高。

### 6.5 局部重绘

用于只改画面中的一块区域。

- 遮罩圈出要改的地方，圈选范围略大于目标。
- 适当羽化，让新内容与周围衔接。
- 强度越高，改动越大；强度越低，越接近原图。
- 重绘模式通常有多档，从“更具创意”到“更贴合原图”。
- 提示词最好描述整张图，而不是只写遮罩里的物体。
- “去掉水印”“把衬衫改成白色”这类语义修改，优先交给编辑模型，而不是普通重绘。

### 6.6 细节增强和面部修复

- **Face Fix**：针对脸部特征优化，适合远景或脸部崩坏。
- **HiRes / Detail Enhancement**：先生成低分辨率图，再按提示词细化并放大。
- HiRes 适合成品阶段，不适合一开始就开。
- 不同模型支持的工具不同，Tsubaki.2/3 与 Haruka v2 的面板项不完全一样。

### 6.7 参数实验协议

每次只改一个变量：

```text
固定：模型、提示词、负面提示词、Seed、画幅、分辨率、LoRA、参考图
只改：Steps 或 CFG 或 Sampler 或 VAE 或 LoRA 权重
```

每组至少看 4 张，避免单张偶然性。记录：

```text
实验编号：
目标：
模型 / 模式：
画幅 / 分辨率：
提示词：
负面提示词：
Seed：
Steps：
CFG：
Sampler：
VAE：
LoRA / 权重：
参考图 / 强度：
唯一改动：
结果评分：
是否保留：
```

## 7. 高阶提示词扩写

### 7.1 什么时候用

适合：

- 一句话想法太短，画面需要补镜头、光线、材质和空间关系
- 多角色、复杂构图、海报、漫画、设定图
- 需要稳定的物理细节和接触点
- 需要把中文想法转成英文高密度提示词

不适合：

- 只想快速测试一个简单构图
- 模型本身已经过度约束
- 你还没确定主体和构图，却先写了一长串细节

### 7.2 输出结构

推荐输出为一个可直接粘贴的块：

```text
[结构化标签：character / artist / 数量 / 景别 / 机位 / 主体 / 服装 / 动作 / 光线 / 材质 / 色调],
[完整英文段落：空间关系、接触点、光源因果、物理细节、情绪收尾]
```

结构化字段放在最前面，例如：

```text
character: mio_(pixai), artist: yoneyama mai,
1girl, solo, cowboy shot, from side, ...
```

### 7.3 十条核心规则

1. **把抽象词具体化。** 不要只写“一个女孩”，要写发型、发色、眼睛、服装和一个可数细节。
2. **用动词句子写空间关系。** 谁压着谁、谁靠着什么、手放在哪里、遮挡顺序是什么。
3. **每个光源都有来源和结果。** 写方向、色温、受光面、阴影面和投影。
4. **加入一个可判断的物理细节。** 例如倒影比光源更暗更柔、雪只积在朝上的表面、液体沿地板缝流动。
5. **颜色要有配额。** 在低饱和画面里只保留一个小面积高饱和点缀，或明确写出有限色板。
6. **用肯定句表达限制。** 不写“不要第二光源”，改写“唯一光源是吊灯，光池之外一片漆黑”。
7. **加入质感三件套。** 媒介质感 + 边缘处理 + 一个轻微“缺陷”，例如胶片颗粒、厚涂笔触、网点、轻微套色偏移。
8. **情绪词放在段落结尾。** 使用编码器能理解的词，如 quiet、serene、melancholy、tense、wistful。
9. **枚举接触点。** 坐在树枝上要写臀部、手、腿、裙摆分别接触哪里。
10. **文字跟随载体。** 文字在布料、招牌、镜子、屏幕上时，要写它如何变形、弯曲、反读或磨损。

### 7.4 权重和构图

- 权重范围通常从 0.8–1.4 开始试。
- 一张图最多给 2–3 个关键标签加权。
- 权重只放在标签串里，不放在自然语言段落里。
- 权重不要加在质量词、角色名或画师字段上。
- 重复一个概念也会形成强调，权重是补充，不是唯一手段。
- 明确一个景别和一个机位，放在标签前部。

景别可选：

```text
extreme close-up, close-up, portrait, upper body, cowboy shot,
full body, wide shot, very wide shot
```

机位可选：

```text
from above, from below, from side, from behind, straight-on,
dutch angle, overhead top-down, pov
```

### 7.5 高级动作

- **细节预算**：明确细节集中在哪，其他区域主动简化。
- **亮度顺序**：指定画面最亮或最饱和的元素。
- **近处细节律**：前景离镜头最近的物体要有最高细节密度。
- **反射规则**：倒影比原物更暗、更柔、更冷；镜中文字反向。
- **多人账本**：写清哪些必须相同、哪些必须不同。
- **动作向量场**：头发、衣摆、粒子、速度线都服从同一个力。
- **图层顺序**：海报和拼贴要写清“文字在人物后/前”“UI 在插画上/下”。
- **画中画**：屏幕、镜子、窗户里的图像要比外层更简化。
- **大规模重复**：花墙、窗格、人群要写清单元结构和远近衰减。

### 7.6 实用模板

```text
[character/artist fields],
[count tags], [shot distance], [camera angle],
[subject and outfit tags], [action tags], [environment tags],
[lighting tags], [palette tags], [texture tags],
[English paragraph: spatial relations, contact points, light consequences, physics details, mood]
```

### 7.7 示例：深夜书店

```text
1girl, solo, cowboy shot, from side, bookstore, book shop, late night, midnight, indoors, standing, reading, holding book, open book, black hair, low ponytail, side bangs, half-closed eyes, downcast eyes, gentle expression, round glasses, oversized cardigan, beige cardigan, long skirt, tote bag, exactly one enamel pin on the bag strap, tall bookshelves, book spines, aisle, warm light, (single hanging lamp:1.2), only light source, pool of light, lamplight from above, dark edges, dust particles, floating dust, wooden floor, floor reflection, one red book, red accent, muted colors, warm brown palette, empty aisle, vignette, film grain, soft shadows, quiet, solitary,

A late-night bookstore aisle where the single hanging lamp is the only light in the frame: the girl stands side-on between the tall shelves, the open book held in both hands, eyes half-lowered behind her round glasses, a tote bag on her shoulder with exactly one enamel pin on its strap. The warm pool falls from directly above, striking her hair, the pages and the backs of her hands, fine dust motes drifting only inside the beam, while the shelf rows fall away into brown darkness at both ends of the aisle. The book spines survive as texture, their lettering worn illegible past the edge of the light, and one red-spined book on the shelf beside her is the single saturated accent in the whole brown palette. A faint warm reflection of the lamp sits on the floorboards below, dimmer and softer than the lamp itself. Film grain and soft-edged shadows over everything. Quiet, solitary.
```

### 7.8 风险与验证

“密度和重复一定是信号”目前只是经验性结论，不是官方定律。它可能提升细节和稳定性，也可能导致：

- 过度约束，画面僵硬
- 细节太多，主体不突出
- 标签互相冲突
- 生成时间增加
- 模型忽略后半段

因此要做 A/B：

```text
A：短标签
B：自然语言完整句
C：自然语言 + 风格积木
D：高密度扩写
```

固定模型、画幅和 Seed，分别看 4 张，再比较主体、构图、光线、细节、手脸稳定性和画面自然度。

## 8. 常见场景配方

### 8.1 单人半身肖像

```text
[style and lighting],
[character: face, hair, eyes, outfit, pose],
[background and depth],
[shot type and lens],
[mood]
```

重点：脸、眼睛、手和光线。不要在特写里塞全身服装说明。

### 8.2 全身角色立绘

```text
[style],
full body, character standing in a neutral but lively pose,
[character file],
[outfit layers, shoes, accessories],
[lighting, shadow, floor contact],
[background and composition]
```

重点：全身必须解决鞋子、脚部落地和服装层次。不要只写上半身。

### 8.3 场景插画

```text
[style],
wide shot, [location], [time of day], [weather],
[foreground / midground / background],
[main subject and scale],
[light source and atmosphere],
[camera position and lens]
```

重点：环境主导时用横图，人物可以很小；用前景遮挡和空气透视建立深度。

### 8.4 海报和封面

```text
[style and lighting],
[poster purpose, aspect ratio, main subject],
[character position and pose],
TYPOGRAPHY:
[title / subtitle / caption hierarchy],
[font style and placement],
[layer order and negative space]
```

重点：文字是设计的一部分，不是生成后的附加物。

### 8.5 角色设定图

重点是模块清单和三视图一致性。先用平涂、干净白底、低戏剧光，确保结构可读，再做最终美化。

### 8.6 漫画页

重点是脚本、分格、视线流和连续性。先写每格发生什么，再写“这一页怎么排”。

### 8.7 多角色场景

重点是名字、位置、前后层级、遮挡关系和各自的动作。不要只写“两个人在说话”。

### 8.8 参考图改图

重点是“改什么 + 保留什么”。需要局部修改时用遮罩；需要语义修改时用编辑模型；需要多图组合时用 Reference Pro。

### 8.9 常用标签库

标签是积木，不是越长越好。每次只选与当前画面目标直接相关的词。

| 类别 | 可用标签 |
| --- | --- |
| 质量与完成度 | masterpiece, best quality, highres, absurdres, sharp focus, detailed, official art, cinematic lighting, depth of field |
| 构图与景别 | portrait, upper body, cowboy shot, full body, wide shot, close-up, from above, from below, from side, from behind, dutch angle, pov, foreshortening, negative space |
| 光线 | soft light, hard light, rim light, backlight, volumetric light, golden hour, moonlight, neon light, chiaroscuro, cast shadow, bloom, lens flare |
| 颜色 | warm palette, cool palette, monochrome, pastel, muted colors, high saturation, limited palette, complementary colors, accent color |
| 材质与质感 | film grain, glossy surface, matte texture, wet surface, fabric folds, metallic, translucent, painterly, impasto, screentone, cel shading |
| 表情与动作 | gentle smile, serious expression, surprised, looking at viewer, looking away, hands on chest, reaching out, turning back, sitting, standing |
| 环境 | classroom, sunflower field, rainy street, bookstore, stage, greenhouse, shrine, train interior, rooftop, convenience store |
| 文字与版式 | title, subtitle, caption, speech bubble, typography, negative space, layered composition, frame break, text hierarchy |

使用原则：

1. 先写主体和动作，再选构图、光线和材质标签。
2. 同一概念不要同时放三四个近义词，除非你明确想加权。
3. 质量标签只放一两个，不要用一长串质量词替代画面描述。
4. 画面简单时标签少一些；画面复杂时再分层补。

### 8.10 其他实用功能

**Variation（变体）**

以当前图为参考，生成相似构图但细节不同的版本。适合已经有喜欢的构图、想换服装、表情或光线时使用。

**Image to Prompt**

从已有图片反推提示词。适合学习别人的构图和用词，但反推结果通常不完整，需要自己补充角色、光线、版式和风格。

**Use as Reference Image**

把当前图作为参考图继续生成。强度越低越接近原图，越高越自由；适合风格转换、姿势参考和局部优化。

**Reference Template**

社区作品的“参考模板”会带入公开的模型、LoRA 和参数。适合学习完整配方。原作者设为非公开的提示词、LoRA 或参考图不会被载入。

**Mio.2 / Agent**

可以用来扩写提示词、从图片提取提示词、连续对话修改画面。它适合做助手，但不能替代你对构图、光线和模型参数的理解。使用时最好明确“保留什么、只改什么”。

**图生视频**

如果需要让静图动起来，优先写细微动作和镜头运动，例如转头、眨眼、风吹头发、镜头缓推。大幅跑步、跳跃等动作容易变形。图生视频是展示手段，不是提高静图质量的主要方法。

## 9. 评估、排查和迭代

### 9.1 评估维度

| 维度 | 问题 |
| --- | --- |
| 主体 | 角色、服装、道具是否符合 |
| 构图 | 景别、位置、前后关系是否清楚 |
| 动作 | 姿势是否自然，接触点是否正确 |
| 解剖 | 手、脸、肢体、脚是否稳定 |
| 光线 | 光源是否明确，阴影是否一致 |
| 风格 | 画风是否统一，材质是否可信 |
| 细节 | 细节是否服务主体，是否过载 |
| 文字 | 字形、位置、层级是否正确 |
| 一致性 | 同一角色跨图是否稳定 |
| 自然度 | 是否像一张完整作品，而非 AI 拼贴 |

### 9.2 常见问题排查

| 问题 | 优先检查 | 处理 |
| --- | --- | --- |
| 人物不像 | 角色名、参考图、LoRA、模型 | 换模型或加角色参考，不要只加质量词 |
| 构图不对 | 景别、机位、画幅、冲突 | 明确 shot type 和位置，删掉矛盾条件 |
| 脸崩 | 分辨率、景别、Face Fix、参考图 | 拉近景别、开面部修复或换模型 |
| 手崩 | 姿势、遮挡、手部 LoRA | 简化手势，改构图，局部重绘 |
| 画面太满 | 细节块过多、背景过复杂 | 删除次要细节，明确细节预算 |
| 画面太僵 | 负面词过多、CFG 过高、权重过重 | 减少约束，降低 CFG 或 LoRA 权重 |
| 风格不明显 | 只写了 quality tags | 加风格积木、Recipe 或 LoRA |
| 文字错 | 语言、格式、文字数量 | 用英文、固定引号格式、编辑模型修字 |
| 角色漂移 | 依赖 Seed | 用角色档案、参考图和 LoRA |
| 像 AI 拼贴 | 光源不一致、接触点缺失 | 写清光源和物理关系，减少无因果元素 |

### 9.3 高质量检查清单

- 主体是否一眼可读
- 画面是否有明确视觉中心
- 光线是否有来源和方向
- 人物是否有落地感和接触点
- 手、脸、脚是否完整
- 服装层次是否可读
- 背景是否服务主体
- 风格是否统一
- 文字是否可读且位置正确
- 是否存在多余角色或重复肢体
- 是否有过度细节或过度约束
- 同一角色在不同图中是否一致

## 10. 常见误区

1. **“质量词越多越好”**：质量词只是保底，构图和光线才是主要因素。
2. **“步数越高越好”**：步数有收益递减，低步数适合探索，高步数适合最终细化。
3. **“CFG 越高越听话”**：过高会过饱和、发硬、过度处理。
4. **“Seed 能锁角色”**：Seed 只能复现同一组设定，不能跨提示词锁人物。
5. **“负面词能覆盖正面”**：正面和负面冲突时，正面通常优先。
6. **“LoRA 可以随便叠”**：架构必须匹配，角色 LoRA 容易互相争夺脸部。
7. **“复制 gallery 提示词就能复刻”**：还要看模型、架构、LoRA、参考图和参数。
8. **“长提示词一定比短提示词好”**：长提示词适合复杂控制，简单画面可能越写越僵。

## 11. 术语表

| 术语 | 含义 |
| --- | --- |
| Prompt | 提示词，描述你想生成的画面 |
| Negative prompt | 负面提示词，描述不想出现的内容 |
| Seed | 随机种子，用于复现或对照 |
| Steps | 采样步数，SDXL 类模型可用 |
| CFG Scale | 提示词遵循强度，SDXL 类模型可用 |
| Sampler | 采样算法，影响收敛和质感 |
| VAE | 最终色彩和对比度解码 |
| LoRA | 轻量适配器，补角色、风格、服装或概念 |
| Recipe | 一键套用的风格配方 |
| Palette | 主色和点缀色控制 |
| Reference image | 参考图，控制角色、姿势、服装或构图 |
| Inpainting | 局部重绘 |
| HiRes | 先低分辨率生成，再细化放大 |
| Face Fix | 面部修复 |
| Text rendering | 在图内生成文字 |

## 12. 资料校准与版本说明

这份手册综合了四份学习资料和 PixAI 官方文档，重点保留可迁移到实际出图的方法。需要注意：

- 资料基于 2026 年 9 月的新版面板，界面和功能可能继续变化。
- Tsubaki.3 的可用模式、工具和权限以当前面板为准。
- Tsubaki.2 和 Tsubaki.3 不开放传统 Steps/CFG/Sampler，不能把 Haruka v2 的参数表直接套过去。
- 作品 gallery 里的一些提示词带有 `<lora:...>`、booru 标签或特定社区模型语法，复制前先确认模型和架构。
- 画师串、Recipe、Palette 和编辑模型的效果会随模型版本变化，建议每次只改一个变量。

## 13. 一页速查

```text
模型：
Tsubaki.3 = 综合、自然语言、复杂构图、文字、编辑
Tsubaki.2 = 多角色、风格预设
Haruka v2 = 经典动漫、SDXL 参数、LoRA

提示词：
主体 + 动作 + 场景
再加：氛围 + 风格
Tsubaki.3 顺序：风格 → 内容 → 角色 → 文字 → 版式

参数：
Tsubaki.3：模式、Seed、负面词、Palette、参考图
Haruka v2：Steps 28 起，CFG 5 起，Euler a 起
Seed：只在全部设定相同时复现
LoRA：0.7 起，每次 0.1，总权重 <1.2

构图：
人物竖图，场景横图
一个景别 + 一个机位
多人写名字、位置、前后层级

检查：
主体清楚、光线有源、接触点明确、手脸完整、文字正确、风格统一
```

## 14. 参考来源

- PixAI 官方提示词基础：https://docs.pixai.art/docs/prompts/prompt-basics
- PixAI 官方提示词进阶：https://docs.pixai.art/docs/prompts/prompt-advanced
- PixAI 官方模型参数：https://docs.pixai.art/docs/models/model-params
- PixAI 官方模型差异：https://docs.pixai.art/docs/models/other-models
- PixAI Tsubaki.3 提示词模板：https://docs.pixai.art/docs/models/tsubaki3-prompts
- PixAI Tsubaki.3 实战流程：https://docs.pixai.art/docs/models/tsubaki3-workflow
- PixAI LoRA 基础与进阶：https://docs.pixai.art/docs/lora/lora-usage
- PixAI 生成面板工具：https://docs.pixai.art/docs/tools/panel-tools
- PixAI 高级设置文章：https://blog.pixai.art/en/pixai-advanced-settings/
