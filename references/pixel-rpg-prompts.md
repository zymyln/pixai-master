# 像素小人：完整提示词模板

按当前角色、方向和参考职责替换后，交付整个可直接粘贴的版本，不能只给改句。下面是基于本轮经验整理的可复用模板，未声称每句都做过单变量验证。PixAI正文英文；网页GPT可中文。Tsubaki.3本用户流程不附独立负面栏。

## PixAI：单方向静止（以背面为例）

当前映射：@image1=用户选定正面造型。上传角色不同则先重写职责。

```text
Create one rear-facing idle pixel sprite of the exact same character shown in @image1, for a four-direction top-down RPG.
Use @image1 for identity, proportions, costume, colors and pixel-art style. Translate the same design into a direct rear view rather than redesigning it.
Show the entire character standing still, back toward the viewer, head and body facing the top of the image. Keep a mild overhead gameplay perspective. Both feet rest on the same ground line, slightly separated; arms relaxed, hair and clothing at rest.
Preserve the reference's head-to-body ratio, hat volume and costume layers. Show only surfaces naturally visible from behind; hide the face and chest details. Keep asymmetric accessories on their original physical side, allowing natural occlusion.
Use compact low-resolution pixel clusters, crisp stepped contours, selective dark outlines and discrete shades. Match the reference's detail density, without extra ornament or smooth illustration shading.
One full character centered on a plain medium gray background. Leave generous empty space around the whole silhouette. No ground shadow, text, labels, borders, props, action pose, wind or additional views.
```

## 网页GPT：左右侧面静止（此例朝右）

上传：图1正面主设计，图2背面结构，图3朝左侧面。实际不全时重写映射，不要求用户不存在的图。

```text
请制作同一角色朝画面右边的单张静止像素图，用于四方向俯视RPG。
图1控制身份、头身和服装配色；图2补充后发与背部结构；图3控制侧面比例、像素颗粒和静止姿态。保持同一个设计，不新增饰品。
鼻尖、胸口、骨盆和鞋尖全部朝右，只显示近侧一只眼睛，不转脸看观众。保持参考的轻微俯视角度、大头短身比例、帽子体量和角色高度。
双臂自然下垂，重心平稳，双腿直立。两脚在同一地面接触线上，远侧鞋略错开，不迈步。头发披风自然下垂，没有风。
根据三维转向处理帽尖、配饰和衣装遮挡；不把不对称配件挪到近侧，不直接水平翻转整张图交付。保持原配色、服装层次与脸部气质。
沿用方形像素块、阶梯轮廓、离散色阶和深色描边，不添加模糊、平滑渐变或高清插画细纹。
方形画幅，单个完整角色居中，所有前景与四边都留空。真正透明PNG，无地面投影、棋盘格、文字、边框、场景或额外视图。
```

## 网页GPT：四帧行走（此例朝右）

图1=当前方向静止，图2=已认可另一方向行走，仅控制节奏。朝左时整体改写方向；正背面则用角色自身左右腿交替并保留对应可见面，不能机械保留侧面动作表述。

```text
请制作同一个角色朝画面右边行走的四帧循环像素动画候选。
图1控制右侧角色设计、头身、服装、配色和像素风格。图2仅参考已认可的步幅与节奏，不复制它的朝向，也不直接镜像整个人物。
输出一行四格横向精灵表，四个单元等宽等高，按播放顺序排列。
四帧中鼻尖、胸口、骨盆和鞋尖始终朝右，严格侧面、轻微俯视，不转向观众。
第1帧：近侧腿向右前方接地，远侧腿向左后方伸出；近侧手臂向后，远侧手臂向前。
第2帧：远侧腿弯曲经过身体下方，近侧腿支撑，身体轻微升高，手臂经过中位。
第3帧：远侧腿向右前方接地，近侧腿向左后方伸出；手臂与第1帧交换。
第4帧：近侧腿弯曲经过身体下方，远侧腿支撑，身体轻微升高，衔接回第1帧。
第1与第3帧必须真实交换近远腿，用自然遮挡和适度远侧暗色帮助辨认，不重复同一姿势。
轻巧小步行走，不跑跳、不踢腿。双腿靴子可辨，手臂与对侧腿协调摆动。头发披风轻微滞后，帽子形状稳定。
各格躯干水平中心一致，共享地面接触基准，保留少量身体起伏和抬脚，不整体左右漂移。
保持全部服装与配饰的形状、颜色和固定位置，不加新纹样、不把帽饰换侧。保持参考的像素颗粒、离散色阶和清楚阶梯轮廓，不模糊或画成高清插画。
所有单元四周留足透明空间，帽檐、头发、双手双脚完整，不能碰边或串入相邻单元。
真正透明背景，不画棋盘格、阴影、文字、编号、边框、分隔线或场景。
```

## 背景提取：原像素保留请求

这是编辑要求，不是无损保证。生成式工具若重绘，应如实说明并考虑确定性抠图。

```text
仅删除背景和角色脚下的地面投影，输出真正透明PNG。完整保留角色及内部阴影，包括深色帽子、靴子、细小配饰和发梢。清除帽饰间隙、发梢间隙及双腿间的背景。
不重新设计或绘制，不改姿势、颜色、比例、像素颗粒、前景位置或画布尺寸。不放大、不裁切、不柔化、不加抗锯齿，不绘制棋盘格。
```
