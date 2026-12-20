# 提示词工程与游戏素材工作流

本文件汇总通用提示词写法、画风积木、负面词基线，以及面向**游戏开发素材（立绘、CG、表情与画风统一）**的标准工作流与诊断排错。

---

## 一、提示词核心规则

### 1. 通用结构与物理锚定
- **单一中心原则**：一张图只承诺一个主景别（`extreme close-up / close-up / portrait / upper body / cowboy shot / full body / wide shot`）和一个主机位（`from above / from below / from side / from behind / straight-on / dutch angle / pov`）。特写不要要求完整鞋履；全身必须解决脚、鞋与地面接触。
- **物理接触点锚定（消解悬空手与漂移）**：
  - 画面有手时，必须指定具体接触物或归宿（如 `fingers lightly gripping the bag strap`、`left arm resting along the sofa armrest`、`right gloved hand raised gently near her collarbone`）。
  - 前伸透视需写明三要素：短缩法（`in a dramatic foreshortened perspective`）、手掌与五指状态、景深分离（`Cinematic depth of field with the reaching hand in the immediate foreground, transitioning into sharp focus on her face`）。
  - **发丝遮单眼**：用物理因果写（`subtle melancholic breeze sweeps her bangs across her face, naturally covering and shadowing her left eye, leaving only her right eye visible`），避免畸形独眼。
  - **坐姿防瘫倒**：避免盲用 `medium-wide shot` 诱发俯视监控视角；优先 `cowboy shot` + `strictly horizontal eye-level camera shot` + `seated upright`。
- **光线因果**：写清光源方向、色温、强弱、受光面、阴影面与反射（不要只写 `beautiful lighting`）。
- **用肯定句代替“不要”**（尤其适用于无独立负面词的 `Tsubaki 3.5`）：不写 `no plush`，改用双手动作占满接触点；不写 `no second light`，改写 `the single chandelier is the only light source`。
- **画幅细节预算律**：相同配置下，`3:4` 竖版全身的衣物蕾丝与褶皱精度明显高于 `16:9` 宽屏远景；宽屏远景衣物细节偏素时，可结合 GPT 单轮局部材质精修补足。
- **文字设计**：能用英文优先英文；使用 `title:「...」`、`subtitle:「...」`、`caption:「...」`，写清位置与载体。

### 2. 高密度扩写与权重（复杂画面按需启用）
- 格式：`[structured tags: character/artist/count/shot/angle/subject/outfit/action/light/palette], [English paragraph: spatial relations, contact points, light consequences, physical details, mood]`
- **权重语法**：`(tag:1.2)`，从 `0.8–1.4` 试起；每张图最多加权 `2–3` 个关键锚点；**权重只放在标签串，不放自然语言段落**；不给质量词加权。

### 3. 冲突自查表

| 冲突类型 | 常见矛盾 | 处理方式 |
| --- | --- | --- |
| 景别冲突 | 特写 + 全身鞋履 | 改半身/牛仔镜头，删掉脚部要求 |
| 视角冲突 | `from side` + 完整正脸 | 改为 3/4 侧脸或正面 |
| 光线冲突 | 无影平光 + 强方向逆光 | 只保留一个主光源 |
| 风格冲突 | 平涂、3D、厚涂同时作主风格 | 只保留一个主风格 |

### 4. Tsubaki 3.5 多格漫画分镜与文字规范

- **模式**：使用 `Default` 模式。
- **分格与气泡**：写清各格比例与气泡锚点（气泡归属哪一格/哪个角色），不规则分格按实际宽高比例描述。
- **气泡文字**：单气泡短句化；高笔画汉字改平假名防糊字；必要时留白防气泡串格。
- **纠偏**：文本偶发细微瑕疵，需外部人工纠偏。

---

## 二、常用画风积木与工业词组

### 通用二次元二重影与细线稿指令（Tsubaki 裸跑 / 搭风格 LoRA 极佳）
```text
cel shading, two shadow layers, hard-edged shadows, primary shadow and secondary shadow,
clean lineart, crisp shadow edges, Thin line drawing, please make the inner line thin
```

### 12 组场景画风积木（按需单选一组接在提示词后，避免互相打架）
1. **光效与镜头（商业插画/高光塑料感）**：`ultra complexity, (chromatic aberration, film_grain, bloom, overexposure, 3D, shiny skin :1.3), Crisp solid linework, flat color fills, and high-gloss specular highlights define the plastic-like surfaces.`
2. **细节丰富度（复杂服装/高密度背景）**：`Hyper-detailed anime illustration in 8K, vivid anime coloring, gradation eyes, official art style, sharp focus, anime screencap and game CG style, clean lineart and cel shading, cinematic depth, stylish lighting with highlights and contrasts, rich outfit, extremely detailed background, meticulously rendered environment with abundant fine details`
3. **高对比戏剧光（夜景/舞台/悬疑）**：`Extreme chiaroscuro lighting, crushingly deep blacks, searing bright highlights, ultra-high contrast, harsh directional light, blinding blown-out specular highlights, near-pure-black shadow, almost no midtones`
4. **纯平涂设定（角色设定图/服装展示）**：`pure flat coloring, no shading, no shadows, no highlights, no gradients, no lighting effects, no rim light, no glow, solid color fills, uniform local colors, clean anime lineart, character design sheet style, soft washed-out palette`
5. **加强线条（清晰动漫轮廓）**：`crisp clean lineart, sharp outlines, flat cel-shading, defined anatomy, clean constructive lines, visible form`
6. **黑白漫画（同人/网点/音效字）**：`Classic monochrome manga style consisting of black ink lines, white highlights, and gray screen tones. Modern Japanese digital doujinshi style with smooth lines, expressive facial rendering, prominent sound effects.`
7. **细腻漫画线（极简留白/情绪线稿）**：`Black-and-white monochrome line art. Only simple diagonal hatching is applied to shadows and parts of the tights; otherwise a minimal composition. Clean, modern anime-manga style. High draftsmanship.`
8. **动画赛璐璐（动画截图感）**：`masterpiece, best quality, amazing quality, Anime Screencap, anime coloring, sl_rr`
9. **动漫人物 + 写实景深背景**：`background has blurred depth of field, scene details lean toward a slightly 3D and realistic look. Hyper-detailed anime illustration, sophisticated 2D anime / web-manga style, sharp delicate lineart, restrained cel shading, cinematic depth`
10. **3D 建模 / 体积光 CG**：`3d, blender (medium), game cg, official art, game screenshot, delicate facial features, smooth skin, soft shadow, soft lighting, rim lighting, cinematic lighting, volumetric light`
11. **浮世绘版画**：`Japanese ukiyo-e woodblock print, bold contour lines, flat color areas, traditional Japanese composition`
12. **Galgame 视觉小说 CG**：`visual novel CG style, Japanese bishoujo illustration, soft cel shading, romantic lighting, polished character rendering`

- **Color Palette 原则**：用色越少画面越统一；低饱和画面可留一个小面积高饱和点缀；Palette 不能替代光源和材质描述。

---

## 三、Haruka v2 完整默认负面词基线

> **仅用于支持负面提示词的模型/入口（如 Haruka v2、画布重绘等支持项）；`Tsubaki 3.5` 不交付独立负面词块。** 输出时先剔除与本轮目标直接冲突的词（如要求纯色底时删 `simple background`、要求素描时删 `sketch`），给出可直接整段替换的完整英文串。

```text
nsfw, worst quality, bad quality, low quality, lowres, anatomical nonsense, artistic error, bad anatomy, interlocked fingers, extra fingers, text, artist name, signature, bad feet, extra toes, ugly, poorly drawn, censor, blurry, watermark, simple background, transparent background, old, oldest, glitch, deformed, mutated, disfigured, long body, bad hands, missing fingers, extra digit, fewer digits, cropped, very displeasing, sketch, jpeg artifacts, username, censored, bar_censor, mosaic_censor, conjoined, bad ai-generated, long neck, skin blemishes, skin spots, acne, the wrong limb, error, black line, excess hands
```

按需补词方向：脸崩补 `bad face, deformed eyes, asymmetric eyes`；纯风景补 `human, person`；纯动漫排斥写实补 `photorealistic, 3d render, photo`。负面词过多导致画面发僵时优先删减。

---

## 四、游戏开发核心工作流

### 1. 角色立绘（半身 / 全身 / 服装展示）
- **画幅选择**：半身/对话立绘常用 `3:4` 或 `3:5`；全身立绘常用 `3:4`、`9:16` 或 `2:3`。
- **三阶段推进**：① 探索阶段允许无底图抽样多套方向；② 收敛阶段记录已确认识别点；③ 验证阶段固定可控条件单变量迭代。
- **全身自检**：双脚完整落地、左右鞋对称、配饰数量与左右位置（如双侧小缎带）必须明确可见。

### 2. RPG 剧情 CG 与「三段式 16:9 CG 工业流」
- **设计顺序**：剧情瞬间 → 视觉中心 → 景别与人物占比 → 前/中/背景层次 → 动作与接触点 → 光源因果 → 风/动态元素 → 画风收尾。
- **多人 CG 骨架**：每个角色必须单独命名，并写明各自位置、比例、裁切、焦点与互动遮挡关系，避免双参考图争抢同一张脸。
- **三段式 16:9 横版 CG 管线（已实机验证）**：
  1. **Stage 1 · 构图打底（`Tsubaki 3.5 Flash` · `XL` 档，沿用旧版 `Tsubaki.3 Flash` 实测管线）**：建立 16:9 纵深构图与主光源。**远景切忌用 `M` 档**（小人脸会糊）。
  2. **Stage 2 · 局部/解剖精修（网页 GPT · 仅限单轮）**：修准手部解剖、织物褶皱与细节完整度。严禁在 GPT 连叠多轮。
  3. **Stage 3 · 洗去 GPT 味（`Tsubaki 3.5` 单挂 `@image1` + 画师串 / 或画布「整圖重繪」`自訂 0.70`）**：剥离 GPT 固定画风，回归日系 CG。若存在非对称手势（如一手后撑、一手搭膝），必须在 `PRESERVE` 中拆解写明左右手位置；构图已定型后**只挂单张 `@image1`**，严禁把两张不同角度的同主体图互撞。

### 3. 跨角色画风统一与 `@image` 编辑
- **参考职责表**：每次必须先列明 `@image1` / `@image2` 的实际文件来源、职责（设计来源 vs 画风标准）、保留项与改变项；绝不固定默认编号含义，绝不从画风图迁入原角色的发色/眼色/帽子。
- **局部表情编辑**：把抽象情绪拆为视线、上/下眼睑、眉毛、嘴角与泪光；**不建议默认用画布局部重绘修眼睛（用户实测效果很差）**；改走文本/参考图重抽时注意精简眼部词并保持与整张脸画风一致；“精神崩溃/绝望”保持心理克制，不默认怪物恐怖化。
- **参考图是打包迁移，不是套滤镜**：`Tsubaki 3.5 Flash` 通常会把媒介笔触、配色色调、光影氛围、脸型神态甚至原构图一起迁来；要在迁移画风同时换角色，须在「画风保真度」与「角色还原度」间权衡（实测归档：[PX-20261219-TSUBAKI35F-IMAGE-REF-MIGRATION](../cases/character-workflows/PX-20261219-TSUBAKI35F-IMAGE-REF-MIGRATION.md)）。
- **单图 vs 双图注意力跷跷板**：单图 `@image1` 画风通常迁得最彻底，但参考图越强或目标角色差异越大，越易连带劫持发色、瞳色与情绪；双图 `@image1`（画风）+ `@image2`（角色）可用权限词与点名次数拨动注意力重心，但容易两端偏移——给画风图过多光影/色调/线稿权会洗偏固有色，抽干这些词又易退化为 `@image2` 主体抠图换背景。
- **强画风选图判据**：想验证真正改画风而非套滤镜，优先挑媒介/笔触反差大的图（粗笔刷涂鸦、厚涂、水彩、纯黑底墨线等），少挑本就接近 `3.5f` 商业精致赛璐璐的图（如高对比碎镜红苹果这类强滤镜精修图），并尽量避开与目标角色发色或诡异气质撞车的元素。
- **单图 `@image1` 写法与纠偏**：
  - **不要把风格词和参考图叠两次**：若 `@image1` 本身已是低饱和雾面灰紫风，再堆叠 `exact art style`、`muted`、`gray-violet`、`matte` 等同向词容易用力过猛，洗掉画面对比度和跳色。
  - **眼部词权重宁简勿繁**：单独拎出一段写 `vivid / glowing / specular catchlight / detailed iris` 会拉高 `3.5f` 眼部精修权重，导致眼睛像高精贴片浮在手绘画面上；压成一两句“与整张脸同画风”的简洁描述反而更融合。
  - **逆情绪迁入时须从场景端反向纠偏**：用冷淡/暗黑系 `@image1` 画活泼少女角色时，只写“可爱”通常压不住，需同步切换背景色温（如晴朗浅蓝白天）、柔和少女脸型、自然睁眼和暖肤色，才能把气质掰回来。
- **双图 `@image1 + @image2` 权限分配清单**：
  - **明确切分职责与词量权重**：给 `@image1` 仅分配目标笔触/背景/特效，尽量减少点名次数；一旦交出 `color atmosphere`、`lighting`、`colored linework`、`icy rim highlights` 等词，青蓝/霓虹等强势色盘往往会直接渗满白发和虹膜。
  - **避免姿势撞车与图文打架**：新姿势需同时避开 `@image1` 和 `@image2` 的原轮廓（否则原图发流/侧脸容易吸回来）；文字对角色外貌/服设的描述须逐项对齐 `@image2` 实图，图文冲突会分散参考置信度并变相抬高 `@image1` 的染偏权重。
  - **视觉权重实测优先于冲突文字**：即使文字误写了常规版帽子/胸针/呆毛，模型在双图模式下仍大概率优先听从 `@image2` 实图细节。

---

## 五、图像诊断与排错速查

诊断顺序：主体 → 构图 → 动作与接触点 → 角色一致 → 光线 → 风格 → 手脚脸 → 文字。每次只列最多 3 个最影响结果的问题，并给出**观察 → 可能原因 → 最小修改 → 成功判据**。

| 观察现象 | 优先排查 | 最小修改动作 |
| --- | --- | --- |
| 人物不像 | 角色识别、参考图、LoRA、画师洗脑 | 补角色硬锚点（呆毛/双鬓/眼色），加角色参考或对应 LoRA，降低客席强个性画师权重 |
| 远景脸崩 / 衣物发素 | 品质档、画幅像素占比 | `Tsubaki 3.5` 切 `XL` 档、拉近景别；`Haruka` 开 Face Fix；宽屏衣物交 GPT 单轮精修 |
| 手崩 / 姿势漂移 | 悬空无接触点、非对称未拆解 | 指定手指具体抓握/贴合接触物；在 `PRESERVE` 中拆分写明左右手各自位置；必要时局部重绘 |
| 中远景背景/家具发糊 | 立绘向 LoRA 权重过高 | 主风格 LoRA 降至 `0.6`，或叠加 `*Ultimate Detailer*`（`0.4~0.5`） |
| 风格过杂或发油腻 | 底模 IP 词与强风格 LoRA 冲突 | 执行 Prompt Reduction 删掉冲突 IP 风格词，回退最近叠加的一层 |
| 编辑/重绘外溢 | 遮罩/重绘强度过高或提示词缺保护 | 缩小遮罩、`羽化 8 / 強度 0.45`（局部重绘）或 `自訂 0.70`（整图重绘）并写死 `PRESERVE` |
| 画面太僵 | 负面词过多、CFG 过高 | `Haruka` 降 CFG、开 `Rescale CFG 0.2~0.4`、精简负面词 |
| 眼睛发黑/变脏 | `hollow / pitch-black / heavy upper eyelid shadow / under-eye shadow` 等暗空词过量 | 删光暗空词，恢复干净眼白与明确瞳色基调 |
| 眼睛像高精贴片浮在手绘上 | 单独强化段（`vivid / glowing / catchlight / detailed iris`）拉高眼部精修权重 | 删减为融入整张脸画风的一两句简短描述 |
| 白发/紫瞳被画风图染色 | `@image1` 权限词过多（`color atmosphere / colored lineart / icy / rim`）或点名次数过多 | 回收光影与固有色权限、改为正面自然日光并精简 `@image1` 提及次数 |
