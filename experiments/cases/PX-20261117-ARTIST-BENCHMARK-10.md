# 实验案例：PX-20261117-ARTIST-BENCHMARK-10

## 基本信息

```text
实验 ID: PX-20261117-ARTIST-BENCHMARK-10
日期: 2026-11-17
项目: 画师串标准化／十位未测画师单变量盲测
任务: 针对本地生图库中尚未在 PixAI 验证的 10 位画师，在 Tsubaki.3 下做同一中性底词单变量盲测
Skill 版本: 0.1.14
可信等级: approved（其中 #9 kurono mitsuki、#2 mishima kurone、#6 hwansang 获用户明确喜欢/满意；其余为 observed）
```

## 目标

```text
用户想表达什么:
对比用户本地画师库中 10 位尚未在 PixAI 测试过的画师，检验它们在 Tsubaki.3 上是否被识别、各自呈何种画风倾向，以及与本地 SDXL/Illustrious 的风格差异。

最重要的视觉信号:
- 不在提示词中写死 cel shading / impasto 等强风格干扰词，完全靠 artist: 标签决定线条、瞳孔画法、光影与上色质感。

成功判据:
- 10 组采用完全相同的中性人物/服装/光线底词与面板设置，能客观看出画师标签本身的风格拉力。
```

## 测试条件

```text
模型 / 模式: Tsubaki.3 / text-to-image
画幅 / 分辨率: 3:4 / 864x1152
品质档: M
生成数量: 每位画师单张对比（共 10 张）
Seed: random
正向提示词路径: experiments/prompts/PX-20261117-ARTIST-BENCHMARK-10.positive.txt
负向提示词路径: none（当前 Tsubaki.3 面板无独立负面词）
参考图: none
LoRA / 权重: none
Recipe: off
提示词助手: off
唯一改变项: 开头的 artist: 标签（均转为 PixAI 空格写法，括号不加反斜杠）
```

## 十位画师实测结果汇总

| 序号 | 原表写法 | PixAI 实测写法 | 响应强度 | 实测视觉特征 | 用户反馈 / 评价 |
| --- | --- | --- | --- | --- | --- |
| #1 | `shiromochi_sakura` | `artist: shiromochi sakura` | 强有效 | 大而通透的宝石感琥珀瞳孔、柔和腮红、细腻发丝顶光与金色轮廓光，高甜萌系轻小说风 | `observed` |
| #2 | `mishima_kurone` | `artist: mishima kurone` | 中等有效 | 柔光空气感与细腻发丝层次，神态温和（比 #1 稍内敛，需更强特征时可试提权至 `1.15`） | **用户喜欢**（`approved`） |
| #3 | `norigure18` | `artist: norigure18` | 强有效 | 全批线条最均匀利落、偏现代日系插画/条漫的干净平涂明暗，暖阳哑光感辨识度高 | `observed` |
| #4 | `kumasteam` | `artist: kumasteam` | 有效 | 外轮廓线干净、裙褶明暗分块利落，眼型略收窄呈沉静现代赛璐璐日常感 | `observed` |
| #5 | `hokori_sakuni` | `artist: hokori sakuni` | 偏弱 | 接近 `Tsubaki.3` 底模默认输出，未明显拉出海边写真感；若需确认识别度需加权至 `1.2` 再测 | `observed` |
| #6 | `hwansang` | `artist: hwansang` | 强有效 | 高饱和度与强冷暖对比（铜红发丝高光、白衬衫冷蓝暗部、深蓝裙褶锐利），清秀二游/韩系质感 | **用户喜欢**（`approved`） |
| #7 | `keihh` | `artist: keihh` | 有效 | 细线搭配柔和轻厚涂质感，自带清透空气感与微风粒子，五官温婉秀气 | `observed` |
| #8 | `zero_(miraichizu)` | `artist: zero (miraichizu)` | 强有效 | 发丝带淡淡紫棕渐变光泽，线条干净柔和，眼眸透亮、衣褶规整，现代日系插画质感 | `observed` |
| #9 | `kurono_mitsuki` | `artist: kurono mitsuki` | **超强有效** | 现实感二次元：接近真实少女的头肩比例、迎光细碎发丝、写实素描感眼睑下睫毛阴影、真实布料垂坠与空气光感 | **用户明确满意**（`approved`） |
| #10 | `fymrie` | `artist: fymrie` | 强有效 | 微垂上眼睑配纤长睫毛，清冷慵懒成熟感，轮廓外带暖桃粉逆光空气晕染，细线配轻柔厚涂 | `observed` |

## 结论

```text
可以复用的条件:
1. 【语法转换规范】从本地 SDXL 迁移到 PixAI Tsubaki.3 时，把下划线改为空格、去掉反斜杠转义（如 zero_\(miraichizu\) -> artist: zero (miraichizu)）即可稳定识别。
2. 【跨平台底模差异】部分画师在本地 SDXL 与 PixAI Tsubaki.3 的表现不同（例如 eufoniuz 在本地偏向现代厚涂，在 Tsubaki.3 则是干净清澈的 2D 动画赛璐璐），跨平台搬运前必须用中性底词单变量盲测一次。
3. 【偏好沉淀】`kurono mitsuki`（现实感二次元）、`hwansang`（高饱和冷暖对比）与 `mishima kurone`（柔光轻小说氛围）均获得用户明确认可，可直接作为后续项目候选画师。

不应复用的场景:
- `hokori sakuni` 在 1.0 权重下特征极弱，不建议直接依赖它做风格锚点。
```

## 证据

```text
图片路径: 用户本地下载目录 10 张单张原图（from-PixAI-2079338228033350142.png ~ from-PixAI-2079341231934085102.png，未入库）
提示词路径: experiments/prompts/PX-20261117-ARTIST-BENCHMARK-10.positive.txt
```
