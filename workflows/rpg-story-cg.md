# RPG 剧情 CG 工作流

## 目标

从故事场景和观众应感受到的情绪出发，生成有叙事、有空间、有光影的电影感 CG。不是机械复刻动画截图，也不是先堆质量词。

## 先确认

必要信息：

- 剧情瞬间：现在正发生什么？
- 角色数量与身份
- 观众视角：谁在画面中心，谁被观察？
- 情绪：安静、紧张、忧伤、危险、温柔、压迫等
- 画幅：竖版角色 CG、横版环境叙事或方图
- 参考图：角色、服装、表情、构图分别参考哪张

缺失时只使用中性的最低默认：单人、竖版、中景或牛仔镜头。光线时段、光源、镜头焦段、景深和色调必须由剧情目标决定，不默认黄昏、夜景或浅景深；在输出中说明假设。

## 设计顺序

1. 写一句剧情目标。
2. 定一个视觉中心。
3. 定景别、机位、人物占画面比例。
4. 安排前景、中景、背景。
5. 写角色外观、服装、动作、视线和接触点。
6. 写主光源、方向、色温、阴影、反射。
7. 写风、雨、烟、粒子、衣摆、发丝等变化因素。
8. 最后加风格、质感和质量约束。

## 提示词骨架

```text
[style; lighting, time of day, lens and depth of field determined by the story goal; aspect ratio]
[one-sentence story moment and location]
[character: identity, face, hair, eyes, outfit, accessories]
[pose, gaze, hands, feet, contact points]
[foreground, midground, background]
[light source, direction, color temperature, shadow, reflection]
[wind, rain, smoke, particles, fabric and hair motion]
[mood and narrative tension]
[consistency and quality constraints]
```

## 示例骨架（用户明确指定黄昏、扫帚、侧脸、忧伤）

这只是用户明确要求该组条件时的示例，不是默认倾向。

```text
cinematic anime illustration, warm dusk light, soft haze, shallow depth of field, 3:4 vertical composition,
a quiet story moment at the edge of a windswept hill,
[character identity and outfit from the reference],
she stands in a three-quarter side profile, one hand resting on the broom handle, the other holding the brim of her hat, gaze lowered toward the distant town,
the broom is planted on the grass and bears part of her weight, the hem of her robe and hair drift in the same wind direction,
the foreground grass bends away from the wind, the town and hills fall into soft atmospheric perspective,
the setting sun sits behind her at frame left, rim-lighting her cheek, hat edge and sleeve while her face stays in soft reflected shadow,
quiet, wistful, restrained melancholy,
consistent face and outfit, natural hands, correct contact with the broom, no extra characters, no text
```

## 多人 CG

- 每个角色单独命名。
- 每个角色单独写位置、比例、裁切、焦点。
- 写清谁在前、谁在后、谁看向谁、谁接触谁。
- 不要让两张角色参考图同时争夺同一张脸。

## 只改表情或眼神时

如果用户只要求修改眼神、表情或嘴巴，转到 [expression-edit.md](expression-edit.md)。不要重新设计构图、服装和背景。

## 输出检查

- 故事瞬间是否一眼可读
- 视觉中心是否清楚
- 人物与环境比例是否合理
- 光源是否一致
- 扫帚、手、帽子、衣摆和风是否物理一致
- 情绪是否克制而非靠恐怖词堆砌
- 是否只有一个主景别和一个主机位

## 三段式横版 CG 工业流程（2026-11-16 实证）

针对 16:9 中远景剧情 CG，单轮文生图容易顾此失彼，已实机验证以下三段式流程（详见 [PX-20261116-THREE-STAGE-CG-PIPELINE.md](../experiments/cases/PX-20261116-THREE-STAGE-CG-PIPELINE.md)）：

1. **Stage 1（`Tsubaki.3 Flash` XL 档）**：建立 16:9 构图、光源与远景透视。**远景切勿用 M 档**，否则小人脸细节会塌陷。
2. **Stage 2（GPT 单轮精修）**：一次性修准手部解剖、衣褶与细节完整度；**不要在 GPT 中连续多轮微调**，否则日系画风会持续走偏。
3. **Stage 3（`Tsubaki.3` 单挂 `@image1` + 画师串，不挂 LoRA）**：用 Stage 2 产物作唯一 `@image1` 洗去 GPT 感、回归纯正日系 CG（如提高权重的 `azuru + yoneyama mai`，或 `mochizuki_shiina`）。
   - **手部防漂移**：若存在非对称手势（如一手后撑扫帚、一手搭膝上），必须在 `PRESERVE` 中拆解写明左右手各自位置。
   - **严禁双同主体 `@image` 互撞**：构图定型后只挂单张 `@image1`，不要把两张不同角度的同角色飞扫帚图同时塞入参考图槽位。
   - **远景不用 `Portrait` Recipe**：`Portrait` 类 Recipe 会强迫角色看镜头并裁切全身/降低远景精度。

## 真实出图状态

本工作流只生成提示词和参数建议。真实 CG 效果需用户实际出图后记录；没有结果时不得声称已验证。
