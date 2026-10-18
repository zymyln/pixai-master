# 角色立绘工作流

## 目标

稳定生成单人立绘、半身或全身角色图，优先保证角色识别、服装层次、手部、鞋子和裁切完整。

## 先确认

- 单人还是多人
- 半身、牛仔镜头、全身或特写
- 竖图、方图或横图
- 角色身份与参考图
- 服装层级、鞋、配饰、道具
- 背景是纯色、场景还是透明感处理
- 是否需要角色设定图或多姿势

## 画幅与裁切

- 头像/半身：方图或 3:4。
- 全身立绘：竖图，常见 3:4、9:16 或 2:3。
- 全身必须解决脚、鞋和地面接触。
- 半身或牛仔镜头可以合法裁掉脚，但要明确裁切位置。
- 特写不要同时要求完整鞋履。

用户当前偏好：部分 Tsubaki.3 Flash 竖版立绘使用 M（768×1280）。这是局部偏好，不套用到横版、近景、其他模型或用户已指定尺寸的任务。

## 角色档案

先从 [characters/_template.md](../characters/_template.md) 或对应角色档案取信息，区分：

- 稳定识别信息
- 用户确认偏好
- 当前项目状态
- 参考图职责
- 未验证假设

不要自行补出未确认的服装、发饰或 LoRA。

## 提示词骨架

```text
[style, lighting, lens, aspect ratio]
single character only, [shot type], [camera angle],
[character identity: face, hair, eyes, ears/tail, body proportions],
[outfit: top, bottom, shoes, materials, layers, asymmetry, accessories],
[pose, gaze, hands, feet, ground contact],
[background and depth],
[light source and shadow],
[mood],
consistent face and outfit, natural hands, complete footwear, no extra characters
```

## 全身检查

- 双脚是否完整
- 鞋底是否落地
- 左右鞋是否一致
- 裙摆、外套和腿部层次是否清楚
- 手是否抓住或自然垂下
- 配饰是否只出现一次
- 人物是否被意外裁切

## 半身检查

- 裁切位置是否自然
- 手是否进入画面并有明确动作
- 服装层次是否在上半身可读
- 背景是否服务人物而不是抢焦点

## 输出建议

默认给出：

- 推荐模型与画幅
- 可直接复制的英文正面提示词
- 负面提示词（如适用）
- 参考图映射
- 下一轮只改一个变量

## 真实出图状态

未实际出图前，不声称某个 Seed、LoRA 或服装组合已经稳定。
