# 伊蕾娜档案（草案）

## 基本信息

```text
Name / Alias: 伊蕾娜 / Elaina
Source / Work: 《魔女之旅》 / Wandering Witch: The Journey of Elaina
Verification status: draft
Preferred model / mode: Tsubaki.3 Flash（仅限用户指定的竖版立绘场景）
Last reviewed: 2026-10-18
```

## 用户已确认偏好

- 紫色眼睛的光泽与细节是重点。
- 精致侧脸、细微表情、电影感构图。
- 高完成度 RPG 剧情 CG，视觉小说/游戏过场质感。
- 常使用角色立绘、表情图和旧图作为参考。
- 部分 Tsubaki.3 Flash 竖版立绘使用长宽比 3:5、尺寸 768×1280、品质档 M；只适用于这类竖版任务，不强行套用到横版 CG、近景、其他模型或已指定画幅。M/L/XL 是品质档不是尺寸（2026-10-23 用户纠正）。
- 常关注角色与场景的一致性，而不是机械复刻动画截图。

## 模型、模式与提示词版本

```text
Preferred model: Tsubaki.3 Flash（用户已确认的局部偏好）
Preferred mode: Flash，竖版立绘
Fallback model: 待确认
Current prompt version: PV-000（仅角色档案草案，未验证）
Prompt history path: 待建立
```

| Prompt 版本 | 日期 | 用途 | 文件/记录 | 状态 |
| --- | --- | --- | --- | --- |
| PV-000 | 2026-10-18 | 角色档案初始化 | 本文件 | draft / not tested |
| PV-001 | 2026-10-18 | Tsubaki.3 草原飞行 CG 第一轮模板 | `references/tsubaki3.md` | draft / not tested |

## 待确认的视觉信息

以下属于常见角色印象，必须用用户提供的参考图确认后才能作为稳定设定：

```text
Hair color / length / bangs: 待确认
Eye shape / iris rendering: 紫色眼睛已确认；具体眼型待确认
Hat shape / brim / band: 待确认
Outfit layers / robe / shirt / boots: 待确认
Broom design: 扫帚为常用道具；具体造型待确认
Accessories / brooch / rings: 待确认
Body proportions / silhouette: 待确认
```

不要自行补出“唯一标准服装”、固定发饰或已验证 LoRA。

## 不能漂移

- 紫色虹膜与高光习惯
- 脸型与侧脸轮廓
- 发型轮廓
- 帽子与扫帚的识别性
- 用户当前参考图中的服装层级
- 角色整体的沉静、聪慧和克制气质

## 参考图职责

编号没有固定含义。`@image1/@image2/@image3` 的用途以用户实际指定为准，不能默认分配。

| 引用 | 用户指定用途 | 必须保留 | 允许改变 | 备注 |
| --- | --- | --- | --- | --- |
| `@image1` | 待用户指定 |  |  | 不能默认当作角色图 |
| `@image2` | 待用户指定 |  |  | 不能默认当作表情图 |
| `@image3` | 待用户指定 |  |  | 不能默认当作姿势图 |

## 项目状态

```text
Current project: 伊蕾娜高完成度 RPG 剧情 CG / 草原飞行 CG / 角色立绘学习
Project stage: 角色档案与 Tsubaki.3 草原飞行 CG 第一轮实验准备
Current target look: 紫色眼睛光泽、精致侧脸、克制情绪、电影感叙事
Current reference set: 待用户提供
Known successful prompts: 暂无已验证配方
Known failures / limitations: 真实出图未验证；具体服装和配饰待参考图确认；Haruka V5.0–5.3 在本项目中未出现用户期望的明显画风转变，属于局部项目观察
```

## RPG CG 方向

- 先定剧情瞬间，再定构图和光线。
- 扫帚、帽子、衣摆、发丝和风向要物理一致。
- 人物与环境要有比例关系，不能只剩大头特写。
- 忧伤要克制，靠眼神、嘴角、姿态和光线表达。
- 只在用户要求时使用“心理性绝望”或更强情绪；不要默认把伊蕾娜做成恐怖化角色。

## Tsubaki.3 草原飞行 CG 项目记录

- 目标：晴朗白天、横版草原飞行剧情 CG。
- 构图：伊蕾娜侧坐在飞行扫帚上，双脚悬空，银发与紫色披风随风飘动，看向前方；蓝天、积云、草原、远山。
- 已选历史构图：Haruka v2 的 V4.2 左下图，用户认可骑乘姿态和风景层次。
- Haruka V5.0–V5.3 的局部实验没有达到用户期望的明显画风转变；这只是本项目条件下的观察，不是通用结论。
- Tsubaki.3 第一轮模板见 [tsubaki3.md](../references/tsubaki3.md)，尚未经过真实出图验证。
- Azure 画师标签已于 2026-11-18 A/B 单变量实测确认有效拼写为 **`artist: azuuru`**（双 u）；旧候选 `azuru` 几乎不被 `Tsubaki.3 Flash` 识别。
- 若使用 V4.2 构图图，必须先让用户指定 `@imageN` 的职责，再写 PRESERVE 和 CHANGE。

## 关联实验案例

| 实验 ID | 案例文件 | 目标 | 状态 | 结论可信等级 |
| --- | --- | --- | --- | --- |
| 待建立 |  | Tsubaki.3 草原飞行基准 | 待建立 | hypothesis |

## 未验证假设

- 具体稳定出图的提示词：未验证。
- 专属 LoRA：未确认。
- 唯一标准服装：未确认。
- 某个 Seed 能稳定锁脸：不成立，不要记录为事实。

## 更新方式

### 2026-10-19 立绘画风来源补录

- 用户找回扶帽加叉腰的原图，以及引用它生成思考姿势的提示词，并明确满意画风。
- 三份原始文本与来源见[画风来源案例](../experiments/cases/PX-20261019-ELAINA-STYLE-SOURCE.md)；它们只补充对话立绘项目，不推定草原 CG 已成功。
- 上述旧段落中的“暂无已验证配方”是初始化阶段记录；当前已有用户认可的历史立绘提示词，但实际参数及稳定复现仍未确认。
- 其画法成为莉迪娅最新满意批次的参考。画风认可不代表思考图的指尖位置等全部符合要求。

用户提供新的角色参考图、成功出图或明确反馈后，更新本档案，并区分：

- 已确认
- 用户偏好
- 当前项目状态
- 未验证假设
