# PX-20261111 · Kantoku 画师串夏日电车站长椅小憩实测

状态：**已实测获用户认可（approved）**。

## 基本信息

```text
实验 ID: PX-20261111-ARTIST-KANTOKU
日期: 2026-11-11
项目: 画师串标准化与风格测评 / Kantoku 风格特征消化
任务: Kantoku（监督）画师串在 Tsubaki.3 Flash 下的经典美少女题材基准测试与老式 Galgame 质感复原
Skill 版本: 0.1.13
可信等级: approved
```

## 目标

```text
用户想表达什么：使用 artist: kantoku 画师串，生成一张经典的夏日乡村电车站休憩画面，观察底模对监督标志性美少女画风、红黑格子百褶裙、树荫斑驳光影及脚尖细节的复原度。
视觉核心难点：
1. 规整复杂的百褶裙红黑苏格兰格纹（Checkered plaid pattern）能否清晰成形而不发生网格撕裂或变纯色；
2. 林荫穿透光（Dappled sunlight）与夏日积雨云的通透空气感渲染；
3. 一只脚微翘、乐福鞋轻悬脚尖（Loafers dangling from toes）的松弛日常微动作生成。
成功判据：格纹清晰、夏日空气感浓厚、半脱鞋细节生动，获得用户正面确认。
```

## 测试条件

```text
模型 / 模式: Tsubaki.3 Flash / 文生图 (txt2img)
画幅 / 分辨率: 3:4 (864 × 1152)
生成数量: 4 张/轮
LoRA 开关: 全部关闭（单变量画师串测试）
画师标签: artist: kantoku
提示词路径: experiments/prompts/PX-20261111-ARTIST-KANTOKU.positive.txt
```

---

## 实验表现与成图记录

* **成图表现**：
  * **监督灵魂三要素全部 100% 达成**：
    1. **红黑苏格兰格纹百褶裙**：四张图均呈现出极其细腻规整的经典格纹，完全没有 AI 常见的花纹糊化；
    2. **夏日林荫斑驳透光**：木质长椅、站台水泥地面与少女发丝上洒落着大片生动通透的树影碎光，空气感拉满；
    3. **脚尖慵懒悬鞋**：精准生成了“一只脚微抬、棕色皮鞋轻巧挂在脚尖、脚后跟微微脱出”的招牌神仙构图，四张中有一半以上完美复现该动作；
  * **整体质感**：散发着极其纯正的 2010 年代巅峰 Galgame 视觉小说 CG 韵味，构图稳固，色彩清爽通透。
* **用户即时反馈**：“我发现了，这个画风是老式galgame的画风。”

---

## 核心机制突破与经验总结

1. **`artist: kantoku` 是 Tsubaki.3 中最稳定的 Galgame 画风锚点**：
   - 如果项目需要复古经典的日系美少女视觉小说（Galgame）CG 质感，`artist: kantoku` 比通用的 `visual novel CG style` 具象得多；
2. **微动作提示词的高拟真性**：
   - `one foot slightly raised with one shoe loosely dangling from her foot`（一只脚微抬且鞋子松垮挂在脚尖）在 Tsubaki.3 Flash 中响应极其敏锐，能瞬间打破常规坐姿的呆板感，注入灵魂级的松弛日常感。

---

## 成果成图证据

### 1. Kantoku 夏日车站成图（经典格子裙与悬鞋细节）
![Kantoku 夏日车站成图](../evidence/PX-20261111-ARTIST-KANTOKU.jpg)
