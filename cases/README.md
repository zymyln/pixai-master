# PixAI 历史实验与案例分类档案

本目录收拢并分类归档所有非像素的 PixAI 实测案例、原始提示词与实图参考，方便按主题查阅与回溯；核心规律均已提炼进 [SKILL.md](../SKILL.md) 与 `references/` 各专题文档。

## 目录结构

| 分类目录 | 内容说明 | 数量 |
| --- | --- | --- |
| [artist-benchmarks/](artist-benchmarks/) | 画师标签单变量盲测、画师串候选池与拼写对照（如 `azuuru` vs `azuru`） | 12 篇 |
| [lora-styles/](lora-styles/) | DiT.3 / SDXL 风格 LoRA、双 LoRA 配比与去风格词纯化实测 | 6 篇 |
| [character-workflows/](character-workflows/) | 角色立绘造型、RPG CG、三段式 CG 管线与跨图画风迁移案例 | 12 篇 |
| [redraw-and-edits/](redraw-and-edits/) | 画布「整圖重繪」与「局部重繪」实测案例 | 2 篇 |
| [prompts/](prompts/) | 各案例对应的原始英文正面 / 负面提示词 `.txt` 文本 | 39 份 |
| [evidence/](evidence/) | 画师对照测试实图样本 | 8 张 |

## 历史总台账与模板

- 历史实验总表：[experiment-log.csv](experiment-log.csv)
- 新案例记录模板：[_case-template.md](_case-template.md)
