# 用户默认负面词与交付偏好

用户于 2026-10-18 明确要求：每次提供负面提示词时，同时包含其提供的默认负面词，因为输入框不一定保留默认值。此为用户输入与交付偏好，不是对所有 PixAI 模型默认配置的官方声明。

## 输出方式

- 入口优先：用户2026-10-19最新反馈当前 Tsubaki.3 面板没有看到负面词选项；该用户当前 Tsubaki.3／Flash 流程（含无图抽样）跳过整个负面词块，将必要限制写入自然语言正文，不再限定只有 `@imageN` 才跳过。以下完整合并规则仅适用于 Haruka 等支持负面提示词的模型/模式。

- 在模型/模式支持负面提示词时，提供一个完整英文代码块，合并下方基线与本轮补充词，可整段替换输入框。
- 不再只说“追加到默认词后”。不把明知需要删除的冲突词放进成品代码块，再让用户自行删除。
- 完全重复的词可去重；原始基线保留如下，作为溯源依据。
- 输出前检查正负冲突。需要删改基线时先给出一句具体说明，并直接交付已调整的完整词串；不要静默删词。
- 例如用户要求简单底色时，`simple background` 与目标冲突；要求透明背景时，`transparent background` 与目标冲突；要求素描画风时，`sketch` 与目标冲突。仅移除与本轮目标直接冲突的词，其余保留。
- 不支持负面提示词的模式，不虚构输入框或参数；按其实际支持的方式表达限制。

## 用户提供的原始基线

```text
nsfw, worst quality, bad quality, low quality, lowres, anatomical nonsense, artistic error, bad anatomy, interlocked fingers, extra fingers, text, artist name, signature, bad feet, extra toes, ugly, poorly drawn, censor, blurry, watermark, simple background, transparent background, old, oldest, glitch, deformed, mutated, disfigured, long body, bad hands, missing fingers, extra digit, fewer digits, cropped, very displeasing, sketch, jpeg artifacts, username, censored, bar_censor, mosaic_censor, conjoined, bad ai-generated, nsfw, long neck, skin blemishes, skin spots, acne, the wrong limb, error, black line, excess hands
```
