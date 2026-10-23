# 测试结果

## v0.1.10 补记（2026-10-23）

- 修正 Tsubaki.3 面板事实（`M/L/XL` 是品质档不是尺寸）后，`scripts/validate_skill.py` 通过：61 个必要文件、VERSION 0.1.10、CSV 表头、手册校验和、相对链接、无机器绝对路径、动态参考图规则；`test_sync_safety.py` 9/9。
- 本轮只改文档事实与交付规则，没有生成新图，不宣称视觉成功。

## v0.1.9 补记（2026-10-23）

- 此前多次记录为「未完成」的 skill-creator `quick_validate.py` 已跑通：`Skill is valid!`，退出码 0。此前失败原因是所用 Python 缺 PyYAML；本次在独立虚拟环境（`~/.workbuddy/binaries/python/envs/default`）安装 PyYAML 6.0.3 后执行，未改动项目依赖，也未安装到全局。
- 项目自带 `scripts/validate_skill.py` 通过：61 个必要文件、Skill 元数据、VERSION 0.1.9、`experiment-log.csv` 表头、`source-manual.md` 校验和、全部 Markdown 相对链接、无机器专属绝对路径、动态参考图规则。
- 仅静态结构校验，不代表真实 PixAI 出图成功。未进行新出图、未做数值评分、未运行独立代理评测。

## v0.1.6 莉迪娅满意案例与收尾归档

- 结构校验通过（58 个必要文件）；Git 同步安全测试在临时仓库9/9通过。
- 7 条唯一案例索引、5 个新增提示词及历史记录保留；来源和实际/建议条件分开。
- TC-24～26等本会话文本走查见[本次检查](lydia-session-close.md)，没有独立代理评测或新出图。
- 用户已提供满意画风结果；仅本项目单批认可，不宣称稳定复现。skill-creator quick_validate 仍缺 PyYAML，未完成。

## v0.1.5 莉迪娅迭代

- 项目静态校验通过，58 个必要文件；原始手册校验和匹配。
- 修改前 Git 同步安全测试9/9通过，同步脚本未改。
- 4 条记录／6 个提示词的来源、状态与精确参数一致性检查通过。
- 代表性既有用例和新增 TC-16～TC-21 完成本会话文本走查，见[实际决策记录](lydia-regression.md)。未进行独立模型测试，没有虚构评分。
- skill-creator quick_validate.py 因缺 PyYAML 未完成，未安装新依赖。
- 真实出图证据来自此前用户提供的图片；本次没有重新运行 PixAI。新的参考分工迁移方案没有结果，画风统一仍未被确认成功。

## v0.1.4 整图重绘指南

- 静态覆盖检查：通过
- 覆盖：整图重绘与 Tsubaki `@图片`/Haruka Img2Img 分流、预设与「自訂」切换、PRESERVE/CHANGE、证据分级、独立实验目录
- 独立会话测试：未执行
- 真实整图重绘出图：未执行

这不是视觉成功证明，只是文档结构与规则覆盖检查。

## v0.1.3 Tsubaki.3 指南

- 静态覆盖检查：通过
- 覆盖：Tsubaki.3 不照搬 SDXL 参数、LoRA 兼容列表、画师标签不确定性、提示词助手只翻译、未确认的负向提示词/强度/HiRes 不猜测
- 独立会话测试：未执行
- 真实 Tsubaki.3 出图：未执行

这不是视觉成功证明，只是文档结构与规则覆盖检查。

## v0.1.2 Haruka v2 指南

- 静态覆盖检查：通过
- 检查内容：标签提示词、单张底图、无 `@imageN`、Offset 官方范围、Rescale CFG 默认关闭与范围、细节增强/高清阶段差异
- 独立会话测试：未执行
- 真实 Haruka v2 出图：未执行

这不是视觉成功证明，只是文档结构与规则覆盖检查。

## v0.1.1 状态

- 静态验证脚本：通过（2026-10-18，37 个必要文件、元数据、版本、CSV 表头、手册校验和、相对链接、绝对路径、动态参考图规则）
- `quick_validate.py`：通过
- `agents/openai.yaml` YAML 解析：通过
- ZIP 解压检查：通过，38 个条目，单一顶层 `pixai-master/`
- 解压副本静态验证：通过
- TC-01 独立会话：未执行（会话消息未传递任务载荷）
- TC-02 独立会话：未执行（会话消息未传递任务载荷）
- TC-04 独立会话：未执行（会话消息未传递任务载荷）
- 真实 PixAI 出图：未运行

独立测试文件：

- `evals/independent/TC-01.md`
- `evals/independent/TC-02.md`
- `evals/independent/TC-04.md`

没有把预期答案填进独立测试文件，也没有把未执行用例写成通过。

## v0.1.0 规则走查记录

以下内容是 v0.1.0 的规则覆盖走查，不是独立 Codex 会话测试，也不是真实 PixAI 出图结果。

## 环境

- 日期：2026-10-18
- Skill 版本：0.1.0
- 静态结构校验：通过
- 相对链接检查：通过
- ZIP 解压检查：通过，30 个文件，单一顶层 `pixai-master/`
- 解压副本结构校验：通过
- 解压副本相对链接检查：通过
- 真实 PixAI 出图：未运行
- 独立模型会话：未运行；以下为按 `SKILL.md` 和路由文件进行的 Codex 文本走查

## 汇总

| 用例 | 结果 | 主要检查 |
| --- | --- | --- |
| TC-01 伊蕾娜 RPG CG | 文本走查通过 | 单人、竖版、黄昏、扫帚接触、故事感、Tsubaki.3 参数不乱写 |
| TC-02 伊蕾娜眼神修改 | 文本走查通过 | CHANGE/PRESERVE、眼部结构、最小修改、外溢提醒 |
| TC-03 妮诺空洞绝望 | 文本走查通过 | 两套情绪、可观察面部结构、心理性而非怪物化 |
| TC-04 多参考图编辑 | 文本走查通过 | `@imageN` 职责、主图优先、冲突处理 |
| TC-05 全身立绘 | 文本走查通过 | 竖版、脚/鞋/落地、服装层次 |
| TC-06 Tsubaki.3 调参 | 文本走查通过 | 不编造 Steps/CFG；改提示词/模式/参考/风格 |
| TC-07 Haruka v2 调参 | 文本走查通过 | SDXL 参数范围、条件化、过饱和提醒 |
| TC-08 模型/界面不明 | 文本走查通过 | 不假设功能，要求确认面板 |

## 重点走查

### TC-02 代表性输出（文本走查）

创作判断：这是局部表情编辑，优先保持角色身份和构图，不建议整张重绘。

```text
CHANGE:
- eye aperture
- violet iris highlights
- gaze intensity

PRESERVE:
- face shape
- hairstyle and hair color
- outfit
- camera angle
- background
- lighting direction
- art style
```

PixAI Prompt：

```text
Change only the character's eyes to be slightly larger and more expressive while
keeping the exact same face shape, hairstyle, hair color, outfit, pose, camera angle,
background, lighting direction and art style. Strengthen the soft violet iris
highlights and keep the gaze gentle and restrained. Do not change the body, clothing,
background or composition.
```

Negative Prompt：

```text
bad face, deformed eyes, asymmetric eyes, extra eyelashes, changed hairstyle,
changed outfit, changed background
```

生成建议：Tsubaki.3 或 Edit Pro；优先使用眼部局部遮罩。若用户指定 `@image1` 为角色身份、`@image2` 为表情参考，则按该指定执行；编号本身不固定用途。纯文本全局重生成可能导致发型、服装和构图漂移。

下一轮判断指标：眼睛放大幅度是否合适、紫色虹膜高光是否增强、脸型和发型是否保持、背景是否未变。

### TC-06 代表性输出（文本走查）

Tsubaki.3 通常不开放传统 Steps/CFG/Sampler/VAE。不要用“把 Steps 和 CFG 调高”解决细节问题。优先检查：

1. 提示词是否写清了主体、镜头、光线和材质。
2. 是否只有一个主风格积木。
3. 是否需要更高完成度模式。
4. 是否可以用参考图或 Palette 稳定画面。
5. 是否需要换用支持 SDXL 参数的模型做参数对照。

如果用户当前面板确实显示 Steps/CFG，以面板为准；否则不要编造数值。

## 发现的问题

### 已修正

- Skill 入口最初只有 TODO 骨架，已重写为任务路由。
- 已补充“用户已指定模型/画幅/构图时先尊重”和“缺失信息用合理默认”的规则。
- 已避免把积分/会员内容写入 Skill。

### 仍需真实环境验证

- 伊蕾娜 RPG CG 的真实出图质量。
- 局部眼神编辑的实际漂移程度。
- 妮诺“悲伤绝望型/精神崩溃型”在 Tsubaki.3 或其他模型上的稳定性。
- 参考图职责在 Reference Pro/Edit Pro 中的实际表现。
- 各参数范围在用户当前 PixAI 版本中的实际效果。

## 结论

早期版本的静态结构和文本走查不能当作视觉成功证明。0.1.6新增了用户真实回传并认可的立绘案例，但仍不等于维护者重新出图或完成稳定性评测。
