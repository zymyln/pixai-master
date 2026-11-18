# PixAI 整图重绘使用指南（Skill 迭代版）

> **版本**：1.0.0  
> **整理时间**：2026-10-18  
> **用途**：供 Codex/PixAI Master Skill 作为参考知识、决策规则和实验日志模板使用。  
> **范围**：PixAI 画布编辑器的 **「整圖重繪」**。请勿与传统 SDXL Img2Img、Tsubaki.3 的 `@图片` 多参考文生图混为一谈。  
> **证据分级**：`[UI]` 用户截图或实际操作确认；`[OBS]` 本次伊蕾娜项目观察；`[HEURISTIC]` 有待验证的操作假设；`[UNKNOWN]` 未确认。

## 0. 给 Codex 的优先规则

1. 先确认用户当前使用的是**画布「整圖重繪」**、传统 **Img2Img**，还是 **Tsubaki.3 `@图片` 参考生成**。不同入口不能互套参数。`[UI]`
2. **五种预设模式**为「更具創意 / 創意 / 預設 / 貼合原圖 / 更貼合原圖」。选择预设后，由预设配置下方高级参数；**手动修改高级参数会切换为「自訂」**。不要声称“仍在使用某预设，同时又手动修改了其下参数”。`[UI]`
3. 提示词须同时写清楚 **PRESERVE（保留）** 与 **CHANGE（改变）**，且保留要求应优先针对**结构**，改动要求针对**画风**。`[HEURISTIC]`
4. 对画风变动和构图稳定性要**分别评分**。不能把画面更锐利、更华丽，直接等同于“已经换成目标画风”。`[OBS]`
5. 每轮尽量只改变一个主要变量；记录底图、模式、参数、完整提示词、生成图片和评价。`[HEURISTIC]`
6. 不要默认此画布编辑器使用 Tsubaki.3 作为底层模型；**截图未显示模型身份**。也不要把 `@图片` 双参考功能自动当成当前整图重绘页面一定支持的选项。`[UNKNOWN]`
7. 下文数值仅为**实验起点**，不是官方规定、保证有效的区间或已验证的物理含义。涉及数值的推荐请保留不确定性。

## 1. 功能定位与适用场景

「整圖重繪」会结合已有底图、提示词、所选模式/自定义参数，对**整张画面重新绘制**。`[UI]`

适用：
- 原图构图、主体姿势基本正确，希望整体提升人物、背景与色彩的统一性。
- 希望明显改变插画线条、上色、笔触、光影或画面气质。
- 需要检验“保住角色与场景骨架，同时换画风”的可行性。

不优先使用：
- 原图的主体姿势、透视或构图存在严重错误；先重新找构图更有效。
- 只需修复眼睛、手部等局部细节；优先考虑局部重绘。
- 用户需要 **结构参考 + 单独画风参考** 的双图控制；可优先测试 Tsubaki.3 `@图片` 功能，但不能假设其必然保持结构。

## 2. 界面与模式规则

### 2.1 预设模式（共五个） `[UI]`

- `更具創意`
- `創意`
- `預設`
- `貼合原圖`
- `更貼合原圖`

按名称推测，大致从偏创意到偏贴合原图排列，但**具体参数映射和结果差异尚无五组严格对照数据**。`[HEURISTIC]`

**模式互斥行为** `[UI]`：
- 选择任意预设：其下的高级参数由预设管理。
- 只要用户手动改变下方高级参数：进入 `自訂`。
- 实验记录必须以**最终显示的模式**为准；不能把自定义结果说成某个预设的效果。

### 2.2 已在用户截图中看到的控制项 `[UI]`

- `強度`（某轮画面显示 0.6；后续截图未完整显示，须单独记录）。
- `創意影響`：有启停开关和数值滑杆。
- `結構保留`：有启停开关。
- `結構保留程度`：数值滑杆。
- `保留時長`：数值滑杆。
- `匹配原圖色彩`：启停开关。
- 提示词输入框。
- 预览 / 采用 / 放弃等操作。

**注意**：当「结构保留」开关开启、数值却为 0 时，不应据此断言结构一定被强力锁定。各滑杆内部实现、线性关系及作用阶段并未得到官方验证。`[UNKNOWN]`

## 3. 参数含义：可用的工作假设，非官方数学定义

| 控制项 | 操作假设 `[HEURISTIC]` | 风险 / 需验证点 |
|---|---|---|
| 強度 | 数值增加，整体可重绘空间可能增加 | 可能同时改人物脸、服装、山川、扫帚；**不能直接套用传统 Img2Img 的 denoise 含义** |
| 創意影響 | 偏高时可能增加重新解释、细节设计变化 | 易出现新增饰品、改发型；开关与数值的联合影响待测 |
| 結構保留程度 | 偏高可能更倾向维持布局/姿势 | 过高可能让风格变化也受限制；实际机制未知 |
| 保留時長 | 可能影响结构约束在生成过程中的持续性 | **仅由名称推断，不应表述为已确认的底层机制** |
| 匹配原圖色彩 | 开启可能更贴近原配色，关闭可能释放配色变化 | **不能保证关闭就能改变笔触或画风** |
| 提示词 | 同时声明场景骨架和目标画风 | “high quality”“more detailed”并不等于风格定位准确 |

### 3.1 起始调参策略 `[HEURISTIC]`

- **轻度润色**：尝试更贴合原图的预设，或自定义中更重视结构；尽量少改人物设定。
- **保构图、改画风**：建议从已有成功自定义组合出发，**先改变画风提示词，再调整结构保留/创意影响**。
- **大幅重新诠释**：可测试更具创意预设，但把角色与结构漂移当作主要风险。

本项目已有一组**可作为起始对照、但非普适最优**的自定义值：

```yaml
mode: 自訂
creative_influence: 0.50
structure_preservation: true
structure_preservation_level: 0.25
preservation_duration: 0.40
match_original_colors: true  # 曾与 false 分别测试
strength: 未从该轮完整截图确认，请勿填猜测值
```

另一次界面截图的 `強度 = 0.6`、`創意影響 = 0.63`、`結構保留程度 = 0`、`保留時長 = 0`、`匹配原圖色彩 = 开`，属于**另一轮配置**，不要合并成同一组。`[UI]`

2026-11-18 双人 16:9 膝枕 CG 多轮实测新增一组**「保结构换画风」工作起点**（[PX-20261118-WHOLE-REDRAW-LAPPING-CG](../experiments/whole-redraw/PX-20261118-WHOLE-REDRAW-LAPPING-CG.md)）`[OBS]`/`[HEURISTIC]`：

```yaml
mode: 自訂
strength: 0.70  # 0.60 保闭眼与神态但换风较克制；0.80 彻底换风但易改写闭眼为睁眼；0.70 为甜蜜点
creative_influence: 0.60
structure_preservation: true
structure_preservation_level: 0.50
preservation_duration: 0.40
match_original_colors: false
```

- 在该组配置下，`artist: eufoniuz`、`eufoniuz:0.95 + keihh:0.65` 与 `tomose shunsaku` 均成功剥离原图 GPT 碎发丝并稳住双腿与手部结构。
- 若画面含**强设定固定道具或水平透视道路**（如紫色封印石、直石板路）需背景零像素变动，优先改用画布 **「局部重繪」** 只遮罩人物（`羽化 = 8`、`強度 = 0.45`），不要硬跑整图重绘或 `@image1`。

## 4. 标准操作流程

1. **选底图**：优先用原始、姿态与构图较好的版本；反复用上轮输出接力可能累积设计漂移。
2. **明确目标**：微调细节 / 改整体风格 / 保姿态重绘 / 大幅重构。
3. **列出不变项**：角色身份、帽子/服饰标识、人物姿势、视线、扫帚朝向、人物所在区域、横纵比、天空和地景布局。
4. **列出变化项**：线条、色彩过渡、光影、笔触、银发、眼睛、服装质感、背景空气透视。
5. **选择预设或自定义**：要比较预设就不要手动改其下滑杆；要精细实验才进入自定义。
6. **记录当前所有参数**：包括截图中看不到的项目，用“未知”标注，不补猜。
7. **填写结构 + 风格 + 禁止改动提示词**（见 §5）。
8. **一次生成、逐项比较**：结构、人设、画风变化、背景、人工痕迹、异常元素。
9. **只改一个主要变量继续实验**：例如先关闭色彩匹配，下一轮才改提示词。
10. **保存与回滚**：保留原底图、上一轮最佳图、提示词原文和配置日志。

## 5. 提示词工程：让模型“重画画风”，而非只“提高锐度”

### 5.1 结构（PRESERVE）

写明需要保留的**具体、可观察事实**：
- 人物是谁、服装主要标识；
- 人物和扫帚的相对位置、侧坐腿部姿态；
- 镜头方向、地平线、山峦和草原的大布局；
- 视线方向与表情；
- 画面比例。

避免重复大量相互矛盾的动作词。此前本项目使用 `side tracking shot` 等镜头词时曾生成不必要的拍摄覆盖元素，应尽量改用 `side view`、`wide composition` 等直观构图描述。`[OBS]`

### 5.2 风格（CHANGE）

不要只写 `high quality anime CG`；请描述：
- **线条**：细致、有粗细变化、手绘感，而不只是锐利。
- **上色**：柔和多层次、细腻的明暗过渡，避免僵硬平涂。
- **光影**：自然日光、环境反射光、柔和空气透视。
- **材质**：银发、斗篷、衬衫与云层分别如何呈现。
- **整体性**：人物与背景使用一致的绘画语言。

### 5.3 本项目整图重绘参考提示词（英文，可直接复制）

```text
Redraw the entire image as a delicate, cohesive Japanese fantasy light novel color illustration rather than simply sharpening the existing anime artwork.

PRESERVE: Keep the wide horizontal composition and the recognizable appearance of Elaina from Wandering Witch. She sits naturally sideways on her flying broom above the sunny grassland, with her legs suspended, a calm gentle smile, long loose silver hair, purple eyes, her distinctive purple witch hat and cloak, white blouse, yellow ribbon, dark skirt, and witch boots. Keep the broom orientation, the main character position, the open blue sky, large white clouds, green meadow, winding river, and distant mountains in approximately the same layout.

CHANGE: Redraw the character and environment in a refined hand-illustrated light novel aesthetic. Use delicate varied linework, soft layered painterly shading, nuanced silver hair strands, luminous but natural violet eyes, graceful fabric folds, subtle reflected daylight, and atmospheric depth. Render the clouds as airy volumes and the grassland with softly painted natural textures. Keep the rendering consistent between character and background, with a bright peaceful summer atmosphere.

DO NOT INTRODUCE: new braids, additional ornaments on the witch hat, redesigned clothing, different poses, extra characters, extra brooms, camera UI, lettering, or a new camera angle. Avoid harsh outlines, excessive glossy effects, and neon-green oversaturation.
```

**标签约束**：这份范例只要求接近**轻小说插画质感**，**不意味着已经验证能生成あずーる（Azure）的原作者画风**。若用户提供目标画风图，应优先提取其可见特征再写。`[OBS]`

### 5.4 常见写法问题

- “重写”一词本身不保证风格大变；需要明确替代的绘画语言。
- “保留原图全部细节”与“完全重新设计人物”互相冲突，应优先保住人物身份和结构，只改变绘画方法。
- 过分强调“clean lines / anime screenshot”可能把效果继续推向原来的赛璐璐风，而不是柔和原画感。`[HEURISTIC]`
- 不要为了飞行场景而过度使用 `camera tracking / REC / viewfinder` 等可能误触画面文字或设备元素的词。`[OBS]`

## 6. 整图重绘 vs Tsubaki.3 `@图片` 双参考

| 入口 | 主要用途 | 本项目状态 |
|---|---|---|
| PixAI 画布 → 整图重绘 | 基于一张底图，对**整张画**重新绘制 | **已通过多轮实测发现画风、背景和服装可明显变化** `[OBS]` |
| Tsubaki.3 生成页 → `@图片` | 同时引用结构图和画风图，使用文字给每张图分工 | **界面已显示 `@` 引用能力，但“双参考有效程度”仍待实验** `[UI]` + `[UNKNOWN]` |
| Haruka v2 传统图生图 | 通过原图及传统参数进行图生图 | 本项目 0.5/0.8 强度实验未获得明显目标画风变化 `[OBS]` |

**严禁**：未经界面验证，就声称“在整图重绘的提示词里使用 `@image2` 会自动引用另一张画风图”。现有截图仅证明**Tsubaki.3 生成页**支持 `@` 图片引用，不证明整图重绘页能直接共享同一机制。`[UNKNOWN]`

若用户想要高度指定的画风且整图重绘文字效果有限：
1. 选结构正确图 A；
2. 找来源可靠、清晰、无大面积文字的风格图 B；
3. 在 **Tsubaki.3 生成页**测试 `@image1` 只参考结构、`@image2` 只参考画风；
4. 对生成结果单独检验姿态保持与风格一致性，**不能假设模型会完全执行参考分工**；
5. 必要时再返回整图/局部重绘精修。

## 7. 本次伊蕾娜项目：观察记录与归因边界

### 7.1 原始任务

一名银发紫眼的伊蕾娜，侧坐飞行扫帚，置身晴朗的广阔绿色草原、远山、白云与蓝天之间。优先保持姿势、身份与宽幅构图，其后尝试更细腻的轻小说原画感。

### 7.2 已见结果 `[OBS]`

1. **某次整图重绘高变化结果**：场景、人物和材质大幅变化，柔和绘画质感明显，但帽子、衣物及人物设计发生漂移。说明此入口可有很强的整体重构能力；**不足以仅凭一次图断言某单独滑杆是成因**。
2. **某次自定义结构保留结果**：创意影响 0.5、结构保留程度 0.25、保留时长 0.4，基本保留扫帚和姿态，人物更清晰，仍偏动漫平涂；当轮完整强度未确认。
3. **色彩匹配开/关比较**：关闭后色彩和帽子装饰、服装细节等出现变化；**并未观察到期待的彻底画风转换**。由于生成具有随机性，只能作为初步线索。
4. **换用细致轻小说画风文字**：画面柔和、银发及人物与背景协调性有所改善，仍保留相当多原本的动漫上色特征。说明文字细化可能有帮助，但未证明仅靠文本可精准复现目标画师。

### 7.3 禁止过度归因

- 不能说“关色彩匹配必然使画风改变”。
- 不能把某次人设跑偏确定归因于创意影响，除非其他变量/Seed 严格控制。
- 不能宣称这几轮画布重绘一定由 Tsubaki.3 模型驱动；底层模型未见证据。
- 不能把已观察到的个别数值当成全模型通用推荐。

## 8. 快速决策表

| 目标 | 优先入口 / 做法 | 核心注意 |
|---|---|---|
| 结构错了 | 先文生图/重新找结构底图 | 不在错误姿态上无限重绘 |
| 结构对，细节一般 | 整图重绘较贴合预设或保结构自定义 | 关注衣服、脸部、扫帚是否偏移 |
| 结构对，画风想明显改变 | 整图重绘明确风格提示词；必要时测试更创意预设 | 风格变化与结构保持分别评估 |
| 要模仿一张明确的画风图 | Tsubaki.3 `@结构图 + @画风图` 试验 | 双参考效果仍需实测 |
| 只需修脸/手 | 局部重绘 | 避免整张图不必要漂移 |
| 色彩太像原图 | 单独试开/关「匹配原圖色彩」 | 色彩变化≠绘画风格变化 |
| 帽子、发型被改 | 明确 PRESERVE 角色关键特征；适度提高结构保持 | 记录变化，而非盲目叠 LoRA |

## 9. 实验记录模板（推荐置于 Skill 的 experiments/ 目录）

```yaml
experiment_id: whole_redraw_YYYYMMDD_001
objective: 保结构 / 换画风 / 提细节
entrypoint: PixAI Canvas > 整圖重繪
source_image: path_or_asset_id
source_image_version: 原始底图 / 上一轮结果
prompt: |
  <完整提示词原文>
mode: 自訂  # 或五种预设之一
strength: null  # 未显示则 null，不猜测
creative_influence_enabled: true
creative_influence: 0.50
structure_preservation_enabled: true
structure_preservation_level: 0.25
preservation_duration: 0.40
match_original_colors: true
seed: null  # 若无法控制，注明不可控
output_image: path_or_asset_id
scores_1_to_5:
  composition: null
  pose: null
  character_identity: null
  style_similarity: null
  rendering_quality: null
  background_character_cohesion: null
observed_changes:
  - ""
failures:
  - ""
confidence: single_run  # single_run / repeated / confirmed_ui
next_change_one_variable: ""
```

**评分建议**：五分制；每次记录“具体发生了什么”，例如“帽子新增羽毛”“长发变编发”“远山位置变化”“背景从平涂转为水彩质感”，不要只写“好看”或“进步”。

## 10. Skill 迭代与知识管理要求

建议将此文档作为**参考文件**而不是覆盖整个 Skill：

```text
pixai-master/
  SKILL.md
  references/
    whole-image-redraw.md   # 本指南
    tsubaki3.md             # 模型/生成页指南，另行维护
  experiments/
    whole-redraw/           # 运行记录及比较说明
```

给 Codex 的集成任务：

1. 将本文件纳入现有仓库的合适目录；先检查现有文件，避免重复覆盖。
2. 在 `SKILL.md` 的路由规则中新增：当用户提及「整图重绘 / 整圖重繪 / full image redraw / 画布重绘」时，读取本参考文档。
3. 明确区分 `Canvas 整图重绘`、`Tsubaki @图片` 和 `Haruka Img2Img` 三个工作流。
4. 将 `[UI]` 标记的模式切换规则列为强约束；将 `[HEURISTIC]` 作为实验起点而非确定事实；将 `[UNKNOWN]` 登记到待验证清单。
5. 保存运行记录与对照图片引用；在多个可复现实验支持同一结论后，才提升规则置信度。
6. 通过正常 Git 提交同步；不要把原作者受版权保护的高清图片直接加入公开仓库，除非有相应使用许可。可以存放来源链接、局部观察和用户自有实验产物（需确认可共享权限）。

## 11. 待验证清单

- [ ] 五种预设模式各自对应的高级参数以及实际差异。
- [ ] `強度` 与 `創意影響` 是否可独立控制、各自对变化范围的影响。
- [ ] `結構保留程度` 与 `保留時長` 的确切行为，是否存在非线性关系。
- [ ] 编辑器整图重绘使用的底层模型/路由是否可查看。
- [ ] 编辑器是否支持多图风格参考；**不要从 Tsubaki 生成页类推**。
- [ ] 同底图、相同提示词、相同 Seed（若可控）的预设对照实验。
- [ ] 指定 Azure 原作画风参考图时，Tsubaki 双参考与整图重绘哪个更稳定地保结构/换风格。

---

**核心原则**：先决定保留什么，再定义改变什么；区分结构保留、角色还原与画风转换的成绩；预设模式与自定义模式不混淆；任何实测结论都保留证据等级。
