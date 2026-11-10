# 画风、Recipe、LoRA、Palette 与画师串

先定基础模型，再用提示词锁住主体和构图，最后才叠加风格手段。每加一层都重新检查主体、构图和画面自然度。

## 13 组画风积木

把积木接在基础提示词后面。一次只加一组做对照，避免把互相冲突的风格同时作为主风格。

### 1. 光效与镜头

```text
ultra complexity, (chromatic aberration, film_grain, bloom, overexposure, 3D, shiny skin :1.3), Crisp solid linework, flat color fills, and high-gloss specular highlights define the plastic-like surfaces.
```

适合：商业插画、镜头感、光晕、色差、塑料高光。  
注意：会明显提高复杂度和“成品感”，不适合极简平涂。

### 2. 细节丰富度

```text
Hyper-detailed anime illustration in 8K, vivid anime coloring, gradation eyes, official art style, sharp focus, anime screencap and game CG style, clean lineart and cel shading, cinematic depth, stylish lighting with highlights and contrasts, rich outfit, extremely detailed background, meticulously rendered environment with abundant fine details, highly intricate elements throughout the entire scene, complex and rich textures in every visible part, ultra precise linework and shading on all background object,
```

适合：复杂服装、精细背景、高信息量插画。  
注意：不要和“极简、留白、平涂”同时作为主风格。

### 3. 高对比

```text
Extreme chiaroscuro lighting, crushingly deep blacks, searing bright highlights, ultra-high contrast, harsh directional light, blinding blown-out specular highlights, near-pure-black shadow, almost no midtones, sharp blades of piercing brightness against absolute darkness,
```

适合：舞台、夜景、悬疑、戏剧性画面。  
注意：会压掉暗部细节。

### 4. 平涂

```text
pure flat coloring, no shading, no shadows, no highlights, no gradients, no lighting effects, no rim light, no glow, solid color fills, uniform local colors, clean anime lineart, character design sheet style. faintly colored, lightly tinted, barely saturated colors, soft washed-out palette, pale translucent-looking local colors, very weak chroma, extremely subtle color filling, almost-white pastel tones.
```

适合：角色设定图、服装展示、极简海报。  
注意：不要同时要求强逆光、厚涂和 3D 光泽。

### 5. 加强线条

```text
crisp clean lineart, sharp outlines, flat cel-shading, defined anatomy, clean constructive lines, visible form,
```

适合：动漫线稿、赛璐璐、清晰轮廓。

### 6. 漫画线条

```text
Classic monochrome manga style consisting of black ink lines, white highlights, and gray screen tones. Modern Japanese digital doujinshi style with smooth lines, expressive facial rendering, prominent sound effects. Black-and-white manga, glossy white highlights, deep black room background, gentle radiating lines, crisp clean lineart, sharp outlines, flat cel-shading, defined anatomy, clean constructive lines, visible form,
```

适合：黑白漫画、同人志、网点、音效字。

### 7. 细腻漫画线

```text
Color and art style * Color: Black-and-white monochrome line art. Only simple diagonal hatching is applied to shadows and parts of the tights; otherwise a minimal composition. * Art style: Clean, modern anime-manga style. High draftsmanship; simplified lines that accurately capture the characters' three-dimensionality and subtle emotional nuances.
```

适合：极简、留白、以线条和情绪为主的漫画。

### 8. 赛璐璐

```text
masterpiece, best quality, amazing quality, Anime Screencap, anime coloring, sl_rr,
```

适合：动画截图感、平涂阴影、清晰色块。

### 9. 背景偏写实

```text
background has blurred depth of field, scene details lean toward a slightly 3D and realistic look. Hyper-detailed anime illustration, sophisticated 2D anime / web-manga style, sharp delicate lineart, clean coloring, restrained cel shading, cinematic depth, subtle realistic texture, slightly realistic facial rendering, sharp focus.
```

适合：动漫人物 + 真实空间背景。

### 10. 3D 建模感

```text
3d, blender (medium), game cg, official art, game screenshot, delicate facial features, smooth skin, masterpiece, best quality, very aesthetic, highres, best illustration, novel illustration, soft shadow, soft lighting, low contrast, rim lighting, cinematic lighting, volumetric light,
```

适合：游戏 CG、手办、3D 角色、柔和体积光。

### 11. 浮世绘版画

```text
Japanese ukiyo-e woodblock print, bold contour lines, flat color areas, traditional Japanese composition,
```

适合：传统日式、版画、平面装饰、复古海报。

### 12. Galgame

```text
visual novel CG style, Japanese bishoujo illustration, soft cel shading, romantic lighting, polished character rendering
```

适合：视觉小说 CG、柔和美少女插画、浪漫氛围。

### 13. 像素风

```text
8-bit pixel art, extremely limited palette, retro console graphics, blocky sprites
```

适合：复古游戏、像素角色。  
注意：不要同时要求 8K 高精度细节。

## Recipe

- 用于快速改变整体画风。
- 可以和提示词、LoRA 叠加，但对照时只保留一个主 Recipe。
- 面板通常会标注适用模型和类别；先看模型是否匹配。
- 做 A/B 时固定提示词、Seed、画幅，只换 Recipe。

## LoRA

LoRA 用来补模型缺的角色、风格、服装、姿势或概念。

使用顺序：

1. 裸跑几张，观察基础模型的强项和短板。
2. 只加一个 LoRA，确认触发词。
3. 权重从 `0.7` 开始，每次调 `0.1`。
4. 太弱调到 `0.8–0.9`；损坏降到 `0.5–0.6`。
5. 多 LoRA 总权重尽量低于 `1.2`。
6. 角色 + 画风、角色 + 姿势较稳。
7. 两个角色 LoRA 容易混脸，不建议。
8. 架构必须匹配；SDXL LoRA 不能用于 DiT/Tsubaki。

Tsubaki.3 当前面板会把不兼容 LoRA 放入“不相容”区域。用户截图中 `Pony XL - Elaina` 和 `Detailed anime style - SDXL pony` 即属于不可用于当前 Tsubaki 设置的示例。只推荐兼容列表中的 LoRA（如 DiT.3 架构）。`[U]`

### 二次元工业级二重影与线稿指令（通用画质提升）

在搭配风格 LoRA 或裸跑 Tsubaki 时，注入以下动画制作级上色词组，能大幅消除 AI 发脏、发灰的塑料质感，形成硬朗干净的官方番剧/二游画风：

```text
cel shading, two shadow layers, hard-edged shadows, primary shadow and secondary shadow, 
clean lineart, crisp shadow edges, Thin line drawing, please make the inner line thin
```

- `two shadow layers` / `primary shadow and secondary shadow`：强制生成动漫一重影与二重影分层。
- `Thin line drawing, please make the inner line thin`：自然语言约束五官和内部衣褶线细化，外轮廓维持清晰。
- **与手绘草线 LoRA 搭配**：配合 `aes_Stylemix`（触发词 `sketchy linework,`），能将手绘铅笔质感与双层立体阴影完美融合，大幅增强插画艺术感。

### DiT.3 风格 LoRA 实战三大法则（三案联合总结）

基于星铁长夜月初测（`PX-20261109-EVERNIGHT-AES-STYLEMIX`）、黄泉情绪纯化（`PX-20261110-ACHERON-AES-STYLEMIX-SOLITUDE`）与长夜月双 LoRA 进阶（`PX-20261110-EVERNIGHT-DUAL-LORA-EYES`）三组实操，确立以下工业化法则：

#### 法则一：纯化风格的“提示词减法原则”（Prompt Reduction）
- **痛点**：传统习惯性在提示词中追加 IP 风格词（如 `honkai star rail art, honkai star rail game cg`）。
- **机理**：强风格 LoRA（如 `aes_Stylemix`）拥有极强的个人笔触。底模中的 IP 官方画风标签强行关联商业手游 3D 平滑、规整高光，会导致“底模商业平滑 vs LoRA 手绘毛线”发生注意力冲突，不仅稀释 LoRA 表现力，还会让画面显得僵硬油腻。
- **操作标准**：**只保留角色本体标签与特征词**（如 `character: acheron_(honkai:_star_rail), 1girl, solo, acheron, long purple hair...`），彻底删除游戏风格词，让风格控制权 100% 留白给 LoRA。

#### 法则二：双 LoRA“主画风 + 局部特化 Detailer”黄金配比（0.7 + 0.4）
- **痛点**：单靠主风格 LoRA 时，局部器官（如眼眸虹膜多层高光、浓密睫毛）常受限于风格笔触而精细度不足；但随意叠加第二个 LoRA 容易导致脸部风格打架变脏。
- **黄金配比公式**：
  - **主风格 LoRA**（如 `aes_Stylemix`）：维持在 **0.7**（主导画面 70% 的骨骼、线条、阴影与构图）；
  - **局部特化 LoRA**（如 `Beautiful Eyes - Anime / Douyin Eyes`）：严格控制在 **0.4**（作为局部 Detailer 注入晶莹多层虹膜与暗黑浓密睫毛，绝不高权越权）。
- **实效验证**：长夜月在 0.7 + 0.4 配比下，双眼展现出水晶切割般的璀璨反光，同时脸庞与发丝完全保留了手绘草线质感，前伸捧脸手势亦毫无形变。

#### 法则三：复杂交互肢体的短缩法（Foreshortening）与接触点锚定
- **手部与镜头交互**：前伸透视必须明确三要素——空间短缩法（`in a dramatic foreshortened perspective`）、手心与五指状态（`palm facing up, with five slender fingers naturally spread and softly curved`）、近大远小景深分离（`hand in the immediate foreground, transitioning into sharp focus on her face`）。
- **内敛神态低张力接触**：表达忧郁、空茫或沉思时，手部采用自然松弛的身体接触点（如 `gloved hand raised gently near her collarbone, fingers softly relaxed in an understated posture`），配合发丝遮单眼（`hair over one eye, single eye visible`）与微仰下颌，稳定人体结构的同时最大化情绪张力。

### 角色向 LoRA 的场景发糊与双 LoRA 组合

- 官方立绘/CG LoRA 通常缺乏复杂的现代室内家具训练数据。在中远景室内任务中容易导致沙发、地面发糊。
- **双 LoRA 搭配**：主画风 LoRA 降至 `0.6 ~ 0.7`，叠加兼容的 DiT.3 细节 LoRA（如 `*Ultimate Detailer*` 权重 `0.4 ~ 0.5`）。
- **后期补救**：生成后使用 HiRes 高清放大或细节增强（Detail Enhancement）修复发虚的家具硬边缘。

排查顺序：

```text
触发词 -> 权重 -> 提示词冲突 -> 架构 -> 参考图/模型是否匹配
```

## Color Palette

- 主色决定整体基调，点缀色决定视觉焦点。
- 用色越少，画面越统一。
- Palette 不能替代光源、材质和阴影描述。
- 同一角色换 Palette 可以做氛围系列图，但不要让配色漂移到失去识别度。

## 画师串

Tsubaki.3 写法：

```text
artist: 92M, artist: yoneyama mai, artist: mika pikazo, artist: nanoka-san
```

规则：

- 每位写成 `artist: 画师名`，冒号后一个空格。
- 一位定基调，两三位混合风格。
- 一次只换一位画师或一个权重。
- 不同模型效果差异很大，不保证跨平台复刻。
- 语法支持不等于模型能识别某个画师；候选拼写要单独测试并记录，不能把一次无效写成“Tsubaki 不支持该画师”。

NAI 转换常用：

| NAI | PixAI |
| --- | --- |
| `{tag}` | `(tag:1.05)` |
| `{{tag}}` | `(tag:1.1)` |
| `[tag]` | `(tag:0.95)` |
| `0.8::a, b::` | `(a:0.8), (b:0.8)` |
| 负权重内容 | 移到负面提示词 |

## 风格组合顺序

```text
基础模型 -> 提示词构图 -> Recipe/风格积木 -> LoRA -> Palette -> 画师串 -> 后期编辑
```

如果主体丢失、构图崩坏或画面变脏，回退最近一层，不要继续叠。
