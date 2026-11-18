# PX-20261109 · 长夜月透视捧脸半身照与 aes_Stylemix 风格实测

状态：**已实测获用户认可（approved）**。

## 基本信息

```text
实验 ID: PX-20261109-EVERNIGHT-AES-STYLEMIX
日期: 2026-11-09
项目: 外部优秀LoRA消化 / Tsubaki.3 动作透视与画风融合
任务: 星铁长夜月（永夜三月七）进攻魅惑半身立绘与前伸透视捧脸手势
Skill 版本: 0.1.11
可信等级: approved
```

## 目标

```text
用户想表达什么：生成《崩坏：星穹铁道》长夜月（Evernight）的 3:4 半身照，带有进攻性、魅惑性神态，右手向前伸出、手心朝上五指张开、似乎要抚捧镜头前方观者的脸。
最重要的视觉信号：长夜月标志性粉紫发与暗黑哥特服饰、进攻魅惑眼神、右手前伸透视（短缩法，手心朝上五指分明）、暗色微光以太空间。
成功判据：高难度手部透视不崩坏、手指结构准确（无多指/连指）、神态强烈且画风艺术感出众。
```

## 测试涉及的 LoRA 档案

| 模型名称 | 作者 | 架构/底模 | 使用热度 | 官方触发词 | 风格特征 |
|---|---|---|---|---|---|
| **aes_Stylemix** | Pyxis | DiT.3 / XL / Tsubaki.3 | 271 万次使用 | `sketchy linework,` | **手绘草线质感（Sketchy Linework）**，富有艺术张力的铅笔/墨线边缘，兼具通透赛璐璐与高级插画质感，社区反响极高 |

---

## 实验设置与提示词架构

* **模型 / 模式**：`Tsubaki.3`（或 `Tsubaki.3 Flash`）
* **画幅 / 尺寸**：`3:4`（推荐 `864×1152`）
* **品质档**：`M` 或 `L`
* **LoRA 挂载**：`aes_Stylemix`（触发词 `sketchy linework,` 置于最前）
* **提示词路径**：`experiments/prompts/PX-20261109-EVERNIGHT-AES-STYLEMIX.positive.txt`

### 提示词结构亮点

1. **双重风格融合**：
   * 前置 `sketchy linework,` 激活手绘感线条；
   * 中间保留 `cel shading, two shadow layers, hard-edged shadows, primary shadow and secondary shadow, crisp shadow edges, Thin line drawing, please make the inner line thin`；
   * 两者叠加产生了**“既有艺术草图的生动笔触，又有工业级二重影的扎实立体感”**。
2. **高难度前伸透视手势的自然语言解构**：
   * 采用短缩法指令：`Her right hand is extended forward toward the viewer in a dramatic foreshortened perspective, palm facing up, with five slender fingers naturally spread and softly curved, hovering intimately as if about to cup and caress the viewer's face`。
   * 结合 `Camera Shot:` 中的焦段分离：`Cinematic depth of field with the reaching hand in the immediate foreground, transitioning into sharp, crisp focus on her captivating face and alluring eyes`。
3. **“进攻魅惑”神态的层次表达**：
   * `intense, alluring, and dangerously seductive expression; half-lidded glossy eyes looking directly into the viewer's eyes with a captivating and predatory smirk on the corner of her lips`。

---

## 结果与用户反馈

* **出图表现**：
  * **手部透视极其惊艳**：右手向镜头前扑出，手掌透视比例宏大，手心完全朝上，5 根手指骨骼与指节形态自然舒展，毫无 AI 经典的手部崩坏或多指粘连。
  * **神态精准传神**：微微俯视的红瞳亮光与若有若无的嘴角笑意，完美拿捏了长夜月“幽暗、危险、诱惑且占有欲强”的角色弧光。
  * **画风质感卓越**：`aes_Stylemix` 赋予了发丝边缘细腻的草线毛刺与水彩晕染感，暗紫色背景与侧逆光轮廓相得益彰。
* **用户评价**：“做了一张非常好的图片”。

---

## 方法论沉淀

1. **`aes_Stylemix`（Pyxis 训）被证实为 DiT.3 顶流风格 LoRA**：
   * 触发词只需 `sketchy linework,`，能与角色固有 tag 和二重影技术词极好相容。
   * 彻底打破传统 AI 平涂的死板，为角色立绘注入了手绘大师草图级的灵动线条。
2. **“手势与镜头交互”的短缩法描述模版确立**：
   * 要想让角色与屏幕前的观者产生肢体互动（如捧脸、拉手、触碰镜头）：
     * 必须指定**空间透视**（`foreshortened perspective`）；
     * 必须指定**朝向与手指开合度**（`palm facing up, five slender fingers naturally spread and softly curved`）；
     * 必须指定**景深与焦点分配**（`hand in immediate foreground, sharp focus on face and eyes`）。
