# 整图重绘实验案例：PX-20261118-WHOLE-REDRAW-LAPPING-CG

```yaml
experiment_id: whole_redraw_20261118_001
objective: 保双人膝枕结构与闭眼安睡神态，同时将 GPT 风格彻底洗为日系动画 / 轻小说 CG
entrypoint: PixAI Canvas > 整圖重繪
source_image: 用户会话底图（16:9 树荫双人膝枕闭眼 CG，未入库）
source_image_version: 原始底图（闭眼版）
prompt: experiments/prompts/PX-20261118-WHOLE-REDRAW-LAPPING-CG.positive.txt
mode: 自訂
strength: 0.70  # 同轮还对照了 0.60 与 0.80；0.70 为甜蜜点
creative_influence_enabled: true
creative_influence: 0.60  # 0.60 轮为 0.50
structure_preservation_enabled: true
structure_preservation_level: 0.50
preservation_duration: 0.40
match_original_colors: false
seed: null
output_image: 用户会话截图（0.6/0.8 tomose shunsaku、0.7 eufoniuz、0.7 eufoniuz+keihh）
scores_1_to_5:
  composition: 5
  pose: 5
  character_identity: 5
  style_similarity: 5
  rendering_quality: 5
  background_character_cohesion: 5
observed_changes:
  - "強度 0.60 + 創意影響 0.50 + 結構保留 0.50/0.40 + 匹配原圖色彩 关（tomose shunsaku）：保住闭眼与低头凝视，成功拉出实教轻小说眼型与红晕，结构零漂移"
  - "強度 0.80 + 創意影響 0.60（tomose shunsaku）：100% 彻底洗成实教彩虹发丝光泽风且双腿依然保住，但伊蕾娜闭眼被改写为睁眼"
  - "強度 0.70 + 創意影響 0.60（artist: eufoniuz）：卡中黄金甜蜜点——彻底洗成清澈剧场版 2D 动画赛璐璐（双人发束、草地树荫全盘统一），同时 100% 保住闭眼安睡、粉发麻花辫与平直双腿"
  - "強度 0.70 + 創意影響 0.60（eufoniuz:0.95 + keihh:0.65）：多出一层空气光晕与微光粒子，氛围更梦幻温婉，但粉发麻花辫简化成耳侧盘发"
failures:
  - "此前在強度 0.60 且結構保留 0 时直接用更具創意预设或纯 @image1 重绘双人膝枕，容易引发崩眼、手误搭帽与双腿弯折变形"
confidence: repeated
next_change_one_variable: "后续复杂双人 CG 固定以此 0.70 自訂基线起手；若遇强设定道具（如封印石、直石板路）需要背景零像素改动，则改走画布「局部重繪」只遮罩人物（羽化 8，強度 0.45）"
```

## 备注

- 面板底层模型未显示，仍按 `[UNKNOWN]` 处理；各滑杆组合结论基于本次多组对照观察 `[OBS]`，作为高效工作起点 `[HEURISTIC]` 留存，不冒充官方数学规则。
- 未在整图重绘提示词中使用 `@imageN`。
- 同日另验证了 **画布「局部重繪」** 锁定强设定道具（紫色封印石 / 水平石板路）：只遮罩人物与扫帚（`羽化 = 8`、`強度 = 0.45`，提示词写整图上下文，如 `azuru:1.0 + norigure18:0.85`）可做到背景与道具 100% 零漂移，同时剥离 GPT 厚涂感。
