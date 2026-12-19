# 实验案例：PX-20261219-TSUBAKI3-VS-35-EVERNIGHT-AES

## 基本信息

```text
实验 ID: PX-20261219-TSUBAKI3-VS-35-EVERNIGHT-AES
日期: 2026-12-19
项目: 崩坏星穹铁道／长夜月 跨代迁移对照
任务: Tsubaki 3.5 Flash vs Tsubaki.3 Flash 同一长夜月提示词 + aes_Stylemix 4v4 对照
Skill 版本: 0.2.1
可信等级: observed
```

## 目标

```text
用户想表达什么: 检验在 Tsubaki.3 Flash 上成立的旧提示词 + 旧 LoRA 配方，能否直接迁移到 Tsubaki 3.5 Flash 并复刻相同气质。
最重要的视觉信号: 浅铅笔飞线、低饱和灰紫雾面调、柔和朦胧神态，以及 veil 不具象化成头顶大头纱。
成功判据: 同词同设置下，对比 3.5 Flash 与 3 Flash 的精致度、字面词执行和角色/画风差异，并标注结论边界。
```

## 测试条件

```text
历史参考图「長夜月 手绘」参数页:
模型 / 模式: Tsubaki.3 Flash（PixAI DiT.3，模式：閃速）
外置 LoRA: 单挂 aes_Stylemix（未挂 Honkai : Star Rail Art 或 Beautiful Eyes）
尺寸: 864 x 1152（3:4）
未显示字段: 具体 LoRA 权重数值、品质档标签（M/L/XL）、预设开关状态、Seed（均未显示，不补写）
视觉特征: 发梢与外轮廓带浅铅笔飞线，脸部和红瞳线条相对收紧（“内净外草”），低饱和灰紫雾面调，裸手托掌放松微弯，神态柔和，veil 未具象化成头顶大头纱。

本次跨代测试:
模型: Tsubaki 3.5 Flash vs Tsubaki.3 Flash（4v4 完全同设置对照）；另 1 张 Tsubaki 3.5（非 Flash）单张观察
外置 LoRA / 权重: 单挂 aes_Stylemix，权重 0.7
预设: 调为「女性」
画幅 / 分辨率: 864 x 1152 / 3:4
Seed: 未记录 / 以原面板为准
品质档: 未记录 / 以原面板为准
正向提示词路径: cases/prompts/PX-20261219-TSUBAKI3-VS-35-EVERNIGHT-AES.positive.txt
负向提示词路径: N/A（Tsubaki 无独立负面词框）
参考图: none
参考图职责: N/A
参考图强度: N/A
Recipe: 未显示
画师标签: 无
提示词助手: 未显示
自动补全: 未显示
唯一改变项: 模型代际（Tsubaki 3.5 Flash vs Tsubaki.3 Flash；另 1 张 3.5 非 Flash 观察）
```

## 跨代对照观察

```text
Tsubaki 3.5（非 Flash，1 张）:
精致感拉满、几乎无草线、高对比硬高光；头顶出现左右对称且边缘清晰的透明大头纱；前景右手变成黑手套（带银环和白色指尖/甲面）且五指僵硬张开；笑容更锋利。

Tsubaki 3.5 Flash（4 张）:
整体明显更精致平滑、强蓝紫逆光光晕与高对比亮边；4/4 未出现明显铅笔飞线，aes_Stylemix 的淡手绘感明显减弱；4/4 将原词 `ethereal semi-transparent veil details` 具象化成头顶头纱（其中 2 张哥特蕾丝边、2 张透明拱形纱）；4/4 保持裸手（未出现 3.5 非 Flash 的黑手套）；神态收敛度好于 3.5 非 Flash，但仍比 3 Flash 锋利工整。

Tsubaki.3 Flash（4 张）:
4/4 保持低饱和灰紫雾面调，外轮廓与发梢保留浅铅笔飞线与呼吸感；前 3 张头顶几乎无实体头纱，第 4 张仅两侧带少量暗纱融入阴影；表情更柔和朦胧。

客观短板:
两排前景伸手各自存在轻微指节发散/比例偏飘（3.5 Flash 部分图指缝偏宽，3 Flash 部分图掌心指节略散、边缘偏糊）；3.5 Flash 的线稿锐度与字面词执行度更高。
```

## 结果

```text
观察到的表现:
整体上 Tsubaki 3.5 Flash 比 Tsubaki.3 Flash 更精致、抛光完成度更高、对字面描述词的执行也更严格。
失败或成功:
跨代直接照搬未复刻 3 Flash 的原有气质；旧配方需按目标风格重新调整。
与基线的差异:
3.5 Flash 精致度、锐度与字面词执行更高，但 aes_Stylemix 手绘草线明显减弱且 `veil` 具象成头纱；3 Flash 保留雾面手绘呼吸感与柔和神态。
用户主观反馈:
未记录。
评分:
未记录。
```

## 结论

```text
可以复用的条件:
跨代使用旧词 + 旧 LoRA 前，按目标风格清理会被字面放大的修饰词、复核预设开关、重测 LoRA 权重/词表；必要时直接按风格诉求分流回 3 Flash。
不应复用的场景:
把 Tsubaki.3 Flash 上跑通的旧提示词 + LoRA 配方原封不动照搬到 Tsubaki 3.5 Flash 并期待复刻相同气质。
边界:
该结论目前仅基于长夜月 aes_Stylemix 单例 4v4 对照（外加 1 张 Tsubaki 3.5 非 Flash 单张观察），不代表“所有 LoRA 在 3.5 Flash 上必然失效”；未实测的 3.5 替代参数不要编造。
下一步:
另行单变量验证字面词清理、预设复核与 aes_Stylemix 权重重测后再沉淀通用规则。
```

## 提示词差异备注

本次原词与旧档 `cases/prompts/PX-20261109-EVERNIGHT-AES-STYLEMIX.positive.txt` 存在差异：本次原词新增前置 `copyright: honkai:_star_rail` 行，第二行重复 `character:` 标签并将 `Character Pose:` 并入标签行，且末尾 `masterpiece` 前为单空格；旧档以 `sketchy linework,character:` 合并开头、`Character Pose:` 独立成行，且 `masterpiece` 前为双空格。本次原词已另存为新文件，未覆写旧档。

## 证据

```text
图片路径: 未上传图片；对照过程与观察以本案例文字叙述为准（含原参数页、3.5 非 Flash 单张、3.5 Flash 四连图、3.5f vs 3f 4v4 对照图）
提示词路径: cases/prompts/PX-20261219-TSUBAKI3-VS-35-EVERNIGHT-AES.positive.txt
其他记录: 旧参考案例 cases/lora-styles/PX-20261109-EVERNIGHT-AES-STYLEMIX.md（仅作历史参考，未改写）
```
