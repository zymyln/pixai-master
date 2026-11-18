# PX-20261116-NANAMI-YUZUSOFT-STYLE：在原七海柚子社画风配比、宽屏构图与 GPT 材质精修案例

## 实验结论摘要

- **角色**：在原七海（Arihara Nanami，《RIDDLE JOKER》）
- **模型**：PixAI `Tsubaki.3`（DiT.3），初测 `M` 档，定稿 `XL` 档
- **黄金画风配方（已验证 `approved`）**：
  - LoRA：`ゆずソフト-Style`（DiT.3）权重 **`0.45`**
  - 风格触发与画师串：`yuzusoft_label_detail, delicate colored lineart, dimensional cel shading, artist: muririn:1.05, artist: kobuichi:1.0`
- **关键边界发现**：
  1. **`@image` 与 LoRA 互斥导致画风回退**：在当前 `Tsubaki.3` 面板中使用 `@image1` 参考图会禁用 LoRA；即使将 `artist: muririn:1.3, artist: kobuichi:1.25` 拉高，仍无法恢复柚子社特有的清透赛璐璐眉眼与彩色细线稿，且特工服前片易变异。**对画风要求高的官方角色图优先纯文字 + LoRA，不用 `@image`。**
  2. **LoRA 权重甜蜜点为 `0.45`**：`0.8` 导致人物对称站桩与过曝泛白；`0.55` 动作恢复但仍略平；`0` LoRA 纯画师串带 `visual novel CG illustration` 会诱发白底俯拍偏置；`0.45` 搭配双画师串兼顾自然动作、立体光影与纯正柚子社脸型。
  3. **坐姿/侧面舒展构图修正**：`4:3` 近景斜侧坐容易导致人物挤在角落、脚尖被裁且眼神仍偷瞄镜头；改为 **`16:9` + `wide shot, full body completely in frame, eye-level side angle, head turned toward the side window looking away from viewer`** 后空间感与故事感明显达标。
  4. **纯色宽松衣物细节补足工作流**：即使开启 `XL` 并补充 `fabric textures, fine stitching` 等词，`ゆずソフト-Style` 的平涂倾向仍会让纯白居家卫衣显得偏素。采用 **「PixAI `Tsubaki.3` + `ゆずソフト-Style 0.45` 定画风与眉眼 -> 网页 GPT 补拉链齿/罗纹袖口/床单织物细节」** 混合流程效果最佳，既保住原汁原味画风又补齐插画质感。

## 已验证可用模板

### 1. 特工服鸭子坐（3:4，M/XL）

```text
1girl, arihara nanami, slightly high-angle front view, sitting on a soft cream rug in a wariza w-sitting pose, knees together in front and calves bent outward symmetrically to both sides on the floor, hands resting neatly on her lap, calm gentle smile, looking at viewer, long straight blonde hair with side braids, high twin-tails tied with large burgundy ribbons, crimson eyes, tilted black garrison side cap with white trim and S-emblem, black shoulder capelet with white trim, black dress with gold buttons, thin burgundy necktie, white front skirt panel with burgundy crest embroidery, white frilled petticoat hem, white gloves, no shoes, 20-denier sheer black nylon pantyhose:1.2, bright cozy room with wooden floor and soft indoor daylight, yuzusoft_label_detail, delicate colored lineart, dimensional cel shading, artist: muririn:1.05, artist: kobuichi:1.0
```

### 2. 特工服侧面床边寻物（4:3，M/XL，不看镜头）

```text
1girl, arihara nanami, side view, profile view, full body, in a cozy sunlit bedroom, kneeling on the wooden floor beside a bed and leaning forward, one hand supporting herself on the floor while the other hand slightly lifts the edge of the white bedsheet, peering intently under the bed to search for a lost item, focused searching expression with slightly furrowed brows, eyes looking down under the bed, oblivious to viewer, long straight blonde hair with side braids, high twin-tails tied with large burgundy ribbons, crimson eyes, tilted black garrison side cap with white trim and S-emblem, black shoulder capelet with white trim, black dress with gold buttons, thin burgundy necktie, white front skirt panel with burgundy crest embroidery, white frilled petticoat hem, white gloves, no shoes, 20-denier sheer black nylon pantyhose:1.2, soft natural indoor daylight, yuzusoft_label_detail, delicate colored lineart, dimensional cel shading, artist: muririn:1.05, artist: kobuichi:1.0
```

### 3. 宽屏侧坐微羞舒展 CG（16:9，M/XL，不看镜头）

```text
1girl, arihara nanami, wide shot, full body completely in frame, eye-level side angle, sitting gracefully on a spacious wooden floor in a sunlit living room, torso upright and slightly angled, both legs together and knees slightly bent upward with feet resting on the floor, one hand resting lightly on the floor beside her for support, head turned toward the side window looking away from viewer, eyes averted, shy bashful expression with soft pink blush on cheeks, long straight blonde hair with side braids, high twin-tails tied with large burgundy ribbons, crimson eyes, tilted black garrison side cap with white trim and S-emblem, black shoulder capelet with white trim, black dress with gold buttons, thin burgundy necktie, white front skirt panel with burgundy crest embroidery, white frilled petticoat hem, white gloves, no shoes, 20-denier sheer black nylon pantyhose:1.2, bright airy room with window curtains and soft afternoon sunlight, yuzusoft_label_detail, delicate colored lineart, dimensional cel shading, artist: muririn:1.05, artist: kobuichi:1.0
```

### 4. 居家服（部屋着）趴床看书（16:9，XL + GPT 精修）

```text
1girl, arihara nanami, wide shot, three-quarter side view, lying on her stomach on a cozy neat bed, propped up on her elbows on a soft pillow, reading an open paperback book with printed pages, relaxed gentle smile, looking down at the book, not looking at viewer, lower legs bent upward at the knees and swaying gently behind her, no shoes, long straight blonde hair spread loosely over her shoulders, no twin-tails, layered silky hair, fine individual hair strands, soft glossy hair highlights, crimson eyes, intricate detailed eyes, jewel-like sparkling iris, delicate eyelashes, luminous translucent skin, wide white fabric headband with a bow on the side, loose oversized white zip-up hoodie zipped up neatly to the collarbone with dark slate-grey hood lining, soft cotton fleece texture, natural fabric folds and creases, fine stitching, metallic zipper detail, dark slate-grey lounge shorts, cozy sunlit bedroom with detailed wooden furniture and gentle rim lighting from window, yuzusoft_label_detail, delicate colored lineart, dimensional cel shading, rich tonal depth, precise garment seams, fabric textures, crisp material highlights, artist: muririn:1.05, artist: kobuichi:1.0
```
