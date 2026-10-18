# 整图重绘实验案例

```yaml
experiment_id: whole_redraw_YYYYMMDD_001
objective: 保结构 / 换画风 / 提细节
entrypoint: PixAI Canvas > 整圖重繪
source_image: path_or_asset_id
source_image_version: 原始底图 / 上一轮结果
prompt: |
  <完整提示词原文>
mode: 自訂  # 或五种预设之一
strength: null  # 未显示则 null
creative_influence_enabled: true
creative_influence: 0.50
structure_preservation_enabled: true
structure_preservation_level: 0.25
preservation_duration: 0.40
match_original_colors: true
seed: null  # 无法控制则注明不可控
output_image: path_or_asset_id
scores_1_to_5:
  composition: null
  pose: null
  character_identity: null
  style_similarity: null
  rendering_quality: null
  background_character_cohesion: null
observed_changes:
  - ""
failures:
  - ""
confidence: single_run  # single_run / repeated / confirmed_ui
next_change_one_variable: ""
```

## 备注

- 参数含义仍按 `[HEURISTIC]` 处理，不能把单次结果归因到某个滑杆。
- 若无法确认底层模型或是否支持多图画风参考，写 `[UNKNOWN]`。
- 不要将 `@imageN` 直接写入整图重绘提示词并假定它有效。
