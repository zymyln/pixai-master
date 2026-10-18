# 高密度提示词扩写

只在复杂画面或用户明确要求“反推体/高密度扩写”时使用。简单画面优先自然语言，避免过度约束。

## 输出结构

```text
[structured tags: character/artist/count/shot/angle/subject/outfit/action/light/palette],
[English paragraph: spatial relations, contact points, light consequences, physical details, mood]
```

结构化字段放最前：

```text
character: name_(series), artist: artist_name,
1girl, solo, cowboy shot, from side, ...
```

除非用户要求，粘贴块内不要混入 `--ar`、Sampler 参数或负面提示词；这些交给 PixAI 面板。

## 十条规则

1. **把抽象锚点具体化。** 发型结构、发色、眼睛状态、服装层次，以及一个可数配件。
2. **用动词写空间关系。** 谁压着谁、谁靠着什么、手放在哪里、谁遮挡谁。
3. **每个光源都有来源和结果。** 方向、色温、受光面、阴影面、投影和反射。
4. **加入一个可判断的物理细节。** 例如倒影比光源更暗更柔、雪只积在朝上的表面、液体沿地板缝流动。
5. **颜色要有配额。** 低饱和画面只保留一个小面积高饱和点缀，或明确有限色板。
6. **用肯定句表达限制。** 不写“不要第二光源”，改写“唯一光源是吊灯，光池之外一片漆黑”。
7. **质感三件套。** 媒介质感 + 边缘处理 + 一个轻微缺陷。
8. **结尾放情绪词。** 用 quiet、serene、melancholy、tense、wistful 等编码器能理解的词。
9. **枚举接触点。** 坐在椅子上要写臀部、背、脚、手和裙摆的接触关系。
10. **文字跟随载体。** 写在布料、招牌、镜子、屏幕上的文字，要写它如何弯曲、拉伸、磨损或反读。

## 权重

```text
(tag:1.2)
```

- 从 `0.8–1.4` 开始试。
- 每张图最多给 2–3 个关键标签加权。
- 只加权会毁掉画面的锚点。
- 权重只放标签串，不放自然语言段落。
- 不要给质量词、角色字段、画师字段加权。
- 重复和同义词也会形成强调，权重只是补充。

## 构图承诺

只选一个景别和一个机位，放在标签前部。

景别：

```text
extreme close-up, close-up, portrait, upper body, cowboy shot,
full body, wide shot, very wide shot
```

机位：

```text
from above, from below, from side, from behind, straight-on,
dutch angle, overhead top-down, pov
```

可选镜头层：

```text
foreshortening, fisheye, depth of field, bokeh, panorama, vanishing point
```

全身必须解决鞋和落地；裁切必须是有意构图。

## 高级动作

- **细节预算**：明确细节集中区域，其他区域主动简化。
- **亮度顺序**：指定最亮或最饱和的元素。
- **近处细节律**：前景最近的物体细节密度最高。
- **反射规则**：倒影更暗、更柔、更冷；镜中文字反向。
- **多人账本**：写清哪些必须相同、哪些必须不同。
- **动作向量场**：头发、衣摆、粒子、速度线服从同一个力。
- **图层顺序**：海报和拼贴写清文字、人物、UI 的前后关系。
- **画中画**：屏幕、镜子、窗户里的图像降低保真度。
- **大规模重复**：写清重复单元和远近衰减。

## 模板

```text
[character/artist fields],
[count tags], [one shot distance], [one camera angle],
[subject], [outfit], [action], [environment],
[lighting], [palette], [texture],
[English paragraph: spatial relations, contact points, light consequences,
physics detail, text carrier, mood]
```

## 示例

输入：

```text
深夜书店，女孩子在看书，氛围好一点
```

输出：

```text
1girl, solo, cowboy shot, from side, bookstore, book shop, late night, midnight, indoors, standing, reading, holding book, open book, black hair, low ponytail, side bangs, half-closed eyes, downcast eyes, gentle expression, round glasses, oversized cardigan, beige cardigan, long skirt, tote bag, exactly one enamel pin on the bag strap, tall bookshelves, book spines, aisle, warm light, (single hanging lamp:1.2), only light source, pool of light, lamplight from above, dark edges, dust particles, floating dust, wooden floor, floor reflection, one red book, red accent, muted colors, warm brown palette, empty aisle, vignette, film grain, soft shadows, quiet, solitary,

A late-night bookstore aisle where the single hanging lamp is the only light in the frame: the girl stands side-on between the tall shelves, the open book held in both hands, eyes half-lowered behind her round glasses, a tote bag on her shoulder with exactly one enamel pin on its strap. The warm pool falls from directly above, striking her hair, the pages and the backs of her hands, fine dust motes drifting only inside the beam, while the shelf rows fall away into brown darkness at both ends of the aisle. The book spines survive as texture, their lettering worn illegible past the edge of the light, and one red-spined book on the shelf beside her is the single saturated accent in the whole brown palette. A faint warm reflection of the lamp sits on the floorboards below, dimmer and softer than the lamp itself. Film grain and soft-edged shadows over everything. Quiet, solitary.
```

## 自检

1. 全身是否解决鞋和脚？
2. 每个光源是否有来源、受光面和阴影结果？
3. 是否至少有一个物理细节？
4. 角色是否至少有一个可数锚点？
5. 颜色是否有配额？
6. 接触点是否枚举？
7. 是否只有一个景别和一个机位？
8. 标签串和英文段落是否都覆盖关键概念？
9. 文字是否有载体和变形？
10. 结尾是否有一两个情绪词？

## 风险

密度不等于质量。长提示词可能僵硬、冲突、过约束或让模型忽略后半段。做 A/B：

```text
A: short tags
B: natural-language paragraph
C: natural language + style block
D: dense tag + paragraph expansion
```

固定模型和画幅；Seed 只能作为起点控制，改提示词后不保证同一角色。
