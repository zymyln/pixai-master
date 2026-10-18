# Whole Image Redraw Experiments

本目录只记录 PixAI 画布「整圖重繪」实验，不与 Tsubaki.3 `@图片` 或 Haruka v2 Img2Img 混用。

## 规则

1. 每轮只改一个主要变量。
2. 保留原始底图、上一轮最佳图和本轮结果。
3. 记录最终显示的模式：五种预设之一，或「自訂」。
4. 选择预设后手动修改高级参数，最终模式必须记为「自訂」。
5. 未显示或无法确认的参数写 `unknown` / `null`，不补猜。
6. 分开评价结构、角色身份、画风、细节、背景和人工痕迹。

## 索引

在 `experiments/experiment-log.csv` 建立索引，使用 `project=whole-redraw`，任务写清是保结构、改画风还是提细节。不要在 CSV 中新增未知字段。

单案例使用 `_case-template.md`。
