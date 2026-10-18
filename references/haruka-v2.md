# Haruka v2 基本使用指南

Haruka v2 是 SDXL 架构的经典日系动漫模型。它适合标签提示词、SDXL LoRA 和传统采样参数，工作方式与 Tsubaki.3 的自然语言长描述不同。

本文参数基于用户当前 Haruka v2 面板和 2026-10-18 的确认；界面标签或默认值变化时，以当前面板为准。

## 一、先记住它的工作方式

- **提示词用标签**：逗号分隔的角色、服装、动作、镜头、背景和风格词，不用 Tsubaki.3 那种长自然语言叙事。
- **支持 SDXL LoRA**：注意架构、触发词、权重和叠加冲突。
- **只有一张底图**：不是 `@image1/@image2` 多参考图系统。不要在 Haruka v2 提示词里写 `@imageN`。
- **底图有强度滑杆**：输出尺寸跟随底图。强度越低越保留原图，越高改动越大。
- **负面提示词可用**：先用默认，再针对当前问题补词。
- **传统采样参数可用**：Steps、Sampler、CFG Scale、Offset、Seed、Rescale CFG。
- **面部优化**：用于脸部修复或改善远景脸部。
- **细节增强**：生成阶段的功能，会额外消耗积分。
- **高清处理**：对 Haruka 已生成图片再做的一次处理，和细节增强目标接近，但发生阶段不同。

## 二、提示词结构

推荐顺序：

```text
quality tags,
character count and identity,
hair / eyes / face,
outfit and accessories,
pose and action,
shot type and camera,
background,
lighting,
style,
LoRA trigger words
```

示例：

```text
masterpiece, best quality, 1girl, solo, elaina, long hair, purple eyes,
wearing black witch hat, black robe, holding broom,
standing on a hillside, looking away, upper body, from side,
distant town, windy grass, warm afternoon light, detailed background,
anime illustration, cinematic composition
```

注意：

- 角色名、作品名和 LoRA 触发词放在合适位置，但不要用长段落解释。
- 先写主体和构图，再补质量词。
- 不要把几十个近义标签同时堆上去；每个关键概念保留一两个有效标签。
- 角色名模型不认识时，用角色 LoRA 或底图补足，不要只靠质量词。

## 三、底图怎么用

Haruka v2 只有一张底图，没有多图 `@` 引用。

| 目标 | 底图强度方向 | 说明 |
| --- | --- | --- |
| 保留原图构图和姿势 | 偏低 | 改动小，先确认构图 |
| 做风格转换、换材质、局部优化 | 中等 | 在保留结构和增加变化之间平衡 |
| 草稿转完成品、明显重绘 | 偏高 | 变化更大，角色和构图漂移风险更高 |

使用规则：

1. 输出尺寸跟随底图；想换画幅，先在面板改底图或单独生成新图。
2. 想保留角色身份时，底图强度不要过高。
3. 想改风格时，用中等强度，并配合标签说明目标风格。
4. 底图不是 `@image1`，参考图职责要写在中文说明里，英文提示词不要插入 `@imageN`。
5. 底图强度是经验起点，具体滑杆范围以当前面板为准。

## 四、参数表

| 参数 | 作用 | 起点与经验 |
| --- | --- | --- |
| Steps | 采样迭代次数 | 20 左右探索；28 左右日常；35–40 最终细化；12 以下风险高 |
| Sampler | 采样算法 | Euler a 探索；DPM++ 2M Karras 细节；DDIM 稳定快速；DPM++ SDE Karras 动态 |
| CFG Scale | 提示词遵循强度 | 5 平衡；3–4 自由；6–7 严格；8 以上容易过曝、发硬 |
| Offset / 偏移 | 控制精细细节等级 | 官方建议 1.5–10；截图默认 4；高值细节更多但可能降低清晰度和活力，低值更清晰、更多样化 |
| Seed | 随机起点 | 相同模型、提示词、底图和设定才可复现；不能跨提示词锁角色 |
| Rescale CFG | 曝光与饱和度修正 | 官方建议范围 0.0–0.7；默认关闭；高值帮助纠正过曝或过饱和 |
| Face Fix / 面部优化 | 脸部修复 | 远景脸崩、脸部细节不足时使用 |
| Detail Enhancement / 细节增强 | 生成时的额外细化 | 构图稳定后再用；额外消耗积分；不要一开始就开 |
| HD / 高清 | 生成后的高清处理 | 对 Haruka 已生成图片再做；与细节增强目标接近，比较时只开一个 |

## 五、Offset 偏移怎么理解

官方说明的核心是“细节等级”：

- 高值：增加细节。
- 代价：可能降低清晰度和活力。
- 低值：结果更清晰、更多样化。
- 官方建议范围：`1.5–10`。
- 当前截图默认值：`4`。

推荐用法：

- 先从 `4` 开始，作为中性起点。
- 想要更多纹理和细节，可小幅上调；每次只动一个值。
- 画面发灰、发虚、细节过密时，尝试下调。
- 不要把它当作“清晰度越高越好”的滑杆；它是细节与清晰度/多样性之间的权衡。
- 具体步进和滑杆刻度以当前面板为准。

## 六、Rescale CFG 怎么理解

官方说明：

- 调整此值以细化影像曝光和饱和度。
- 较高值可帮助纠正过度曝光或过饱和的结果。
- 建议范围：`0.0–0.7`。
- 用户当前面板默认关闭。

推荐用法：

- 默认关闭；画面没有过曝或过饱和时不用强行开启。
- 使用较高 CFG 后出现高光溢出、颜色过艳或对比过硬，可试 `0.2–0.4`。
- 仍过曝再逐步接近 `0.7`；不要一次拉满。
- 它修正曝光和饱和度，不负责构图、角色相似度或画风。
- 开启后仍要检查暗部是否被压平、颜色是否失去层次。

## 七、细节增强与高清的区别

两者目标接近，但发生阶段不同：

| 功能 | 阶段 | 用途 | 注意 |
| --- | --- | --- | --- |
| 细节增强 | 生成图片时 | 在生成阶段补充细节 | 额外消耗积分；构图未定时不要开 |
| 高清 | 生成后的再处理 | 对 Haruka 成品做高清化/细化 | 先有满意的基础图，再处理 |

建议流程：

1. 先用普通生成确认构图、角色和服装。
2. 固定 Seed 和提示词，再开启细节增强或高清中的一种。
3. 对比清晰度、纹理、脸部、手部和背景细节。
4. 不要同时开两个功能后判断“哪个更好”，否则无法区分效果来源。

## 八、推荐工作流

### 快速探索

```text
Steps 20, Euler a, CFG 5, Offset 4, Rescale CFG off
```

先看构图和姿势，不急着开细节增强。

### 日常出图

```text
Steps 28, Euler a 或 DPM++ 2M Karras, CFG 5, Offset 4
```

角色和构图稳定后，再决定是否加 Face Fix。

### 最终细化

```text
Steps 35–40, DPM++ 2M Karras, CFG 5–6, Offset 4–6
```

如果出现高光溢出或颜色过饱和，再试 Rescale CFG `0.2–0.4`。细节增强和高清分开测试。

### 角色更像参考

- 使用角色 LoRA，确认触发词和架构。
- 底图强度不要过高，优先保留脸型和发型。
- CFG 可小幅提高到 6–7，但不要用高 CFG 代替角色参考。

## 九、LoRA 使用

- 只用 SDXL 架构 LoRA。
- 默认权重从 `0.7` 开始，每次调整 `0.1`。
- 先检查触发词，再改权重。
- 角色 + 画风、角色 + 姿势较稳；两个角色 LoRA 容易混脸。
- 多 LoRA 总权重尽量低于 `1.2`。
- LoRA 效果过强时，先降权重，不要用负面词硬压。

## 十、负面提示词

默认基线：

```text
lowres, bad anatomy, bad hands, text, error, missing fingers,
extra digit, fewer digits, cropped, worst quality, low quality,
jpeg artifacts, signature, watermark, blurry
```

按问题补充：

| 问题 | 可添加 |
| --- | --- |
| 手和肢体 | bad hands, missing fingers, extra limbs, deformed |
| 脸部 | bad face, deformed eyes, asymmetric eyes |
| 纯风景 | human, person, text, watermark |
| 想要动漫 | photorealistic, 3d render, photo |
| 想要写实 | anime, cartoon, illustration, drawing |

负面词不是越多越好。画面变僵时先减少负面词，而不是继续加。

## 十一、排错

| 现象 | 优先检查 | 调整 |
| --- | --- | --- |
| 角色不像 | 角色名、LoRA、底图强度 | 换合适 LoRA，降低底图强度或改用角色参考 |
| 构图不对 | 标签、底图、画幅 | 先确认底图和尺寸，再补镜头标签 |
| 画面太糊 | Steps、Offset、Sampler | 提高 Steps，降低 Offset，换 DPM++ 2M Karras |
| 画面过曝 | CFG、Rescale CFG | 降低 CFG，试 Rescale CFG 0.2–0.4 |
| 画面太硬 | CFG、负面词 | 降低 CFG，减少负面词 |
| 细节太杂 | Offset、细节增强 | 降低 Offset，关闭细节增强后重测 |
| 角色漂移 | Seed、底图、LoRA | 不要只靠 Seed；固定底图和角色 LoRA |
| 高清后变化太大 | 高清处理设置 | 保留基础图，单独比较高清前后 |

## 十二、版本边界

- Haruka v2 的提示词以标签为主，不建议写 Tsubaki.3 式长段落。
- 它只有一个底图，不使用 `@image1` 多参考图语法。
- 细节增强和高清的具体选项可能随面板变化；未确认的按钮和数值不要写成固定事实。
- 本文的 Steps、CFG、Offset、Rescale CFG 数值是条件化起点，不是跨模型保证。
- 真实出图效果需用户回传结果验证。
