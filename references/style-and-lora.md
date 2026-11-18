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

### Tsubaki.3 已验证热门画师档案库（2026-11-11 实测）

| 画师名 / 权威标签 | 核心风格 DNA | 适用题材 / 标志性视觉要素 | 实操避坑与搭配法则 |
|---|---|---|---|
| **Mika Pikazo**<br>`artist: mika pikazo` | 极端高饱和波普撞色（荧光红/黄/蓝）、多色层级虹膜、街头涂鸦感 | 赛博朋克、街头潮流机能风、元气自信少女、徽章/贴纸/泡泡糖 | 个人风格极强，需注意角色原设服饰与发带是否被画师习惯带偏；DiT.3 架构改词需重新抽卡 |
| **sincos**<br>`artist: sincos` | 通透漫反射空气感、柔和清澈光影、写实质感（制服布料、木地板反光） | 校园 JK、水手服/衬衫、安静内敛日常漫、青春怀旧叙事 | 单画师容易生成呆滞侧面立正站姿；必须注入靠窗回眸与金色黄昏斜射逆光破局，建议权重 `1.15` |
| **Rouka**<br>`artist: rouka (akatyann)` | 极致少女萌感（Moe Appeal）、横跨鼻梁的软糯通透腮红、水灵大眼 | 日系轻小说彩插、温馨日常私服（毛衣开衫）、纯情治愈系 | Danbooru 消歧义必须带括号 `rouka (akatyann)`；脱帽时容易将角色幼态化洗脑，需补足呆毛/小细辫/尖下巴特征 |
| **Azure**<br>`artist: azuuru` | 空灵淡雅轻小说仙气、细腻水彩微风发丝、《魔女之旅》官方原案 | 原作插画还原、淡雅水彩奇幻风、端庄秀丽角色 | **2026-11-18 A/B 实测确认权威写法为双 u 的 `azuuru`**（旧写法 `azuru` 几乎不被 Tsubaki.3 识别）；与客席画师搭配时建议设为主导（权重 `1.0` 或更高），将客席萌系画师降为 `0.8` 辅助润色 |
| **Kantoku**<br>`artist: kantoku` | 经典 2010 年代老式 Galgame 视觉小说 CG、通透水润光泽 | 经典夏日校服、红黑苏格兰格子裙、木长椅、树荫斑驳碎光 | 监督灵魂三要素高稳定复现：格子百褶裙、光影空气感、以及一只脚微翘悬鞋小动作（`loosely dangling from foot`） |
| **Jyt**<br>`artist: jyt` | “动态壁纸区常客”（二次元绝缘体）、清透干净无油腻感、薄荷糖果色 | 露台冷饮、元气夏装、Wallpaper Engine 唯美壁纸级插画 | 权威标签为 `artist: jyt`；搭配 `vibrant candy color palette, soft translucent lighting` 能激发出极佳的棉花糖渐变发色 |
| **Mochizuki Shiina**<br>`artist: mochizuki_shiina` | 商业手游活动 / 抽卡级 CG 质感、清澈宝石蓝天、薰衣草发丝反光与强轮廓光 | 16:9 宏大剧情 CG、奇幻高空/逆光特写 | 单挂 `@image1` 重绘时对非对称手部姿势保真度极高，画面商业感极强；若需更贴近原作轻小说脸型，可与原作画师混配 |
| **Rella**<br>`artist: rella` | 极高空气感、圣洁通透的天空光辉与精细发丝氛围 | 大场景天空/幻想光影氛围图 | 2026-11-16 实测与 `azuru:1.0` 混配时，若权重给到 `1.1` 会把既有角色（如伊蕾娜）的脸型拉离原作神态，用于特定角色时需压低权重 |
| **黒野満月**<br>`artist: kurono mitsuki` | 现实感二次元：真实少女头肩比例、迎光细碎发丝、素描感眼睑阴影、真实布料垂坠 | 写实日常、青春电影感、现代服饰插画 | 2026-11-17 盲测获用户高度满意；无需复杂修饰词即可稳定出片 |
| **hwansang**<br>`artist: hwansang` | 高饱和度与强冷暖对比（暖发丝高光+冷白衬衣阴影）、清秀修长脸型 | 现代二游插画、鲜明日光对比日常/战斗 | 2026-11-17 盲测获用户喜欢；自带强冷暖反差，注意别再叠加过强滤镜词 |
| **三嶋くろね**<br>`artist: mishima kurone` | 柔和轻小说空气感、细腻发丝层次、温和甜美神态 | 奇幻轻小说插画、温柔日常半身/牛仔镜头 | 2026-11-17 盲测获用户喜欢；表现比 `shiromochi sakura` 更内敛柔和，需要更强特征可试提权至 `1.15` |
| **しろもち桜**<br>`artist: shiromochi sakura` | 高甜萌系：大宝石感瞳孔、柔和腮红、金色轮廓发丝光 | 恋爱轻小说、高甜美少女立绘 | 2026-11-17 盲测强有效，萌度极高，易冲淡冷峻角色气质 |
| **norigure18**<br>`artist: norigure18` | 极工整清晰的均匀线条、干净哑光暖阳平涂明暗 | 现代日系条漫/插画、清新日常 | 2026-11-17 盲测强有效，线条辨识度全批最高 |
| **zero (miraichizu)**<br>`artist: zero (miraichizu)` | 发丝带紫棕渐变光泽、线条干净柔和、透亮眼眸与规整衣褶 | 现代日系插画、轻小说人设 | 2026-11-17 盲测强有效；注意在 PixAI 中括号不加反斜杠 |
| **fymrie**<br>`artist: fymrie` | 微垂上眼睑配纤长睫毛、清冷成熟感、暖桃粉逆光空气晕染 | 成熟系少女、文艺唯美氛围插画 | 2026-11-17 盲测强有效；自带慵懒成熟神韵 |
| **keihh**<br>`artist: keihh` | 细线配柔和轻厚涂、清透空气感与微风粒子、温婉五官 | 亚系唯美插画、柔和风景人像 | 2026-11-17 盲测有效 |
| **kumasteam**<br>`artist: kumasteam` | 干净利落的现代赛璐璐轮廓线、清晰裙褶分块、沉静眼型 | 日系校园赛璐璐、日常立绘 | 2026-11-17 盲测有效 |
| **hokori sakuni**<br>`artist: hokori sakuni` | 1.0 权重下响应偏弱，接近 `Tsubaki.3` 底模默认 | 待进一步加权（`1.2`）验证 | 2026-11-17 盲测未拉出明显风格特征，暂不作主风格锚点 |

### DiT.3 架构画师串实战两大铁律（2026-11-11 实机验证）

#### 铁律一：全文本注意力雪崩效应（固定 Seed 改词构图必突变）
- **机理**：Tsubaki.3 是 Diffusion Transformer（DiT）架构，依托全文本自注意力（Self-Attention）机制计算所有 Token 的两两关联。哪怕只微调或删除几个词（如去除发顶杂带），后方所有 Token 序列位置编码全部错位，相同 Seed 面对移位后的 Token 序列会产生注意力雪崩，导致姿势与构图全面重构。
- **实战准则**：在 DiT 架构中，文生图阶段“固定种子改词”无法锁定姿态；修细节应直接**放开 Seed 重新随机抽卡**，或使用**画布涂抹修图（Inpaint）**锁定姿势。

#### 铁律二：客席画师防“角色洗脑”的三大发型硬锚点法则
- **机理**：当角色脱下标志性服饰（如摘掉魔女帽、脱去大斗篷）并使用强个性画师（如 Rouka）时，画师自带的萌系脸型和浓腮红会压过角色原设，导致角色失真变为通用萌妹。
- **实战准则**：
  1. 必须在提示词中显式补足脱帽后的三大发型硬锚点：`iconic curved ahoge on top of head`（呆毛） + `two thin braided sidelocks`（两鬓细麻花辫） + `slender face, sharp chin`（特征尖下巴）；
  2. 神态纠偏：将纯情大腮红拨正为角色专属气质（如 `confident knowing smile, slightly smug`）；
  3. 双画师主次分配：官方原案画师（如 Azure）设为基准 `1.0`，客席画师降为 `(artist: rouka:0.8)` 仅提供水润笔触。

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
