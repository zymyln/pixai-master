# PX-20261023-LOOPTOWN-OPENING-CG

状态：`hypothesis`（提示词已交付，尚未真实出图验证）
日期：2026-10-23
项目：循环小镇 开场 CG（伊蕾娜乘扫帚愉快飞行）
出口：PixAI Tsubaki.3，横版剧情 CG
关联：`references/tsubaki3.md` 第八节草原飞行模板、`characters/elaina.md`

## 目标与判断

- 剧情瞬间：故事开场，伊蕾娜飞在空中，正在享受飞行本身，还没有抵达小镇。
- 情绪：轻快、愉快、开阔。取参考图的**愉悦微笑**，不外放成大笑（要更外放时再加一档词）。
- 视觉中心：侧坐姿势 + 手扶帽檐 + 扬起的笑，三者方向一致。
- "飞行中的感觉"靠四件事表达，不靠运动模糊：① 头发与衣摆同时向后；② 扫帚前倾；③ 云与地面以软透视掠过；④ 双脚悬空、膝盖微屈。
- 画幅：横版开场，16:9。
- 构图：**与参考图大幅不同**。参考图是仰角大特写、腿部占满前景；本片改为平视偏高的中远景，人物约 1/3 画高，环境占多数，双脚完整在画内。

## 参考图映射

用户于 2026-10-23 提供 `伊蕾娜飞行参考.webp`（本地 `C:\Users\Elaina\Desktop\`），明确要求「就这种感觉，但构图必须大大改变」。据此：

| 引用 | 用途（用户指定 + 助手细化） | 必须保留 | 必须改变 |
|---|---|---|---|
| `@image1` | **角色造型 + 天空氛围**参考，**不承担构图** | 脸型、紫色虹膜、微红脸颊、愉悦微笑；银白偏丁香的长发；宽檐黑帽配粉紫内衬；白衬衫＋金色大蝴蝶结领结；黑长袍配浅色内里；粉色蕾丝边短裤；黑长靴配粉口金边；金色怀表吊坠；侧坐扫帚＋一手扶帽檐 | 机位从仰角改平视偏高；景别从大特写改中远景；人物占比降到约 1/3；去掉前景巨腿；补上草原、道路、小镇、远山、两侧云层 |

造型说明：以上服装是按这张参考图描述的，**只用于本轮**，不写进角色档案当真锁定设定。
另：当前面板 `@imageN` 与 LoRA 不能同时开，且没有独立负面词框，限制已写进正文。

## 版本 B：参考图版（首轮就跑这个）

整段粘贴进提示词框，参考图作为 `@image1` 上传。

```text
Use @image1 as the character and atmosphere reference only. Do not copy its camera angle, framing or character scale.

PRESERVE:
- face shape, violet eyes, slightly flushed cheeks and the happy closed-mouth smile
- long pale silver-lilac hair with loose flowing strands
- wide-brimmed black witch hat with pink-purple lining
- white blouse, large gold-yellow ribbon bow at the collar, black long coat with pale lilac lining
- pink shorts with white lace trim, black boots with pink cuffs and gold edging
- small gold pocket-watch pendant
- sitting sideways on the broom with one hand holding the hat brim

CHANGE - this is the main point of this image:
- camera: from a low-angle close-up to a wide eye-level view, camera almost level with her, only slightly raised
- scale: she now takes about one third of the frame height, full body including both boots clearly inside the frame
- no oversized legs in the foreground, both legs hang down freely in the open air
- the broom crosses the lower half of the frame as a gentle diagonal, bristles at frame right
- add the world she is flying over: green meadows far below, a winding dirt road, a small town with tiled roofs and a church spire in the valley, layered blue mountains on the horizon, large drifting cumulus clouds on both sides of the frame

Beautiful anime illustration, bright summer daylight, clear blue sky, delicate linework, gentle cel shading, cinematic wide landscape composition.

An opening key visual: Elaina flies high above a vast green countryside on her broom, enjoying the ride.

Her long hair and the hem of her coat stream backward to the same side in the wind, the gold bow flutters. The broom tilts slightly forward as if gliding, the pink cuffs of her boots catch the light.

Strong sunlight from the upper right through thin clouds, warm highlights along the hat brim, cheek, shoulder and the edge of her coat, bright reflected light from the clouds below, soft blue shadow under the broom and on her legs. The grass below bends in moving waves, a few leaves and petals swirl past in the wind.

Joyful, light-hearted, a sense of speed and open air. Single character, full body visible, both hands with five fingers, feet touching nothing, clean image without heavy motion blur, no text, no logo, no watermark.
```

## 版本 A：无参考图基准（对照用，可跳过）

想单独验证构图能否成立时用这版，不加参考图。服装词已按参考图校正。

```text
Beautiful anime illustration, bright summer daylight, clear blue sky, soft white cumulus clouds, delicate linework, gentle cel shading with warm sunlight, cinematic wide landscape composition.

An opening key visual: Elaina flies high above a vast green countryside on her broom, enjoying the ride.

elaina (majo no tabitabi), 1girl, solo, long pale silver-lilac hair, violet eyes with bright highlights, wide-brimmed black witch hat with pink-purple lining, white blouse, large gold-yellow ribbon bow at the collar, black long coat with pale lilac lining, pink shorts with white lace trim, black boots with pink cuffs, sitting sideways on a flying broom.

Camera is almost level with her, slightly raised, wide view. She sits sideways on the broom with both legs hanging down, knees slightly bent, her feet clearly suspended in the air. One hand rests on the broom shaft, the other holds the brim of her hat against the wind. She looks ahead over the landscape with a happy smile.

Her long hair and the hem of her coat stream backward to the same side in the wind. The broom crosses the lower half of the frame as a gentle diagonal, tilting slightly forward as if gliding. Far below, green meadows, hedgerows and a winding dirt road pass by in soft perspective; a small town with tiled roofs and a church spire sits in the valley ahead. Layered blue mountains and large white clouds fill the horizon.

Strong sunlight from the upper right, warm highlights along her hat brim, cheek, shoulder and the edge of her coat, bright reflected light from the clouds below, cool blue shadow under the broom and on her legs.

Joyful, light-hearted, a sense of speed and open air. Single character, full body visible, both hands with five fingers, feet touching nothing, clean image without heavy motion blur, no text, no logo, no watermark.
```

## 版本 C：网页 GPT 版（用户自行操作，本技能不代调）

与 Tsubaki.3 的差别：GPT 不吃 `@imageN` 语法，也吃不准"1/3 画高"这种量化数字，但它对**段落式自然语言**和**分条禁令**的服从度更高。因此这版改成中文分条指令，把"人不能变、构图必须变"提到最前面。

使用顺序：先上传 `伊蕾娜飞行参考.webp` → 再粘贴下面全文 → 一轮只让它改一处。

```text
请根据我上传的这张参考图，重新构图，生成一张 16:9 横版游戏开场 CG。

【必须保持不变】
1. 角色就是参考图里的同一个人，不要重新设计她的脸：紫色眼睛、略带红晕的脸颊、愉快的抿嘴微笑、侧脸轮廓都要一致。
2. 头发是银白色偏淡丁香色，长发带碎发与细辫。
3. 服装细节全部保留：黑色宽檐女巫帽（内衬粉紫色）、白色衬衫、领口金色大蝴蝶结、黑色长外套（内衬浅丁香色）、粉色蕾丝边短裤、黑色短靴（粉色靴口加金色边缘）、胸前的小金怀表吊坠。
4. 姿势保留：侧坐在扫帚上，一只手扶住帽檐。
5. 氛围保留：晴朗夏日、蓝天、白云、明亮通透的光。

【必须大幅改变——这一版的重点】
1. 机位：参考图是低机位仰拍，请改成接近平视、只略高一点点的视角。
2. 景别：从大腿以上的大特写改成中远景，全身可见，两只靴子都要在画面内。
3. 人物占比：只占画面高度约五分之一，整个画面约七成是风景和天空。
4. 不要前景巨腿，双腿自然垂在空气中，膝盖微屈，双脚不接触任何东西。
5. 补上她飞过的世界：下方辽阔的绿色草原、一条蜿蜒土路、山谷里带瓦顶和教堂尖顶的小镇、远处层叠的蓝色山脉、画面两侧大朵积云。
6. 扫帚从画面左下斜穿到右侧，呈一条缓斜线，微微前倾像在滑翔。
7. 视线看向前进方向，不要看镜头。

【光线】
阳光从右上方透过薄云，帽檐、脸颊、肩膀和外袍边缘有暖色高光；下方云层反射亮光；扫帚下方与腿部是偏冷的蓝色阴影。

【风格与限制】
精致的日式动画插画，线条干净，柔和的赛璐璐上色，色彩明快通透。
只要一个人；不要文字、logo、水印、边框；不要模糊或运动模糊；双手五指正常。

输出 16:9 横版。
```

GPT 特有的坑与补救句：

| 现象 | 补一句 |
|---|---|
| 把角色重画成另一个人 | 保留参考图角色的脸和服装，其他部分才可以重画 |
| 人物还是太大 | 人物再缩小，让风景占画面七成以上 |
| 缩得过头、人变成小点 | 人物稍微放大，约占画面高度五分之一 |
| 又回到仰角 | 机位固定在平视，不要从下往上看她 |
| 造型细节丢失（金蝴蝶结、粉靴口） | 逐一重述丢失的那一项，不要让它自由发挥 |

## 版本 D：第二轮完整替换版（改腿姿与视线）

依据 2026-10-23 PixAI 回传，只改三处，其余沿用版本 B：腿的关节与朝向、占比收到 1/4、视线明确不看镜头。风向句合并为一句，减少模型拆开理解的机会。

```text
Use @image1 as the character and atmosphere reference only. Do not copy its camera angle, framing or character scale.

PRESERVE:
- face shape, violet eyes, slightly flushed cheeks and the happy smile
- long pale silver-lilac hair with loose flowing strands
- wide-brimmed black witch hat with pink-purple lining
- white blouse, large gold-yellow ribbon bow at the collar, black long coat with pale lilac lining
- pink shorts with white lace trim, black boots with pink cuffs and gold edging
- small gold pocket-watch pendant
- sitting sideways on the broom with one hand holding the hat brim

CHANGE - this is the main point of this image:
- camera: wide eye-level view, almost level with her, only slightly raised
- scale: she takes about one quarter of the frame height
- legs: seen from the side, both legs are on the same side of the broom shaft, knees bent, shins hanging below the broom, boot toes pointing down. She is not stretching her legs forward and her knees are not lifted in front of her.
- the broom crosses the lower frame as a gentle diagonal, bristles at frame right
- add the world she is flying over: green meadows far below, a winding dirt road, a small town with tiled roofs and a church spire in the valley, layered blue mountains on the horizon, large drifting cumulus clouds on both sides of the frame

Beautiful anime illustration, bright summer daylight, clear blue sky, delicate linework, gentle cel shading, cinematic wide landscape composition. Open air and distant grassland fill the space below the broom, not her legs.

An opening key visual: Elaina flies high above a vast green countryside on her broom, enjoying the ride.

Her head is turned toward the far end of the broom: she looks ahead over the landscape and not at the viewer. Her hair and the hem of her coat stream backward to the same side, away from her face. The broom tilts slightly forward as if gliding, the pink cuffs of her boots catch the light.

Strong sunlight from the upper right through thin clouds, warm highlights along the hat brim, cheek, shoulder and the edge of her coat, bright reflected light from the clouds below, soft blue shadow under the broom and on her legs. The grass below bends in moving waves, a few leaves and petals swirl past in the wind.

Joyful, light-hearted, a sense of speed and open air. Single character, both hands with five fingers, feet touching nothing, clean image without heavy motion blur, no text, no logo, no watermark.
```

失败时的两档补救（一次只加一档）：

| 现象 | 追加句 |
|---|---|
| 腿还是往前伸 | `her knees are tucked slightly behind the broom shaft, only her boots show below it` |
| 人还是太大 | `she is small in the frame, the landscape dominates` |
| 又看镜头 | `in profile, her face turned away from the camera` |

## 版本 E：画风修正（双参考）

### 2026-10-23 GPT 版回传：构图合格，画风不合格

用户用版本 C 在网页 GPT 出图（`gpt伊蕾娜cg.png`，约 1086×613）。状态：**构图通过了，画风要退回重做**。

| 项 | 判定 |
|---|---|
| 腿姿 | ✅ 终于垂下来了，膝盖弯曲、靴尖朝下、双脚悬空 |
| 机位与占比 | ✅ 平视、人物约 45%，环境占优 |
| 纵深层次 | ✅ 前景花丛石墙 → 中景城镇 → 远景山脉，三段清楚 |
| 背景内容 | ⚠️ 跑成"湖畔城堡度假地"，有湖和城堡；本作开场要草原＋小镇，不要湖 |
| 画风 | ❌ 核心问题，见下 |

**画风差在哪（逐条对比 `@image1` 官方参考）**

1. 渲染方式：GPT 出的是高精度插画——软阴影、体积光、空气感、边缘模糊；参考图是**动画赛璐璐**，阴影边界硬、色块干净。
2. 线条：GPT 版线稿偏细且局部断掉，靠色块堆形体；参考图是统一、清晰、可数的线。
3. 眼睛：GPT 版眼形被压窄拉长，高光结构单薄；参考图是大眼、多层高光、瞳孔清晰。
4. 脸型：GPT 版下颌偏尖、气质成熟；参考图更圆润、更少女。
5. 色彩：GPT 版偏淡偏灰、层次靠渐变；参考图饱和度高、明快。
6. 造型漂移：帽子从挺括尖顶变成软塌并多出帽子装饰；胸口金色吊坠被放大成奖章；外套下摆边长并外翻露出大片内衬；靴口的粉色翻边与金扣是参考图没有的。

**结论**：构图与画风要分开解决。GPT 的默认审美就是往"高精度插画"跑，继续用它修画风只会越修越插画。**构图定在这张，画风回 Tsubaki.3 重出。**

### 提示词（双参考：`@image1` 官方图管人和画风，`@image2` GPT 图只管布局）

```text
Two reference images with different jobs. Do not blend their styles.

@image1 controls the character and the rendering style.
@image2 controls only the layout: camera angle, her scale in the frame, leg pose, broom line and the layering of foreground, middle ground and background.

If they conflict: @image1 wins for face, costume and painting style; @image2 wins only for layout.

PRESERVE from @image1:
- rounder youthful face, large violet eyes with layered highlights, pink blush
- cel shading with hard shadow edges, flat color blocks, crisp clean lineart, high saturation
- pointed wide-brimmed black hat with pink-purple lining, no bells or extra ornaments on the hat
- white blouse with a lace front, one large gold-yellow ribbon bow, small gold pocket-watch pendant
- black long coat ending at the hip with pale lilac lining, pink lace-trimmed shorts, black boots with pink cuffs
- sitting sideways on the broom, one hand holding the hat brim

TAKE from @image2 (layout only):
- eye-level wide view, she takes about 45 percent of the frame height
- both legs on the same side of the broom, knees bent, shins hanging down, boot toes pointing down
- the broom crosses the frame as a long diagonal from the left edge, bristles at frame left
- foreground ridge with small flowers along the bottom edge, then a town, then distant ranges

CHANGE from @image2:
- remove the lake and the castle, they are not in this scene
- replace the background with open green grassland, a winding dirt road, a small town with tiled roofs and a church spire in the valley, layered blue mountains on the horizon
- do not copy its soft painterly light, haze or shallow depth of field

Style lock, this is the most important part: TV anime screencap look, cel shading with hard shadow edges, flat color blocks, crisp thin lineart, limited and high-saturation palette, two-tone shading on skin and cloth, minimal gradients. No volumetric god rays, no haze, no bloom, no painterly texture, no soft focus, no airbrushed rendering.

An opening key visual: Elaina flies above a vast green countryside on her broom, enjoying the ride, bright summer daylight, clear blue sky, large cumulus clouds.

Her head is turned toward the far end of the broom: she looks ahead over the landscape, not at the viewer. Her hair and the hem of her coat stream backward to the same side, away from her face.

Strong sunlight from the upper right, hard-edged shadow on the underside of the hat brim, her sleeves and the broom, warm reflected light from the clouds below.

Joyful and light-hearted. Single character, both hands with five fingers, feet touching nothing, clean image, no text, no logo, no watermark.
```

如果面板只允许挂一张参考图：用 `@image1`（官方图）管人和画风，布局描述改回版本 D 的文字，并把上面的 Style lock 整段保留——画风这一层**必须靠词锁**，不能只靠"anime style"这种空话。

下一轮只判断一件事：**阴影边界是不是硬的、色块是不是干净的**。软了就再压，一次加一档 `flat colors, no gradients`。

## 版本 F：改用旧 CG 当画风参考（锁词方向反转）

用户 2026-10-23 决定：**官方动画画风也不要**，改用旧项目第一章结尾 CG `ch1_ending_field_dusk.png`（2048×1144，黄昏草原骑扫帚）作为画风基准。

### 旧 CG 的实际画法（读图观察）

- 柔和赛璐璐 + 轻微渐变，阴影边缘偏软但有形，不是硬切平涂。
- 线稿细、干净，线色随局部颜色走（不是纯黑线）。
- 阴影偏**紫色**，不用灰或黑。
- 强方向性逆光，帽檐、头发、披风外缘有明显边缘光。
- 背景是分层笔触感的绘画，远山低对比，空气里有细小光点。
- 饱和度中等偏高，暖光对冷影。

与官方参考图的差别：官方更平、更硬、更像 TV 动画截图；旧 CG 更柔、更暖、更有视觉小说 CG 的空气感。用户选后者。

**同时必须注意的造型差异**：旧 CG 里伊蕾娜是**跨坐扫帚、紫黑靴、黑色短裙**；本轮目标是**侧坐垂腿、黑靴粉口、粉蕾丝短裤**。所以旧 CG 只能借画风，造型与姿势一律不准抄。这条已写进提示词的禁止项。

### 提示词（`@image1` = ch1_ending_field_dusk.png 管画风，`@image2` = gpt伊蕾娜cg.png 管布局与造型）

```text
Two reference images with different jobs.

@image1 is the style reference only: copy its rendering, line quality, color treatment and light handling. Do not copy its character design, its pose, its sunset time of day or its composition.
@image2 is the layout and costume reference: camera angle, her scale in the frame, leg pose, broom line, the layering of the background, and her clothing details.

If they conflict: @image1 wins for rendering and color; @image2 wins for layout, pose and costume.

TAKE from @image1 (style only):
- soft cel shading with gentle gradients, not flat hard-edged shading
- clean thin lineart with slightly colored line weight
- purple-tinted shadows instead of gray or black
- strong rim light along the hat brim, hair and coat edge
- layered painterly background with low-contrast distant mountains
- small floating light specks in the air
- medium-high saturation, warm light against cool shadow

TAKE from @image2 (layout and costume):
- eye-level wide view, she takes about 45 percent of the frame height
- both legs on the same side of the broom, knees bent, shins hanging down, boot toes pointing down
- long diagonal broom from the left edge, bristles at frame left
- foreground ridge with small flowers, then a town, then distant ranges
- costume: pointed wide-brimmed black hat with pink-purple lining, white blouse with a lace front, one large gold-yellow ribbon bow, small gold pocket-watch pendant, black coat ending at the hip with pale lilac lining, pink lace-trimmed shorts, black boots with pink cuffs

CHANGE from @image2:
- remove the lake and the castle, they are not in this scene
- background becomes open green grassland, a winding dirt road, a small town with tiled roofs and a church spire in the valley

Do not copy from @image1: her purple boots, her crossed-leg riding pose, her black skirt, her sunset sky.

An opening key visual: Elaina flies above a vast green countryside on her broom, enjoying the ride. Bright summer daylight, clear blue sky, large cumulus clouds, sunlight from the upper right through thin clouds.

Her head is turned toward the far end of the broom: she looks ahead over the landscape, not at the viewer. Her hair and the hem of her coat stream backward to the same side, away from her face, the gold bow fluttering.

Warm highlights along the hat brim, cheek, shoulder and the edge of her coat, bright reflected light from the clouds below, soft purple-toned shadow under the broom and on her legs.

Joyful and light-hearted. Single character, both hands with five fingers, feet touching nothing, clean image, no text, no logo, no watermark.
```

如果开场想要黄昏（与旧 CG 同时段，风险是与第一章尾声撞氛围）：把 `Bright summer daylight, clear blue sky, large cumulus clouds, sunlight from the upper right through thin clouds.` 替换为 `Late afternoon golden light, warm low sun from frame left, the sky turning orange and violet at the horizon, the grassland lit from the side.` 建议先用白天版，片头用黄昏会让两个 CG 在记忆里混成一场。

## 版本 G：造型照旧 CG，画风用提示词探索

用户 2026-10-23 再定：**人物服装与骑姿沿用旧 CG 那一套**（跨坐、紫黑靴、深色短裙），**画风不再靠参考图锁，改为提示词探索**。

这样职责就干净了：参考图只留一张管布局（GPT 那张，横版平视、三层纵深、草原小镇），造型与画风全部由文字控制。

### 造型基线（照 `ch1_ending_field_dusk.png`）

- 宽檐帽：黑色帽身带暗紫调，帽侧一枚小金环。
- 披风：黑紫色，内衬浅粉。
- 上衣：白衬衫，领口一个大号金黄连结，垂两条带尾。
- 下装：深色短裙。
- 靴：暗紫黑色，及小腿，靴口浅色翻边。
- 骑姿：**跨坐**——一条腿在扫帚杆前、一条在杆后，两膝弯曲，靴子分垂两侧。
- 一手握杆、一手扶帽檐；银白长发，紫眼，颊部微红，愉快微笑。

### 基础模板（仅存档参考，已被下方 G1 完整版取代，不要直接交付这一版）

```text
Beautiful anime game CG illustration. [STYLE]

An opening key visual: Elaina flies above a vast green countryside on her broom, enjoying the ride.

elaina (majo no tabitabi), 1girl, solo, long silver-white hair, violet eyes, slightly flushed cheeks, a happy smile.

She straddles the broom: one leg in front of the shaft and one behind it, both knees bent, her boots hanging down on either side, feet touching nothing. One hand rests on the shaft before her, the other holds the brim of her hat against the wind.

Costume: wide-brimmed black witch hat with a dark violet crown and a small gold ring on the side, black-violet cape with pale pink lining, white blouse, large gold-yellow ribbon bow at the collar with two hanging tails, dark short skirt, dark violet boots with pale cuffs reaching mid-calf.

The broom crosses the frame as a long diagonal, tilting forward as if gliding. Far below: green grassland, a winding dirt road, a small town with tiled roofs and a church spire in the valley, layered blue mountains on the horizon, large cumulus clouds in a clear sky.

She looks ahead over the landscape, not at the viewer. Her long hair and the cape stream backward to the same side.

Light: bright summer sunlight from the upper right, rim light along the hat brim, hair and cape edge, soft purple-toned shadow under the broom and on her legs.

Joyful, light-hearted. Single character, five fingers on each hand, no text, no logo, no watermark.
```

### G1 完整版（默认主推，直接整段复制，不含占位符）

用户 2026-10-23 要求：不要给 `[STYLE]` 这类占位模板让用户自己拼，交付必须是可直接粘贴的完整版。此版为 S1 柔和赛璐璐已融合的成品。

```text
Beautiful anime game CG illustration. Soft cel shading with gentle gradients, clean thin lineart with slightly colored line weight, purple-tinted shadows instead of gray, layered painterly background with low-contrast distant mountains, medium-high saturation, a few small floating light specks.

An opening key visual: Elaina flies above a vast green countryside on her broom, enjoying the ride.

elaina (majo no tabitabi), 1girl, solo, long silver-white hair, violet eyes, slightly flushed cheeks, a happy smile.

She straddles the broom like riding it: one leg in front of the shaft and one behind it, both knees bent, her dark boots hanging down on either side, feet touching nothing. One hand rests on the shaft before her, the other holds the brim of her hat against the wind.

Costume: wide-brimmed black witch hat with a dark violet crown and a small gold ring on the side, black-violet cape with pale pink lining, white blouse, large gold-yellow ribbon bow at the collar with two hanging tails, dark short skirt, dark violet boots with pale cuffs reaching mid-calf.

Wide horizontal composition, camera almost level with her, three layers of depth: a grassy ridge with tiny wildflowers along the bottom edge, a town in the middle distance, layered blue mountains far away. She takes about half of the frame height.

The broom crosses the frame as a long diagonal, tilting forward as if gliding. Below and beyond: green grassland, a winding dirt road, a small town with tiled roofs and a church spire in the valley, a clear blue sky with large cumulus clouds.

She looks ahead over the landscape, not at the viewer. Her long hair and the cape stream backward to the same side, the gold bow fluttering.

Bright summer sunlight from the upper right, rim light along the hat brim, hair and cape edge, warm reflected light from the clouds below, soft purple-toned shadow under the broom and on her legs.

Joyful, light-hearted. Single character, five fingers on each hand, no text, no logo, no watermark.
```

用法：**不挂参考图**，纯文字。2026-10-23 本机实测表明，一旦把构图参考图挂上去，造型和画风会被一起锁死，文字失效。

### 备选画风（如需切换，另行索取完整版，不提供占位模板）

- S2 二分平涂：`Crisp cel shading with a clear two-tone split, minimal gradients, clean uniform lineart, flat color blocks, high saturation, graphic and readable shapes, simplified background bands.`
- S3 半厚涂：`Semi-painterly rendering, visible brush strokes in the background and in the cloth folds, soft blended shading, colored lineart that fades into the color, rich saturation, strong atmospheric depth.`
- S4 视觉小说 CG：`Polished visual novel CG rendering, soft airbrushed shading with subtle gradients, glossy highlights on hair and eyes, delicate lineart, luminous warm light, a light atmospheric haze in the distance.`

切换方法：把 G1 开头那一整段（`Beautiful anime game CG illustration.` 起，到 `floating light specks.` 止）替换成上面任一段，其余一个字不动。需要成品版直接说，交付时会给完整全文。

### 怎么跑、怎么记

- 一轮只跑 S1 与 S2 各 4 张，先看差异最大的两个方向；定了方向再在中间插一档。
- 探索轮允许一次多张取样，但**同一轮不要同时改造型或构图**，否则归因不了。
- 每版记五项：阴影边界（硬/柔）、线稿存在感（有/无/色线）、色彩饱和（低/中/高）、背景笔触（平/绘画）、与旧 CG 的接近度（1–5）。

### 已知风险

跨坐姿势与"远景小人物"天然冲突：人在画面里只占 45% 时，跨坐的腿部结构会读不出来。若出现两腿糊成一块，解法是把人物提到 55%，或改成扫帚与身体接近垂直的侧视角度。

## 参数

| 项 | 值 |
|---|---|
| 模型 | Tsubaki.3（Flash 与否按当前面板，记录全名） |
| 长宽比 | 16:9 横版 |
| 具体像素 | 1536×864（首轮）；定稿后同比例用 2048×1152 |
| 品质档 | M（首轮）；L 在构图通过后再试 |
| 参考图 | `@image1` = 伊蕾娜飞行参考.webp |
| 提示词助手 | 关闭（英文直接输入，避免二次翻译） |
| 品质标签 / 自动补全 / Recipe | 全部关闭 |
| LoRA | 不加。与 `@image1` 互斥，且 `Pony XL - Elaina` 与当前 Tsubaki 不兼容 |
| 画师标签 | 首轮不加；后续可单测 `artist: azure`（候选拼写，未验证） |
| Seed | 首轮随机；构图满意后锁 Seed 再调细节 |

## 构图较参考图的具体差异

| | 参考图 | 本片目标 |
|---|---|---|
| 机位 | 低机位仰拍 | 平视，略高于扫帚 |
| 景别 | 大腿以上的大特写 | 中远景，全身可见 |
| 人物占比 | 几乎占满，腿是前景主体 | 约 1/3 画高 |
| 背景 | 只有天空、云、一点远山 | 草原、道路、小镇、远山、两侧云层 |
| 扫帚 | 横穿画面下方，被裁切 | 下半画面的斜线，完整可见 |
| 视线 | 看向镜头外左上 | 看向前进方向 |

## GPT 辅助环节

出图前（只做一致性审查，不许重写）：

```text
下面是一段给 AI 生图用的英文提示词，同时带一张参考图。请只做一件事：检查它有没有自相冲突或物理错误——风向是否统一、手脚接触是否合理、光线方向与阴影是否矛盾、有没有互相打架的形容词，以及"保留"和"改变"两段是否互相覆盖。逐条列出问题，每条给一句最小改动的修正，不要重写整段，不要增加新元素。

[粘贴版本 B 全文]
```

出图后（只判读，不建议改结构）：

```text
这是一张游戏开场 CG，参考图是低机位大特写，目标是改成中远景。请按五点判读并指出最严重的一处：① 是否真的摆脱了参考图的仰角与巨腿前景；② 侧坐扫帚的受力是否可信（重心、膝盖、双脚悬空）；③ 头发、衣摆、领结是否朝同一风向；④ 手与帽檐、扫帚的接触；⑤ 人物占比是否约 1/3、环境是否读得出来。不要重写提示词，不要建议换构图。
```

## 下一轮判读指标

用户回传结果后按顺序看，一次只认一个问题：

1. **构图是否真的改了**：仍是大仰角或腿部占满画面，即判失败，回退加 `full body, wide shot, character about one third of the frame height`。
2. **姿态可信度**：侧坐、双脚悬空不踩物、重心不飘。
3. **风向一致性**：头发、衣摆、领结同向；反向飘动即判失败。
4. **手**：扶帽檐的手五指正常且真的碰到帽檐；握扫帚那只不穿模。
5. **造型细节**：金蝴蝶结、粉短裤蕾丝边、粉靴口这些参考图特征是否保住；丢失说明参考图权重被构图指令压过去了。

## 未验证项

- 参考图是仰角时，模型是否仍会顽固继承仰角（本轮主要风险）。
- Tsubaki.3 对"保留造型但大幅换构图"这类指令的执行力度未知。
- 16:9 与 1536×864 在该面板是否原样接受，以实际出图尺寸为准。
- `artist: azure` 拼写是否有效，未验证。

## 结果回填

### 2026-10-23 本机示意试跑（非 Tsubaki.3，结论不外推）

- 工具：本机 `ImageGen`，图生图，参考图 `伊蕾娜飞行参考.webp`，1536×1024、medium。
- 产物：`D:/loop-town/docs/art-ai-trial/Anime_game_key_visual__wide_la_2026-10-23T11-28-57.png`（右下带 AI 水印，仅示意）。
- **构图改变成功**：仰角大特写已变成平视中远景，环境占多数，草原、道路、山谷小镇、教堂尖顶、远山、两侧积云全部到位，扫帚呈斜线，双脚完整在画内。
- **造型保留成功**：金蝴蝶结、粉内衬宽檐帽、白衬衫、黑长袍、粉色蕾丝短裤、粉口金边短靴、金色吊坠、紫色眼睛、愉悦微笑均在。
- **未达标**：人物仍占约 55% 画高，目标是 1/3；双腿依旧构成下半画面的视觉主体，虽不再是特写级巨腿。说明"换构图"指令有效但不彻底。
- 修正方向：把占比词从 `about one third` 压到 `about one fifth`，补 `environment dominant`、`the character is small in the frame`、`70% of the frame is landscape and sky`；并去掉可能把注意力拉回人体的 `full body` 连续强调，改为一次即可。
- 边界：本机模型与 Tsubaki.3 不同，以上只证明该提示词的结构能改变机位，**不代表 Tsubaki.3 会得到同样结果**。

### 2026-10-23 PixAI 方案 A 回传（4 张，真实 Tsubaki.3 结果）

用户回传 4 张拼图截图（横版，各自独立成图）。状态由 `hypothesis` 升为 `observed`。

**成功的三项**

1. 机位彻底摆脱仰角：4 张全部是平视或略高，没有一张回到低机位看天。
2. 环境补齐：草原、蜿蜒土路、山谷小镇（含教堂尖顶）、层叠远山、蓝天积云、少量落叶，全部到位。
3. 造型细节全保：金蝴蝶结、粉紫内衬宽檐帽、白衬衫、黑长袍、粉蕾丝短裤、粉口金边靴、银色长发、紫色眼睛一个没丢。手指未见明显崩坏。

**共同的两个硬伤**

1. **腿是向前伸直的，不是垂下来的**。4 张都把这个坐姿画成"坐在扫帚上把腿往前伸"，膝盖只是微弯，靴子朝向画面外侧。这是本轮最严重的错误，因为它直接导致：
2. **人物占比下不去**（实测 45%–60%，目标 1/3）。腿一往前伸，画面下半就被腿的体积吃掉，光压"占比"数字没用。

结论：占比和腿姿不是两个问题，是同一个问题的两面。**改腿姿优先于改占比词**，先让腿垂下去，占比会自己变小。

**分张记录**

| 序 | 姿态 | 占比 | 视线 | 其他 |
|---|---|---|---|---|
| 1 | 双腿前伸，靴子朝前下 | ~58% | 看镜头 | 扫帚在身后近竖直，斜线不成立 |
| 2 | 双腿前伸 | ~60% | 看镜头 | 构图最居中，光照均衡，但腿最占画面 |
| 3 | 双腿前伸 | ~52% | 侧看 | 头发向右、袍摆向左，**风向矛盾** |
| 4 | 双腿前伸 | ~46% | 侧看 | 构图最接近目标，左侧留白多，适合压开场字幕 |

**风向**：1、2、4 基本同向；3 号袍摆与头发反向，判为单张失败。

**视线**：1、2 号直视镜头，是参考图（原本看向画外）的残留；3、4 号已转向前进方向。



## 版本 H（最新）：PixAI 双参考分工

用户 2026-10-23 19:46 指出：不该拿本机工具的图生图行为去推 PixAI。PixAI 支持 `@image` 多参考，本来就是各取所需。改为两张参考正经分工：

| 参考 | 职责 | 明确不给 |
|---|---|---|
| `@image1` = `ch1_ending_field_dusk.png` | 画风（渲染/线稿/紫调阴影/边缘光/背景绘画感）＋ 角色设计 ＋ 骑姿（跨坐） | 不给构图、不给黄昏天空、不给它的人物占比 |
| `@image2` = `gpt伊蕾娜cg.png` | 构图（横版平视、三层纵深、留白、扫帚斜线）＋ 表情 ＋ 环境层次结构 | 不给画风、不给粉短裤与粉口靴、不给湖与城堡 |

冲突规则：脸/服装/画风归 image1，机位/景别/构图/表情归 image2。

### 完整提示词（整段复制）

```text
Two reference images, each with a different job. Do not merge their roles.

@image1 controls the painting style, the character design and her riding pose.
@image2 controls the composition, the camera and the facial expression.

When they conflict: @image1 wins for style, character design and pose; @image2 wins for camera, framing and expression.

FROM @image1 - style, use all of it:
soft cel shading with gentle gradients, clean thin lineart with slightly colored line weight, purple-tinted shadows instead of gray or black, strong rim light along the hat brim, hair and cape edge, layered painterly background with low contrast in the distance, medium-high saturation, warm light against cool shadow, a few small floating light specks.

FROM @image1 - character, keep exactly:
long silver-white hair, violet eyes, slightly flushed cheeks, wide-brimmed black witch hat with a dark violet crown and a small gold ring on the side, black-violet cape with pale pink lining, white blouse, large gold-yellow ribbon bow at the collar with two hanging tails, dark short skirt, dark violet boots with pale cuffs reaching mid-calf.

FROM @image2 - composition, keep exactly:
wide horizontal frame, camera almost level with her, she takes about half of the frame height, three layers of depth with a grassy ridge along the bottom edge, a town in the middle distance and layered mountains far away, generous open sky above her, and the broom crossing the frame as a long diagonal.

FROM @image2 - expression: a calm happy closed-mouth smile, bright eyes, her face turned toward the direction of travel and not toward the camera.

POSE, from @image1: she straddles the broom, one leg in front of the shaft and one behind it, both knees bent, her boots hanging down on either side, feet touching nothing. One hand rests on the shaft before her, the other holds the brim of her hat against the wind. Her long hair and the cape stream backward to the same side.

CHANGE from @image1: the time of day is not sunset. Keep its rim-light treatment and purple shadows, but the sky is a bright clear summer blue with large cumulus clouds and the sunlight comes from the upper right.

CHANGE from @image2: do not use its pink shorts or its pink-trimmed boots, use the costume listed above. Remove its lake and castle; the land below is open green grassland with a winding dirt road, a small town of tiled roofs and one church spire, and layered blue mountains on the horizon.

An opening key visual: Elaina flies above a vast green countryside on her broom, enjoying the ride. Joyful, light-hearted, a sense of open air.

Single character, both hands with five fingers, feet touching nothing, clean image, no text, no logo, no watermark.
```

### 参数

16:9 横版、1536×864、品质档 M；提示词助手关、Recipe 关、品质标签关；LoRA 不开（与 `@image` 互斥）。

### 这一版的关键判断

- 两张图的最大冲突是"坐姿"：image1 跨坐、image2 侧坐垂腿。必须指定姿势归属，否则模型会混出"半跨半侧"的怪姿势。这里判给 image1。
- 第二冲突是"服装"：image2 的粉短裤粉靴辨识度极高，容易盖过 image1 的深色短裙紫靴。所以正面写完整服装清单，再单独写一句不要 image2 的靴子。
- 第三冲突是"时段"：image1 是黄昏，若不显式否掉，整张会被拉成金色夕阳。已单独写 CHANGE。

## 版本 I：按面板示例改成叙述式 @image 引用

用户 2026-10-23 19:47 贴出 PixAI 上传区提示：**「使用 @ 来提及你想带入提示词中的参考图片，这样就能结合多张参考图片里的元素，创造出你脑中设想的互动画面」**，举例是「让 @image2 把一朵小花放在 @image1 的猫耳旁，同时 @image1 中的角色带着羞涩的微笑…」。

结论：PixAI 的多参考是**叙述式元素组合**，@imageN 要出现在句子里执行具体动作，而不是我上一版那种 `FROM @image1 - style:` 的分块清单。清单虽然信息全，但和面板的语义习惯不合。

### 完整提示词（整段复制，`@image1`=旧CG 黄昏骑扫帚，`@image2`=GPT 蓝天构图）

```text
Keep the character, her costume and the painting style of @image1: long silver-white hair, violet eyes, slightly flushed cheeks, the wide-brimmed black witch hat with a dark violet crown and a small gold ring, the black-violet cape with pale pink lining, the white blouse with a large gold-yellow ribbon bow, the dark short skirt, and the dark violet boots with pale cuffs reaching mid-calf.

Use the composition of @image2: a wide horizontal frame, camera almost level with her, she takes about half of the frame height, a grassy ridge along the bottom edge, a town in the middle distance, layered mountains far away and generous open sky above her, with the broom crossing the frame as a long diagonal.

Place the character from @image1 into the composition of @image2: she straddles the broom with one leg in front of the shaft and one behind it, both knees bent, her boots hanging down on either side and touching nothing, one hand on the shaft before her and the other holding the brim of her hat against the wind. Her long hair and the cape stream backward to the same side.

Give her the expression of @image2: a calm happy closed-mouth smile and bright eyes, her face turned toward the direction of travel rather than toward the camera.

Keep the painting style of @image1 across the whole frame: soft cel shading with gentle gradients, clean thin lineart with slightly colored line weight, purple-tinted shadows instead of gray, strong rim light along the hat brim, hair and cape edge, layered painterly background with low contrast in the distance, medium-high saturation, warm light against cool shadow.

Change the time of day from @image1: it is not sunset. The sky is a bright clear summer blue with large cumulus clouds, the sunlight comes from the upper right, and the shadows stay violet.

Do not copy from @image2: her pink shorts, her pink-trimmed boots, the lake and the castle. Below her is open green grassland with a winding dirt road, a small town of tiled roofs and one church spire, and layered blue mountains on the horizon.

An opening key visual: Elaina flies above a vast green countryside on her broom, enjoying the ride. Joyful, light-hearted, a sense of open air. Single character, five fingers on each hand, feet touching nothing, clean image, no text, no logo, no watermark.
```

### 与版本 H 的差别

- 把 `FROM @image1 - xxx:` 清单改成"Keep the … of @image1:"的叙述句，@imageN 进入句子主干。
- 新增一句 `Place the character from @image1 into the composition of @image2`，直接对应面板示例「把 A 放进 B」的句式，这是让两张图融合而不是各占一半的关键句。
- 否定项也改成 `Do not copy from @image2`，保持叙述一致。

### 参数

16:9、1536×864、品质档 M；LoRA 不开（与 @image 互斥）；提示词助手关、Recipe 关、品质标签关。

## 版本 J：网页 GPT 对照组（同一分工，中文分条）

与版本 I 同源，只换表达方式：GPT 不认 `@imageN`，改成「图1／图2」；并且 GPT 会把上传图重画成自己的风格，所以**画风必须逐条写死**，不能只写"参考图1的画风"。

上传顺序：先旧 CG，后 GPT 那张。

```text
我给你两张参考图，请用它们合成一张 16:9 横版的游戏开场 CG。

【图1：角色、服装、骑姿、画风都以它为准】
- 角色：银白长发、紫色眼睛、脸颊微红
- 帽子：宽檐女巫帽，深紫帽身，侧面一枚小金环
- 披风：黑紫色，内衬浅粉
- 上衣：白衬衫，领口一个大号金黄蝴蝶结，垂两条带尾
- 下装：深色短裙
- 靴：暗紫黑色及小腿，靴口浅色翻边
- 骑姿：跨坐在扫帚上，一条腿在杆子前、一条在杆子后，两膝弯曲，靴子分垂两侧，双脚悬空；一手握杆，一手扶帽檐
- 画风：柔和赛璐璐加轻微渐变；线细、线色随局部颜色走；阴影偏紫，不要偏灰黑；帽檐、头发、披风边缘有明显逆光；背景是分层笔触感的绘画，远处低对比；色彩中高饱和

【图2：构图、机位、表情以它为准】
- 横版，视线接近平视，人物约占画面高度一半
- 三层纵深：最下面一道带野花的草坡，中景一座小镇，远景层叠山脉，上方留出大片天空
- 扫帚从左到右斜穿画面
- 表情：安静的抿嘴微笑、眼睛明亮，脸朝前进方向，不要看镜头

【冲突时】
- 角色长相、服装、画风 → 图1 赢
- 机位、景别、构图、表情 → 图2 赢
- 坐姿用图1的跨坐，不要图2的侧坐垂腿

【必须改掉】
- 不要图2的粉色短裤和粉色靴口，改用上面写的深色短裙与暗紫靴
- 不要图2的湖和城堡
- 不要图1的黄昏：天空改成明亮的夏日蓝、大朵积云，光从右上方来，但阴影保持紫色调

【画面内容】
伊蕾娜乘扫帚飞在辽阔的绿色草原上空，愉快地享受飞行。下方是草原、一条蜿蜒土路、山谷里带瓦顶和一座教堂尖顶的小镇，远处层叠的蓝色山脉。长发和披风朝同一侧向后飘。

【限制】
只要一个人；双手五指正常；双脚不接触任何东西；不要文字、logo、水印；不要模糊。

输出 16:9 横版。
```

GPT 失败时的补救句：

| 现象 | 补一句 |
|---|---|
| 画风又变成高精度插画 | 阴影边界要清楚，颜色分块上，不要体积光、不要雾、不要柔焦 |
| 角色脸被重画 | 图和服装按第一张保留，只有构图和表情照第二张 |
| 粉色短裤又回来了 | 下装是深色短裙，靴子是暗紫黑配浅色靴口，不是粉色 |
| 变成夕阳 | 现在是白天，天空是明亮的蓝 |

## 版本 K：PixAI 双参考第二轮（姿势权重上调）

### 2026-10-23 19:50 回传判读（4 张）

| 项 | 结果 | 说明 |
|---|---|---|
| 画风 | ✅ 成功 | 柔和赛璐璐＋微渐变、紫调阴影、背景有笔触感、色彩明快，比 GPT 那一版明显更接近旧 CG |
| 服装 | ✅ 成功 | 深色短裙、暗紫黑靴配浅色靴口、黑紫披风粉内衬、金黄大蝴蝶结、宽檐帽粉紫内衬全部到位，**粉短裤没回来** |
| 构图 | ✅ 成功 | 横版平视、三层纵深（草坡/小镇教堂尖顶/远山）、扫帚斜穿、上方留白，与 @image2 的结构一致 |
| 表情 | ✅ 成功 | 抿嘴微笑、眼睛明亮，3、4 号已侧脸朝前进方向 |
| 姿势 | ❌ 失败 | 4 张全是**侧坐、双腿并拢垂在同一侧**，跨坐没执行 |

**归因**：姿势句原本排在第四段，而 `@image2` 的侧坐是整张图的主体动作，权重天然更强；光写 "she straddles" 压不过它，必须①把姿势提到全文第一句，②显式否定侧坐，③把 @image2 的职责收缩到"只给背景与机位"。

### 完整提示词（整段复制）

```text
Elaina is straddling her broom: one leg in front of the shaft and one behind it, both knees bent, her boots hanging down on either side, feet touching nothing. She is not sitting sideways with both legs on one side of the shaft.

Keep the character, her costume and the painting style of @image1: long silver-white hair, violet eyes, slightly flushed cheeks, the wide-brimmed black witch hat with a dark violet crown and a small gold ring, the black-violet cape with pale pink lining, the white blouse with a large gold-yellow ribbon bow, the dark short skirt, and the dark violet boots with pale cuffs reaching mid-calf.

Use @image2 only for the landscape and the camera, never for her body pose: a wide horizontal frame, camera almost level, she takes about half of the frame height, a grassy ridge with small wildflowers along the bottom edge, a town with tiled roofs and one church spire in the middle distance, layered mountains far away, generous open sky above her, and the broom crossing the frame as a long diagonal.

Give her the expression of @image2: a calm happy closed-mouth smile and bright eyes, her face turned toward the direction of travel rather than toward the camera.

Keep the painting style of @image1 across the whole frame: soft cel shading with gentle gradients, clean thin lineart with slightly colored line weight, purple-tinted shadows instead of gray, strong rim light along the hat brim, hair and cape edge, layered painterly background with low contrast in the distance, medium-high saturation, warm light against cool shadow.

Change the time of day from @image1: it is not sunset. The sky is a bright clear summer blue with large cumulus clouds, the sunlight comes from the upper right, and the shadows stay violet.

Do not copy from @image2: her seated pose, her pink shorts, her pink-trimmed boots, the lake and the castle. Below her is open green grassland with a winding dirt road, a small town of tiled roofs and one church spire, and layered blue mountains on the horizon.

An opening key visual: Elaina flies above a vast green countryside on her broom, enjoying the ride. Joyful, light-hearted, a sense of open air. Single character, five fingers on each hand, feet touching nothing, clean image, no text, no logo, no watermark.
```

### 参数

16:9、1536×864、品质档 M；LoRA 不开；提示词助手关、Recipe 关、品质标签关。

### 若这轮仍是侧坐，两条路

1. 把人物提到 55%–60% 并让身体与扫帚接近垂直的侧视，跨坐的结构才读得出来（45%–50% 的远景里，跨坐在视觉上不如侧坐自然）。
2. 接受侧坐。四张里 3、4 号的侧坐其实成立，画风和造型都已经达标；跨坐是"更像旧 CG"，不是"更好看"。

## 版本 L：GPT 画风强改尝试（预期成功率低）

### 2026-10-23 19:51 用户回传：GPT 组"几乎没有任何变化"

准确说：**内容变了，渲染没变**。

- 变了的：短裤从粉色变深色、靴子变深色配浅色靴口、帽檐内衬变粉紫、领口金蝴蝶结保留 —— 服装指令生效了。
- 没变的：画风仍是高精度插画（软阴影、光晕、细碎高光、弱线条、背景细节堆叠），与旧 CG 的柔和赛璐璐仍差一个体系。

**原因**：GPT 的图像编辑是"在输入图上重绘"，会继承输入图的渲染体系。它的文字理解主要用于增删元素与改颜色，几乎动不了"渲染方式"这一层。上一轮的输入图就是它自己那张插画，所以画风只能原地打转。

### 唯一可能有效的写法（把画风当成重绘目标，而不是修饰）

```text
请把这张图完全重画一遍，只保留构图、角色和服装，画风必须换掉：

- 柔和赛璐璐上色：亮部到暗部只隔一层过渡，边界柔和但有形，不要光滑的喷枪渐变
- 阴影偏紫，不要偏灰或偏黑
- 头发只用大块高光带，不要细碎反光点
- 去掉体积光、镜头光晕、空气雾、景深虚化
- 背景改成笔触感的平涂分层，远山低对比，不要照片级细节
- 描边要清楚可见

目标质感：日式动画的游戏 CG，柔和但有明确色块，不是高精度插画。
```

### 但我的建议是：GPT 组到此为止

理由三条：

1. 结构性问题。GPT 的强项是"按描述摆画面"，弱项正是"换渲染体系"，这是模型定位，多轮也绕不过去。
2. 已有替代。PixAI 那 4 张已经把画风、服装、构图、表情四项做到位，只差姿势，投入产出比完全不在一个量级。
3. 继续在 GPT 里修，最可能的结果是画面越来越碎（它每次重绘都会丢一点角色结构），而不是越来越像旧 CG。

如果还要用 GPT，正确用法是**换底图**：拿旧 CG 当输入图做重绘（画风天然正确），只让它改构图与姿势；而不是拿它自己的插画当底图。

## 版本 M：姿势三次不听话 → 判定为结构性问题

### 2026-10-23 19:54 第三轮回传（4 张）

- 画风、服装、构图、表情维持上一轮的达标状态，画质稳定，没有回退成插画风。
- **姿势第三次仍是侧坐并腿**。跨坐在三轮、三次不同写法下都没有出现。

### 判定

这不再是提示词措辞问题，而是**参考图冲突的结构问题**：

`@image1` 虽然是跨坐，但它在提示词里承担画风与造型两个重活；`@image2` 的人物更大、更清晰、构成画面主体，它的侧坐在融合时天然胜出。只要 @image2 参与构图，侧坐就会跟着进来——因为在这个模型里"构图"和"人物姿态"很难被切开，它们在同一张图里是绑定的。

### 直接结论

在**保留 @image2 构图**的前提下，跨坐基本不可能稳定拿到。想要跨坐只有一条路：换掉 @image2，改用一张本身就是跨坐且构图可用的参考图（或者只用旧 CG 单图重绘，但它近景黄昏，改动量更大）。

### 我的建议：接受侧坐，定稿

1. 四项已达标，唯一分歧是"跨坐更接近旧 CG"这一条审美偏好，而侧坐在这个远景构图里视觉上更成立。
2. 继续为姿势烧轮次，收益只有"更像旧 CG"，风险是画风或构图被重新洗牌。
3. 若将来某张 CG 必须跨坐（例如特写镜头），单独用一张跨坐参考图做，不要把构图参考和姿势参考塞进同一张图。

### 选图参考（缩略图判读，细节需看原图）

- 优先选**人物在左侧、小镇与教堂在中景右侧、扫帚斜线完整**的那张（2 或 3 号）：人物偏左，右侧与上方留白，正适合游戏内压开场字幕或对话框。
- 4 号人物偏右上、靠近边缘，游戏内加 UI 容易压到人，慎选。
- 1 号人物偏左但扫帚前段较长，构图重心略散。

## 版本 N：修人物（脸与画风回正）

用户 2026-10-23 19:56 定：**第二张定稿为今后参考图**（已归档至 `loop-town/assets/cg/opening/originals/opening-flying-v01.png`，1280×720）。下一步修人物。

### 脸部差异诊断（对照旧 CG 与 `elaina_standing.png`）

| 项 | 现在这张 | 应回到 |
|---|---|---|
| 脸型 | 下颌偏窄，五官偏萌系幼态 | 圆润、有脸颊肉感、少女而非幼态 |
| 眼睛 | 眼形偏圆，瞳孔与高光偏碎 | 大眼、紫色通透、多层高光、瞳孔清楚 |
| 腮红 | 很淡 | 两颊有明显粉红 |
| 头发 | 发量偏少、发丝细碎 | 成束的块面感，发梢分明 |
| 靴 | 粉色翻边偏厚，出现浅色袜感 | 暗紫靴＋浅色窄口 |
| 裙 | 偏短 | 深色短裙，长度到胯下 |
| 帽 | 帽檐内衬粉边过宽 | 内衬只露窄边 |
| 画风 | 阴影过渡偏软、局部平滑 | 色块边界再清楚一点，保留紫调阴影 |

### 方案 A：只修脸（局部重绘／遮罩，推荐）

遮罩范围：头发＋脸＋帽檐下缘，略大于目标并羽化；强度用"贴合原图"一侧。

```text
A wide anime game CG of a silver-haired witch in a black wide-brimmed witch hat, sitting sideways on a flying broom with both legs together, above a green valley with a small town and a church spire far below, layered mountains and large cumulus clouds behind her, a flowered slope in the lower left corner, bright summer daylight.

Her face and hair are exactly as @image2: a rounder youthful face with a soft cheek, large violet eyes with layered highlights and clear pupils, thin eyebrows, a clear pink blush on both cheeks, and thick silver-white hair falling in separated locks with a neat side fringe.

Keep the rest unchanged: her pose, the broom, the black-violet cape with pale pink lining, the white blouse, the gold-yellow ribbon bow, the dark skirt, the dark violet boots, the landscape, the light and the cel-shaded rendering.
```

参考图：`@image1` = `opening-flying-v01.png`（待修画面），`@image2` = `elaina_standing.png`（脸部基准，1024×1536，脸最清楚）。

### 方案 B：脸和整体画风一起修（整图重生成）

只在面板没有遮罩工具时用，代价是构图可能微漂。

```text
Keep the composition, the pose and the landscape of @image1 exactly: a silver-haired witch sitting sideways on a flying broom with both legs together, a green valley with a small town and a church spire below, layered mountains and large cumulus clouds, a flowered slope in the lower left, bright summer daylight.

Her face, hair and costume are as @image2: a rounder youthful face, large violet eyes with layered highlights, a clear pink blush, thick silver-white hair in separated locks, a black wide-brimmed witch hat with a narrow pale lining, a black-violet cape with pale pink lining, a white blouse, a gold-yellow ribbon bow, a dark skirt, dark violet boots with a narrow pale cuff.

Render it in the painting style of @image3: soft cel shading with gentle gradients, clean thin lineart with slightly colored line weight, purple-tinted shadows, clear color-block edges, layered painterly background with low contrast in the distance, medium-high saturation.

Do not copy from @image3: its sunset sky, its pose, its composition. Do not change the framing or the scale of the character.
```

参考图：`@image1` = 这张、`@image2` = `elaina_standing.png`、`@image3` = `ch1_ending_field_dusk.png`。

### 参数

16:9、**2048×1152**（这张原图只有 1280×720，修完若要进游戏建议同时出一次高清，或对结果超分）；品质档 M，定稿前再试 L。LoRA 不开。

### 提醒

- 局部重绘只改遮罩内，脸对了之后靴口、裙长、帽檐这些还要单独一轮，一次只改一处。
- 不要在同一轮里既修脸又改画风，否则出问题无法归因。

## 版本 O：人物整体画风转移（继续参考图，三版对照）

用户 2026-10-23 19:58 纠正：要改的不只是脸，**整个人物（脸/发/身体/衣服/上色方式）都要换成旧项目画法**，继续用参考图探索。

### 基准选择：人物用立绘，不用旧 CG

| 候选 | 为什么 |
|---|---|
| `elaina_standing.png`（1024×1536，全身正面） | ✅ 人物基准。脸、发型、服装结构、鞋、上色方式全部可读，与旧 CG 同一设计同一画风 |
| `ch1_ending_field_dusk.png` | 只作**氛围/光影**参考。人物是侧脸远景，衣服和眼睛细节不可读，当人物基准会丢信息 |

### 一个必须先接受的代价

立绘是竖版全身，塞进横版远景（人物占 45%–50%）时，人脸只剩一两百像素——**画风细节会自然丢失，看起来就像"变了又没变全"**。要让画风真正落地，人物占比建议提到 55%–65%。这是物理限制，不是提示词问题。

### V1 双参考：人物全部来自立绘，版面来自新图

`@image1` = `opening-flying-v01.png`，`@image2` = `elaina_standing.png`

```text
Keep the composition, the camera, the pose and the landscape of @image1 exactly: a silver-haired witch sitting sideways on a flying broom with both legs together, a green valley with a small town and a church spire far below, layered mountains and large cumulus clouds, a flowered slope in the lower left, bright summer daylight.

Replace the whole figure with the one drawn in @image2, in every respect: her face and hair, her body proportions, her clothes, and above all the way she is drawn and coloured — the same cel-shaded rendering, the same line quality, the same shadow shapes and the same colour palette as @image2.

Her clothes from @image2: the black wide-brimmed witch hat, the black-violet cape with pale pink lining, the white blouse, the big gold-yellow ribbon bow, the dark skirt and the dark violet boots.

Keep her sitting sideways on the broom, both legs hanging on the same side with the boots pointing down, one hand on the shaft and the other holding the hat brim against the wind.

Do not keep the drawing style of @image1: its rendering is too soft and too painterly, and its figure does not look like the same character. The new image must look drawn by the same hand as @image2.

The landscape keeps the light of @image1 but is painted in the same style as @image2, with clear colour blocks and simple shapes.

She takes about sixty percent of the frame height so that her face and clothes stay readable.

An opening key visual: she flies above a vast green countryside, enjoying the ride. Joyful, light-hearted. Single character, five fingers on each hand, feet touching nothing, clean image, no text, no logo, no watermark.
```

### V2 三参考：再加旧 CG 管氛围与光影

`@image1` = 新图版面，`@image2` = 立绘管人物，`@image3` = `ch1_ending_field_dusk.png` 管氛围

```text
Keep the composition, the camera, the pose and the landscape of @image1 exactly: a silver-haired witch sitting sideways on a flying broom with both legs together, a green valley with a small town and a church spire far below, layered mountains and large cumulus clouds, a flowered slope in the lower left, bright summer daylight.

Replace the whole figure with the one drawn in @image2, in every respect: face and hair, body proportions, clothes, and above all the way she is drawn and coloured.

Her clothes from @image2: the black wide-brimmed witch hat, the black-violet cape with pale pink lining, the white blouse, the big gold-yellow ribbon bow, the dark skirt and the dark violet boots.

Keep her sitting sideways on the broom, both legs hanging on the same side with the boots pointing down, one hand on the shaft and the other holding the hat brim against the wind.

Render the whole picture in the manner of @image3: soft cel shading with gentle gradients, clean thin lineart with slightly colored line weight, purple-tinted shadows instead of gray, strong rim light along the hat brim, hair and cape edge, layered painterly background with low contrast in the distance, medium-high saturation, warm light against cool shadow.

Do not copy from @image3: its sunset sky, its composition, its crossed-leg riding pose.
Do not keep the drawing style of @image1: its figure does not look like the same character and its rendering is too soft.

She takes about sixty percent of the frame height so that her face and clothes stay readable.

An opening key visual: she flies above a vast green countryside, enjoying the ride. Joyful, light-hearted. Single character, five fingers on each hand, feet touching nothing, clean image, no text, no logo, no watermark.
```

### 跑法与判读

- 先跑 V1：只判断"人物是不是同一个人、画法是不是同一只手"。构图崩了不要紧，构图下一轮能救。
- V1 人物对了但氛围不够旧 CG → 再跑 V2。
- 判读三问：① 脸是不是立绘那张脸；② 上色是不是色块＋紫影，而不是软渐变；③ 衣服结构（帽/领结/披风/靴）是否与立绘一致。
- 参数：16:9、1536×864 或 2048×1152、品质 M、LoRA 不开。

## 版本 P：改用「整图重绘」——这才是换画风的入口

用户 2026-10-23 20:04 反馈：@image 这轮"意义不大"，要的是**旧 CG 那个画风感**，希望 AI 真正理解画风并画出来。

### 判断：入口用错了

| 入口 | 它实际在做什么 | 适不适合换画风 |
|---|---|---|
| Tsubaki.3 `@图片` | 从参考图里**取元素**（脸、衣服、构图）重新生成一张 | ❌ 已四轮验证：能换内容，换不动渲染方式 |
| 画布「整圖重繪」 | 保住底图**骨架**，按提示词把**整张画法**重画一遍 | ✅ `references/whole-image-redraw.md` 已记录本项目实测：画风、背景、服装可明显变化 |

所以"让 AI 理解画风"的正确入口是整图重绘，不是多图参考。两者不要混。

### 操作

底图：`opening-flying-v01.png`（1280×720，构图已认可）。

参数（参照 `references/whole-image-redraw.md` 已记录的配置，**均为实验起点，非最优**）：

```
模式：自訂（手动改过滑杆就一定是自訂，不能再说是某个预设）
創意影響：0.50
結構保留：开
結構保留程度：0.25
保留時長：0.40
匹配原圖色彩：开
強度：以面板实际显示为准，先记录真实值再动，不填猜测值
```

### 完整提示词（整段复制）

```text
Redraw the entire image as a Japanese anime game CG illustration painted the way the reference style is painted: soft cel shading with gentle gradients, thin clean lineart whose colour follows the local colour, shadows tinted violet instead of gray, strong rim light along the hat brim, hair and cape edge, and a layered hand-painted background with low contrast in the distance.

PRESERVE:
- the character identity: a silver-haired witch with violet eyes
- her outfit anchors: black wide-brimmed witch hat, black-violet cape with pale pink lining, white blouse, large gold-yellow ribbon bow, dark skirt, dark violet boots with pale cuffs
- her sitting sideways on the broom with both legs on the same side, boots pointing down, one hand on the shaft and the other holding the hat brim
- the composition, the wide horizontal framing and the diagonal of the broom
- the layout: a flowered slope at the lower left, a town with a church spire in the middle distance, layered mountains, large cumulus clouds and open blue sky
- bright summer daylight with the light coming from the upper right

CHANGE:
- painting method: replace the soft airbrushed shading with cel shading that has one clear but gentle transition between light and shadow
- shadows: tint them violet and keep them as readable shapes, not as smooth gradient falloff
- linework: thin, clean and slightly coloured, visible along the silhouette
- hair: render as separated locks with broad highlight bands instead of many thin glints
- eyes: larger, with a clear violet iris and layered highlights
- cloth: folds as simple shapes carrying a single shadow tone, not soft gradients
- background: layered brush strokes, low contrast far away, no photo-like micro detail
- remove bloom, lens glare, atmospheric haze and shallow depth-of-field blur

Do not introduce:
- new ornaments or extra braids
- a different hat, a different bow, or a different skirt length
- extra characters or extra brooms
- a new camera angle, camera UI or lettering
```

### 判读与调参方向

- **分别打分**：结构（1–5）／人物身份（1–5）／画风相似度（1–5）／整体协调（1–5）。不能因为"更华丽"就判成"画风对了"。
- 画风没变但结构稳 → 抬「創意影響」，或降「結構保留程度」，**一次只动一个**。
- 画风变了但人设崩 → 抬「結構保留程度」，并在 PRESERVE 里补回丢失的那一项。
- 色彩太像原图 → 单独试关「匹配原圖色彩」；但要记住：色彩变化 ≠ 画风变化。
- 禁用词：`clean lines`、`anime screenshot`、`high quality anime CG` —— 文档已记录这类词会把效果继续推回原来的赛璐璐/平涂方向。

### 证据边界

- 整图重绘能否稳定复现旧 CG 画风：**未验证**。本项目此前只观察到"画风可明显变化"，不等于能精准复现某一画风。
- 滑杆的内部机制、底层模型：[UNKNOWN]。不要把上面的数值说成官方推荐。

## 版本 Q：整图重绘首轮（强度 0.5）诊断与修正

### 2026-10-23 20:08 结果

用户判断准确：**画风确实变了，但不是要的方向**。产物更精美、更细腻，走的是"轻小说插画/半厚涂"，而不是旧 CG 的"动画赛璐璐"。

**变对了的**：整体柔和度统一、头发成束、眼睛更大更亮、背景绘画化、人物占比提到约 65%。
**没变对的**：阴影仍是大面积多层渐变；线几乎看不见；发丝细碎；这套组合读起来是"高端插画"，不是"游戏 CG"。

**造型漂移（强度 0.5 下 PRESERVE 失效的证据）**

| 部位 | 漂移 |
|---|---|
| 帽子 | 帽顶变高，多了金色吊饰与绳结 |
| 头发 | 新增两条细辫（本在禁止项里） |
| 外套 | 从披风变成大翻领短外套，袖子变宽 |
| 裙 | 变短、开衩变大 |
| 靴 | 粉色靴口变浅紫，加金色扣 |
| 领结 | 变小、形态改变 |

### 我的描述错在哪

`soft cel shading with gentle gradients` 里的 **gentle gradients 被模型放大成"喷枪柔化"**，`painterly background` 又把整张推向插画。方向词一旦带"柔和/绘画感"，模型就会往精美插画一路走，而旧 CG 的关键恰恰是**只有两阶明暗、色块边界可见**。

### R2 完整提示词（改描述 + 降强度）

参数：强度 **0.35**（比上轮低，减少重新解释）；其余滑杆不变（創意影響 0.50 / 結構保留 0.25 / 保留時長 0.40 / 匹配原圖色彩 开）；模式记「自訂」。

```text
Redraw the entire image as a Japanese anime game CG illustration.

RENDERING: cel shading built from two flat tones — a base tone and one shadow tone — with only a narrow transition between them. Colour blocks stay readable. Shadows are tinted violet, never gray. The lineart is thin but clearly visible, and its colour follows the local colour. Rim light runs along the hat brim, the hair and the cape edge. No airbrushed shading, no soft-focus glow, no bloom, no hazy depth of field.

PRESERVE:
- the character identity: a silver-haired witch with violet eyes
- her outfit anchors: black wide-brimmed witch hat with no ornaments, black-violet cape with pale pink lining, white blouse, large gold-yellow ribbon bow, dark skirt reaching mid thigh, dark violet boots with a narrow pale cuff
- her sitting sideways on the broom with both legs on the same side, boots pointing down, one hand on the shaft and the other holding the hat brim
- the composition, the wide horizontal framing and the diagonal of the broom
- the layout: a flowered slope at the lower left, a town with a church spire in the middle distance, layered mountains, large cumulus clouds and open blue sky
- bright summer daylight with the light coming from the upper right

CHANGE:
- hair: a few broad, clearly separated locks with a single highlight band each, not many thin strands and not small glints
- eyes: a clear violet iris with layered highlights and a defined pupil
- cloth: folds as simple shapes each carrying one shadow tone
- landscape: layered flat colour shapes; brush texture only in the far mountains, with low contrast

Do not introduce:
- braids, ribbons, tassels, pendants or any ornament on the hat
- a different collar shape, a shorter skirt, or a different boot cuff colour
- extra characters, extra brooms
- a new camera angle, camera UI or lettering
```

### 若 R2 仍偏柔

一次只动一处，按此顺序：① 强度降到 0.30；② 把 `two flat tones` 改成 `two hard-edged tones`；③ 抬「結構保留程度」到 0.40 把人设拉回来。

### 长期解法：画风 LoRA

文字只能把画风推向某个大致方向，**锁不住具体画风**——这是这类模型的性质，不是提示词能解决的。用户 2026-10-22 已有自训画风 LoRA 的经验（`PX-20261022-LYDIA-EXPRESSIONS`），因此真正的稳妥路线是：

1. 用旧项目素材训一个**画风 LoRA**：8 张伊蕾娜立绘 ＋ 5 张第一章 CG（共 13 张，偏少但可试）。
2. 训练目标写"画风"，不要写角色名，避免学成角色 LoRA。
3. 使用时注意兼容列表：Tsubaki.3 与 `@image`、部分 LoRA 互斥；自训 LoRA 可能更适合在 Haruka v2 下加载。
4. 风险：13 张容易把"伊蕾娜这个角色"当成画风一起学进去，出现固定姿势或固定构图。

## 版本 R：回到双参考，画法参考放到 @image2 并逐条写死

用户 2026-10-23 20:13 纠正两点：

1. **莉迪娅那批成图靠的是 `@image` 双参考，LoRA 有影响但不是成功主因**（见 `PX-20261019-LYDIA-STYLE-APPROVED`：`@image1` 管人物与衣装，`@image2` 控制画法，"不迁入其角色身份"）。我上一轮把 LoRA 说成正解，是过度归因，收回。
2. 整图重绘这轮返图明显失败，**回到双参考**，把旧 CG 找出来，强烈要求参考它对人物和脸的画法。

### 为什么之前双参考没成功

不是结构错，是**画法那一段没有可执行的抓手**。之前只写 `Keep the painting style of @image1`，模型拿不到具体指令。莉迪娅那次之所以成，是因为画法参考图是**同样的人像立绘**，人像对人像，结构同构。这次是"场景图对场景图"，难度高一层，必须把脸的画法拆成可检查的条目。

### 完整提示词（`@image1` = 新版构图图，`@image2` = `ch1_ending_field_dusk.png`）

```text
@image1 provides the character, her costume, her pose and the composition.
@image2 controls only how the picture is painted. Do not bring her identity, her costume, her pose or her background from @image2.

This is the most important requirement: her face and her whole figure must be painted in the exact manner of @image2. If her face looks like a different artist painted it, the image has failed.

Face, painted the way @image2 paints it:
- pale warm skin, a pink blush on the cheeks, and shadows tinted violet-pink instead of gray
- eyes drawn with a defined dark upper lash line, a clear violet iris with a soft gradient, one broad highlight at the top of the iris and a smaller one at the bottom, and a dark pupil
- the nose and the mouth are indicated by two or three short lines, not modelled as shaded volumes
- the face is built from two tones only: the base tone and one shadow shape under the fringe, beside the nose and under the chin, with a clean edge and only a narrow soft transition

The rest of her follows the same logic:
- hair made of a few broad locks, each with one wide highlight band; the shadow side is cool blue-violet rather than dark gray; the strands end in sharp tips
- thin lineart in dark violet-brown rather than pure black, still visible along the silhouette
- clothing folds as simple shapes, each carrying one shadow tone
- no airbrushed gradients, no soft-focus glow, no bloom, no photo-like micro detail

From @image1 keep: her face design (silver hair, violet eyes, small smile), the black wide-brimmed hat with pink-violet lining, the black-violet cape with pale pink lining, the white blouse, the big gold-yellow ribbon bow, the dark skirt and the dark violet boots with narrow pale cuffs; sitting sideways on the broom with both legs on the same side and the boots pointing down; the wide horizontal framing, the flowered slope at the lower left, the town with a church spire in the middle distance, the layered mountains and the cumulus clouds, and the light from the upper right.

Do not add braids, tassels, pendants, hat ornaments or any new decoration. Do not change the skirt length, the collar shape or the boot cuff colour.

Bright summer daylight, joyful and light-hearted. Single character, five fingers on each hand, feet touching nothing, no text, no logo, no watermark.
```

参数：16:9、2048×1152、品质档 M；LoRA 不开（与 @image 互斥）；提示词助手关。

### 脸部参考图已裁好（直接用它当 @image2）

旧 CG 是 2048×1144 的场景图，脸只占很小一块，整张丢进提示词会被摊薄。已从 `ch1_ending_field_dusk.png` 裁出头部与上半身：

- 文件：`D:/loop-town/assets/cg/opening/references/elaina-face-from-old-cg.png`
- 尺寸：650×640；裁剪区域 x1150–1800、y60–700
- 内容：侧脸、帽子、长发、披风、金领结、白衬衫、短裙，画法与脸部细节在画面里占主导
- 用途：替代整张旧 CG 当 `@image2`，专门控制"人物与脸的画法"

因此实际分工：`@image1` = 新版构图图（人物身份、服装、姿势、构图），`@image2` = 这张脸部裁切（画法）。

裁图里也带着旧 CG 的帽饰与靴子造型，与新版图的差异属于同一个角色的不同画法，可以接受；若出现明显的帽上吊饰或靴口颜色回退，在禁止项里补一句即可。

## 版本 S：用用户截取的角色图当画法参考（并修正上一版的误判）

用户 2026-10-23 20:14 直接截了旧 CG 的角色部分（968×786），已归档：
`D:/loop-town/assets/cg/opening/references/elaina-figure-from-old-cg.jpg`

这张比程序裁图更好用：全身、跨坐、帽子/发饰/领结/披风/裙/靴的结构全部可读，画法细节占满画面。

### 必须修正的误判

上一版禁止项里写了 `no braids, tassels, pendants`，**与参考图直接冲突**——旧 CG 本来就有：

- 帽侧垂着一枚金色小圆盘吊饰
- 头发一侧系着粉色小缎带
- 靴口是粉色翻边，配粉色高跟

所以之前判为"漂移"的三项，其实是原设定。禁止项必须改成"不要新增参考图里没有的装饰"，否则模型一边被告知不要吊饰、一边看到参考图有吊饰，会各取一半。

### 造型基线（照这张图）

| 部位 | 设定 |
|---|---|
| 帽 | 紫黑色宽檐，帽带浅粉，帽侧垂一枚金色小圆盘 |
| 发 | 银白长发，一侧系粉色小缎带，发梢锐利成束 |
| 领结 | 金黄大蝴蝶结，垂两条，中央一枚金色扣 |
| 披风 | 黑紫，内衬粉，边缘一道粉线，向后张开 |
| 衬衫 | 白，袖口荷叶状，腰部有细深色腰带 |
| 裙 | 黑色打褶短裙 |
| 靴 | 紫黑短靴，靴口粉色翻边，粉色高跟 |
| 画法 | 两阶明暗、阴影偏紫红、线细且为深紫褐、头发大块高光带、皮肤浅暖带腮红 |

### 完整提示词（`@image1` = 新版构图图，`@image2` = 上面这张角色截图）

```text
@image1 provides the composition: the wide horizontal framing, the flowered slope at the lower left, the town with a church spire in the middle distance, the layered mountains, the cumulus clouds, the open blue sky and the light from the upper right.

@image2 controls how the character is painted and how she is designed. Do not take the sunset sky or the background of @image2.

This is the most important requirement: her face and her whole figure must be painted in the exact manner of @image2. If her face looks like a different artist painted it, the image has failed.

Face, painted the way @image2 paints it:
- pale warm skin with a clear pink blush on the cheeks; shadows tinted violet-pink, never gray
- eyes with a defined dark upper lash line, a clear violet iris with a soft gradient, one broad highlight at the top of the iris and a smaller one at the bottom, and a dark pupil
- the nose and the mouth are only two or three short lines, not modelled as shaded volumes
- the face is built from two tones only: the base tone plus one shadow shape under the fringe, beside the nose and under the chin, with a clean edge and only a narrow transition

Her design, exactly as @image2: a black wide-brimmed witch hat with a pale pink hatband and a small gold disc hanging at the side; long silver hair with a small pink ribbon tied on one side and sharp tapered locks; a large gold-yellow ribbon bow with two hanging tails and a gold clasp at the centre; a black-violet cape with pale pink lining and a thin pink edge; a white blouse with ruffled cuffs; a thin dark belt; a black pleated short skirt; dark violet ankle boots with pink folded cuffs and pink heels.

The rest follows the same painting logic: hair in a few broad locks each with one wide highlight band and a cool blue-violet shadow side; thin lineart in dark violet-brown rather than pure black, still visible along the silhouette; clothing folds as simple shapes each carrying one shadow tone; no airbrushed gradients, no soft-focus glow, no bloom, no photo-like micro detail.

Pose from @image1: she sits sideways on the broom with both legs on the same side, knees bent, boots pointing down, one hand on the shaft and the other holding the hat brim against the wind.

Do not add any decoration that is not in @image2 - no extra braids, no extra pendants on the hat, no extra clasps. Do not change the skirt length, the collar shape or the boot design.

Bright summer daylight instead of the sunset of @image2; the sky is clear blue, the clouds are white, the light comes from the upper right, but every shadow stays violet.

Joyful and light-hearted. Single character, five fingers on each hand, feet touching nothing, no text, no logo, no watermark.
```

参数：16:9、2048×1152、品质档 M；LoRA 不开；提示词助手关。

## 版本 T：结论——`@image` 能迁移"造型"，不能迁移"画法"

### 2026-10-23 20:20 第 N 轮回传

四张的**造型全部到位**：紫黑宽檐帽＋粉帽带＋帽侧金圆盘、粉发带、金黄领结、黑紫披风粉内衬、黑短裙、紫黑靴粉口。姿势侧坐，构图草原＋村镇＋远山＋积云，人物偏左。

**画法依旧没变**：阴影柔和渐变、线几乎不可见、头发高光细碎、整体明度高偏糖果色。和旧 CG 的"两阶明暗＋可见深紫褐线稿＋紫红阴影＋偏暖低饱和"仍是两个体系。

### 今天全部轮次的汇总（这是判断依据，不是一次印象）

| 轮次 | 移动了什么 | 造型迁移 | 画法迁移 |
|---|---|---|---|
| @image 双参考 ×4 | 造型、构图、表情 | ✅ 每次都成 | ❌ 一次没成 |
| GPT 组 ×2 | 服装元素 | ✅ | ❌ |
| 整图重绘 0.5 | 整体变"精美插画" | ⚠️ 漂移 | ⚠️ 变了，但方向错 |
| 整图重绘 R2 | — | — | 未测 |

结论：**"造型元素"可以稳定迁移，"渲染画法"没有一次成功迁移。** 这不是提示词措辞问题，是功能边界。

### 为什么（修正对莉迪娅案例的误读）

莉迪娅那批被当作"双参考迁移画风成功"，但仔细看它的构成：`@image1` 是 GPT 出的莉迪娅设计图，`@image2` 是伊蕾娜立绘——**两张本来就是同一个画风体系**，image2 提供的是"精细度与线稿密度"，不是"换一种画法"。所以那次不存在跨画风迁移。

这次要跨的是"旧项目 CG 的画法"与"Tsubaki.3 默认渲染"之间的鸿沟。参考图能告诉模型"画谁、穿什么、什么构图"，但改不了模型自身的渲染先验。

### 四条真正可行的路（按可靠性排序）

1. **回到生成旧 CG 的那个模型/工具**。画风是模型的属性，用同一个模型，画风天然一致，不需要迁移。**这是最可靠的一条，但前提是知道旧 CG 出自什么。**
2. **画风 LoRA**。这是在同一模型内改写渲染先验的唯一直接手段。此前说"用 LoRA"被否是因为莉迪娅不需要迁移；本轮情况不同，属于真实跨画风。素材：8 立绘＋5 CG，13 张偏少。
3. **后期统一**：用图像处理把生成图的饱和度、色阶、线条往旧 CG 靠（降饱和、色阶量化、加回线稿层）。可控但属于修图，不是生成。
4. **接受 Tsubaki.3 的默认画风**，旧 CG 只当角色设计参考。

### 需要用户回答的一个问题

**旧 CG 是用什么做的？**（PixAI 的哪个模型？网页 GPT？NovelAI/Niji？本地 SD？还是找画师画的？）

答案决定下一步：如果是某个具体模型，直接回那个模型出图，这轮讨论就可以结束；如果来源不可复现，才会落到 LoRA 或后期统一。

## 版本 U：复现旧 CG 的生产链路（PixAI 出图 → GPT 重绘画法）

### 关键信息

用户 2026-10-23 20:23 回忆：**旧 CG 是 PixAI 生成的，再交给 GPT 修出画风**。

先查了证据：`ch1_ending_field_dusk.png` 的 PNG 只有 IHDR/IDAT/IEND，**没有 tEXt/iTXt 元数据**，生成参数已被重新保存抹掉，无法从文件反推模型。

### 这解释了今天为什么一直撞墙

- 今天做的是 **GPT 修 GPT 自己的图**（`gpt伊蕾娜cg.png` → GPT 重绘），模型继承输入图的渲染体系，所以只改元素、不改画法。
- 旧 CG 那条链路是 **PixAI 出图 → GPT 重画**。跨模型时，GPT 必须重新解释整张画，它就把自己的画法盖上去——而它的默认画法恰好是"两阶阴影＋清楚线稿＋偏暖色"。
- 也就是说：旧 CG 那个"我要的画风"，本质是 **GPT 图像模型的重绘风格**，不是 PixAI 某个模型的风格。

这同时修正了我此前"GPT 改不了画风"的结论：**GPT 改不动它自己的图，但能改别的模型的图。** 条件是底图必须来自另一个模型。

### 复现步骤

1. 底图用 PixAI 出的那张（`opening-flying-v01.png` 或最新一轮里造型最全的一张）。
2. 交给网页 GPT，要求**整张重画**，不是局部修改。
3. 画法逐条写死（见下），PRESERVE 只保构图、角色与服装。
4. 它一定会重画角色，所以服装细节要给清单，否则会丢。

### 完整提示词（中文，给网页 GPT）

```text
请把这张图完全重画一遍。只保留构图、角色和服装，画法必须整个换掉。

【画法】
- 阴影只有两阶：底色加一阶暗部。暗部的边界清楚，只留很窄的过渡，不要大面积渐变。
- 暗部偏紫红，不要灰，也不要黑。
- 线稿细但看得见，颜色是深紫褐，不是纯黑。
- 头发分成几大束，每束一条宽的高光带，发梢要尖；暗部偏蓝紫。
- 眼睛：上眼睑一条深色线，紫色虹膜带柔和渐变，虹膜上方一块大高光、下方一小块，瞳孔清楚。
- 鼻子和嘴只用两三笔线勾，不要画出体积。
- 衣服褶皱是简单形状，每块只带一个暗部。
- 背景分层平涂，远山低对比，只在最远处留一点笔触。

【保留】
- 构图：横版，人物在左侧侧坐扫帚，下方草坡、村镇与教堂尖顶，远处层叠山脉，天空有大朵积云。
- 角色：银白长发，一侧粉色小缎带；紫黑宽檐帽，浅粉帽带，帽侧一枚金色小圆盘；金黄大蝴蝶结领结；黑紫披风配粉内衬；白衬衫；黑色打褶短裙；紫黑短靴，靴口粉色翻边、粉色高跟。
- 姿势：侧坐在扫帚上，双腿并拢在同一侧，膝盖弯曲，靴尖朝下，一手握杆，一手扶帽檐。

【不要】
- 不要体积光、镜头光晕、雾气、景深虚化、喷枪渐变、照片级细节。
- 不要新增装饰、不要改裙长与领型、不要改靴子。
- 不要文字、logo、水印。

输出 16:9 横版。
```

### 判读

- 成了：这张就可以定稿，之后所有 CG 都用同一条链路（PixAI 出内容 → GPT 定画法）。
- 只改了颜色没改画法：说明它把请求当成了"调色"，补一句 `不是调整颜色，是把整张重新画一遍`。
- 角色崩了：把服装清单拆细，并加一句 `脸和服装照原图，只有画法可以换`。

## 版本 V：真正的答案——画风是"多轮迭代漂移"出来的

### 2026-10-23 20:27 用户更正并出示生成历史

用户原话：那张 CG 是**一直在 PixAI 里用参考图疯狂迭代很多很多轮，还用上了重绘**，最后只剩脸修不好才交给 GPT。**GPT 没有产出这个画风。** 最初的参考图还是找的壁纸，一步一步走到成品。

上一节"旧 CG 画风＝GPT 的重绘风格"的推断**作废**。

### 历史网格里能读到的关键事实

我把用户发来的生成历史逐行看了一遍：

- 早期几行：黄昏草地、前景草有厚涂质感、人物偏写实厚涂动漫，画风和目标成品完全不同。
- 中段：阴影逐渐收成色块，帽形与披风轮廓开始稳定，仍偏厚涂。
- 后段：出现明亮蓝天、紫白帽子、清楚线稿的版本，接近成品。
- 整个序列是**同一条缓慢漂移的轨迹**，每一轮只前进一点。

结论：**画风不是一次"迁移"来的，是几十轮累积收敛出来的。** 这解释了今天所有"单轮失败"——单轮本来就只能移动一点点，我用单轮去要求跨体系的跃迁，方法错了。

### 方法必须改成"迭代收敛"

之前的结构其实没大错，错在只做一轮就换写法。正确做法是把迭代固化成流程：

| 要素 | 规则 |
|---|---|
| 参考图（北极星） | **固定不变**，始终是旧 CG 角色截图 `elaina-figure-from-old-cg.jpg` |
| 底图（当前位置） | **每轮换成上一轮最接近目标的那一张** |
| 提示词 | 每轮只改 **1–2 个画风维度**，其余原样复制 |
| 每轮产量 | 4 张，选 1 张作为下一轮底图 |
| 记录 | 每轮记"距目标差在哪一项"，只写具体差异，不写"更好看" |

### 10 轮漂移计划（每轮只动一项，顺序不要跳）

| 轮 | 只调这一项 | 观察 |
|---|---|---|
| 1 | 阴影阶数：`two flat tones, hard edge` | 阴影有没有变成两块，而不是渐变 |
| 2 | 线稿存在感：`visible thin lineart in dark violet-brown` | 轮廓线是否出现 |
| 3 | 色温：`warm light, low saturation, violet shadows` | 是否从糖果色转向偏暖低饱和 |
| 4 | 头发块面：`broad locks with a single highlight band` | 发丝是否从细碎变成块状 |
| 5 | 眼睛结构：`defined lash line, layered highlights` | 眼睛是否变成动画式结构 |
| 6 | 皮肤：`pink blush, violet-pink shadow` | 脸是否有腮红与紫调暗部 |
| 7 | 布料：`folds as simple shapes, one shadow tone` | 衣服褶皱是否简化 |
| 8 | 背景：`layered flat shapes, low contrast far` | 远景是否退成低对比色块 |
| 9 | 去掉柔化：`no bloom, no haze, no soft-focus` | 是否还有光晕与雾感 |
| 10 | 综合锁形：把前 9 项合成一段，压 0.35–0.4 强度 | 是否稳定，能否作为新基线 |

每轮都以上一轮最佳图为底图，参考图始终是那张角色截图。**中途不要换参考图，也不要一次改两项**——一改两项又回到今天的老路上。

### 判断标准

- 每轮只问一句："这一项有没有变？"变了就进下一轮，没变就把该项的描述再具体化一档（例如从 `two flat tones` 推进到 `two hard-edged tones, no gradient between them`）。
- 连续两轮某项都不动，说明这项不是靠提示词能解决的，先跳过，别死磕。

## 版本 W：砍掉构图参考，只留一张（角色截图），构图全走文字

### 2026-10-23 20:31 第 1 轮结果

四张出来，**画风仍旧是原来的柔光糖果色**，只有构图轻微变化。用户判断准确：`@图片2`（构图图）把整张图的画法也一起带过来了，画风参考被它盖掉。

### 新结构：单参考

| 角色 | 承担 |
|---|---|
| `@图片1` = 旧 CG 角色截图 | 角色设计 ＋ 画法（唯一锚点） |
| 文字 | 全部构图 |

这比双参考更纯粹：少一张图，就少一个争夺画风的来源。角色截图本身不带完整构图（背景只有一小块黄昏草地），对构图的约束也弱。

```text
@图片1 is the only reference. Use it for the character and for how the picture is painted.

Paint the character exactly the way @图片1 is painted: shading built from two flat tones with a hard edge and no gradient, shadows tinted violet, thin visible lineart in dark violet-brown, hair in a few broad locks each with one wide highlight band, eyes with a defined lash line and layered highlights.

Her design as @图片1: black wide-brimmed hat with a pale pink band and a small gold disc at the side, long silver hair with a pink ribbon on one side, a big gold-yellow ribbon bow, a black-violet cape with pale pink lining, a white blouse, a black pleated short skirt, and dark violet boots with pink cuffs and heels.

Composition, described only in words and deliberately different from @图片1:
- wide horizontal frame
- she sits sideways on the broom with both legs on the same side, knees bent, boots pointing down, one hand on the shaft and the other holding the hat brim
- she stands in the left third of the frame and takes about half of the frame height
- below and behind her: green grassland, a winding dirt road, a small town with tiled roofs and one church spire in the valley, layered blue mountains
- large white cumulus clouds and open sky
- bright summer daylight from the upper right; the sky is not a sunset and there is no sunset glow

The character and the landscape must look painted by the same hand as @图片1.

No bloom, no haze, no soft focus, no photo-like detail. No extra decorations. No text, no logo, no watermark.
```

### 判读（这轮看两件，不看别的）

1. **画风**：阴影是否两阶硬边、暗部偏紫、线稿可见。
2. **构图**：人物是否在左侧、是否侧坐、背景是否草原＋村镇＋远山，而不是被拉回旧 CG 的黄昏斜角。

若构图被旧 CG 锁住（比如又变成黄昏、又变成跨坐近景），把构图那一段整段挪到提示词**最前面**，让它在模型读取画风之前先立住。

## 版本 X：单参考结果——构图听文字，画风不听

### 2026-10-23 20:37 结果（4 张）

| 项 | 结果 |
|---|---|
| 构图 | ✅ **完全成功**。草原、蜿蜒土路、村镇与教堂尖顶、层叠远山、大朵积云全到位；人物偏左、扫帚斜穿。这些全是文字描述的，模型照做了 |
| 造型 | ✅ 帽（含帽侧金色小饰）、粉发带、金领结、黑紫披风粉内衬、白衬衫、黑短裙、紫靴粉口全在 |
| 画风 | ❌ 仍是柔光渐变、糖果色、细碎高光、线稿几乎不可见 |
| 姿势 | ⚠️ 侧坐但双腿向前伸直，不是垂下 |

### 这次结果的价值：把责任分清了

- **文字能管构图**：一整段构图描述被完整执行，说明提示词本身没问题，模型读得懂。
- **文字与单参考都管不了画法**：这次连"唯一的画风锚点"都没能改变渲染。模型读的是"画什么"，不读"怎么画"。

所以问题不在措辞，**在于这个模型（当前 Tsubaki.3）的渲染是固定的**。继续换写法不会有结果。

### 下一步必须换变量：模型，不是提示词

用户的历史记录证明画风在 PixAI 里确实被推过去过，那么差异极可能来自**当时用的模型/模式，和今天不同**。今天全程是 Tsubaki.3。

要问清：**当年那张 CG 用的是 PixAI 的哪个模型？** 生成历史里通常能看到模型名。知道名字，直接换模型重做，画风就是那个模型的属性，不需要"迁移"。

### 备选：后期统一（不依赖模型行为）

如果模型名找不回来，还有一条能立刻验证的路：用图像处理把现有图的画法硬掰过去——降饱和、色阶量化（把连续渐变压成几档）、暗部染紫、提高锐度补回线感。这属于修图而非生成，效果可控、可迭代，适合做最后 10% 的收口。

## 版本 Y（重要更正）：单参考这一轮其实成功了

### 2026-10-23 20:48 看到原图后的重新判读

上一节写"画风一点没动"——**错了**。我当时看的是 1545×218 的四合拼图，每张只有 386×218，人物不到 150 像素，根本判不出画法。看到用户发来的 1280×720 原图后，结论完全不同。

已归档：`D:/loop-town/assets/cg/opening/candidates/opening-flying-v02-round1.jpg`（1280×720，sha256 `6b975515…e671`）。

**真正到位的（对照旧 CG）**

1. 线稿：清楚可见，轮廓有深色描边，粗细均匀，不是模糊融进色块。
2. 阴影：两阶为主。披风是大块紫＋更深暗部；脖子下方、手臂内侧、腿部都有硬边阴影，不是柔和渐变。
3. 头发：成束，发梢锐利，一条宽高光带，暗部偏紫。
4. 眼睛：上眼睑线明确、紫瞳、高光清楚。
5. 没有体积光、没有光晕、没有雾、没有景深虚化。
6. 背景分层平涂，远山低对比。

也就是说：**"单参考 ＋ 画法逐条写死"这条路是有效的**。之前几轮失败的原因不是方法不对，是我把构图图和画风图放在一起、让构图图抢了画法。

**还差的（按重要性）**

| 项 | 现状 | 旧 CG |
|---|---|---|
| 色温与饱和 | 鲜翠绿草地＋饱和蓝天空，偏冷偏艳 | 偏暖、降低饱和，草带黄绿调 |
| 线色 | 接近黑 | 深紫褐，更柔和 |
| 背景层次 | 村镇是成排白房子，略平 | 有笔触、有空气透视 |
| 表情 | 眼睛偏大偏圆，读作萌 | 含蓄成熟，眼形略窄 |
| 人物细节 | 扶帽檐的手偏简、腿略细长 | 结构完整 |

### 第 2 轮：只调"色温与线色"这一组

其余全部沿用，不要动构图和造型。

```text
@图片1 is the only reference. Use it for the character and for how the picture is painted.

Paint everything the way @图片1 is painted: shading built from two flat tones with a hard edge and no gradient, hair in a few broad locks each with one wide highlight band, thin lineart that stays visible along the silhouette, and no bloom, haze or soft focus.

COLOUR, this round's only change: warm and slightly desaturated. The grass is a soft yellow-green rather than vivid emerald, the sky is a lighter and less saturated blue, and the lineart is dark violet-brown instead of near-black. Shadows carry a violet-pink tint. Keep the palette calm and warm, like a printed animation cel.

Her design as @图片1: black wide-brimmed hat with a pale pink band and a small gold disc at the side, long silver hair with a pink ribbon on one side, a big gold-yellow ribbon bow, a black-violet cape with pale pink lining, a white blouse, a black pleated short skirt, and dark violet boots with pink cuffs and heels.

Composition, unchanged from the previous round: wide horizontal frame, she sits sideways on the broom in the left third taking about half the frame height, both legs on the same side with the boots pointing down, one hand on the shaft and the other holding the hat brim; below and behind her green grassland, a winding dirt road, a small town with tiled roofs and one church spire in the valley, layered blue mountains, large cumulus clouds, bright summer daylight from the upper right.

No extra decorations. No text, no logo, no watermark.
```

### 流程教训（写给之后的自己）

**以后所有画风判读必须以原图为准，不得用多图拼贴的小缩略图下结论。** 今天因为这一点，连续两次误判（先是说"画风完全没变"，再是据此推断"模型改不了画法"），白绕了一大圈。

## 第 2 轮结果（色调＋线色）：达标，但构图漂了

归档：`D:/loop-town/assets/cg/opening/candidates/opening-flying-v02-round2.jpg`（1280×720，sha256 `dc1262c2…`）

### 色调改动已验证（整图统计，非目测）

| 指标 | round1 | round2 | 变化 |
|---|---|---|---|
| 平均饱和度 | 0.492 | 0.441 | 降低 |
| 平均明度 | 0.768 | 0.798 | 提亮 |
| 草地绿色色相 | 0.245 | 0.174 | 往黄偏移（0.167 为纯黄） |
| 草地绿色饱和度 | 0.624 | 0.474 | 明显收敛 |
| 高饱和像素占比 | 30.5% | 12.8% | 腰斩，整体更克制 |

### 额外收获

村镇从"成排白房子"变成红屋顶＋白墙，教堂尖顶更清楚，背景层次比上一轮好，接近旧 CG 那种中世纪小镇感。

### 副作用（需要下一轮修）

| 项 | 问题 |
|---|---|
| 人物占比 | 从约 50% 涨到 65% 左右，帽子顶到画面上沿 |
| 姿势 | 双腿又变成向前伸直，不是并拢垂下 |
| 扫帚 | 角度变平，几乎横穿，斜线感弱了 |
| 眼睛 | 仍偏大偏圆，读作萌 |

### 第 3 轮：只修构图，色调原样锁住

**参考图：挂 1 张** —— `D:/loop-town/assets/cg/opening/candidates/opening-flying-v02-round2.jpg`（刚出的这张）

```text
@图片1 is the only reference. Use it for the character, the painting style and the colour palette: two flat tones with a hard edge, dark violet-brown lineart, warm slightly desaturated yellow-green grass, a soft light blue sky, and no bloom, haze or soft focus.

Keep the colour and the rendering exactly as @图片1. Do not change the palette.

COMPOSITION, this round's only change: pull her back in the frame. She takes about half of the frame height, not more, and there is clear empty sky above her hat. She stays in the left third but with breathing room around her. She sits sideways on the broom with both legs together on the same side, knees bent and the lower legs hanging down, boot toes pointing down - she is not stretching her legs forward. The broom crosses the frame as a clean diagonal rising slightly to the right.

Her design as @图片1: black wide-brimmed hat with a pale pink band and a small gold disc at the side, long silver hair with a pink ribbon on one side, a big gold-yellow ribbon bow, a black-violet cape with pale pink lining, a white blouse, a black pleated short skirt, and dark violet boots with pink cuffs and heels.

Background as @图片1: red-roofed town with a church spire in the middle distance, a winding dirt road, yellow-green meadows, layered mountains and large cumulus clouds, bright summer daylight from the upper right.

Keep her eyes the size they are in @图片1; do not enlarge them.

No extra decorations. No text, no logo, no watermark.
```

参数：16:9、2048×1152、品质档 M、LoRA 不开。

## 第 3 轮改向：用户提供俯瞰构图，背景照用，只换角色画风

### 2026-10-23 20:54 用户反馈与新材料

用户：**构图没问题，问题是地面太低**（地平线低、草坡占下半画幅，缺少高空感）。并用 GPT 做了一张俯瞰式构图：

- 归档：`D:/loop-town/assets/cg/opening/references/composition-aerial-gpt.jpg`（1672×941，与旧 CG 完全同规格）
- 特征：高空俯瞰。下缘一线白云与绿坡；中景河谷、拼块农田、蜿蜒土路、红瓦小镇与教堂尖顶；更远处河流／湖、林山与层叠蓝山；**地平线偏高，天空只占窄窄一条**。
- 角色造型基本正确：紫帽粉檐＋金吊饰、白发粉带、金领结、黑紫披风粉内衬、白衬衫、黑短裙、紫靴粉口。
- 角色画风仍偏柔和插画（线较粗较黑、阴影过渡软、眼睛偏萌）。

用户要求：用这张的构图，把角色画风换成旧 CG 那套。

### 为什么不能直接双参考

今天已验证 4 轮：双参考时构图图的画法会盖掉画风参考。这张的角色又大又清晰，双参考几乎必然被它抢走画风。

所以分两条，**背景零损失的那条优先**：

### 方案 A（推荐）：局部重绘，只重画角色

遮罩范围：整个角色（含帽子、扫帚前段），略大于轮廓并羽化。这样背景一个像素都不用重出。

参考图：`@图片1` = `D:/loop-town/assets/cg/opening/references/elaina-figure-from-old-cg.jpg`（旧 CG 角色截图，只管画法）

```text
A high aerial anime game CG: a silver-haired witch in a black wide-brimmed hat sits sideways on her broom, flying high above a wide valley. Below her a bank of white clouds and the edge of a green slope, then a river valley with patchwork fields, hedgerows, a winding dirt road and a small town with red tiled roofs and a church spire, then a blue river, forested hills and layered blue mountains under a bright sky. The horizon sits high, so the sky occupies only a narrow band.

Redraw the character in the painting manner of @图片1: shading built from two flat tones with a hard edge and no gradient, thin visible lineart in dark violet-brown, hair in a few broad locks each with one wide highlight band, eyes with a defined lash line and layered highlights, and no bloom, haze or soft focus.

Her design as @图片1: black wide-brimmed hat with a pale pink band and a small gold disc at the side, long silver hair with a pink ribbon on one side, a big gold-yellow ribbon bow, a black-violet cape with pale pink lining, a white blouse, a black pleated short skirt, and dark violet boots with pink cuffs and heels.

Keep everything outside the character unchanged: the clouds, the fields, the town, the mountains, the sky and the lighting.

Do not add decorations. No text, no logo, no watermark.
```

### 方案 B（备选）：整张重出，构图靠文字复刻

参考图：`@图片1` = 旧 CG 角色截图（唯一）

```text
@图片1 is the only reference. Use it for the character and for how the picture is painted.

Paint everything the way @图片1 is painted: two flat tones with a hard edge and no gradient, thin visible lineart in dark violet-brown, hair in a few broad locks each with one wide highlight band, no bloom, no haze, no soft focus.

Composition, high aerial view: the camera looks down over a wide valley from far above. A bank of white clouds and the edge of a green slope run along the bottom edge; beyond them, a river valley with patchwork fields, hedgerows, a winding dirt road and a small town with red tiled roofs and a church spire; further back, a blue river, forested hills and layered blue mountains. The horizon sits high, about one fifth from the top, so the sky is only a narrow band.

She sits sideways on the broom in the left third at about half of the frame height, both legs together on the same side, knees bent, boot toes pointing down, one hand on the shaft and the other holding the hat brim.

Her design as @图片1: black wide-brimmed hat with a pale pink band and a small gold disc at the side, long silver hair with a pink ribbon on one side, a big gold-yellow ribbon bow, a black-violet cape with pale pink lining, a white blouse, a black pleated short skirt, and dark violet boots with pink cuffs and heels.

Warm slightly desaturated palette. No extra decorations. No text, no logo, no watermark.
```

参数：两案都用 16:9、2048×1152、品质档 M、LoRA 不开。

## 方案 C：双参考，但让构图图"抄"画风图（措辞反转）

用户 2026-10-23 20:57 指出：重绘不能挂参考图，那就直接双参考——让构图好的那张去抄另一张角色的画风。

### 之前为什么失败（措辞问题，不是结构问题）

之前写的是 `Keep the painting style of @图片1`——这句话的意思是"保持构图图自己的画法"，等于把要换掉的那一方保护起来了。

正确的写法是反过来，把构图图的角色当作**待重绘对象**：

`Take the character out of @图片1 and repaint her completely in the technique of @图片2.`

一句话把因果关系定死：@图片1 提供内容，@图片2 提供技法，而不是两者平起平坐。

### 参考图配置：挂 2 张

| 编号 | 文件 | 尺寸 | 负责 |
|---|---|---|---|
| `@图片1` | `D:/loop-town/assets/cg/opening/references/composition-aerial-gpt.jpg` | 1672×941 | 构图、背景、光线、角色位置——这些都保留 |
| `@图片2` | `D:/loop-town/assets/cg/opening/references/elaina-figure-from-old-cg.jpg` | 968×786 | 只管角色与画法，不引入它的黄昏天空和构图 |

上传顺序不能反：构图图先传。

```text
@图片1 provides the composition and the background: a high aerial view of a wide valley, a bank of white clouds and a green slope along the bottom edge, patchwork fields, hedgerows, a winding dirt road, a small town with red tiled roofs and a church spire, a blue river, forested hills, layered blue mountains, and a bright sky with the horizon sitting high so the sky is only a narrow band.

@图片2 defines how the character is painted.

Take the character out of @图片1 and repaint her completely in the technique of @图片2. Her face, hair, eyes, skin, clothes and boots must all be drawn the way @图片2 draws them: shading built from two flat tones with a hard edge and no gradient, thin visible lineart in dark violet-brown instead of a thick black line, hair in a few broad locks each with one wide highlight band, eyes with a defined lash line and layered highlights and a smaller, less round shape, pale warm skin with a pink blush and violet-tinted shadows.

Do not keep the character's rendering from @图片1.

Her design: black wide-brimmed hat with a pale pink band and a small gold disc at the side, long silver hair with a pink ribbon on one side, a big gold-yellow ribbon bow, a black-violet cape with pale pink lining, a white blouse, a black pleated short skirt, and dark violet boots with pink cuffs and heels.

Keep everything in @图片1 outside the character unchanged: the clouds, the fields, the town, the mountains, the sky and the lighting. Keep her position, her scale and her pose.

Warm slightly desaturated palette. No extra decorations. No text, no logo, no watermark.
```

参数：16:9、2048×1152、品质档 M、LoRA 不开（与 @图片 互斥）。

### 判读

- 角色是否出现了细线稿、两阶阴影、成束头发：这三项同时在，说明"抄技法"成立。
- 若角色仍是粗黑线＋软阴影：说明 @图片1 的角色权重压过了 @图片2，此时把 `Take the character out of @图片1 and repaint her...` 整句提到最前面。
- 背景要是被动过（云、村镇、山变形），补一句 `The background must not be repainted.`

## 第 3 轮结果（方案 C）：角色画风抄成功，剩下"画法分裂"

归档：`D:/loop-town/assets/cg/opening/candidates/opening-flying-v03-round3.jpg`（1280×720，sha256 `9429ed27…`）

### 成功的部分

| 项 | 结果 |
|---|---|
| 角色线稿 | ✅ 细、深紫褐、轮廓清楚，不再是粗黑线 |
| 角色阴影 | ✅ 两阶硬边。帽檐内侧、披风、腿部、靴子都是色块＋暗部，没有渐变 |
| 头发 | ✅ 成束、发梢锐利、宽高光带、暗部偏紫 |
| 皮肤 | ✅ 浅暖＋腮红＋紫调阴影 |
| 构图 | ✅ 完全保留：高空俯瞰、下缘云海、田园拼块、红瓦小镇＋双塔教堂、河流、远山 |
| 造型 | ✅ 帽（粉带＋侧挂金圆盘）、粉发带、金领结、黑紫披风粉内衬、白衬衫、黑短裙、紫靴粉口 |

**措辞反转这一招是有效的**：`Take the character out of @图片1 and repaint her completely in the technique of @图片2` 比之前所有写法都准。

### 唯一的大问题：角色与背景不是同一只手

- 角色是硬边色块赛璐璐；背景却是软渐变插画——云是柔化的体积，天空有空气透视，草地是细腻渐变。
- 两者并置时读起来像"动画角色贴在插画背景上"，这是合成感最刺眼的来源。
- 次要问题：眼睛仍偏大偏亮（萌感），腿是一条垂一条搭而非并拢垂下（视觉上尚可）。

### 第 4 轮：把背景也拉进同一套画法

参考图配置（沿用第 3 轮的成功组合，挂 2 张）：

| 编号 | 文件 | 负责 |
|---|---|---|
| `@图片1` | `D:/loop-town/assets/cg/opening/candidates/opening-flying-v03-round3.jpg` | 构图、角色、位置全部保留 |
| `@图片2` | `D:/loop-town/assets/cg/opening/references/elaina-figure-from-old-cg.jpg` | 提供画法基准 |

```text
@图片1 provides the composition, the character, her pose and her position. Keep all of them exactly.

This round's only change: paint the background in the same technique as the character, so the whole image looks drawn by one hand.

Repaint the landscape the way @图片2 paints its background: flat colour shapes with a hard edge, two tones per shape, almost no gradient. The clouds become solid white shapes with a single pale blue-violet shadow block underneath instead of soft volumetric fluff. The fields become clear flat patches of yellow-green and green. The forested hills become flat dark-green shapes. The distant mountains become three or four flat blue bands with low contrast and no haze. The sky becomes a single light blue with a subtle vertical shift, not a glowing gradient.

Remove all atmospheric haze, bloom, glow and soft-focus, in the background as much as the character.

Keep the character exactly as she is in @图片1: same face, same rendering, same colours, same size and pose. Do not repaint her.

Warm slightly desaturated palette. No extra decorations. No text, no logo, no watermark.
```

参数：16:9、2048×1152、品质档 M、LoRA 不开。

判读：云有没有变成"白色块＋一块浅蓝紫暗部"；远山有没有退成几条平涂色带；整体有没有再出现雾感。三项齐了，这张就可以定稿进素材。

## 第 4 轮（修订）：参考图全部更新

上一版把画法参考仍指向"角色截图"，但这一轮要做的是**改背景的画法**，需要的是背景示范，所以换成旧 CG 整张（2048×1144，有草原、远山、云的完整画法）。

| 编号 | 文件 | 尺寸 | 负责 |
|---|---|---|---|
| `@图片1` | `D:/loop-town/assets/cg/opening/candidates/opening-flying-v03-round3.jpg` | 1280×720 | 内容基准：构图、角色、姿势、位置、角色画法 |
| `@图片2` | `D:/majonotabi/assets/cg/ch1_ending_field_dusk.png` | 2048×1144 | 背景画法示范：草原平涂、远山低对比分层、云块面、边缘光 |

```text
@图片1 provides the composition, the character, her pose and her position. Keep all of them exactly, and keep the character's rendering exactly as it is.

This round's only change: repaint the background in the technique demonstrated by @图片2, so the character and the landscape look drawn by one hand.

Look at how @图片2 paints its landscape:
- the meadow is wide flat shapes of yellow-green with a single darker green shadow band, no gradient
- the distant mountains are three or four flat blue bands, each a solid tone, low contrast, sharp boundary between bands
- the clouds are solid white shapes with one pale blue-violet shadow block beneath them, not soft volumetric fluff
- the sky is a single flat blue with only a very slight vertical change
- there is no haze, no bloom, no glow and no soft-focus anywhere

Rebuild the background of @图片1 with those same rules: the cloud bank along the bottom edge becomes hard-edged white shapes with one shadow block each; the patchwork fields become flat colour patches; the forested hills become flat dark-green shapes; the river becomes one flat blue shape with a single highlight; the distant mountains become flat blue bands.

Do not take the sunset sky, the composition or the character design from @图片2.

Keep the character exactly as she is in @图片1: same face, same rendering, same colours, same size and pose. Do not repaint her.

Warm slightly desaturated palette. No extra decorations. No text, no logo, no watermark.
```

参数：16:9、2048×1152、品质档 M、LoRA 不开。

## 定稿候选 v04：用户自行迭代成功

归档：`D:/loop-town/assets/cg/opening/candidates/opening-flying-v04-usable.jpg`（**1672×941**，与旧 CG 同规格，可直接进游戏）

### 判读

- **画法是统一的**：角色与背景同一只手，没有第 3 轮那种"动画角色贴插画背景"的裂缝。这是本稿最大的进步。
- 造型全对：紫黑宽檐帽＋浅粉帽带＋帽侧金圆盘、银白长发＋粉发带、金黄领结、黑紫披风粉内衬、白衬衫荷叶袖、黑短裙、紫黑靴粉口。
- 构图：高空俯瞰，河谷／拼块农田／河流／红瓦小镇＋教堂尖顶／层叠蓝山／大朵积云齐全，人物侧坐垂腿、手扶帽檐。
- 用户评价："终于算能用了"。

### 剩余色差（整图统计）

| 区域 | 本图 | 备注 |
|---|---|---|
| 天空 | 饱和 0.509 / 明度 0.885 | 偏艳偏亮，比旧 CG 硬 |
| 远山 | 饱和 0.086 / 明度 0.916 | 雾感略重 |
| 农田 | 饱和 0.270 | 已克制，不需动 |

### 结论

**这张作为开场 CG 的可用候选定稿**。继续调只建议动两项：天空降一档饱和与亮度、远山减少雾感。其余不再改——继续迭代的边际收益已经低于风险（每轮重生成都可能丢一次造型）。

若还要再收一轮，参考图配置：`@图片1` = 本图，`@图片2` = 旧 CG 整张；提示词只加一段：
`Change only the sky and the far mountains: bring the sky down one step in saturation and brightness so it reads as a calm pale blue rather than a vivid one, and make the far mountain bands more solid with less atmospheric haze. Keep everything else exactly as it is.`
