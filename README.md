# PixAI Master

专为 **PixAI 生图** 与 **游戏开发素材产出**（立绘、剧情 CG、画风统一与重绘精修）整理的精简 Skill，同时明确网页 GPT 仅作前期找构图与二次小幅修图辅助。当前主力模型为 **Tsubaki 3.5 / 3.5 Flash**（日常主力 `3.5 Flash`），旧版 `Tsubaki.3` 保留为历史兼容参考；旧版 `Tsubaki.3 Flash` 配方跨代到 `3.5 Flash` 需按模型差异另调。

## 核心文档结构（共 7 份，可直接同步至 Google Drive / Gemini 网页端技能）

- [SKILL.md](SKILL.md)：总控入口、硬约束、标准输出模板与模块路由
- [references/models-and-redraw.md](references/models-and-redraw.md)：`Tsubaki 3.5 / 3.5 Flash`、`Haruka v2` 与独立「垫图重绘（局部/整图）」总览
- [references/artist-strings.md](references/artist-strings.md)：独立画师串词库（通用 `artist:` 格式、已实测档案与避坑法则）
- [references/loras-and-recipes.md](references/loras-and-recipes.md)：独立 LoRA 与 Recipe 库（DiT.3 / SDXL 兼容清单与双 LoRA 配比）
- [references/prompt-writing-and-workflows.md](references/prompt-writing-and-workflows.md)：提示词写法、12 组画风积木、Haruka 默认负面词、工作流与诊断排错
- [references/gpt-assist.md](references/gpt-assist.md)：网页 GPT 辅助定位（找构图 + 二次小幅微调）与实操判据
- [references/characters.md](references/characters.md)：常用角色档案库（伊蕾娜、莉迪娅、在原七海、春日野穹）

## 分类案例档案

所有历史实测案例、原始英文提示词与对照图均分类归档于 [cases/README.md](cases/README.md)：
- `cases/artist-benchmarks/`：画师单测、画师串候选与拼写对比
- `cases/lora-styles/`：风格 LoRA 与双 LoRA 实测
- `cases/character-workflows/`：角色立绘与剧情 CG 管线案例
- `cases/redraw-and-edits/`：画布整图重绘与局部重绘案例
- `cases/prompts/` 与 `cases/evidence/`：原始英文提示词与实图证据

## 校验与云盘同步

```powershell
# 静态校验（链接、结构与硬规则）
python scripts/validate_skill.py

# 将 7 份核心文档同步到 Google Drive（供 Gemini 网页端技能直接挂载，低于 10 个文件上限）
python scripts/sync_gdrive.py

# Git 安全同步（pull/push/sync 完成后会自动顺带刷新 Google Drive 核心文档）
python scripts/sync_skill.py sync
```
