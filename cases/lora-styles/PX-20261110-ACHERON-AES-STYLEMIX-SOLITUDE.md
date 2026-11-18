# PX-20261110 · 黄泉去风格Tag纯化与单眼虚无悲伤情绪实测

状态：**已实测获用户认可（approved）**。

## 基本信息

```text
实验 ID: PX-20261110-ACHERON-AES-STYLEMIX-SOLITUDE
日期: 2026-11-10
项目: 外部优秀LoRA消化 / Tsubaki.3 情绪神态与风格纯化
任务: 星铁黄泉（Acheron）3:4 半身立绘，日常刘海微遮单眼、淡淡虚无悲伤感与纯手绘草线风格
Skill 版本: 0.1.12
可信等级: approved
```

## 目标

```text
用户想表达什么：生成《崩坏：星穹铁道》黄泉的半身照，还原日常只露出一只眼睛（厚重刘海自然垂落遮蔽另一侧）、带有一种淡淡的虚无与悲伤感。
视觉核心难点：
1. 避免刻板遮眼（如眼罩或死板贴片），通过微风与发丝自然投射的深层阴影完成单眼露出的神态；
2. 传递“虚无令使／自灭者”所特有的空茫、回忆消逝、清冷内敛的哀伤氛围；
3. 彻底排除底模关联的游戏商业CG风格干扰，让手绘草线LoRA（aes_Stylemix）充分展现其插画张力。
成功判据：用户在生成的4张图中确认“第3张最好”，神态、阴影与手部自然度均达到高水准。
```

## 测试涉及的 LoRA 档案

| 模型名称 | 作者 | 架构/底模 | 使用热度 | 官方触发词 | 风格特征 |
|---|---|---|---|---|---|
| **aes_Stylemix** | Pyxis | DiT.3 / XL / Tsubaki.3 | 271 万次使用 | `sketchy linework,` | 手绘草线质感（Sketchy Linework），刀削般的利落边缘笔触，打破AI平涂油腻感 |

---

## 实验设置与核心方法创新

* **模型**：`Tsubaki.3`
* **画幅 / 尺寸**：`3:4`（推荐 `960×1280` 或 `864×1152`）
* **品质档**：`M` 或 `L`
* **LoRA 挂载**：`aes_Stylemix`（推荐权重 `0.75 ~ 0.85`）
* **提示词路径**：`experiments/prompts/PX-20261110-ACHERON-AES-STYLEMIX-SOLITUDE.positive.txt`

### 1. “提示词纯化减法原则”：彻底剔除游戏官方风格词

在此前测试中，常习惯性加入 `honkai star rail art, honkai star rail game cg`。但在搭配高个性化风格 LoRA（如 `aes_Stylemix`）时，实测发现：
- 底模中的游戏风格词会强行激活“商业手游 3D 平滑渲染与规整线条”的先验；
- 这种先验与 LoRA 的“毛糙草线、松弛水彩墨水感”产生严重对冲，稀释 LoRA 特色。
- **解法**：**只保留角色本体标签**（`character: acheron_(honkai:_star_rail), 1girl, solo, acheron` 及紫发侧单马尾、黑颈圈），将所有游戏画风修饰词彻底剔除，画风完全让渡给 LoRA。

### 2. 单眼与复杂情绪表达的自然语言构建

- **微扬下颌与单眼视线**：
  `Upper body half-length portrait in a 3/4 view. Her body is turned slightly away while her head tilts gently back toward the viewer. A subtle melancholic breeze sweeps her bangs across her face, naturally covering and shadowing her left eye, leaving only her right eye visible.`
- **虚无与悲伤神态**：
  `Her single exposed eye gazes directly at the viewer with a distant, gentle, and sorrowful expression of emptiness and fading memories; lips slightly parted in a quiet, bittersweet calm.`
- **手部放松锚定**：
  不采用过度夸张的攻击手势，采用低张力的松弛锚定：`Her right gloved hand is raised gently near her collarbone, fingers softly relaxed in a natural and understated posture`。

---

## 结果与用户反馈

* **出图对比**：
  * 第 1、4 张：低眉顺从，表现平稳，但情绪张力偏弱；
  * 第 2 张：发型分路反向，手势略偏张扬；
  * **第 3 张（获选最佳）**：下颌微扬、视线清冷空茫，刘海在面部投下大面积立体阴影，仅有一只眼眸透出冷冽紫光；抬起的爪甲手套轻触锁骨处，线条利落如钢笔草绘，背景暗雨与彼岸花瓣意境拉满。
* **用户评价**：“第三张最好”。

---

## 方法论沉淀

1. **强风格 LoRA 需配合“提示词减法”**：
   当目标是强烈的手绘/插画风格时，不可把底模的原生 IP 画风词（如 `game cg`、`official art`）当成安全词无脑堆砌，角色 Tag 足够锁定长相，减法反而能让画面风格质感跃升。
2. **“发丝阴影遮眼 + 锁骨微触手势”是高难度忧郁角色的黄金模版**：
   既解决了 AI 画单眼容易生成畸形独眼的痛点，又通过下颌微扬与锁骨接触点稳定了人体骨骼。
