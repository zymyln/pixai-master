# Changelog

## 0.1.6 - 2026-10-19

- 收录莉迪娅双参考画风迁移的用户满意结果，首张为优先候选；保存完整提示词和参考图描述，未知种子、尺寸与实际模式不补填。
- 更新角色档案：可爱但不幼态、双侧棕缎带、白色长袖、棕腰封四扣、青裙金边与侧叠片；不再以学徒工具塑造角色，表情差分留待后续。
- 保存伊蕾娜原图与思考姿势的三份提示词、后续失败与随机抽样回顾；此前 hypothesis 与 observed 记录保留。
- 工作流补充保持精致度、选择最新认可的人物图、选择最有代表性的画风图，以及可比景别；不得把单批成功写成稳定配方。
- 当前 Tsubaki.3 不交付独立负面词；用户反馈 LoRA 不能与 @图片同时使用，仅作为当前界面约束记录。

## 0.1.5 - 2026-10-19

- 根据用户随后修正，Tsubaki.3 当前面板未见负面词入口的工作规则扩展到无图抽样；保留用户“好像”的不确定性，不外推为永久官方规格。新增 TC-23。

- 追加用户明确确认的 Tsubaki.3 使用特性：`@imageN` 图片引用时无负面提示词功能；该入口只给正文限制，新增 TC-22，保留其他入口的完整默认负面词偏好。

- 新增莉迪娅候选档案、造型探索与画风迁移的回顾记录、完整基线正负提示词和截图确认参数。
- 新增跨角色画风一致性工作流：角色设计来源与绘制标准分工，分别检查身份保留、画风接近和完成度。
- 区分探索与受控验证，尊重用户多次无底图取样与不急于固定造型的意图；配饰检查改为按指定数量及左右位置验收。
- 收录用户默认负面词，交付完整合并后的可粘贴版本；冲突在交付前处理并说明，不要求用户手工删词。
- 新增 TC-16～TC-21 场景用于文本走查，不把静态验证或对话回顾当作新出图测试。
- 造型偏好属用户确认的本项目方向；幼态、配饰缺失和迁移效果的原因仍待验证。伊蕾娜作绘制标准的新方案尚未出图，未晋升为通用成功配方。
- 基于 0.1.4（Git 基点 b1dfb3a）迭代；原始手册不变。回滚可从 Git 历史查看该基点，保留新实验文件后再按需选择旧版本。

## 0.1.4 - 2026-10-18

### Added

- 新增 `references/whole-image-redraw.md`，整合 PixAI 画布整图重绘指南，保留 `[UI]/[OBS]/[HEURISTIC]/[UNKNOWN]` 证据等级。
- 新增 `workflows/whole-image-redraw.md`，提供入口判断、PRESERVE/CHANGE 和实验流程。
- 新增 `experiments/whole-redraw/`，保存整图重绘专用案例和参数记录。
- 增加整图重绘入口区分、预设/自訂切换的回归用例。

### Clarified

- 整图重绘是单底图整体重画，不默认支持 `@imageN` 多图引用。
- Tsubaki.3 `@图片` 与 Haruka v2 传统 Img2Img 不共享同一套参数或引用机制。
- 手动修改预设下方高级参数后，最终模式记录为「自訂」。
- 强度、创意影响、结构保留程度、保留时长和色彩匹配的底层机制仍是实验假设，不写成官方定义。
- 整图重绘底层模型和是否支持多图画风参考仍标为 `[UNKNOWN]`。

## 0.1.3 - 2026-10-18

### Added

- 新增 `references/tsubaki3.md`，整合 Tsubaki.3 提示词格式、当前面板事实、LoRA 兼容性、画师标签、参考图职责和实验顺序。
- 在 `SKILL.md`、`references/model-selection.md`、`references/style-and-lora.md` 和 `references/reference-and-editing.md` 中加入 Tsubaki.3 路由与边界。
- 在 `characters/elaina.md` 中加入伊蕾娜草原飞行 CG 的项目记录和待验证提示词版本。
- 增加 Tsubaki.3 的 LoRA 兼容性、画师标签、提示词助手和未知面板回归用例。

### Clarified

- Tsubaki.3 支持自然语言、标签和混合提示词，不强制单一格式。
- 当前截图中的 `Pony XL - Elaina` 和 `Detailed anime style - SDXL pony` 与所选 Tsubaki 设置不兼容，不得推荐。
- 提示词助手当前只翻译，不自动改写或优化。
- `artist:` 语法支持不代表模型能识别某个画师；Azure 拼写仍是待验证项。
- 未确认的负向提示词、参考图强度、HiRes 或面部修复入口不得猜测。
- 伊蕾娜草原飞行 CG 的项目经验只写入角色项目状态，不视为角色通用设定。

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
