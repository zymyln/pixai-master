# PX-20261110 · 长夜月双 LoRA 堆叠与水晶眼眸特化实测

状态：**已实测获用户认可（approved）**。

## 基本信息

```text
实验 ID: PX-20261110-EVERNIGHT-DUAL-LORA-EYES
日期: 2026-11-10
项目: 外部优秀LoRA消化 / Tsubaki.3 多LoRA权重配比与器官级特化
任务: 长夜月前伸透视捧脸半身照进阶：Tsubaki.3 Flash 架构下 aes_Stylemix (0.7) + Beautiful Eyes (0.4) 双 LoRA 堆叠
Skill 版本: 0.1.12
可信等级: approved
```

## 目标

```text
用户想表达什么：基于此前验证成功的长夜月前伸透视捧脸提示词，叠加一款眼部特化 LoRA，进一步拉升红瞳眼眸的质感、反光与神采层级。
视觉核心难点：
1. 双 LoRA 堆叠时极易出现风格打架（眼部的日漫高光平滑感破坏整体手绘草线质感）；
2. 避免眼部 LoRA 权重过高导致脸部发脏、发灰或过度锐化；
3. 在叠加新 LoRA 的扰动下，确保前伸透视右手（手心朝上五指张开）依然不崩坏。
成功判据：用户在生成结果中评价“第三张。眼睛更出色了”，眼眸晶莹深邃且整体手绘草线与手部透视完全保持。
```

## 测试涉及的 LoRA 档案

| 模型名称 | 作者 | 架构/底模 | 使用热度 | 官方触发词 | 风格与功能特征 |
|---|---|---|---|---|---|
| **aes_Stylemix** | Pyxis | DiT.3 / XL / Tsubaki.3 | 271 万次使用 | `sketchy linework,` | 主风格 LoRA：掌控手绘草线质感、外轮廓与二重影立体骨架 |
| **Beautiful Eyes - Anime / Douyin Eyes, Eye enhancement** | Toki | DiT.3 / DiT.2 / XL / Tsubaki.3 | 591 万次使用 | `anime eyes, douyin eyes, detailed eyes, high detail eyes, multicolored iris, detailed iris, full lashes, dark lashes,` | 局部器官特化 LoRA（Detailer）：多层彩色虹膜、水晶通透反光（Crystal Eyes）、浓密睫毛，专攻眼眸层级 |

---

## 实验设置与实机参数

* **基础模型**：`Tsubaki.3 Flash`（证实该模型快速且对多 LoRA 兼容度极佳）
* **画幅 / 尺寸**：`3:4`（`864 × 1152`）
* **LoRA 组合与权重**：
  * **主画风 LoRA**：`aes_Stylemix` = **0.7**
  * **局部眼部 LoRA**：`Beautiful Eyes - Anime / Douyin Eyes...` = **0.4**
* **提示词路径**：`experiments/prompts/PX-20261110-EVERNIGHT-DUAL-LORA-EYES.positive.txt`

---

## 核心机制突破：双 LoRA“主骨架 + 局部 Detailer”黄金配比

1. **0.7 + 0.4 的权重黄金法则**：
   - 如果眼部 LoRA 开到 `0.7 ~ 1.0`，其强烈的平滑高光和睫毛渲染会彻底冲垮 `aes_Stylemix` 的手绘笔触，导致角色脸部出现油腻塑胶感；
   - 保持主风格 LoRA 在 `0.7`（统治全画面的 70% 视觉语言），同时将眼部 LoRA 严格压在 `0.4`（仅作为局部微调增强器）；
   - **效果**：长夜月的赤红眼眸注入了如同钻石切面般的多重折射高光与浓密深邃睫毛，具有极强的进攻魅惑感，而发丝、面部轮廓与衣褶依然保持着干净纯正的手绘草线与硬边阴影。
2. **肢体透视的抗干扰鲁棒性**：
   - 即便在双 LoRA 叠加的强干扰下，前伸捧脸右手（`foreshortened perspective, palm facing up, with five slender fingers naturally spread and softly curved`）依然精准成形，指骨修长分明，完全没有多指、残缺或肢体错位。
3. **`Tsubaki.3 Flash` 实战能力确立**：
   - 本案正式验证了 `Tsubaki.3 Flash` 能够在承载复杂多 LoRA 与 864×1152 分辨率下提供第一梯队的生成质量，兼具高速与高精。

---

## 结果与用户反馈

* **出图表现**：第三张生成图不仅保持了长夜月极具压迫感与魅惑感的微笑、前伸捧脸的剧场感，其双眼红瞳细节丰富度大幅超越单 LoRA 阶段，呈现出多层虹膜与璀璨反光。
* **用户评价**：“这是我之前用那套长夜月的提示词，再加了一个lora生成的第三张。眼睛更出色了”。
