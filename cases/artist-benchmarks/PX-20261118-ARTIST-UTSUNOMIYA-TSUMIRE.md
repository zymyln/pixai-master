# 实验案例：PX-20261118-ARTIST-UTSUNOMIYA-TSUMIRE

## 基本信息

```text
实验 ID: PX-20261118-ARTIST-UTSUNOMIYA-TSUMIRE
日期: 2026-11-18
项目: 画师串标准化／宇都宮つみれ（和泉妃爱画风）
任务: 验证 artist: utsunomiya tsumire 在 PixAI 上对和泉妃爱（まどそふと）游戏画风的复刻效果
Skill 版本: 0.1.14
可信等级: approved
```

## 目标

```text
用户想表达什么:
测试画师标签 `artist: utsunomiya tsumire`（宇都宮つみれ）在 PixAI 中是否被识别，并能否稳定复刻《ハミダシクリエイティブ》和泉妃爱所属的游戏立绘/CG 画风。

最重要的视觉信号:
- まどそふと / 宇都宮つみれ特有的废萌 Galgame 甜美五官比例、通透彩线稿与柔和光影质感。

成功判据:
- 用户实际出图确认该画师标签可用，且呈现目标游戏画风。
```

## 测试条件

```text
模型 / 模式: unknown（用户自行在 PixAI 实测，未附具体面板截图）
UI 版本 / 面板备注: 
画幅 / 分辨率: unknown
生成数量: unknown
Seed: unknown
正向提示词路径: unknown（用户自行测试）
负向提示词路径: unknown
参考图: unknown
参考图职责: 
参考图强度: 
LoRA / 权重: unknown
Recipe: unknown
画师标签: artist: utsunomiya tsumire
品质标签: unknown
提示词助手: unknown
自动补全: unknown
唯一改变项: 引入画师标签 artist: utsunomiya tsumire
```

## 结果

```text
观察到的表现:
用户自行实机测试确认 `artist: utsunomiya tsumire` 可有效触发并复刻和泉妃爱的游戏画风。

失败或成功: 成功
与基线的差异: 从未测试状态晋升为已验证可用 Galgame 画师标签
用户主观反馈: “utsunomiya tsumire这个画师串我刚刚自己测试过了，是可以用的，可以复刻和泉妃爱的游戏画风。”
评分: 
```

## 结论

```text
可以复用的条件:
- 需要废萌 Galgame（まどそふと / 和泉妃爱方向）游戏立绘或 CG 画风时，可直接使用 `artist: utsunomiya tsumire`。
- 按本技能画师串通用规则，该已验证标签默认同时适用于 `Tsubaki.3`、`Haruka v2` 与画布「垫图重绘」。

不应复用的场景:
- 具体最佳权重配比、以及与其他角色/LoRA 混配时的洗脑边界尚未经过多轮单变量对照，首次跨角色复用时建议从默认 `1.0` 起测，若强个性角色被覆盖再适当降权（如 `0.75~0.85`）。
```

## 证据

```text
图片路径: 用户自行实测，未上传会话截图
提示词路径: unknown
其他记录: 已收录至 references/artist-strings.md 与 cases/experiment-log.csv
```
