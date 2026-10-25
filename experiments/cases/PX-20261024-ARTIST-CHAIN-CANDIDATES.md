# 画师串候选清单（2026-10-24 调研整理）

用途：Tsubaki 系模型（Tsubaki.3 / Tsubaki.2 / Tsubaki v1.1）的 `artist:` 画师串选型。
证据分级：**A＝多源互证，可直接用**；**B＝社区单例实证（带权重）**；**C＝旧模型实例，新模型待测**；**D＝候选，未验证**。
规则不变：语法支持 ≠ 模型认识该画师；每次只换一位画师或一个权重；固定 seed 四格对照，换 2~3 个 seed 复验。

---

## A 级 · 多源互证（可直接起手）

| 画师 | 写法 | 证据 |
|---|---|---|
| 米山舞 | `artist: yoneyama mai`（亦见 `artist: yoneyama_mai`、`artstyle: Yoneyama Mai` 都出过图） | 本 skill 来源手册记录 ＋ Tsubaki.3 参考 ＋ DiT.2 社区出图实例，三源互证 |
| mika pikazo | `artist: mika pikazo` | 本 skill 来源手册（Tsubaki.3 示例串成员） |
| 92M | `artist: 92M` | 本 skill 来源手册（Tsubaki.3 示例串成员） |
| nanoka-san | `artist: nanoka-san` | 本 skill 来源手册（Tsubaki.3 示例串成员） |
| mochizuki_shiina | `artist: mochizuki_shiina` | Tsubaki.3 官方 showcase Round 3 点名实际使用 |
| amazuyu_tatsuki / kawata_hisashi / mitsumi_misato | `(Artist: amazuyu_tatsuki, artist: kawata_hisashi, artist: mitsumi_misato)` | Tsubaki.3 官方展示作品 prompt（括号组写法实证） |

## B 级 · Tsubaki.2/DiT.2 社区实例（带权重的真实活例）

同一张 Tsubaki.2 作品的 7 连串，证明「带权重语法」在 DiT.2 真实可跑：

```text
(artist:ressec:1.7),(artist:nixeu),(artist:asano_(kazusasn):0.8),(artist:shei99:1.1),(artist:sowb:0.8),(artist:kim_eb:0.8),(Artist:kazuho iwamoto:0.7)
```

要点：无权重＝1.0；`Artist` 首字母大写可识别；1.7 超官方建议上限（0.5~1.5）仍能跑，但属冒险值。
这七位在 Tsubaki.3 上未单独验证，移用需重测。

## C 级 · Tsubaki v1.1（DiT.1）实例——Tsubaki.3 上待测

| 画师 | 写法 | 备注 |
|---|---|---|
| ratatatat74 | `(((artist:Ratatatat74)))` | Danbooru 大 tag；三重括号出图实例 |
| ppolar | `(((artist:Ppolar)))` | 同上 |

## D 级 · 本项目目标候选（未验证，优先测）

| 画师 | 候选拼写 | 现状 |
|---|---|---|
| あずーる（魔女之旅原作画师） | **`azuru`（第一候选）**、`azure`（第二候选） | 2026-10-24 查证：Danbooru《魔女之旅》词条原文 "illustrated by **Azuru**"——Danbooru 正式 tag 是 azuru。仍需 Tsubaki.3 四格对照实测；两拼写一次只测一个 |

## 使用建议

1. 起手组串从 A 级挑：一位定基调（如 yoneyama mai），再混 1~2 位调细节；
2. 练权重用 B 级那套写法在 Tsubaki.2 上试，Tsubaki.3 的逐位权重社区尚存疑，先小成本验证；
3. `azuru` 的测试就是本项目「贴回魔女之旅画风」的关键实验：固定 seed，①无串对照 ②`(artist: azuru)` ③`(artist: azure)`，四格留档；
4. 每测一个往本文件追加一行结果（画师/写法/模型/seed/结论/日期），测过的才算数。

---

## 2026-10-25 补充：B 站流萤换装秀案例（Tsubaki.3 十连串实证）

来源：bilibili opus 1261294262623928326（2026-10-20，《PixAI 流萤换装秀》，17 组换装 prompt 共用一串）。

```text
artist:tarou2,artist:toma (toma50),artist:luicent,artist:ushikani kassen,artist:hintobento, artist: konya_karasue, artist: modare, artist: nanoka-san,(,artist:yoneyama mai:2),(,artist:rella:1.2)
```

- **逐位权重在 Tsubaki.3 实际被使用**：`(,artist:yoneyama mai:2)` 权重 2、`(,artist:rella:1.2)` 权重 1.2——巴哈帖的「Tsubaki.3 权重存疑」被此案例推翻至少到「社区在用」级别；待我们自己的同 seed 对照复验。
- 特殊写法：括号内以逗号开头 `(,artist:...:w)`——是否必要未知，可能是作者习惯，实测时按原样与规范写法各试一次。
- nanoka-san 与 yoneyama mai 都在本案卷 A 级清单里，本案例是第三方交叉印证。
- 新增 B 级候选（同案例出图，未单独验证）：tarou2 / toma (toma50) / luicent / ushikani kassen / hintobento / konya_karasue / modare / rella。
- 该案例无 seed、无负面提示词信息；模型标注「PixAI Tsubaki.3 + Opus5.5」。

---

## 2026-10-25 补充②：花火万圣夜案例（同作者同串，16 组交叉印证）

- bilibili opus 1260957769127690248（2026-10-20，《【PixAI】花火的万圣夜》），与流萤案例**同一作者、同一套十连画师串**（逐字一致），角色换花火（星穹铁道），16 套换装主题全部共用。
- **用户反馈：这套串的出图画风「比较喜欢」**——列为画风调优的头号候选串。
- 结构不变：8 位默认权重 + `(,artist:yoneyama mai:2)` + `(,artist:rella:1.2)`；每段以 `detailed expressive face, no text` 收尾；模型标注 Tsubaki.3 + Opus5.5。
- 本地保存的 HTML 无正文配图（懒加载未保存），在线抓取被风控拦截；「看图对画风」这一步只能靠实测串本身。
- 下一步（A4 轮）：把整套十连串原样搬到本实验固定台（伊蕾娜窗边 + seed 717503970674696），验证这套串在用户自己场景下的表现。

## 2026-10-25 补充③：花火案例五张实图画风指纹（用户供图，已存 evidence/PX-20261025-hanabi-ref-1~5）

- 五张：小恶魔 / 女巫 / 吸血鬼 / 小丑 / 黑猫。共同指纹：
  1. **高完成度官图感**——二游活动 CG 规格的渲染密度；
  2. **材质光泽**：漆皮高光、天鹅绒、蕾丝，材质区分度极高；
  3. **戏剧光**：强轮廓光/逆光（月亮、烛火、烟花），暖冷对撞的彩色阴影；
  4. **线条干净锐利**，脸部表情演绎生动；
  5. 背景信息密度高但不抢人（虚化+光斑控制层次）。
- **归因警示（重要）**：该案例的风格 = 画师串 + 它自带的风格 tag 块（Hyper-detailed / official game event CG illustration / gradation eyes / stylish lighting 等）**共同产物**，不能全记在画师串头上。要在自己场景复现该画风，两样都要搬。
- A5 轮设计：本实验固定台（伊蕾娜窗边 + seed 717503970674696）+ 十连串 + 案例风格 tag 块（替换我们自己的风格前缀），目标是「把喜欢的画风搬到自家角色上」。

---

## 2026-10-25 验证状态更新（本实验台：Tsubaki.3，伊蕾娜窗边，seed 717503970674696）

- **azuru**：D 级 → **T1 已验证**（A1 轮）。识别成立，方向＝原作平涂淡彩、清亮白发，权重 1.0 健康。
- **azure**：D 级 → **T1 已验证**（A2 轮）。与 azuru 同效（别名映射）。
- **yoneyama mai**：A 级 → **T1 已验证**（A3-① 双串 / A3-② 权重 2）。特征＝重色块、光影对比、背景细节密度。
- **双串混合**（azuru + mai）：T1 已验证，相性良好、脸稳。
- **逐位权重**：T1 已验证生效（mai:2 可感知增量）；`(,artist:x:w)` 怪写法可用。
- **十连串（花火案例原串）**：T1 已验证可跑（A5 + B2），产出＝手绘水彩/官图感，**指纹极强、会重写角色设计**——不用于游戏内 CG 一致性。
- mochizuki_shiina / amazuyu_tatsuki / kawata_hisashi / mitsumi_misato / 92M / mika pikazo：仍为 T2（第三方佐证，本台未测）。
- B 级 8 位（tarou2 等）：仍为 T2（混串出图佐证，单测未做）。

---

## 2026-10-25 用户口味筛查（全部 T1/T2 画师已人工看图过目）

- **喜欢**：mochizuki_shiina（画风）、konya_karasue（插画精致感）、modare（人物画风）、rella（精致感到位）。
- **喜欢但暂用不到**：mika pikazo（艳丽画风）。
- 未表态：azuru/yoneyama mai（已实测锚点）、其余 T2/T3。
- **影响**：C2 单测队列确定为本轮口味四强——mochizuki_shiina / konya_karasue / modare / rella，逐个上固定台（Tsubaki.3 + 伊蕾娜窗边 + seed 717503970674696）单测，按 CG 感五组件 + AI 味红 flags 打分。
- 注意：这四位全部只有混串佐证，单人贡献未知——单测既是验识别也是验风格。
