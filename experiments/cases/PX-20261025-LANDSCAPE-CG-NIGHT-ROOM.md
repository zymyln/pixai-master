# PX-20261025-B · 横幅（16:9）游戏 CG 生成探究：夜晚房间靶场

状态：**设计定稿，待出图**。承接人像实验（PX-20261025-ARTIST-CHAIN-BASELINE.md）的获胜配方，搬到场景 CG 上验证。

## 一、靶子为什么选夜晚房间（d1-cg-03）

- 剧本场景提示词最完整（房间陈设、双光源、窗外密度都有成文规格）；
- 有 8 条验收判据 + 一张 GPT 定稿（`d1-cg-03-night-inn-gpt-v2.jpg`）当质量标尺；
- 最大看点：**风格块里的 `stylish lighting with highlights and contrasts` 与场景的「安静、大面积暗部」存在天然张力**——配方能不能压住「闹」，是横幅 CG 能不能用的关键。

## 二、配方（人像实验获胜组合，原样迁移）

1. 十连画师串（花火案例原串，含 mai:2 / rella:1.2）；
2. 案例风格 tag 块（Hyper-detailed... official game event CG...）；
3. 场景正文：d1-cg-03 方案 §七的房间规格（按 GPT 定稿的两扇大窗口径）；
4. 结尾约束全保留（无雨雪泪、室内大面积暗部、窗外冷光主光）＋ 案例式收尾 `Detailed expressive face, no text`。

## 三、参数

| 项 | 值 |
|---|---|
| 模型 / 模式 | Tsubaki.3 / 默认 |
| 长宽比 / 尺寸 | **16:9 / 1600×900** |
| 品质档 | M（场景探索轮） |
| LoRA / Recipe | 无 |
| 张数 / Seed | x4 / **不锁**（新场景新探索，锁定无意义） |

## 四、提示词（整段直接粘贴）

```text
artist:tarou2,artist:toma (toma50),artist:luicent,artist:ushikani kassen,artist:hintobento, artist: konya_karasue, artist: modare, artist: nanoka-san,(,artist:yoneyama mai:2),(,artist:rella:1.2), Hyper-detailed anime illustration in 8K, vivid anime coloring, gradation eyes, official art style, sharp focus, official game event CG illustration, clean lineart and cel shading, cinematic depth, stylish lighting with highlights and contrasts, rich outfit, visual novel night scene,

Inside a small wooden guestroom at night, viewed from inside the room toward the large windows. Elaina from Majo no Tabitabi, a young witch with long silver-white hair and violet eyes, stands near the window in three-quarter rear profile, her face turned slightly toward the glass, looking out at the quiet town below. She wears a white blouse with a neck ribbon and a short black skirt with purple boots. Her wide-brimmed witch hat and her travel case are set down on the wooden chair at the lower left of the frame, showing she has already settled in.

Large dark wooden window frames with blue-tinted glass cut across the left and upper edge of the frame in the near foreground. The room around her is mostly in shadow: timber beams and pale ochre plaster walls, a warm brown plank floor, a teal blue rug with a pale blue border, a narrow single bed with a deep blue blanket and a white pillow, a small writing desk holding a closed red book and a white candle, a coat rack with a blue-grey coat and boots, a small red-brown leather travel case, and a potted green plant. A single wall candle gives a faint warm orange glow.

Through the windows, the town below has settled for the night: a few low house rooftops, warm lamplight in only two or three windows, two street lamps glowing along the street, and low dark tree silhouettes against a deep indigo night sky. The distant town is soft, dark and low in contrast.

Cool blue night light from the window is the main light, rim-lighting her profile, hair and shoulder, while the room stays in warm shadow. Her expression is a small, calm, contented smile. The mood is quiet, comfortable and unhurried.

Single character. No other people. No text. No speech bubble. No UI frame. Do not add rain, snow, falling leaves, tears, or dramatic magical light. The interior stays mostly dark; the night window light is the main light. Detailed expressive face, no text
```

## 五、验收（对照 d1-cg-03 的 8 条判据）

1. 插画风非像素；2. 侧后身贴窗；3. 帽子+旅行箱叙事证据在；4. **窗外暗静**（亮窗≤4、街灯≤2）——风格块的「强对比」最容易在这条上翻车；5. 窗外比室内暗；6. 七件陈设齐；7. 表情克制；8. 无雨雪泪光。
**总判据**：与 GPT 定稿（gpt-v2）并排比较，打平或更好才算配方在场景 CG 上立住。

## 六、归档

- 返图整版存 `evidence/PX-20261025-B1-nightroom-grid-tsubaki3.jpg`；
- 若成立，后续横幅 CG（未来章节的 SC-09 遗迹、SC-02 镇门等）直接沿用「十连串+风格块+场景规格正文」的模板。

---

## B1 轮返图评审（2026-10-25 07:34）

返图：`evidence/PX-20261025-B1-nightroom-grid-tsubaki3.jpg`（16:9 四宫格）。

| # | 判据 | 结果 |
|---|---|---|
| 1 | 插画风非像素 | ✓ |
| 2 | 侧后身贴窗、人物占高约 55% | **半过**：贴窗 ✓，但四张全是「房间全景+小人」，人物占比明显小于规格——氛围图化 |
| 3 | 帽子+旅行箱叙事证据 | r1/r4 有（紫帽在凳+箱），r2 不明，r3 不明 |
| 4 | 窗外暗静（亮窗≤4、街灯≤2） | **部分翻车**：亮窗/街灯数量守住了，但**星空回潮**——四张天上一堆星，原方案明确「原稿没提星、不要满屏星点」 |
| 5 | 窗外比室内暗 | 边缘：烛光把室内照得偏亮，对比关系被削弱 |
| 6 | 七件陈设 | 基本齐（床/地毯/书+烛/衣帽架/箱/绿植） |
| 7 | 表情克制 | ✓（脸小或背/侧向） |
| 8 | 无雨雪泪光 | ✓ 但星星同属「没要求的东西」 |

**额外偏差**：窗户被画成**向内打开的敞开窗**（规格是玻璃窗），r3 人物疑似在窗外——构图逻辑错误。

### 结论

- 配方横幅化后**出图漂亮但未打平 gpt-v2**：整体更「童话夜景」，「人占 55% 的安静收束感」丢了，星空是明确违规项。
- **风格块与安静夜 scenes 的张力被证实**：`stylish lighting with highlights and contrasts` 在人像上提完成度，在夜景场景上推「闹」——预判兑现。
- 定性：这批可当**氛围/场景参考图**用，不能替换 d1-cg-03 定稿。

### 若继续的修法（待作者裁定是否投入）

1. 人物占比写死：`she occupies about half of the frame height, seen from behind at close distance`；
2. 星空封禁：`clear deep indigo sky without stars`；
3. 窗户写死关闭：`closed window with glass panes, shutters folded`；
4. 室内压暗：`the room is mostly in deep shadow, only faint candle glow`。

---

## B2 轮设计：复杂度降档——空中扫帚简单场景（2026-10-25，作者定）

- 作者诊断：B1 房间结构崩、人物崩——根因判断为**长物品清单 × 重风格块超出模型承载**，提示词复杂度必须降。
- B2 场景：空中骑扫帚的伊蕾娜（回归开场 CG 的经典母题），只保留「人+扫帚+天空+远景小镇」，零物品堆叠。
- 本轮验的问题：卸掉复杂度后，配方（十连串+风格块）的**纯画风质量**到底什么水平。
- 参数：16:9 / 1600×900 / M / x4 / seed 不锁。提示词见下（整段可粘贴）。

---

## B2 轮结果：极简场景×配方——手绘风拉满（2026-10-25，作者判定记录）

- 返图：`evidence/PX-20261025-B2-broom-simple-grid-tsubaki3.jpg`；空中骑扫帚极简场景，同配方（十连串+风格块）。
- **结果：手绘水彩感拉满。** 松动的笔触、粉彩配色、 looseness 的动感线条——画师串的画风指纹**极强**，直接把输出拽进了它自己的美学，压过了 Tsubaki.3 默认走向。
- 两个附带观察：
  1. **角色设计漂移**：服装与项目伊蕾娜设定不符（斗篷配色、装饰都跑）——角色 tag + 画师串的组合会被画师串重写造型；
  2. 扫帚上凭空出现紫色蝴蝶结（帽子丝带的元素串位）——多画师串的元素迁移现象。
- **作者裁定：这风格不是游戏 CG 要的，记录备查。**
- 复杂度假设被证实：同一配方，B1（长物品清单）结构崩，B2（极简）画面完整——**崩因确实在「物品堆叠×重风格块」超载，不在配方本身**。

## 本阶段（画师串探索）总结论

1. **azuru/azure 均被 Tsubaki.3 识别**（azuru 为 Danbooru 正式 tag），方向=原作平涂淡彩，权重 1.0 健康——想要「原作小说插画风」的素材时可用；
2. **逐位权重在 Tsubaki.3 生效**（mai:2 有可感知增量），`(,artist:x:w)` 怪写法不阻断解析；
3. **十连串画风指纹极强**：产出高完成度手绘水彩/官图感，但会重写角色设计、压过项目既定画风——**不适合游戏内 CG 的一致性要求**，可作宣传图/风格探索备选；
4. **长物品清单 × 重风格块 = 结构崩**：场景 CG 提示词必须保持克制；
5. **游戏 CG 的画风一致性，继续走现有管线**（自家定稿 CG 当画风锚 + GPT 精修），画师串不进主线。
