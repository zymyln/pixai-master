# PX-20261111 · sincos 画师串校园 JK 走廊全身图与侧面站立平淡问题复盘

状态：**已实测记录（observed）**。

## 基本信息

```text
实验 ID: PX-20261111-ARTIST-SINCOS
日期: 2026-11-11
项目: 画师串标准化与风格测评 / sincos 风格特征消化
任务: sincos 画师串在 Tsubaki.3 Flash 下的校园 JK 经典题材文生图测试与构图平淡病因复盘
Skill 版本: 0.1.13
可信等级: observed
```

## 目标

```text
用户想表达什么：使用 artist: sincos 画师串，生成一张经典的校园 JK 全身图（黑发高马尾、黑色过膝袜、水手制服），观察 sincos 招牌的通透空气感与细腻写实质感。
视觉核心难点：
1. 全景全身（Full body view）构图下，人物比例是否失真、鞋袜下摆是否被裁切；
2. 基础标签提示词是否足以唤醒画师特有的漫反射光感与微尘光斑；
3. 避免 DiT.3 底模生成呆滞的参考图式立正站姿。
成功判据：人物形态自然生动，具有日系青春日常的空气感与通透光影。
```

## 测试条件

```text
模型 / 模式: Tsubaki.3 Flash / 文生图 (txt2img)
画幅 / 分辨率: 9:16 (720 × 1280)
生成数量: 4 张/轮
LoRA 开关: 全部关闭（单变量画师串测试）
画师标签: artist: sincos
提示词路径: experiments/prompts/PX-20261111-ARTIST-SINCOS.positive.txt
```

---

## 实验轮次与表现记录

### 第一轮：中规中矩的站立提示词初测

* **提示词**：采用常规的站姿与走廊光影（`standing quietly near tall campus windows, elegant natural posture, quiet afternoon hallway`）。
* **成图表现**：
  * 四张图全部被模型收敛为 **“90 度纯侧面立正站桩”**；
  * 双手紧贴裤缝、身子笔挺、表情呆滞克制，配合全图偏灰粉色的平光，画面极其缺乏动感与戏剧张力；
  * 虽制服与鞋袜完整无形变，但完全未展现画师的灵魂魅力。
* **用户反馈**：“感觉有点平淡”。

---

## 核心机制突破与经验总结

1. **`artist: sincos` 标签的“被动收敛性”**：
   - sincos 本身风格偏向克制、安静的日系青春写实，在缺乏明确动作与光源引导的提示词下，DiT.3 底模极其容易陷入“三维建模参考侧视图”式的极简站立，丧失艺术美感。
2. **破局法则（动态回眸 + 强方向性逆光切割）**：
   - **姿势必须破除平视侧站**：改用“3/4 身侧轻倚窗台 + 回眸看镜头（`leaning against window, body in 3/4 view, looking over shoulder`）”与微风吹拂发尾裙摆；
   - **光影必须强化穿透力**：从平光改为强烈的“金色黄昏斜阳逆光（`dramatic golden hour lighting, sunbeams pouring through window, long shadows`）”，用斜射光束切割画面空间；
   - **权重适度放大**：推荐将画师词调至 `(artist: sincos:1.15)` 以深度激活细腻笔触。

---

## 成果成图证据

### 1. 初测成图（平淡侧面站姿复盘）
![sincos 走廊侧面初测成图](../evidence/PX-20261111-ARTIST-SINCOS.jpg)
