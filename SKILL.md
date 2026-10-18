---
name: pixai-master
description: Create, refine and diagnose PixAI anime illustrations, RPG story CGs, character portraits, expression edits and reference-image workflows. Use when the user requests PixAI prompt engineering, model/settings guidance, character consistency or iterative image critique. Do not use for generic image generation outside PixAI.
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
- Tsubaki.3 的 LoRA 必须检查兼容列表；不兼容的 Pony XL / SDXL LoRA 不得推荐给当前设置。
- PixAI 整图重绘、Tsubaki.3 `@图片` 生成、Haruka v2 传统 Img2Img 是三个不同入口；不能互套 `@图片`、强度或参数。
- 整图重绘选择预设后手动修改高级参数，最终模式应记录为「自訂」；不要把结果继续说成某个预设。
- 整图重绘底层模型、滑杆内部机制和多图参考能力未确认，必须保留 `[UNKNOWN]` / `[HEURISTIC]` 边界。
- 账号、积分、会员和价格不是本技能的工作范围，除非用户明确要求。
- 不声称已直接操作 PixAI 网站或调用未验证的 API。真实出图验证必须由用户提供结果或明确另行授权。
- 用户已明确模型、画幅、构图或参数时，先尊重已有要求；只有发现明显冲突时才提出修正。
- 缺失信息不影响执行时，用合理默认继续，并在输出中简短注明假设；只有关键模型/参考图信息才追问。

## 先判断任务

| 用户意图 | 路由 |
| --- | --- |
| RPG 剧情 CG、电影感叙事画面 | [workflows/rpg-story-cg.md](workflows/rpg-story-cg.md) |
| 单人立绘、半身、全身、服装展示 | [workflows/character-portrait.md](workflows/character-portrait.md) |
| 只改表情、眼神、嘴角或情绪强度 | [workflows/expression-edit.md](workflows/expression-edit.md) |
| 用参考图换装、换姿势、换背景或组合多图 | [workflows/reference-image-edit.md](workflows/reference-image-edit.md) |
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

角色任务先读 [characters/_template.md](characters/_template.md)，再读对应角色档案。伊蕾娜和妮诺档案目前是草案，未确认信息必须保留“待确认”，不能当成官方设定。

## 标准输出

生成任务默认按以下顺序输出，除非用户只要提示词或已有明确格式：

1. **创作判断**：任务类型、视觉重点、建议工作流，简短说明。
2. **参考图映射**：逐张写 `@imageN → 用户指定用途 → 必须保留 → 允许改变`。
3. **PixAI Prompt**：英文、可直接复制、无中文注解。
4. **Negative Prompt**：仅在该模型/模式支持或确实适用时给出。遵循[用户默认负面词与交付偏好](references/negative-prompt-defaults.md)，合并默认词和本轮补充词，提供可直接整段替换的完整代码块，不要求用户自行拼接或删除冲突词。
5. **生成建议**：模型、模式、画幅、分辨率、Seed、LoRA、参考图强度等；不确定的标注“以当前面板为准”。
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
- 下一轮只改变一个变量，并说明成功判据。
- 未知信息已标注“待确认”或“以当前面板为准”。
