# PixAI Master 0.1.11

## 三类分工

内容按三类组织。找东西先确定料性。

| 类 | 管什么 | 入口 |
|---|---|---|
| 一 PixAI 本体 | 模型、提示词、工作流、参数、排错 | [SKILL.md](SKILL.md) 的路由表 |
| 二 像素工艺 | 四向、行走帧、精灵表、Perfect Pixel | [像素角色协作流程](workflows/pixel-rpg-character.md) |
| 三 GPT 辅助 | 用户自己操作网页 GPT 的改图、差分与杂项辅助 | [GPT 辅助经验](gpt/README.md) |

角色结论放 `characters/`，一次性实验放 `experiments/`，都不塞进这三类。

## 安装位置

把 `pixai-master/` 整个文件夹复制到该机器实际的 Codex skills 目录，例如 `$CODEX_HOME/skills/pixai-master`。不要只复制 `SKILL.md`。

## 调用

```text
$pixai-master 画一个伊蕾娜黄昏 RPG 剧情 CG，竖版，忧伤但不夸张。
```

```text
$pixai-master 只修改这张图的眼睛，放大并增强紫色虹膜高光，其他内容不要变。
```

```text
$pixai-master 诊断这张图为什么不自然，并给下一版提示词。
```

## GitHub 多电脑同步

私有仓库：`https://github.com/zymyln/pixai-master`

- [MULTI_PC_SETUP.md](MULTI_PC_SETUP.md)：新电脑部署、Skill 路径、备份和目录链接。
- [GITHUB_SYNC.md](GITHUB_SYNC.md)：status/pull/push/sync、实验保存、分支与 PR 流程。
- [GITHUB_SYNC_TEST_RESULTS.md](GITHUB_SYNC_TEST_RESULTS.md)：临时仓库中的同步安全测试结果。

当前机器的 `github.com:443` 不稳定，因此生产 remote 使用 `ssh.github.com:443` 的 SSH 别名 `github-pixai`。其他电脑可按 `MULTI_PC_SETUP.md` 选择 HTTPS 或 SSH over 443。

## 像素小人与网页 GPT 辅助

- [制作工作流](workflows/pixel-rpg-character.md)：造型、地图尺度、四向、Perfect Pixel、Aseprite和动画检查。
- [完整提示词模板](references/pixel-rpg-prompts.md)：PixAI静止、网页GPT侧面与四帧行走、去背景。
- [伊蕾娜案例](experiments/cases/PX-20261022-ELAINA-PIXEL-SPRITES.md)：认可结果、失败与待验证事项。非通用GPT生图入口。

## 整图重绘

- [整图重绘参考](references/whole-image-redraw.md)
- [整图重绘工作流](workflows/whole-image-redraw.md)
- 实验记录目录：`experiments/whole-redraw/`

## 文件职责

- `SKILL.md`：唯一的任务路由和输出协议。
- `CHANGELOG.md`：版本变化记录。
- `references/`：模型、提示词、风格、参考编辑、排错和原始手册。
- `workflows/`：RPG CG、立绘、表情、参考图、诊断、实验流程。
- `gpt/`：第三类。用户自己操作网页 GPT 的改图、差分与杂项辅助。
- `characters/`：角色档案模板、伊蕾娜/妮诺草案与莉迪娅项目候选方向。
- `experiments/`：实验 CSV、案例模板和经验晋升规则。
- `evals/`：固定测试用例、评分标准和测试结果。
- `assets/`：交付模板和提示词记录卡。
- `scripts/validate_skill.py`：静态验证脚本。
- `scripts/sync_skill.py`：冲突安全的双向同步。
- `scripts/save_experiment.py`：创建实验编号、CSV、案例和提示词记录。
- `scripts/test_sync_safety.py`：临时仓库同步安全测试。

## 更新

1. 先备份当前 `pixai-master/`。
2. 用新版本覆盖同名文件。
3. 保留 `experiments/`、`characters/` 中用户自己的记录。
4. 更新 `VERSION`。
5. 运行 skill 结构校验。
6. 重新运行 `evals/test-cases.md` 的代表性用例。

## 静态验证

```text
python scripts/validate_skill.py
```

脚本会检查：

- 必要文件是否齐全
- `SKILL.md` 名称和描述
- `agents/openai.yaml` 元数据
- `VERSION` 是否为 `0.1.10`
- 实验 CSV 表头
- 原始手册校验和
- Markdown 相对链接
- 是否出现机器专属绝对路径
- 参考图用途是否为动态规则

## v0.1.10 变化

- 修正 Tsubaki.3 面板事实：`M/L/XL` 是**品质档**不是尺寸，尺寸由长宽比决定并支持自定义。旧的「16:9 分辨率 M 1280×720」一类写法作废。
- 补充 2026-10-23 截图证据：竖版长宽比 3:5、1:1、9:16、3:4；与横版那组互为翻转，另有 2 个图标未识别（疑似横竖切换 `[H]`）。
- 交付规则升级：每次给提示词必须同时给出**长宽比 + 具体像素尺寸 + 品质档**三项。
- 同步修正 [角色立绘工作流](workflows/character-portrait.md) 与 [伊蕾娜档案](characters/elaina.md) 里把品质档写成尺寸的偏好描述。
- 详见 [Tsubaki.3 使用指南](references/tsubaki3.md)。

## v0.1.9 变化

- 内容按三类重组，`SKILL.md` 与 `README.md` 都加了「三类分工」表：一类 PixAI 本体、二类像素工艺、三类 GPT 辅助。
- 新增 `gpt/` 目录，把原先寄生在像素栏目里的网页 GPT 规则独立成一类：
  - [GPT 辅助经验](gpt/README.md)：分工判据，以及为什么不并进 PixAI 工作流。
  - [图片改图与差分](gpt/image-edit.md)：只写处境不写五官、指令长度、改图与重画的五条判据、旋钮可靠性表、差分链漂移、失败台账。
  - [非图片辅助](gpt/assist.md)：结构梳理、交叉审查、翻译与脚本；没验证的标 `[待验证]`。
- 原「像素小人与 GPT 网页辅助」拆成两节：像素部分留在类二，网页 GPT 的通用规则移入类三，不再暗示 GPT 属于像素专属。
- 本轮只新增文件与改索引，没有移动任何既有文件，原有相对链接未变。

## v0.1.1 变化

- `@image1/@image2/@image3` 改为动态职责，必须由用户指定，不再固定分配。
- RPG CG 不再默认黄昏、夜景或浅景深；光线、时段、镜头和景深由剧情目标决定。
- 角色档案增加模型、模式、提示词版本、项目状态、动态参考图索引和关联实验案例。
- 新增 `scripts/validate_skill.py` 静态验证脚本。
- 新增 `CHANGELOG.md`。
- 重新生成 v0.1.1 可迁移 ZIP。

## v0.1.2 变化

- 新增 [Haruka v2 基本使用指南](references/haruka-v2.md)。
- 补充标签提示词、单张底图与强度、SDXL LoRA、Offset、Rescale CFG、细节增强和高清的区别。
- 明确 Haruka v2 不使用 `@imageN` 多参考语法。

## v0.1.3 变化

- 新增 [Tsubaki.3 使用指南](references/tsubaki3.md)。
- 补充提示词格式、当前面板边界、LoRA 兼容性、画师标签、`@图片` 引用和实验顺序。
- 将伊蕾娜草原飞行 CG 作为项目记录写入角色档案，不上升为角色通用设定。
- 增加 Tsubaki.3 回归测试：LoRA 兼容、画师标签、提示词助手语义和未知面板。

## v0.1.4 变化

- 新增 [整图重绘参考](references/whole-image-redraw.md) 和 [整图重绘工作流](workflows/whole-image-redraw.md)。
- 明确区分 PixAI 画布整图重绘、Tsubaki.3 `@图片` 和 Haruka v2 Img2Img。
- 保留 `[UI]/[OBS]/[HEURISTIC]/[UNKNOWN]` 证据等级。
- 新增 `experiments/whole-redraw/` 独立实验记录目录。

## v0.1.6 变化

- [莉迪娅当前档案](characters/lydia.md)：用户已满意最终一轮画风，第 1 张为继续制作的优先候选，尚未定稿。
- [满意的双参考案例](experiments/cases/PX-20261019-LYDIA-STYLE-APPROVED.md)：完整保留当轮英文交付稿、图号职责、推荐设置与实际未知参数。
- [后续探索回顾](experiments/cases/PX-20261019-LYDIA-LATE-REVIEW.md)：保留过度简化、肢体缺失和放弃公共 LoRA 的过程，不虚构因果。
- [伊蕾娜画风来源](experiments/cases/PX-20261019-ELAINA-STYLE-SOURCE.md)：保存用户找回的原始提示词、思考姿势原稿与助手改写稿。
- 精细线稿、柔和赛璐璐与服装细节可并存；裁切与头部显示尺寸需要可比。单批用户认可不等于可稳定复现。
- 未自动上传图片或合并 main；使用 Git 工作副本继续同步。

## v0.1.5 变化（此前阶段记录）

- [莉迪娅候选档案](characters/lydia.md)：记录用户选图方向、实际确认的 Haruka 参数和仍待验证的迁移目标。
- [跨角色画风一致性](workflows/style-consistency.md)：区分角色设计与绘制标准，分别检查身份保留和画风接近。
- [默认负面词偏好](references/negative-prompt-defaults.md)：合并完整默认与补充词、交付前处理冲突。
- 探索可无底图随机多次取样，验证轮再控制变量；已收录造型回顾、认可基线、首轮迁移观察及待试方案四条记录。
- 当时新的迁移方案没有结果；该阶段未确认成功。后续满意结果另列于 v0.1.6，不覆盖旧实验状态。检查结果见 [回归走查](evals/lydia-regression.md)。

## 回滚

保留上一版本的完整 ZIP。需要回滚时，删除/移走当前 `pixai-master/`，解压上一版 ZIP，确认 `$pixai-master` 能被发现。

## 跨电脑迁移

- 使用完整 Git 工作副本，或与 VERSION 对应的已验证迁移 ZIP；本轮没有生成 v0.1.6 ZIP。
- ZIP 内只有一个顶层 `pixai-master/` 文件夹。
- 所有 Skill 内引用使用相对路径。
- 不包含账号、令牌、私人图片或绝对机器路径。
- 角色参考图、生成图和大型素材单独存放，按相对路径记录。

## 已知限制

- 未接入 PixAI 网站自动操作。
- 未调用未验证的 PixAI API。
- v0.1.1 的 TC-01、TC-02、TC-04 独立会话测试未执行：当前环境的子会话没有收到测试任务载荷，相关文件已标记“未执行”。
- 真实出图效果仍需用户实际 PixAI 结果验证；文本测试不等同于视觉成功。
- 伊蕾娜与妮诺档案是草案，未确认信息保留“待确认”。

像素栏目补充：[惊讶符号与简单NPC经验](experiments/cases/PX-20261023-PIXEL-EMOTES-NPCS.md)，流程和完整模板沿用类二入口。
