# Changelog

## 0.1.2 - 2026-10-18

### Added

- 新增 `references/haruka-v2.md`，覆盖 Haruka v2 的标签提示词、单张底图、SDXL LoRA、负面提示词、Steps、Sampler、CFG、Offset、Seed、Rescale CFG、面部优化、细节增强和高清处理。
- 在 `SKILL.md` 和 `references/model-selection.md` 中加入 Haruka v2 路由。

### Clarified

- Haruka v2 不使用 `@image1/@image2` 多参考图语法。
- 底图有强度滑杆，输出尺寸跟随底图。
- Offset 官方建议范围 1.5–10，默认截图值 4；高值增加细节但可能降低清晰度和活力，低值更清晰、更多样化。
- Rescale CFG 默认关闭，官方建议范围 0.0–0.7；较高值帮助纠正过曝或过饱和。
- 细节增强发生在生成阶段并额外消耗积分；高清是对 Haruka 成品再做的一次处理。比较时一次只开一个。

## 0.1.1 - 2026-10-18

### Changed

- 参考图映射改为动态规则：`@image1`、`@image2`、`@image3` 的用途必须以用户实际指定为准，不再固定为角色、表情或姿势。
- RPG CG 工作流取消黄昏、夜景和浅景深的默认倾向；光线、时段、镜头和景深由剧情目标决定。
- 角色档案模板与伊蕾娜、妮诺草案增加：
  - 首选模型与模式
  - 提示词版本表
  - 当前项目状态
  - 动态参考图索引
  - 关联实验案例
- 更新测试记录，新增独立会话测试文件位置；TC-01、TC-02、TC-04 因会话消息未传递任务载荷而标记为未执行。

### Added

- `scripts/validate_skill.py`：检查必要文件、相对链接、Skill 元数据、版本、实验 CSV 表头和原始手册校验和。
- `references/source-manual.sha256`：锁定原始手册副本，防止未经确认的修改。
- `CHANGELOG.md`：记录版本变化。

### Preserved

- 未修改 `references/source-manual.md`。
- 保留 v0.1.0 的知识文件和实验记录结构。
- 真实 PixAI 出图仍未验证，不把文本测试当作视觉成功。

### GitHub collaboration infrastructure

- 增加私有 GitHub 仓库双向同步系统，不设置主电脑或只读副电脑。
- 增加 `scripts/sync_skill.py`、`scripts/save_experiment.py`、`scripts/test_sync_safety.py`。
- 增加 `MULTI_PC_SETUP.md`、`GITHUB_SYNC.md`、`.gitignore`、GitHub Actions 验证和 PR 模板。
- 本机使用 `ssh.github.com:443` 和每台电脑独立 SSH key，规避不可达的 `github.com:443`。
- 实验图片默认不自动上传；提示词、案例和 CSV 可以进入 Git。
- 核心 Skill 修改使用独立分支和 PR，未经用户批准不合并。

## 0.1.0 - 2026-10-18

### Added

- 初始 `pixai-master` Skill。
- 模型、提示词、参考编辑、风格、诊断和扩写参考。
- RPG CG、立绘、表情、参考图、诊断和实验工作流。
- 伊蕾娜与妮诺角色档案草案。
- 实验 CSV、案例模板、评分标准和测试用例。
- 完整原始手册副本。
