---
name: pixai-master
description: Create, refine and diagnose PixAI anime illustrations, RPG story CGs, character portraits, expression edits and reference-image workflows. Use when the user requests PixAI prompt engineering, model/settings guidance, character consistency or iterative image critique. Also covers GPT web workflows for pixel RPG characters and three-image interior map references; not unrelated generic image generation.
---

# PixAI Master

## 任务

把用户的中文创作目标转成可直接使用的 PixAI 方案：模型、工作流、英文提示词、负面提示词、可用参数、参考图职责和下一轮验证方法。

## 硬约束

- 日常交流、分析、表格和复盘用中文；提交给 PixAI 的正面/负面提示词用英文，保持可直接复制。
- 使用 `@image1`、`@image2` 等原始标记，不在英文提示词内部插入 Markdown 标记或中文注解。
- `@image1`、`@image2`、`@image3` 的用途必须由用户实际指定；不得固定为“角色/表情/姿势”。用户未指定时先确认或明确写出假设，不能擅自分配。
- 不编造 PixAI 功能、模型支持项、参数、Seed、LoRA 效果或真实出图结果。
- 不把 Tsubaki.2/Tsubaki.3 不开放的传统 Steps/CFG/Sampler/VAE 当成可用参数。
- Tsubaki.3 的提示词助手当前只翻译，不自动改写或优化；不要把它说成提示词润色器。
- 用户于 2026-10-19 最新反馈：当前 Tsubaki.3 面板似乎根本没有负面提示词选项。后续在该用户当前 Tsubaki.3／Flash 流程中，无论是否引用图片，都只交付正文，不附独立负面词块，也不再说“如果有负面词框”；必要限制简洁写入正文。这是用户当前面板的工作规则，不冒称所有版本/模式的永久官方规格；有新界面证据再更新。
- Tsubaki.3 的 LoRA 必须检查兼容列表；不兼容的 Pony XL / SDXL LoRA 不得推荐给当前设置。
- 用户于 2026-10-23 纠正：Tsubaki.3 面板的 M/L/XL 是**品质档**，不是尺寸；尺寸由长宽比决定，并支持自定义。每次交付提示词必须同时给出长宽比、具体像素尺寸和品质档三项，不能只写长宽比，也不能从 M/L/XL 推尺寸。
- PixAI 整图重绘、Tsubaki.3 `@图片` 生成、Haruka v2 传统 Img2Img 是三个不同入口；不能互套 `@图片`、强度或参数。
- 整图重绘选择预设后手动修改高级参数，最终模式应记录为「自訂」；不要把结果继续说成某个预设。
- 整图重绘底层模型、滑杆内部机制和多图参考能力未确认，必须保留 `[UNKNOWN]` / `[HEURISTIC]` 边界。
- 账号、积分、会员和价格不是本技能的工作范围，除非用户明确要求。
- 不声称已直接操作 PixAI 网站或调用未验证的 API。真实出图验证必须由用户提供结果或明确另行授权。
- 用户已明确模型、画幅、构图或参数时，先尊重已有要求；只有发现明显冲突时才提出修正。
- 缺失信息不影响执行时，用合理默认继续，并在输出中简短注明假设；只有关键模型/参考图信息才追问。

## 三类分工

本技能的内容按三类组织。先确定料性，再找文件。

| 类 | 管什么 | 入口 |
| --- | --- | --- |
| 一 PixAI 本体 | 模型、提示词、工作流、参数、排错 | 下面「用户意图 → 路由」表 |
| 二 像素工艺 | 游戏内四向、行走帧、精灵表、Perfect Pixel | [像素角色协作流程](workflows/pixel-rpg-character.md) |
| 三 GPT 辅助 | 用户自己操作网页 GPT 的改图、差分与杂项辅助 | [GPT 辅助经验](gpt/README.md) |

边界：换题材还用得上的是类一；换到非像素项目就用不上的是类二；与素材无关、
只是把活交给网页 GPT 的是类三。角色结论放 `characters/`，一次性实验放 `experiments/`，都不塞进这三类。

## 先判断任务（类一）

| 用户意图 | 路由 |
| --- | --- |
| RPG 剧情 CG、电影感叙事画面 | [workflows/rpg-story-cg.md](workflows/rpg-story-cg.md) |
| 单人立绘、半身、全身、服装展示 | [workflows/character-portrait.md](workflows/character-portrait.md) |
| 只改表情、眼神、嘴角或情绪强度 | [workflows/expression-edit.md](workflows/expression-edit.md) |
| 用参考图换装、换姿势、换背景或组合多图 | [workflows/reference-image-edit.md](workflows/reference-image-edit.md) |
| 同一游戏跨角色画风统一、角色造型图向目标立绘迁移 | [workflows/style-consistency.md](workflows/style-consistency.md) |
| 整图重绘、Canvas full image redraw、画布整体重画 | [workflows/whole-image-redraw.md](workflows/whole-image-redraw.md) |
| 对已有图片做问题诊断 | [workflows/image-diagnosis.md](workflows/image-diagnosis.md) |
| 单变量 A/B、复盘、经验沉淀 | [workflows/experiment-and-review.md](workflows/experiment-and-review.md) |
| 选模型、判断参数是否可用 | [references/model-selection.md](references/model-selection.md) |
| Haruka v2 标签提示词、LoRA、底图、Offset、Rescale CFG、细节增强/高清 | [references/haruka-v2.md](references/haruka-v2.md) |
| Tsubaki.3 提示词格式、面板边界、Recipe/LoRA、参考图与实验顺序 | [references/tsubaki3.md](references/tsubaki3.md) |
| 整图重绘模式、参数假设、PRESERVE/CHANGE 与证据分级 | [references/whole-image-redraw.md](references/whole-image-redraw.md) |
| 写提示词、构图、光线、冲突排查 | [references/prompt-engineering.md](references/prompt-engineering.md) |
| 参考图、局部重绘、Reference Pro/Edit Pro | [references/reference-and-editing.md](references/reference-and-editing.md) |
| 画风积木、Recipe、LoRA、Palette、画师串 | [references/style-and-lora.md](references/style-and-lora.md) |
| 高密度标签串 + 英文段落扩写 | [references/prompt-expansion.md](references/prompt-expansion.md) |
| 图像问题、质量检查、排错 | [references/troubleshooting.md](references/troubleshooting.md) |
| 用网页 GPT 改已有图的表情、情绪、状态 | [gpt/image-edit.md](gpt/image-edit.md) |
| 用网页 GPT 制作像素游戏室内地图三图参考 | [gpt/pixel-interior-map.md](gpt/pixel-interior-map.md) |
| 用网页 GPT 做整理、审查、翻译、脚本 | [gpt/assist.md](gpt/assist.md) |

莉迪娅姿势与表情续作另读 [LoRA 与表情接续案例](experiments/cases/PX-20261022-LYDIA-EXPRESSIONS.md)，其中包含用户最新选图及已否决方案。星铁风格 DiT.3 LoRA、结构化分段与坐姿室内场景经验见 [DiT.3 风格 LoRA 实测案例](experiments/cases/PX-20261107-HSR-DIT3-LORA-SILVERWOLF.md)；前伸透视捧脸手势与 aes_Stylemix 手绘质感融合见 [长夜月透视手势案例](experiments/cases/PX-20261109-EVERNIGHT-AES-STYLEMIX.md)；去风格词纯化与单眼虚无情绪见 [黄泉风格纯化案例](experiments/cases/PX-20261110-ACHERON-AES-STYLEMIX-SOLITUDE.md)；双 LoRA 黄金配比（0.7画风+0.4眼部Detailer）见 [长夜月双LoRA眼部特化案例](experiments/cases/PX-20261110-EVERNIGHT-DUAL-LORA-EYES.md)；在原七海（柚子社画风 0.45 + 双画师串、`@image` 互斥实测、宽屏留白与 GPT 材质精修）见 [在原七海柚子社画风案例](experiments/cases/PX-20261116-NANAMI-YUZUSOFT-STYLE.md)；春日野穹（`Detailed Anime style` LoRA 0.6 适配、16:9 侧坐 + GPT 3 句话衣物精修、3:4 椅子内八去玩偶与画幅细节预算律）见 [春日野穹全流程实测案例](experiments/cases/PX-20261116-KASUGANO-SORA-WORKFLOW.md)；十位新增画师单变量盲测（含 `kurono mitsuki`、`hwansang`、`mishima kurone` 等）见 [十位画师盲测案例](experiments/cases/PX-20261117-ARTIST-BENCHMARK-10.md)；`azuru` vs `azuuru` A/B 实测纠正见 [あずーる权威标签实测](experiments/cases/PX-20261118-AZURU-VS-AZUURU-AB.md)；画布「整圖重繪」保结构换画风（`自訂` `0.70` 甜蜜点）见 [双人膝枕整图重绘案例](experiments/whole-redraw/PX-20261118-WHOLE-REDRAW-LAPPING-CG.md)。

角色任务先读 [characters/_template.md](characters/_template.md)，再读对应角色档案。伊蕾娜、妮诺、[莉迪娅](characters/lydia.md)、[在原七海](characters/arihara-nanami.md)和[春日野穹](characters/kasugano-sora.md)档案分别区分项目偏好、候选设计与未确认信息，不能当成官方设定。

## 类二：像素小人与网页 GPT 协作

当任务是游戏内四向静止、行走帧、像素角色参考或精灵表时，读 [像素角色协作流程](workflows/pixel-rpg-character.md)。它覆盖 PixAI 探索、用户操作网页 GPT、Perfect Pixel、Aseprite 与拆帧验收。

- 情绪动作、独立符号和简单NPC也归类二：先看实际游戏尺度与剧情最小需求，不默认人人四向、多表情。补充见[惊讶与NPC案例](experiments/cases/PX-20261023-PIXEL-EMOTES-NPCS.md)。
- 每次修改都交付完整替换版，不能只给补充句。模型正文、参考图职责和下一步处理说明分开。
- 本轮案例与失败边界：[伊蕾娜四向与行走](experiments/cases/PX-20261022-ELAINA-PIXEL-SPRITES.md)；可改写模板：[完整提示词](references/pixel-rpg-prompts.md)。64像素、80×80、四帧、140ms是本项目候选，不是通用标准。

## 类三：GPT 辅助

用户自己操作网页 GPT。本技能只交付可复制的提示词、判读标准与验收条件，不代为调用网页 GPT 生图，除非本次明确授权。

- 图片改图与表情差分：读 [用网页 GPT 做图片改图与差分](gpt/image-edit.md)。核心三条：只写处境不写五官；差分类提示词压到五句以内；先按五条判据确认是改图而不是重画。
- 非图片的辅助（结构梳理、交叉审查、翻译、脚本）：读 [GPT 非图片辅助](gpt/assist.md)。
- 像素室内地图的完整场景、物品素材图、空场景三图：读 [室内地图三图流程](gpt/pixel-interior-map.md)。
- 角色表情差分的网页 GPT 改图边界：只改神态，不改结构。需要换构图、换姿势、改服装几何时回类一，不要指望对话式改图。

## 标准输出

PixAI 生成任务默认按以下顺序输出，除非用户只要提示词或已有明确格式；网页 GPT 室内地图任务使用对应工作流：

1. **创作判断**：任务类型、视觉重点、建议工作流，简短说明。
2. **参考图映射**：逐张写 `@imageN → 用户指定用途 → 必须保留 → 允许改变`。
3. **PixAI Prompt**：英文、可直接复制、无中文注解。
4. **Negative Prompt**：仅在该模型/模式支持或确实适用时给出。遵循[用户默认负面词与交付偏好](references/negative-prompt-defaults.md)，合并默认词和本轮补充词，提供可直接整段替换的完整代码块，不要求用户自行拼接或删除冲突词。
5. **生成建议**：模型、模式、长宽比、具体像素尺寸、品质档（M/L/XL，仅 Tsubaki.3）、Seed、LoRA、参考图强度等；不确定的标注“以当前面板为准”。
6. **下一轮判断指标**：用户回传结果后优先检查什么。

用户说“只给提示词”时，只保留提示词和必要的参数备注，不强行输出长报告。

## 提示词规则

- 先选模型，再选提示词结构，最后才谈参数。
- Tsubaki.3 优先按“风格与效果 → 画面概述 → 角色 → 文字 → 版式”组织。
- SDXL/标签模型优先按“质量/模型标签 → 角色与数量 → 景别/机位 → 动作 → 服装 → 环境 → 光线 → 风格”组织。
- Haruka v2 使用标签提示词和单张底图，不使用 `@imageN` 多参考语法；需要底图时按面板强度滑杆控制保留程度。
- 一张图只承诺一个景别和一个机位；多人场景必须命名并分配位置、比例、裁切和焦点。
- 光线必须写出方向、色温、受光面、阴影或反射结果。
- 角色必须有具体锚点：发型结构、眼睛状态、服装层次、一个可数配件或标记。
- 不用无意义的质量词代替构图；质量词只做保底。
- 已有图片的修改，先写 `CHANGE` 和 `PRESERVE`，再写提示词。
- 参考图职责不固定；用户说哪张控制什么，就按哪张执行。多图冲突时以用户指定的主图为准。
- 先区分自由找灵感与受控验证。用户还在探索时允许无底图多次抽样，不急于固定造型；修改多个设计项或随机 Seed 的结果不用于归因单项参数效果。
- 跨角色画风任务先读目标图的实际绘制特征，不把“游戏立绘”默认等同于极简平涂。莉迪娅已有用户满意的双参考案例，续作先读角色档案与该案例，不重新从粗略无图模板开始。

## 角色与实验

- 角色档案分为：稳定识别信息、用户确认偏好、当前项目状态、参考图索引、未验证假设。
- 用户没有确认的服装、发色、配饰和 LoRA 不能写成既定事实。
- 一次成功不等于通用规律。实验先记为 `observed`，重复出现且用户确认后才可晋升。
- 用户说“复盘并记录”时写实验案例；用户明确说“更新技能”时才修改核心规则。
- 不删除失败实验，不伪造评分，不把对话记忆当作永久存储。

## 质量门

返回前检查：

- 模型与参数支持项一致。
- 画面只有一个视觉中心，没有景别、动作、风格或属性冲突。
- 画幅、裁切、人物比例和机位一致。
- 英文提示词可直接粘贴，`@imageN` 未被破坏。
- 多人、文字、参考图和编辑范围都有明确职责。
- 验证轮明确一个主要改变项与成功判据；探索轮说明变化范围，不冒充单变量对照。
- 正负词、配饰数量/左右位置、年龄感和用户指定色彩没有明显冲突；交付完整可粘贴版本。
- 未知信息已标注“待确认”或“以当前面板为准”。
