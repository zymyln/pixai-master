# 资料来源与专题索引

## 一级资料

- `references/source-manual.md`：用户提供的《PixAI 高质量图像创作完整手册》忠实副本，用于逐段核对和溯源。

## 专题对应

| 专题 | 对应手册位置 | 本 Skill 文件 |
| --- | --- | --- |
| 核心结论、十步流程、模型选择 | 第 0–2 节 | `SKILL.md`、`references/model-selection.md` |
| 提示词公式、景别、光线、构图、负面词 | 第 3 节 | `references/prompt-engineering.md` |
| Tsubaki.3 单图、多人、设定图、海报、漫画、参考编辑 | 第 4 节 | `workflows/`、`references/prompt-engineering.md` |
| 13 组风格积木、Recipe、LoRA、Palette、画师串 | 第 5 节 | `references/style-and-lora.md` |
| Steps、CFG、Sampler、VAE、Seed、参考强度、局部重绘 | 第 6 节 | `references/model-selection.md`、`references/reference-and-editing.md` |
| 高密度扩写、十规则、权重、高级动作 | 第 7 节 | `references/prompt-expansion.md` |
| 场景配方、评估、排查、误区 | 第 8–10 节 | `workflows/`、`references/troubleshooting.md` |
| 版本说明与官方来源 | 第 12–14 节 | `references/source-manual.md`、本文件 |

补充资料：

- `references/haruka-v2.md`：用户在 2026-10-18 确认的 Haruka v2 面板行为，包括底图、Offset、Rescale CFG、细节增强和高清处理。它不是原始手册的一部分，属于用户面板确认后的补充。
- `references/tsubaki3.md`：基于 2026-10-18 用户面板截图和项目经验整理的 Tsubaki.3 指南。使用 `[S]/[U]/[H]/[V]` 标记区分资料、界面事实、工作假设和已验证经验；未验证项不得当成平台规格。
- `references/whole-image-redraw.md`：用户提供的《PixAI 整图重绘 Skill 使用指南 v1.0》，保留 `[UI]/[OBS]/[HEURISTIC]/[UNKNOWN]` 证据等级。整图重绘不与其他参考图入口混用。

## 可信度

| 等级 | 来源 | 使用方式 |
| --- | --- | --- |
| 一级 | 用户提供的完整手册 | 默认知识基线 |
| 二级 | 用户当前面板截图、生成记录、明确反馈 | 优先于旧资料；局部观察不自动变成通用规律 |
| 三级 | PixAI 官方文档 | 用于更新或核对时间敏感规格；记录 URL 与日期 |
| 四级 | 社区经验、模型推断 | 只能标为 `hypothesis` 或 `unverified` |

## 版本

- Skill 版本：见根目录 `VERSION`
- 手册版本：以 `references/source-manual.md` 的内容为准
- 最近整理日期：2026-10-18

## 官方入口

- 提示词基础：https://docs.pixai.art/docs/prompts/prompt-basics
- 提示词进阶：https://docs.pixai.art/docs/prompts/prompt-advanced
- 模型参数：https://docs.pixai.art/docs/models/model-params
- 模型差异：https://docs.pixai.art/docs/models/other-models
- Tsubaki.3 提示词模板：https://docs.pixai.art/docs/models/tsubaki3-prompts
- Tsubaki.3 实战：https://docs.pixai.art/docs/models/tsubaki3-workflow
- LoRA 基础：https://docs.pixai.art/docs/lora/lora-usage
- LoRA 进阶：https://docs.pixai.art/docs/lora/lora-advanced
- 生成面板工具：https://docs.pixai.art/docs/tools/panel-tools
