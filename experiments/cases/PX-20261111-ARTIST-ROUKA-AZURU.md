# PX-20261111 · Rouka 萌系测试与 Azure 双画师融合修正伊蕾娜角色失真实测

状态：**已实测获用户认可（approved）**。

## 基本信息

```text
实验 ID: PX-20261111-ARTIST-ROUKA-AZURU
日期: 2026-11-11
项目: 画师串标准化与风格测评 / 角色原案与客席画师权重融合
任务: Rouka（ろうか）单画师软萌风格测试，以及 Azure（あずーる）+ Rouka 双画师串融合下伊蕾娜脱帽常服五官纠偏与风格统一实测
Skill 版本: 0.1.13
可信等级: approved
```

## 目标

```text
用户想表达什么：画一张不戴魔女帽、身穿温暖日常私服毛衣开衫的伊蕾娜半身照。先测试萌系战神 Rouka 的表现，再尝试将原作官方插画师 Azure（azuru）与 Rouka 结合，打造既有原作仙气又有萌系通透感的高级插画。
视觉核心难点：
1. 摘掉巫师帽和大斗篷后，伊蕾娜失去最强外轮廓识别标志，极易退化为通用银发萌妹；
2. Rouka 画风自带强烈的圆脸、浓腮红与娇羞内倾神态，严重冲淡伊蕾娜标志性的清秀尖下巴与自信微傲娇神态；
3. 如何通过“角色权重前置 + 发型特征硬锚点 + 画师主次配比”精准找回角色本尊长相。
成功判据：保留毛衣常服的温馨亲近感，同时头顶呆毛、鬓角麻花辫、尖下巴与从容神采完全在线，用户认可出图。
```

## 测试条件

```text
模型 / 模式: Tsubaki.3 Flash / 文生图 (txt2img)
画幅 / 分辨率: 3:4 (864 × 1152)
生成数量: 4 张/轮
LoRA 开关: 全部关闭（单/双画师串测试）
画师标签:
- Rouka 规范标签: artist: rouka (akatyann), artist: rouka
- 原作插画师标签: artist: azuru
提示词路径:
- Rouka 单画师: experiments/prompts/PX-20261111-ARTIST-ROUKA-STANDALONE.positive.txt
- 双画师纠偏版: experiments/prompts/PX-20261111-ARTIST-ROUKA-AZURU-FINAL.positive.txt
```

---

## 实验轮次与表现记录

### 第一轮：Rouka 单画师常服测试（PX-20261111-ARTIST-ROUKA-STANDALONE）

* **成图表现**：
  * 横跨鼻梁的软糯通透腮红极为惊艳，眼眸水润有神，粗针织开衫与鹅黄缎带充满日常治愈感；
  * 但角色气质过于幼态娇羞，下巴偏圆，开始显现角色长相脱离伊蕾娜本人的倾向。

### 第二轮：Rouka + Azure 初次结合（角色严重漂移）

* **成图表现**：
  * 画风进一步偏向萌系，脸型彻底变成了 Rouka 惯性的纯情小圆脸，满脸大通红，完全失去了伊蕾娜原作的聪慧与仙气。
* **用户反馈**：“我觉得你提示词可能有问题，这两次的脸都不是很像伊蕾娜”。

### 第三轮：手术级特征锁死与主次权重调校（PX-20261111-ARTIST-ROUKA-AZURU-FINAL）

* **纠偏方案**：
  1. **角色权重加固**：前置 `(elaina (majo no tabitabi):1.25)`；
  2. **锁死脱帽 3 大物理发型特征**：`iconic curved ahoge on top of head`（灵动弯曲呆毛） + `two thin braided sidelocks`（两鬓细麻花小辫） + `parted bangs with hair strand between eyes`（额前中分缕）；
  3. **脸型与神采拨正**：加入 `slender face, delicate sharp chin`（纤细尖下巴），删除浓腮红，改用 `confident knowing smile, slightly smug expression`（自信从容微带小自恋神态）；
  4. **画师主次分配**：原作画师主导 `artist: azuru`，Rouka 降为辅助清透笔触 `(artist: rouka:0.8)`。
* **成图表现**：头顶标志性呆毛与耳侧两缕细辫完美重现，尖尖的精致下巴与自信灵动的紫眸眼神彻底找回伊蕾娜本尊神采。
* **用户反馈**：“好了一些吧”。

---

## 核心机制突破与经验总结

1. **Danbooru 歧义消解规范**：
   - 单词 `rouka` 在日文和图库中原义为“走廊”，因此该画师在 Danbooru 与 PixAI 中的权威标准消歧义标签是带括号的 **`artist: rouka (akatyann)`**，实操中建议并列 `artist: rouka` 以保底激活。
2. **脱帽角色防漂移“三大黄金发型锚点”**：
   - 具有强辨识度标志服饰的角色（如魔女帽、面具、斗篷）一旦剥离，必须在提示词中补足微观发型锚点：**`ahoge`（呆毛） + `braided sidelocks`（鬓角小辫） + `sharp chin`（特征脸型）**，否则极易被画师的固有脸型“洗脑”。
3. **主客双画师协同法**：
   - 原作官方画师（如 Azure）权重维持在 `1.0` 或作为主调，客席个性画师（如 Rouka）降至 `0.7~0.8`。既保留了客席画师的通透润泽感，又守住了角色的灵魂长相。

---

## 成果成图证据

### 1. Rouka 单画师测试成图（软糯治愈）
![Rouka 单画师成图](../evidence/PX-20261111-ARTIST-ROUKA-STANDALONE.jpg)

### 2. 双画师初测脸型漂移对照
![Rouka + Azure 初测脸型漂移](../evidence/PX-20261111-ARTIST-ROUKA-AZURU-DRIFT.jpg)

### 3. 双画师纠偏最终成图（呆毛/小细辫/尖下巴神韵回归）
![Rouka + Azure 纠偏成图](../evidence/PX-20261111-ARTIST-ROUKA-AZURU-FINAL.jpg)
