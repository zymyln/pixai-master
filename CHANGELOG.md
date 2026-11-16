# Changelog

## 0.1.14 - 2026-11-16

- **三段式 16:9 横版剧情 CG 工业流实证归档（`PX-20261116-THREE-STAGE-CG-PIPELINE`）**：完成伊蕾娜高空乘扫帚“忧郁离去” 16:9 CG 实战全流程沉淀，确立 `Tsubaki.3 Flash XL 打底 → GPT 单轮精修 → Tsubaki.3 单挂 @image1 + 画师串洗画风` 三段式管线，在保留构图与动作的同时彻底剥离 GPT 厚重线条感。
- **非对称手部 `PRESERVE` 锚点规则**：针对 `@image1` 重绘时容易将“右手后撑扫帚、左手轻搭膝上”漂移回“双手搭膝前”的问题，确立必须在 `PRESERVE` 中拆解写死左右手各自落点的写法。
- **新收录画师与避坑记录**：
  - 在 `references/style-and-lora.md` 补充 `artist: mochizuki_shiina`（高饱和商业手游 CG 光感、手部姿势保真极高）与 `artist: rella`（高空氛围感强，但 `1.1` 权重会拉偏伊蕾娜原作脸型）。
  - 在 `workflows/rpg-story-cg.md` 固化三段式横版 CG 规范、禁止双同主体 `@image` 互撞、以及远景 CG 慎用市集 `Portrait` Recipe 的避坑结论。

## 0.1.13 - 2026-11-11

- **画师串（Artist Strings）系统化实机测评与成图归档**：在 `Tsubaki.3 Flash` 架构下单变量深度测评 5 大热门画师串，完成 5 份实操案卷归档，同步随附提示词与成图证据（`experiments/evidence/`）。
- **`artist: mika pikazo`（波普街头撞色）**：归档 `PX-20261111-ARTIST-MIKA-PIKAZO`。实机验证了极端高饱和波普艺术、多色层级虹膜与街头机能贴纸的极强响应；结合星铁银狼实机测试，沉淀了 DiT.3 架构注意力雪崩效应（固定种子删词导致全局姿势突变，文生图需随机种子重抽或使用画布涂抹修图）。
- **`artist: sincos`（怀旧校园空气感）**：归档 `PX-20261111-ARTIST-SINCOS`。复盘了基础站姿容易被底模收敛为呆滞 90 度纯侧面立正站姿的病因，确立破局法则：必须注入靠窗回眸动态叙事与黄昏斜射逆光切割，并适度拉高权重至 1.15。
- **`artist: rouka (akatyann)` 与 `artist: azuru`（萌系与官方原案融合）**：归档 `PX-20261111-ARTIST-ROUKA-AZURU`。确立 Danbooru 权威标准消歧义标签为 `artist: rouka (akatyann)`；针对摘掉魔女帽后角色脸型被 Rouka 幼态化圆脸洗脑的问题，沉淀了“三大发型硬锚点法则”（呆毛 `ahoge` + 鬓角细麻花辫 `two thin braided sidelocks` + 尖下巴 `sharp chin`）与主客画师配比法则（官方原案 Azure 1.0 : 客席萌系 Rouka 0.8）。
- **`artist: kantoku`（老式经典 Galgame）**：归档 `PX-20261111-ARTIST-KANTOKU`。实机验证监督三大招牌灵魂要素：红黑苏格兰格纹百褶裙、树荫斑驳光影空气感、以及一只脚微翘乐福鞋轻悬脚尖（`one foot slightly raised with one shoe loosely dangling from her foot`）的松弛日常感。
- **`artist: jyt`（二次元绝缘体 / 壁纸级唯美画风）**：归档 `PX-20261111-ARTIST-JYT`。实机验证该画师在 Tsubaki.3 Flash 下清爽通透的糖果色调（Candy palette）、晶莹棉花糖发丝光感与手持冰饮的元气青春感，达到 Wallpaper Engine 热门动态壁纸水准。
- **扩展手册指南**：在 `references/style-and-lora.md` 建立「Tsubaki.3 已验证热门画师档案库」与「DiT.3 架构画师串实战两大铁律（注意力雪崩与三大发型硬锚点法则）」。

## 0.1.12 - 2026-11-10

- **三案联合总结与工业化方法论整合**：联合归档长夜月透视手势初测（`PX-20261109-EVERNIGHT-AES-STYLEMIX`）、黄泉风格纯化与虚无情绪实测（`PX-20261110-ACHERON-AES-STYLEMIX-SOLITUDE`）以及长夜月双 LoRA 水晶眼眸特化实测（`PX-20261110-EVERNIGHT-DUAL-LORA-EYES`），沉淀 DiT.3 风格 LoRA 实战三大法则。
- **纯化风格的提示词减法原则**：在强风格 LoRA（如 `aes_Stylemix`）任务中，实测证实应彻底删除底模关联的游戏商业画风词（如 `honkai star rail art, honkai star rail game cg`），仅保留角色本体标签与特征词，避免商业平滑与手绘草线注意力冲突，让 LoRA 发挥 100% 艺术张力。
- **双 LoRA 堆叠黄金配比（0.7 + 0.4）**：实测收录 Toki 训练的眼部特化 LoRA `Beautiful Eyes - Anime / Douyin Eyes, Eye enhancement`（DiT.3/DiT.2/XL，591万使用，触发词 `anime eyes, douyin eyes, detailed eyes, high detail eyes, multicolored iris, detailed iris, full lashes, dark lashes,`）；确立「主画风 LoRA 0.7 + 局部特化 Detailer 0.4」黄金配比，在完全不污染手绘草线骨架的前提下，实现眼眸水晶折射光感与多层虹膜质变飞跃。
- **验证 Tsubaki.3 Flash 效能**：实机验证 Flash 模型在承载复杂多 LoRA 与 864×1152 纵向构图下的极速出图与高精解剖保真度。
- **高难度情绪与发丝遮眼模板**：确立微风发丝自然遮蔽单眼（`hair over one eye, single eye visible`）、微仰下颌与清冷虚无空茫眼神描述，配合锁骨/领口低张力手部接触点锚定。

## 0.1.11 - 2026-11-09

- 实测收录 Pyxis 训练的顶流手绘草线 LoRA `aes_Stylemix`（DiT.3 / XL，触发词 `sketchy linework,`）。
- 确立高难度镜头前伸透视（短缩法）手势描述模板：`foreshortened perspective, palm facing up, five slender fingers naturally spread and softly curved, hovering intimately as if about to cup the viewer's face`，完美解决近镜头手部崩坏并实现手心朝上五指分明。
- 归档星铁长夜月半身照实验案卷（`PX-20261109-EVERNIGHT-AES-STYLEMIX`），验证了进攻魅惑神态、二重影赛璐璐与手绘草线风格的高水准融合。

## 0.1.11 - 2026-11-07

- 实测收录两款基于 100 张官方图训练的 DiT.3 原生风格 LoRA：`Honkai : Star Rail Eidolon screen illustration Style`（暗调电影感/星魂特化，0.8 权重）与 `Honkai : Star Rail Art`（明亮官方游戏 CG，0.8 权重）。
- 确立二次元工业级二重影指令：`cel shading, two shadow layers, hard-edged shadows, primary shadow and secondary shadow, crisp shadow edges, Thin line drawing, please make the inner line thin`，有效消除 AI 发灰发脏感。
- 引入结构化分段语法：针对 Tsubaki.3/DiT 架构，采用 `Character Pose:`、`Background Environment:`、`Camera Shot:` 分块，显著降低注意力串位与属性污染。
- 确立肢体与手部“物理接触点锚定”法则，解决多余肢体与悬空手问题。
- 探索坐姿与中远景室内场景边界：收录银狼沙发坐姿二郎腿实验（`PX-20261107-HSR-DIT3-LORA-SILVERWOLF`），明晰角色立绘向 LoRA 缺乏写实家具训练数据的短板，沉淀机位锁定（cowboy shot + 水平平视）与中远景双 LoRA 降权（0.6 权重 + Detailer 0.4）解决方案。

## 0.1.11 - 2026-10-23

- 类二像素工艺补情绪动作、独立符号、NPC最小需求、柜台遮挡和尺寸对照；追加完整惊讶/NPC/擦杯模板。
- 记录实际四向接入、轻微抖动接受、呼吸未采用、惊讶试接、旅馆老板候选和面包店老板取消递物；本地与入库边界明确。
- 重影诊断补alpha分布与清帧检查，不以半透明计数单独归因；不改变类一或类三既有流程。

## 0.1.10 - 2026-10-23

- 修正 Tsubaki.3 面板事实：用户纠正“M 代表品质，不会顶下尺寸；尺寸是上面几个，还可以自定义”。`M/L/XL` 是品质档，不是尺寸或分辨率档位；尺寸由长宽比决定并支持自定义。
- `references/tsubaki3.md` 新增「2026-10-23 修正」小节，并把原「16:9 分辨率 M 1280×720；L 1632×912；XL 1888×1056」拆成「尺寸」与「品质档」两行；常见错误表与待验证清单同步补充。
- 补充竖版长宽比证据：3:5、1:1、9:16、3:4；两组数值与横版组互为翻转，另有 2 个图标未识别（疑似横竖切换 `[H]`）。
- 交付规则升级：每次给提示词必须同时给出长宽比、具体像素尺寸和品质档三项。写入 `SKILL.md` 硬约束与标准输出第 5 条。
- 修正 `workflows/character-portrait.md` 与 `characters/elaina.md` 中把品质档写成尺寸的偏好描述。
- VERSION 与校验脚本同步到 0.1.10。

## 0.1.9 - 2026-10-22

- 内容按三类重组：一类 PixAI 本体、二类像素工艺、三类 GPT 辅助。SKILL.md 与 README 都加了「三类分工」表与边界判据。
- 新增 `gpt/`：`README.md` 讲分工判据与为何不并进 PixAI 工作流；`image-edit.md` 收网页 GPT 改图与差分的判据（只写处境、指令长度、改图与重画五条判据、旋钮可靠性、差分链漂移、失败台账）；`assist.md` 收非图片辅助，未验证项标 `[待验证]`。
- 原「像素小人与 GPT 网页辅助」拆成两节，网页 GPT 的通用规则移出像素栏目，不再暗示它属于像素专属。
- 本轮只新增文件与改索引，未移动既有文件，相对链接不变。VERSION 与校验脚本同步到 0.1.9。

## 0.1.8 - 2026-10-22

- 新增独立像素小人栏目：PixAI与用户网页GPT协作、完整提示词、Perfect Pixel和Aseprite流程。
- 收录伊蕾娜四向/行走案例，区分已认可、预览、未接入，记录重绘抠图、裁切误判、串格、网格和动画对齐边界。
- 提供可复用完整静止/行走/去背景模板；保留旧工作流与用户素材隐私，不把局部规格当通用规范。

## 0.1.7 - 2026-10-22

- 整理自训 Haruka LoRA 观察、警戒/沉思及平静选图、惊讶失败与 GPT 候选来源；未知参数不补填，未执行提示词不算成果。
- 更新莉迪娅当前状态与表情工作流，保留历史记录；单次经验不晋升为通用成功规律。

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
