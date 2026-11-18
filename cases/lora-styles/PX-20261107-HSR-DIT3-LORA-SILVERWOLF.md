# PX-20261107 · 星穹铁道 DiT.3 风格 LoRA 与姿态/场景控制实测

状态：**已实测复盘并结题**。

## 基本信息

```text
实验 ID: PX-20261107-HSR-DIT3-LORA-SILVERWOLF
日期: 2026-11-07
项目: 外部优秀LoRA消化 / Tsubaki.3 风格控制与坐姿场景探索
任务: 星铁银狼沙发坐姿二郎腿生成与两款 DiT.3 官方风 LoRA 边界探索
Skill 版本: 0.1.11
可信等级: observed
```

## 目标

```text
用户想表达什么：使用 PixAI 上作者“蜉蝣”训练的 DiT.3 风格 LoRA，生成银狼在沙发上翘二郎腿的坐姿图像，探索近景与中远景客厅场景下的画风、姿势与环境控制。
最重要的视觉信号：银狼标志性外观（螺旋双马尾/风镜/朋克夹克）、二郎腿坐姿几何清晰、齐平腰部机位、星铁官方 CG / 星魂光影质感。
成功判据：画风高度贴近星铁官方品质，二郎腿肢体无崩坏无多余腿，机位稳定。
```

## 测试涉及的两款 DiT.3 LoRA 档案

| 模型名称 | 作者 | 架构/底模 | 训练集 | 推荐权重 | 官方触发词 | 风格特征 |
|---|---|---|---|---|---|---|
| **Honkai : Star Rail Eidolon screen illustration Style** | 蜉蝣 | DiT.3 / Tsubaki.3 | 100 张官方星魂原画 | 0.7~0.9（推荐 0.8） | `honkai : star rail eidolon screen illustration style, honkai : star rail eidolon screen illustration art` | **暗调电影感（Low-Key）**，纯色/深灰蓝暗底，强烈侧逆光（Rim Light），微光沉静眼瞳，特写专注 |
| **Honkai : Star Rail Art** | 蜉蝣 | DiT.3 / Tsubaki.3 | 100 张官方宣传/游戏 CG | 0.7~0.9（推荐 0.8） | `honkai star rail art, honkai star rail game cg` | **明亮高调（High-Key）**，鲜艳色彩，水润高光眼瞳（Glossy eyes），倾斜构图（Dutch angle），适合大场面 |

---

## 实验轮次与表现记录

### 第一轮：星魂 LoRA 侧面腰部平视近景（PX-20261107-SILVERWOLF-EIDOLON）

* **参数**：Tsubaki.3 / 4:3 (1152×864) / 品质档 M / LoRA 权重 0.8 / 提示词见 `experiments/prompts/PX-20261107-SILVERWOLF-EIDOLON.positive.txt`
* **关键指令**：
  * 赛璐璐二重影技术词：`cel shading, two shadow layers, hard-edged shadows, primary shadow and secondary shadow, crisp shadow edges, Thin line drawing, please make the inner line thin`
  * 姿态与机位：`side view, full side profile shot, waist-level camera angle, camera height aligned with her waist, sitting relaxed on a simple modern leather sofa, crossing her legs, one leg crossed over the other knee`
* **结果**：
  * **二郎腿 4 张全部成功（零肢体崩坏）**：搭放腿与支撑腿层次分明，大腿皮带、膝盖弯折与脚踝自然。
  * **腰部齐平机位锁定生效**：视角牢牢固定在沙发座面高度，产生强烈的慵懒沉浸感。
  * **星魂光影极佳**：深灰蓝暗底与银紫色发丝外边缘的侧逆光非常干净，完全无 AI 发灰塑料感。
  * 用户评价：“还是不错的”。

### 第二轮：通用 CG LoRA 结构化分段近景（PX-20261107-SILVERWOLF-ART-CLOSEUP）

* **参数**：Tsubaki.3 / 4:3 (1152×864) / 品质档 M / LoRA 权重 0.8 / 提示词见 `experiments/prompts/PX-20261107-SILVERWOLF-ART-CLOSEUP.positive.txt`
* **引入进阶技法**：
  * **结构化分段语法**：`Character Pose:`、`Background Environment:`、`Camera Shot:` 分块。
  * 手部接触点物理锚定：`left arm rests naturally along the sofa armrest, fingers relaxed, while her other hand rests on her lap`。
  * 尾部中文概念强化：`崩坏：星穹铁道风格, 崩坏：星穹铁道艺术, 崩坏：星穹铁道官方艺术`。
* **结果**：
  * 色彩饱和度提升，沙发皮质反光与发尾蓝紫渐变更加鲜明。
  * 但因景别包含 `close-up`，镜头自动推进到胸腰以上，下半截沙发与小腿被裁切。

### 第三轮：通用 CG LoRA 中远景客厅二郎腿（环境发糊与姿态漂移）

* **参数**：Tsubaki.3 / 16:9 (1600×900) / 品质档 M / LoRA 权重 0.8
* **修改意图**：将景别拉远为 `medium-wide shot`，加入客厅环境（地毯、茶几、大沙发、靠枕）。
* **出现的问题**：
  1. **机位漂移（俯视）与骨骼瘫软**：`medium-wide` 导致模型将镜头抬高为俯视，配合 `slouched/leaning back`，银狼呈现向后滑躺、陷入沙发的姿态，双腿向前悬空伸出，二郎腿平衡感变差。
  2. **场景发糊**：沙发靠背与背景书架、茶几呈现出低频肉感模糊，缺乏建筑与家具硬边缘。
* **根因定位**：
  * 该 LoRA 训练集为官方角色原画，**缺乏写实现代室内家具/硬装建筑数据**。强制中远景时，模型缺乏家具纹理支撑导致发糊。

### 第四轮：0.6 权重与锁平机位调优（PX-20261107-SILVERWOLF-ART-LIVINGROOM）

* **参数**：Tsubaki.3 / 16:9 (1600×900) / 品质档 M / **LoRA 权重降至 0.6**
* **修改点**：
  * 姿态重构：`cowboy shot, strictly horizontal eye-level camera shot, absolutely no high angle, seated upright with a firm posture`，强制立起脊柱。
  * 背景锐化：加入 `deep focus, sharp architectural lines, clear leather texture`，去除默认模糊。
* **结果**：
  * 画面比第三轮有所改善，书架、植物与沙发立体结构显现，银狼重新回到端坐状态。
  * 但姿态自然度仍较敏感，背景细节依然受制于 LoRA 偏科。
* **用户结论**：“有一些改进，但姿势上也许还是很难控制自然，细节上也并不出色，我认为可能是 LoRA 的问题。不过没关系，至少证明了对画风的把控。”

---

## 核心经验与方法论沉淀

1. **DiT.3 架构的 LoRA 具备无缝兼容性**：
   * 彻底打破 Tsubaki.3 不兼容 SDXL/Pony LoRA 的限制，DiT.3 风格 LoRA 可在当前面板稳定加载。
2. **两款 LoRA 的分工明确**：
   * 暗调、近景、特写、情绪沉静、侧逆光 $\rightarrow$ 首选 `Eidolon screen illustration Style`（0.8）。
   * 亮调、华丽宣发、多角色互动、倾斜动态 $\rightarrow$ 首选 `Honkai : Star Rail Art`（0.8）。
3. **二次元工业级“二重影”上色指令被证实通用有效**：
   * `cel shading, two shadow layers, hard-edged shadows, primary shadow and secondary shadow, crisp shadow edges, Thin line drawing, please make the inner line thin`。
   * 此组词可大幅削减 AI 原生的“发脏/油腻发灰感”，赋予硬边赛璐璐与清爽内线。
4. **结构化分段语法（Structured Headers）能有效抑制大模型注意力串位**：
   * 使用 `Character Pose:`、`Background Environment:`、`Camera Shot:` 分段，有效隔离了背景词对角色服饰的干扰。
5. **官方立绘 LoRA 的能力边界**：
   * 角色向 LoRA 极度擅长角色本身与光影轮廓，但不擅长中远景复杂写实家装与大面积家具细节。
   * **若需中远景高细节场景**：需将角色 LoRA 权重压低至 0.6，并叠加专门的细节/场景 LoRA（如 `*Ultimate Detailer*` 0.4 权重），或依赖后期的 HiRes 高清放大修复。
