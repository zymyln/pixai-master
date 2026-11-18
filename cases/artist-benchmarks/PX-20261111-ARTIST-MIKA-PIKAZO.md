# PX-20261111 · Mika Pikazo 画师串基准与星铁银狼波普赛博风实测

状态：**已实测获用户认可（approved）**。

## 基本信息

```text
实验 ID: PX-20261111-ARTIST-MIKA-PIKAZO
日期: 2026-11-11
项目: 画师串标准化与风格测评 / Mika Pikazo 风格特征消化
任务: Mika Pikazo 单画师串在 Tsubaki.3 Flash 下的波普冲击力基准测试与星穹铁道银狼赛博潮流插画生成
Skill 版本: 0.1.13
可信等级: approved
```

## 目标

```text
用户想表达什么：使用 artist: mika pikazo 画师串，结合星铁角色银狼的官方特征（螺旋双马尾、护目风镜、泡泡糖、朋克机能夹克），生成具有强烈个人辨识度的街头波普赛博插画。
视觉核心难点：
1. 底模对画师个人标签的激活灵敏度，是否能激发出极具代表性的高饱和撞色、多色层级虹膜与潮流波普贴纸；
2. 避免画师风格过度侵蚀角色原设（如在头部产生不合原设的繁杂多余发带/彩色兔耳）；
3. 探索 DiT.3 架构下固定 Seed 改词微调的局限性。
成功判据：高饱和色彩与波普光影强烈，银狼标志性外观精准在线，头顶无异物，用户认可出图。
```

## 测试条件

```text
模型 / 模式: Tsubaki.3 Flash / 文生图 (txt2img)
画幅 / 分辨率: 3:4 (864 × 1152)
生成数量: 4 张/轮
LoRA 开关: 全部关闭（单变量画师串基线测试）
画师标签: artist: mika pikazo
提示词路径:
- 基准测试: experiments/prompts/PX-20261111-ARTIST-MIKA-PIKAZO-BASELINE.positive.txt
- 银狼成图: experiments/prompts/PX-20261111-ARTIST-MIKA-PIKAZO-SILVERWOLF.positive.txt
```

---

## 实验轮次与表现记录

### 第一轮：画风基准测试（PX-20261111-ARTIST-MIKA-PIKAZO-BASELINE）

* **提示词**：潮流波普元气少女半身特写，强调高饱和撞色、多色虹膜、街头机能夹克。
* **成图表现**：色彩冲击力极强，红、蓝、黄荧光色在画面中爆裂分布，眼眸层级丰富，波普艺术风格被底模 100% 唤醒。
* **用户反馈**：“很明显。接下来我想做一张星穹铁道银狼的图片，就用这个画师串试试”。

### 第二轮：银狼初试与异物排查

* **提示词**：注入银狼角色词，但因提示词中包含 `colorful ribbons in hair`，在特定 Seed 下被底模具象化为头顶大面积的彩色兔耳状异物。
* **尝试固定 Seed 删词**：用户尝试锁死 Seed 并剔除发带提示词，却发现角色姿势和构图发生剧烈漂移。

### 第三轮：随机种子剔除发带定稿（PX-20261111-ARTIST-MIKA-PIKAZO-SILVERWOLF）

* **方案**：彻底剔除 `, colorful ribbons in hair` 词组，放开 Seed 随机重新生成。
* **成图表现**：头顶彻底清爽，只保留了银发天然的层次与赛博风镜，银灰螺旋卷双马尾、粉色泡泡糖、露脐抹胸、机能皮衣与银牌颈圈全员完美在线，Mika Pikazo 招牌的高饱和波普光影在暗部与发尾自然流动。
* **用户反馈**：“我直接随机种子重新生成了（去掉发带提示词），出图”。

---

## 核心机制突破与经验总结

1. **`artist: mika pikazo` 标签在 Tsubaki.3 Flash 极度敏锐**：
   - 无需外挂任何 LoRA，即可直接激发出最高级别的波普高饱和色阶、多色虹膜与矢量贴纸感。
2. **DiT.3 架构的“全局注意力雪崩效应”**：
   - Tsubaki.3 属于 Diffusion Transformer（DiT）架构，依托全文本自注意力（Self-Attention）机制计算所有 Token 的两两关联；
   - 即使只删掉一个词，后续所有 Token 的位置编码全部错位，导致相同的 Seed 走向完全不同的去噪轨迹，无法像老一代 UNet 那样实现“固定种子局部微调”；
   - **实战准则**：在 DiT 架构中文生图修细节，应采用**放开 Seed 重新抽卡**，或使用**画布涂抹重绘（Inpaint）**锁定姿态。

---

## 成果成图证据

### 1. 基准测试成图
![Mika Pikazo 基准测试](../evidence/PX-20261111-ARTIST-MIKA-PIKAZO-BASELINE.jpg)

### 2. 银狼最终成图
![Mika Pikazo 银狼成图](../evidence/PX-20261111-ARTIST-MIKA-PIKAZO-SILVERWOLF.jpg)
