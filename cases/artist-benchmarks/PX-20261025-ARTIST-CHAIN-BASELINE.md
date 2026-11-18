# PX-20261025 · 画师串对照实验：基线（Tsubaki.3，无 LoRA 无画师串）

状态：**基线已出，待补 seed**。

## 目的

为画师串 A/B 测评建立对照组。之后所有加画师串的轮次都用**同一 seed + 同一提示词**重跑，差异才能归因到画师串本身。

## 基线设置

- 模型：Tsubaki.3；无 LoRA、无 Recipe、无画师串、无参考图，纯文生图
- 长宽比：3:4（1200×1600）；品质档：M；张数 x4（批内同 seed）
- seed：**717503970674696**（用户 2026-10-25 提供，x4 批内共享）

## 基线提示词（定稿，后续轮次除画师串外一字不动）

```text
Refined Japanese fantasy anime illustration, delicate clean linework, soft cel shading, quiet indoor scene.

A half-body side-view portrait of Elaina from Majo no Tabitabi, a young witch with long silver-white hair and violet eyes, wearing a white blouse with a neck ribbon. She stands at a wooden-framed window in three-quarter side profile, facing the window. One hand rests gently on the windowsill. She looks out of the window with a small, calm, contented smile, her expression relaxed and unhurried.

Soft natural daylight comes through the window from outside, gently lighting the side of her face, her hair edge and her hand on the sill, while the room behind her stays in soft shadow. The window frame is dark warm wood; outside the glass is a bright, softly blurred townscape. Shallow depth of field keeps the focus on her profile.

Single character. No hat. No other people. No text. No speech bubble. No UI frame. Clean and simple composition with one visual center: her smiling profile by the window.
```

## 基线结果

- 返图：`evidence/PX-20261025-baseline-grid-tsubaki3.jpg`（x4 四宫格）
- 判据核对：侧视角 ✓ / 一手扶窗沿 ✓ / 半身 ✓ / 无帽 ✓ / 平静小微笑 ✓ / 单一视觉中心 ✓
- **选 r2**（左起第二张）：侧脸轮廓最清楚、窗沿与手的结构最稳
- 风格观察：典型的「通用 AI 动漫感」——光滑、柔雾、发色偏淡紫。**这正是画师串要打破的东西**，作为对照非常理想。

## 后续轮次计划（每轮只加一个变量，其余与此基线完全一致）

| 轮 | 变量 | 写法 |
|---|---|---|
| A1 | 画师串·azuru | `(artist: azuru)` 放提示词最前 |
| A2 | 画师串·azure | `(artist: azure)` |
| A3+ | A 级清单抽测 | 如 `(artist: yoneyama mai)` |

评价维度：线条粗细、阴影边缘、整体配色、脸型与眼睛比例、发色是否仍偏蓝紫。每轮换 2~3 个 seed 复验后才能下结论。

---

## A1 轮结果：(artist: azuru)（2026-10-25）

- 返图：`evidence/PX-20261025-A1-azuru-grid-tsubaki3.jpg`；seed 717503970674696 锁定，提示词仅最前加 `(artist: azuru)`，其余与基线一字不差。
- **构图骨架与基线一致**（seed 锁定生效），对比全部落在画法层——归因条件成立。

### 对照基线（r2）逐维

| 维度 | 基线 | A1 | 判读 |
|---|---|---|---|
| 线条 | 软雾、边界弱 | 明显更清晰，轮廓线立得住 | ✓ 向手绘方向走 |
| 阴影边缘 | 连续柔渐变 | 更接近色块/平涂，边缘有形 | ✓ あずーる平涂特征方向 |
| 配色 | 发色淡蓝紫、整体雾 | 头发更白更暖、整体更清亮 | ✓ 基线的「蓝紫漂色」被拉回 |
| 脸型眼比 | 通用柔 | 眼形更利落，紫瞳高光更明确 | ✓ 无崩坏 |
| 背景 | 糊 | 木框边缘、窗外镇景都更实 | ✓ |

### 结论

**`azuru` 被模型识别，且方向正确**（平涂淡彩、清亮白发的原作画师特征），权重 1.0 无崩坏。四张里 r2 仍最稳（侧脸/手/窗沿），与基线选图一致。

### 边界与下一步

- 单 seed 结论，按方法论**还需换 1~2 个 seed 复验**才能升为确认级；
- A2 轮：`(artist: azure)` 同 seed——验证拼写别名是否也通（一次廉价实验补全拼写问题）；
- A3 轮方向：画师串混合（如 azuru + yoneyama mai），以及逐位权重在 Tsubaki.3 是否生效。

---

## A2 轮结果：(artist: azure)（2026-10-25）

- 返图：`evidence/PX-20261025-A2-azure-grid-tsubaki3.jpg`；同 seed 717503970674696，仅画师串换成 `(artist: azure)`。
- **判读：走分支 1——`azure` 与 `azuru` 同效。** A2 与 A1 的画风变化方向、幅度肉眼不可辨（同为清亮白发、平涂化阴影、清晰线稿），与基线差异同样明显；无「认错人」迹象（脸/构图/配色都正常）。
- 解读：`azure` 是 `azuru` 的别名映射（或两者命中同一画师向量）。
- **实用结论：两拼写皆可用，记录保留 `azuru` 为规范写法**（Danbooru 正式 tag，跨模型迁移时最稳）。
- 拼写问题就此关闭。下一优先级：A3 画师串混合 + 逐位权重验证；用户将提供外部案例补充 B 级候选。

---

## A3-① 轮结果：双串等权 azuru + yoneyama mai（2026-10-25）

- 返图：`evidence/PX-20261025-A3a-dual-equal-grid-tsubaki3.jpg`；同 seed，画师串 `(artist: azuru), (artist: yoneyama mai)`。
- **混合成立，两位都被识别。** 对照 A1（azuru 单串）：
  - 头发/衣服的层次变多，灰紫色调与体积感上升（mai 的重色块方向进入）；
  - 窗框、窗外镇景细节密度明显提高（mai 善背景的特征）；
  - あずーる的淡彩基底还在——整体仍清亮、白发未走深；
  - 脸稳定无崩，眼比保持利落。
- 判读：等权下混合结果**偏 mai 的 shading + azuru 的底色**，符合「排前权重大」的社区经验（azuru 在前守住基调）。
- 风险观察：双串没有出现预想中最常见的「脸被拉扯」，这两位相性良好。

---

## A3-② 轮结果：(artist: azuru), (,artist:yoneyama mai:2)（2026-10-25）

- 返图：`evidence/PX-20261025-A3b-mai2-grid-tsubaki3.jpg`；同 seed，画师串在 A3-① 基础上给 mai 加权重 2（B站案例原写法 `(,artist:...:2)`）。
- **逐位权重在 Tsubaki.3 生效**：对照 A3-①（1.0/1.0），mai 加到 2 后光影对比更强、头发层次与细节密度再上一档、窗外建筑更实——mai 方向的**可感知增量**，且未压穿画面（azuru 底色与清亮白发仍在）、脸无崩。
- 附带结论：`(,artist:...:2)` 括号内逗号开头的怪写法**没有阻断解析**，权重吃进去了（规范写法 `(artist: xxx:2)` 是否等效，留一条对照轮即可，不影响实用）。
- 修正记录：本节初稿曾被误标为「A4 十连串」——实际用户跑的是 A3-②；十连串（花火案例原串整体上台）尚未实测，仍是待办。
- 本日阶梯（同 seed 同提示词，只动画师串）：
  1. 基线＝通用 AI 动漫感（光滑发雾、无主风格）；
  2. A1 azuru＝平涂淡彩、清亮白发、线条立起来；
  3. A3-① 双串等权＝azuru 底色 + mai 的层次与背景细节；
  4. A3-② mai 权重 2＝向 mai 官图感再推一档，细节最厚。
- 待办：A4 十连串上台；权重对照轮（规范写法）；换 seed 复验。

---

## A5 轮结果：十连串 + 案例风格块（2026-10-25，人像实验收官）

- 返图：`evidence/PX-20261025-A5-chain-plus-styleblock-grid-tsubaki3.jpg`；同 seed，十连串 + 案例风格 tag 块（Hyper-detailed... official game event CG...）替换自家风格前缀。
- 结果：暖调阳光、光斑氛围、衣料与窗框渲染密度显著上探，整体向案例的官图感靠拢；脸稳。
- **用户裁定：效果显著，不必再死磕这张/这个 seed，人像实验收官。** 转向横幅（16:9）游戏 CG 生成探究。
- 本日人像实验总账（同 seed 台）：基线 → A1 azuru → A3-① 双串等权 → A3-② mai:2 → A5 十连+风格块。五条画风路线可复现；azuru/azure 双拼写、逐位权重生效、`(,` 写法可用均已验证。

---

## Lydia @image 参考图实验（R1 系列，2026-10-25）

背景：测「@image 参考图 × 画师串」共存前，先做无串基线。参考图＝`lydia_standing_angry.png`（仓库无莉迪娅 CG，用立绘顶）；鞋子按企划 v0.12 补「棕系带短靴」（参考图无鞋）。

### R1（3:4 平视）→ 作者判：构图平庸，像设定图 → R1b 设计（9:16+低仰角+跺脚）→ 作者否决跺脚 → R1c 设计（俯拍）→ 作者纠正方向 → **R1d：低机位仰拍、她低头俯视镜头**

### R1d 结果（evidence/PX-20261025-R1d-lydia-lowangle-grid.jpg）

- **做到了**：低机位仰拍成立（靴子近景变大、透视压迫感有了）；参考保真依旧稳（人设/服装/黑裤袜/棕靴全对）；双脚分开站稳、抱臂全执行。
- **没做到**：①「低头瞪镜头」的眼神——四张的脸基本还是平视正面，模型默认把脸画成正对镜头，俯视关系只在身体透视上、没落到脸上；②r1 头顶几乎裁切；③嫌弃感强度不稳（r4 最好，皱眉可见）。
- **作者结论：构图仍是难点。**

### 已定位的技法缺口（下一发 R1e 的两个修正）

1. **「居高临下瞪」的正确画法＝头前倾压低 + 下巴收 + 眼睛从刘海下方向上瞪**——R1d 只写了 chin lowered，模型把脸画回了平视；必须把「头」和「眼」分开指令；
2. 头顶留白写死：`clear space above her head`。

### R1e 结果与转向（2026-10-25）

- 返图：`evidence/PX-20261025-R1e-lydia-lowangle-grid.jpg`。头顶留白 ✓、嫌弃表情 ✓、透视略有——但「拉不开」：机位没敢贴地（灭点停在腰部）、脸仍是水平正对、瞪视关系没有落到脸上。
- **结论（重要）：纯文字指挥镜头语言已到天花板**——模型对稀有机位/头部三维朝向会向训练均值回归。文字管「有什么」，管不住「怎么拍」。
- 作者决策：放弃全身仰拍，转**半身面对面 POV**——她微微向上瞪着对面的人（机位=对面人的视角，略高于她视线）。这是模型舒适区，「微微向上瞪」是文字可执行幅度。
- R1g 设计：半身、3:4、@image1 人物+画风、无画师串基线 → 之后同构图加画师串，回到「@image × 画师串共存」主实验。

### R1h 结果：叉腰版胜出（2026-10-25）

- 返图：`evidence/PX-20261025-R1h-lydia-akimbo-grid-tsubaki3.jpg`。作者判定：**叉腰版模型明显理解了，画得更好更对**。
- 结论：姿势词的可执行度差异巨大——`arms crossed`（抱臂）模型执行了但姿态发僵，`hands on hips with elbows out`（叉腰）训练数据充足、结构锚点明确（手有明确放置点），模型理解到位、气场自然。**给姿势指令时优先选训练数据里高频、结构明确的姿势。**
- 参考保真持续稳定；嫌弃瞪视表情延续在线。
- 下一步：R1i 方图负空间构图（人物右置+走廊纵深）把叉腰姿势装进去 → 构图过关后锁 seed 加画师串（R2 共存实验）。

---

## R1i 失败 + 新基线确立（2026-10-25 08:57）

- **R1i（方图负空间）被作者否定**：「太垃圾」。教训：作者要的是**人物撑满画面但不挤**，不是留白——「挤」的解法在姿势/角度/镜头关系，不在负空间。负空间方向作废。
- **作者自跑出新基线**（screenshot 存档 `evidence/PX-20261025-R2-base-flash-akimbo-panel.jpg`）：
  - 模型：**Tsubaki.3 Flash v1**（注意：不是此前验证 azuru 等用的常规 Tsubaki.3——是变体，验证结论是否迁移待观察）
  - 使用了**提示词助手改写**后的提示词（非我们原文！改写版开头 "A half-body shot from the waist up of the character from image1 in a softly blurred, warm-toned indoor setting. Shot from..."，全文待作者从「查看全部」复制）
  - 尺寸 864×1152（3:4）；seed **3575434250494858**；结果=腰上叉腰、低头微瞪的莉迪亚，作者满意，**以此为 R2 基座**
- R2 计划：改写后提示词全文 + 最前加 `(artist: mochizuki_shiina)` + 同 seed 重跑——验证「@image × 画师串共存」。
- 风险标注：Flash 变体 + 助手改写提示词，两个新变量都在基座里；A/B 时两者原样保留即可，但结论只对「Flash + 此改写提示词」负责。

---

## 重要修正（2026-10-25 09:11，作者澄清）

1. **此前所有轮次（基线/A1~A5/B1/B2）用的模型一直是 Tsubaki.3 Flash**，不是常规 Tsubaki.3——案卷里的模型标注全部按 Flash 修正。结论继续有效，但归属改为「Flash 上验证」。
2. **提示词助手每次都在自动改写**——我们写的原文从未直出。A/B 对照依然成立（两边走同一改写管线），但「实际执行的 prompt」≠本文。案卷里的提示词按「送入改写管的原文」理解。
3. R2 实验按作者指示执行：R1h 叉腰原文 + 最前加 `(artist: mochizuki_shiina)` + seed 3575434250494858 + Flash + 864×1152——主问题：画师串能否与 @image 共同生效、是否会破坏参考图保真。

---

## R2 轮结果：@image × 画师串 共存成立（2026-10-25 09:14，主实验结题）

- 返图：`evidence/PX-20261025-R2-mochizuki-refpluschain-grid-flash.jpg`；R1h 叉腰原文 + `(artist: mochizuki_shiina)` 前置，同 seed 同参数同参考图。
- **判读：效果十分显著——共存成立。**
  - 画师串生效：画风被 mochizuki_shiina 明显拉动（渲染更厚、发丝细节与透光感、眼部高光更精致、整体暖调官图感）；
  - **人设保真未破**：红发绿眼、白衬衫棕领结棕腰封深青裙全部保住，叉腰构图与镜头不动；
  - 同 seed 对照干净，归因无歧义。
- **结题结论（主问题回答）**：Tsubaki.3 Flash 上，**@image 参考图与画师串可以共同生效**——参考图锁人物身份，画师串调画风，二者分工成立。
- 至此标准管线定型：**参考图锁人物 → 画师串调风格 → seed 锁构图**，三件套可自由组合。
- 实验台账：基线/A1 azuru/A2 azure/A3-①② 双串与权重/A5 十连+风格块/B1 夜景横幅/B2 极简/R 系列 @image 实验——全部存 evidence。

### R2b 附测：(artist: azuru) + @image（2026-10-25 09:18）

- 返图：`evidence/PX-20261025-R2b-azuru-refpluschain-flash.png`；与 R2 同 seed 同提示词，仅画师串换成 azuru。
- 结果：共存再次成立——人设/服装/构图不动，画风被 azuru 拉向**更平的赛璐璐、更干净的线、更简的渲染**，与 mochizuki 版（更厚更柔的官图渲染）形成鲜明同轴对照。
- 价值：同一张固定台上，**换一个画师串=换一种成品画风**，人物不动——「画风转向盘」实锤；azuru 在 @image 场景下也复现了 A1 的平涂特征（第二次验证）。
