# 在原七海（Arihara Nanami）角色档案

## 基本信息

```text
Name / Alias: Arihara Nanami / 在原七海
Source / Work: RIDDLE JOKER（ゆずソフト / Yuzusoft）
Verification status: confirmed（已对照官方立绘与用户返图实测确认）
Preferred model / mode: Tsubaki.3 + ゆずソフト-Style LoRA (0.45)
Last reviewed: 2026-11-16
```

## 稳定识别信息

以下均已对照官方解包立绘（`E:\riddle joker\Extracted\立绘\02_在原七海\01_全服装姿势一览\`）核验：

```text
Hair / bangs / eye shape / iris / face:
- 常规/特工/校服发型：金色长直发，两侧编发（side braids），耳侧高位双马尾配酒红色大蝴蝶结（high twin-tails tied with large burgundy ribbons），齐刘海，绯红/酒红色大眼（crimson eyes）带柚子社标志性高光。
- 居家服（部屋着）发型：散开及腰金色长直发（no twin-tails），宽边白色软发带配一侧白色蝴蝶结（wide white fabric headband with a bow on the side）。

Outfit layers / hat / accessories / props:
1. 特工服（任務，七海a_任務_姿势1_表情01.png）：
   - 头饰：斜戴白边黑底船形帽，带白色 S 徽章（tilted black garrison side cap with white trim and S-emblem）。
   - 上身：白边黑色肩部小披肩（black shoulder capelet with white trim）、黑色连衣裙配金扣与细酒红领带（black dress with gold buttons, thin burgundy necktie）、白手套（white gloves）。
   - 裙摆：白色前片带酒红色纹章刺绣（white front skirt panel with burgundy crest embroidery）、白色荷叶边裙撑下摆（white frilled petticoat hem）。
   - 腿部与鞋：半透黑丝（20-denier sheer black nylon pantyhose:1.2），黑色系带短靴配暗红鞋带（black lace-up ankle boots with dark red laces）；室内居家场景可改为 no shoes。
2. 校服（制服）：
   - 奶油黄敞开西装外套（cream-yellow open blazer）、浅薰衣草灰针织背心/开衫与短裙（pale lavender-grey cardigan/vest & skirt）、深灰袜与深色鞋。
3. 居家服（部屋着，七海a_部屋着_姿势1_表情01.png）：
   - 白色（极淡薰衣草白）宽松拉链连帽卫衣，帽子内衬为深蓝灰色，前口袋（loose oversized white zip-up hoodie zipped up neatly to the collarbone with dark slate-grey hood lining, front pockets）。
   - 深灰蓝居家短裤（dark slate-grey lounge shorts）、光腿（bare legs）。
   - 脚部：深灰蓝毛绒室内短靴，脚背各缀两颗白色小毛球（dark slate-grey fuzzy indoor slipper boots with two small white pom-poms on each front；文生图可稳定简化为同款毛球拖鞋，床上场景建议 no shoes）。

Body proportions / silhouette: 娇小少女体型，站姿肩窄腰细，坐姿或俯卧时注意留足全身画幅。
Color palette: 金发、酒红/绯红眼与蝴蝶结、黑/白/暗金（特工服）、白/深蓝灰（居家服）。
```

## 用户确认偏好

```text
Preferred art direction: 正宗柚子社赛璐璐清透画风（彩线稿+清透眉眼高光），避免无 LoRA 的默认厚涂暖光脸
Preferred expression range: 温柔平静、微羞别过脸、专注寻物、放松阅读
Preferred camera/framing: 拒绝贴边挤角落；坐姿与侧视图优先 wide shot 留白
Preferred aspect ratio: 竖屏坐姿/全身 3:4 或 2:3；叙事向 Event CG / 横卧 / 侧面伸展用 16:9 或 4:3
```

## 模型、模式与提示词版本

```text
Preferred model: Tsubaki.3（M 档快抽构图，XL 出图或结合网页 GPT 精修材质细节）
Preferred mode: 文生图 + ゆずソフト-Style (DiT.3) LoRA 0.45
Fallback model: 无（已实测 @image 会禁用 LoRA，无法单独靠画师串还原柚子社画风）
Current prompt version: PV-004
Prompt history path: ../experiments/cases/PX-20261116-NANAMI-YUZUSOFT-STYLE.md
```

| Prompt 版本 | 日期 | 用途 | 文件/记录 | 状态 |
| --- | --- | --- | --- | --- |
| PV-001 | 2026-11-16 | 特工服屋顶站姿 / 3:4 地毯抱膝 | `PX-20261116-NANAMI-YUZUSOFT-STYLE.md` | approved |
| PV-002 | 2026-11-16 | 特工服 3:4 鸭子坐（wariza） | `PX-20261116-NANAMI-YUZUSOFT-STYLE.md` | approved |
| PV-003 | 2026-11-16 | 特工服 4:3 侧面床边寻物 / 16:9 侧坐微羞 | `PX-20261116-NANAMI-YUZUSOFT-STYLE.md` | approved |
| PV-004 | 2026-11-16 | 居家服（部屋着）2:3 验证 & 16:9 趴床看书 + GPT 精修 | `PX-20261116-NANAMI-YUZUSOFT-STYLE.md` | approved |

## 当前项目状态

```text
Current project: PixAI Tsubaki.3 在原七海角色图与柚子社画风工作流探索
Project stage: 多套官方服装与多机位 CG 均已跑通，沉淀为可复用模板
Current target look: 柚子社官方 CG 质感（LoRA 定眉眼与赛璐璐，GPT 可补强织物纹理细节）
Current reference set: 官方解包立绘（仅作视觉核对与服装描述依据，生成时不启用 @image）
Known successful prompts: ゆずソフト-Style (0.45) + yuzusoft_label_detail, delicate colored lineart, dimensional cel shading, artist: muririn:1.05, artist: kobuichi:1.0
Known failures / limitations:
- 启用 @image 会导致 PixAI Tsubaki.3 禁用 LoRA，单靠 @image1 + 画师串（1.05~1.3）会偏回厚涂 AI 光影且偶发错画特工服前片。
- ゆずソフト-Style 单独开 0.8 会过度对称站桩与泛白过曝；0.55 仍略平；0.45 配双画师串最佳。
- 纯画师串带 `visual novel CG illustration` 会诱发白底俯拍偏置；室外或室内实景需删除该词。
- 宽松纯色居家卫衣在 XL 下仍偏平滑，可通过网页 GPT 二次修图补强拉链齿、罗纹袖口与织物褶皱。
```

## 不能漂移

- 特工服：船形帽 S 徽章、耳侧酒红蝴蝶结+长双马尾、白边小披肩、白色刺绣前片、白手套、荷叶边下摆。
- 居家服：必须写 `long straight blonde hair worn down, no twin-tails` 与白色蝴蝶结发带，否则模型会惯性画回双马尾。
- 画风底线：必须启用 `ゆずソフト-Style (0.45)` + `artist: muririn:1.05, artist: kobuichi:1.0`，不切回无 LoRA 的 `@image` 路线。
