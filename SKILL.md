---
name: pixai-master
description: Generate, refine and diagnose PixAI anime illustrations and game development assets (character portraits, story CGs, expressions, redraws) using Tsubaki 3.5 / 3.5 Flash (legacy Tsubaki.3 compatible), Haruka v2, Canvas Redraw, LoRAs, Recipes and artist strings, with GPT strictly as a composition/minor-edit helper.
---

# PixAI Master

## 定位与目标

本技能专为 **PixAI 生图** 与 **游戏开发素材产出**（角色立绘、剧情 CG、画风统一与重绘精修）设计：把用户的中文创作需求转化为可直接复制执行的 PixAI 方案（模型/入口、提示词、参数、参考图映射与下一轮调整方向）。

- **主力体系**：PixAI 两大模型（**Tsubaki 3.5 / 3.5 Flash**、**Haruka v2**）及独立于模型的 **垫图重绘（局部重绘 / 整图重绘）**。旧版 `Tsubaki.3` 保留为历史兼容参考。
- **辅助定位**：**网页 GPT 仅用于「前期寻找构图」与「成图后二次小幅度局部修图」**；因其画风固定，不作为最终成图主力，修后通常需回 PixAI 重绘洗风。

---

## 硬约束

1. **交付即可复制**：日常交流与分析用中文；提交给 PixAI 的正/负面提示词用纯英文，**禁止在提示词里出现 `[STYLE]` 占位符或 Markdown 反引号**（如 `` `@image1` ``），每次修改都给完整替换版。
2. **模型与入口严禁混用**：
   - **Tsubaki 3.5（含 3.5 & 3.5 Flash，日常主力 3.5 Flash）**：DiT.3 架构（自然语言与 Tag 兼容），**只需正面提示词**（无独立负面词框），1 或 4 张，**M/L/XL 为品质档位而非尺寸**（交付必须同时写明长宽比 + 具体像素尺寸 + 品质档），支持 `@image`（当前面板与 LoRA 互斥），无内置 HiRes，不开放传统 Steps/CFG/Sampler/VAE。旧版 `Tsubaki.3` 参数口径相同，保留作历史兼容参考。
   - **Haruka v2**：传统 SDXL 架构（**纯 Tag 写法，无自然语言叙事**），无 `@image` 多参考但有**单张「底图 + strength」**、**细节增强**与**面部修复**，必须交付**完整负面提示词**、Sampler、Steps、CFG、Offset（及按需 Rescale CFG）。
   - **独立垫图重绘（局部重绘 / 整图重绘）**：位于画布编辑器，既不是 `@image` 也不是 Haruka 底图；手动改预设滑杆后最终模式记为「自訂」。
3. **画师串通用规则**：画师串本质是正面提示词内的风格 Tag，写作格式固定（`artist: 画师名`）；**经过测试的画师串默认在 Tsubaki 3.5、Haruka v2 与垫图重绘中通用**（基于 `Tsubaki.3` 沉淀的画师串与 LoRA 在 3.5 上基本全部通用）。
4. **参考图职责不默认**：使用 `@image1`、`@image2` 时，必须按用户实际指定写清「来源文件名 → `@imageN` → 保留项 → 改变项」，严禁擅自固定编号含义。
5. **诚实边界**：不编造未验证的参数、Seed、LoRA 效果或出图结果；未知面板项标注「以当前面板为准」。
6. **跨代配方不直接照搬**：`Tsubaki.3 Flash` 上跑通的旧提示词 + LoRA 配方不可原封不动照搬到 `Tsubaki 3.5 Flash`（后者整体更精致、对字面词更严格）；跨代使用需参考 `references/models-and-redraw.md` 与对应案例另做调整。

---

## 模块路由（按需读取）

| 需求 | 目标文档 |
| --- | --- |
| 选模型、查 Tsubaki 3.5 / Haruka v2 规格、局部重绘与整图重绘参数 | [references/models-and-redraw.md](references/models-and-redraw.md) |
| 挑选与组合画师串、避坑（如 `azuuru` 写法、DiT.3 注意力雪崩与防洗脑） | [references/artist-strings.md](references/artist-strings.md) |
| 查兼容 LoRA、触发词、双 LoRA 配比（`0.7 + 0.4`）与 Recipe 用法 | [references/loras-and-recipes.md](references/loras-and-recipes.md) |
| 提示词写法、12 组画风积木、Haruka 负面词基线、立绘/CG/三段式流程与排错 | [references/prompt-writing-and-workflows.md](references/prompt-writing-and-workflows.md) |
| 用网页 GPT 找构图、单轮局部修图与五条“改图 vs 重画”判据 | [references/gpt-assist.md](references/gpt-assist.md) |
| 调用伊蕾娜、莉迪娅、在原七海、春日野穹的视觉锚点与已测配方 | [references/characters.md](references/characters.md) |
| 查阅历史实测案例、原始英文提示词 `.txt` 与对比图 | [cases/README.md](cases/README.md) |

---

## 标准输出模板

除非用户要求“只给提示词”，否则按以下顺序交付：

1. **创作判断**：选定入口（Tsubaki 3.5 Flash / Haruka v2 / 局部或整图重绘）、视觉重点与流程说明。
2. **参考图 / 底图清单**（有参考图时必填）：逐张列明 `文件来源 → @imageN（或底图） → 负责保留 → 允许改变`。
3. **PixAI Prompt**：纯英文、可直接整段粘贴（含固定格式的画师串与触发词）。
4. **Negative Prompt**：**仅 Haruka v2 等支持负面词的入口输出**（基于默认基线剔除冲突词后的完整可替换代码块）；Tsubaki 3.5 跳过此块，必要限制用肯定句写入正文。
5. **生成参数建议**：
   - Tsubaki 3.5：模式（1 / 4 张）、**长宽比 + 具体像素尺寸 + 品质档（M/L/XL）**、LoRA/Recipe（如用）。
   - Haruka v2：Sampler、Steps、CFG、Offset、底图 strength、是否开面部修复/细节增强、LoRA/Recipe。
   - 垫图重绘：局部/整图模式（预设或「自訂」）、强度及结构保留参数。
6. **下一轮判断指标**：回传结果后优先核查什么，以及单变量微调方向。

---

## 返回前质量门

- 提示词语法与所选模型架构匹配（Tsubaki 3.5 可自然语言/混合；Haruka v2 纯 Tag；重绘写清 `PRESERVE / CHANGE`）。
- 画面只有一个视觉中心，景别、机位、接触点与光线因果无冲突。
- Tsubaki 3.5 未附带独立负面词，未混用 `@image` 与外置 LoRA，且同时给出了长宽比、像素尺寸与 M/L/XL 品质档。
- 角色核心识别特征、左右成对配饰与画师标签拼写（如 `azuuru`）已核对。
