# 春日野穹（Kasugano Sora）角色档案

## 基本信息

```text
Name / Alias: Kasugano Sora / 春日野穹
Source / Work: 缘之空（ヨスガノソラ / Yosuga no Sora）
Verification status: confirmed（已通过 2026-11-16 多轮 PixAI Tsubaki.3 出图与 GPT 局部衣物精修实测验证）
Preferred model / mode: Tsubaki.3 (XL) + Detailed Anime style LoRA (0.6)
Last reviewed: 2026-11-16
```

## 稳定识别信息

```text
Hair / bangs / eye shape / iris / face:
- 银白色长直发，双侧高位双马尾配黑色丝带蝴蝶结（twin-tails tied with black ribbon bows），整齐微透气的直刘海，深灰瞳孔带通透高光，白皙肌肤，少女比例脸型。

Outfit layers / hat / accessories / props:
- 经典白连衣裙：翻领/圆领配白色蕾丝花边、泡泡短袖配袖口蕾丝、领口细黑丝带蝴蝶结、腰间黑丝带束腰、过膝双层荷叶边/蕾丝摆白裙；室内常搭白色罗纹短袜（white ankle socks）。
- 可选道具：小型黑色毛绒长耳兔玩偶（带缝线与纽扣眼），按剧情/情绪需求出现或移除。

Body proportions / silhouette:
- 纤细少女体型；坐姿（地板侧坐 / 椅子正面内八）需注意留出全身上下呼吸空间，防止脚尖裁切。

Color palette:
- 银白发、纯白裙与白袜、深灰瞳、黑丝带/黑兔点缀，搭和室木地板与暖黄午后窗光。
```

## 用户确认偏好

```text
Preferred art direction: 清透柔和的日系轻小说 / 视觉小说手绘风，细线稿与温柔明暗过渡；拒绝油腻 3D 或厚重粗黑线
Preferred expression range: 沉静内敛微愁、或略带害怕/警惕不安的微蹙眉神态
Preferred camera/framing: 拒绝贴边裁脚；16:9 横屏用于侧坐舒展构图，3:4 竖屏用于正面全身椅子坐姿
Preferred aspect ratio: 16:9（横屏侧坐 CG）、3:4（竖屏全身立绘/情绪坐姿）
```

## 模型、模式与提示词版本

```text
Preferred model: Tsubaki.3（XL 品质档；注意 Tsubaki.3 无内置高清放大功能）
Preferred mode:
- 常规/竖屏（3:4）：Tsubaki.3 + Detailed Anime style (DiT.3, 权重 0.6) 直出已具备高精细度衣物与表情
- 宽屏远景（16:9）：Tsubaki.3 + Detailed Anime style (0.6) 定构图画风 -> 网页 GPT（3 句话局部衣物精修）补足蕾丝与织物纹理
Fallback model: Tsubaki.3 纯文本裸跑（已验证无 LoRA 也能准确识别角色与经典和室窗边构图）
Current prompt version: PV-004
Prompt history path: ../experiments/cases/PX-20261116-KASUGANO-SORA-WORKFLOW.md
```

| Prompt 版本 | 日期 | 用途 | 文件/记录 | 状态 |
| --- | --- | --- | --- | --- |
| PV-001 | 2026-11-16 | 窗边半身探索基线（无 LoRA） | `../experiments/prompts/PX-20261116-KASUGANO-SORA-WINDOW.positive.txt` | approved |
| PV-002 | 2026-11-16 | 16:9 木地板侧坐（Detailed Anime style 0.6） | `../experiments/prompts/PX-20261116-KASUGANO-SORA-FLOOR-16X9.positive.txt` | approved |
| PV-003 | 2026-11-16 | 16:9 单图网页 GPT 局部衣物画法与蕾丝/短袜纹理精修 | `../experiments/prompts/PX-20261116-KASUGANO-SORA-GPT-CLOTHING-EDIT.positive.txt` | approved |
| PV-004 | 2026-11-16 | 3:4 正面椅子内八坐姿、无玩偶、略带害怕表情 | `../experiments/prompts/PX-20261116-KASUGANO-SORA-CHAIR-PIGEONTOE.positive.txt` | approved |

## 当前项目状态

```text
Current project: PixAI Tsubaki.3 春日野穹手绘视觉小说 CG 与多姿势情绪探索
Project stage: 已跑通半身基线、16:9 侧坐 + GPT 衣物精修定稿、3:4 正面椅子内八害怕神态
Current target look: 清透细线稿手绘日漫 CG（16:9 可配 GPT 补强蕾丝与针织袜纹理，3:4 原生直出已够细）
Current reference set: 暂无外部固定参考图；需要 GPT 精修时从 4 宫格中单独裁切最稳单张使用
Known successful prompts:
- Tsubaki.3 结构化分段语法（Character Pose / Background Environment / Camera Shot）+ Detailed Anime style (0.6)
- 不带兔玩偶时彻底省略 rabbit/plush 词汇，并用双手轻揪裙摆占满手部接触点
Known failures / limitations:
- Tsubaki.3 本身无高清放大（HiRes）功能。
- 16:9 宽屏远景人物像素占比较小时，即使开 XL 档，白裙蕾丝与织物细纹仍会偏素，需交网页 GPT 单轮 3 句局部精修补足。
- Detailed Anime style 卡片自带的 `:2.0` 触发词权重为 Illustrious-XL 写法，直接照搬进 Tsubaki.3 容易过硬；去高权改为 `(clean lines:1.1~1.15)` + LoRA 权重 `0.6` 最稳。
```

## 参考图索引

编号没有固定含义，用途以用户实际指定为准。

| 引用 | 用户指定用途 | 必须保留 | 允许改变 | 备注 |
| --- | --- | --- | --- | --- |
| `@image1` | 待用户指定 | 待用户指定 | 待用户指定 | Tsubaki.3 中挂载 `@image1` 会禁用 LoRA |
| `@image2` | 待用户指定 | 待用户指定 | 待用户指定 | 不可默认固定角色/画风职责 |
| `@image3` | 待用户指定 | 待用户指定 | 待用户指定 | 先明确主图再写 PRESERVE / CHANGE |

## 关联实验案例

| 实验 ID | 案例文件 | 目标 | 状态 | 结论可信等级 |
| --- | --- | --- | --- | --- |
| `PX-20261116-KASUGANO-SORA-WORKFLOW` | [春日野穹全流程实测案例](../experiments/cases/PX-20261116-KASUGANO-SORA-WORKFLOW.md) | 窗边基线、16:9 地板侧坐 + GPT 衣物精修、3:4 椅子内八害怕坐姿 | approved | approved |

## 不能漂移

- 银白色双马尾与双侧黑色丝带蝴蝶结（不能画成单侧或消失）。
- 经典白裙的领口黑丝带与腰间黑丝带（注意保留柔和细线稿，不油腻不 3D）。
- 需要“不要玩偶”时，正文中绝不写 `no rabbit / no plush`（无独立负面框下会反向召唤），必须靠具体手部接触动作占位。
- 椅子坐姿与地板侧坐都要给足上下留白，避免脚尖裁切或俯视变形。

## 未验证假设

- 待确认：黑色哥特洋装造型在同套 LoRA 权重下的黑衣层次与发丝分离度。
- 待验证：3:4 第 1 张椅子内八图是否需要再经过一轮 GPT 衣物精修，或原生 XL 已满足最终用途。
- 不要当作官方事实：本次 `white ankle socks` 与和室窗景均为项目偏好与工作默认值，不代表角色唯一官方穿搭。
