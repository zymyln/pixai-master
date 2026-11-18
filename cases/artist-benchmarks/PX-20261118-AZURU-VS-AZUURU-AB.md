# 实验案例：PX-20261118-AZURU-VS-AZUURU-AB

## 基本信息

```text
实验 ID: PX-20261118-AZURU-VS-AZUURU-AB
日期: 2026-11-18
项目: 画师串标准化／《魔女之旅》あずーる标签验证
任务: 单变量 A/B 实测 artist: azuru 与 artist: azuuru 在 Tsubaki.3 Flash 上的真实响应差异
Skill 版本: 0.1.14
可信等级: approved
```

## 目标

```text
用户想表达什么:
核实历史文档中沿用的 `artist: azuru` 与 Danbooru 规范标签 `artist: azuuru` 在 PixAI Tsubaki.3 上究竟哪一个真正被模型识别。

最重要的视觉信号:
- 轻小说水彩空气感、あずーる标志性柔和半垂微弯眼型、脸颊暖晕与欧洲小镇背景色调。

成功判据:
- 完全固定底词、模型、画幅与数量（各 x4），仅替换 `azuru` 与 `azuuru`，看两组 4 张是否出现系统性画风分化。
```

## 测试条件

```text
模型 / 模式: Tsubaki.3 Flash / text-to-image
画幅 / 分辨率: 3:4 / 864x1152
生成数量: A 组 x4，B 组 x4
Seed: random
正向提示词路径: experiments/prompts/PX-20261118-AZURU-VS-AZUURU-AB.positive.txt
负向提示词路径: none（当前 Tsubaki.3 面板无独立负面词）
参考图: none
LoRA / 权重: none
提示词助手: off
唯一改变项: A 组 `artist: azuru` vs B 组 `artist: azuuru`
```

## 结果

```text
观察到的表现:
- A 组（`artist: azuru`）：4 张均呈普通对称正脸平光输出，缺乏水彩空气感与原作神韵，且 4 张均机械裁切掉半截帽顶，实质上仅触发了底模默认的 `elaina (majo no tabitabi)` 概念。
- B 组（`artist: azuuru`）：4 张全部明显唤醒あずーる（Azure）《魔女之旅》原作轻小说插画风格——柔和半垂微弯的眼型、淡雅水彩晕染腮红、灰银发丝空气体积感、水彩笔触衣褶与小镇背景，且构图完整保留帽子轮廓。

失败或成功: 成功（形成决定性 A/B 实证，纠正历史误用拼写）
用户主观反馈: “你可以看到应该完全不一样，上面是azuru，下面是azuuru”
评分: A 组画师识别 1/5；B 组画师识别 5/5
```

## 结论

```text
可以复用的条件:
- 在 PixAI Tsubaki.3 / Tsubaki.3 Flash 中调用《魔女之旅》插画师あずーる时，唯一权威有效标签为 `artist: azuuru`（双 u）。

不应复用的场景:
- 停止继续使用 `artist: azuru`（该拼写在 Tsubaki.3 中几乎无画师响应，仅历史档案保留原记录作溯源）。
```

## 证据

```text
图片路径: 用户会话返图（A/B 8 张同屏对比截图，未入库）
提示词路径: experiments/prompts/PX-20261118-AZURU-VS-AZUURU-AB.positive.txt
```
