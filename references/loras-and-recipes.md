# LoRA 与 Recipe 独立指南

LoRA 与 Recipe 是扩展画风、角色与局部精度的核心插件，**`Tsubaki 3.5` 与 `Haruka v2` 均支持**，但底层架构严格隔离，不可混用。

> **兼容性备注**：原有基于 `Tsubaki.3` 沉淀的 DiT.3 LoRA 在 `Tsubaki 3.5` 上基本全部通用；如手感略有偏差，仅需微调权重即可，无需推翻重测。

---

## 一、LoRA 通用铁律

1. **架构严格匹配**：
   - `Tsubaki 3.5`（含 `3.5 Flash`）只能加载兼容列表中的 **DiT.3 架构**（或标注兼容 `DiT.3`）LoRA；面板明确判为不相容的 `Pony XL` / 纯 `SDXL` LoRA（如 `Pony XL - Elaina`、`Detailed anime style - SDXL pony`）禁止推荐给 `Tsubaki 3.5`。
   - `Haruka v2` 使用 **SDXL 生态** LoRA。
2. **与 `@image` 的边界（Tsubaki 3.5）**：当前面板下，**开启 `@image` 参考图时无法同时使用外置 LoRA**（二选一）。
3. **权重与叠加原则**：
   - 先裸跑基准，再单加 1 个 LoRA，确认触发词与模型卡推荐值（模型卡推荐 > 默认 `0.7` 起调）。
   - 多 LoRA 总权重尽量控制在 `1.2` 以内；两个角色 LoRA 极易混脸，不建议叠加。
4. **双 LoRA 黄金配比（`0.7 + 0.4`）**：
   - **主画风 LoRA（`0.7`）**：主导骨骼、线条、阴影与构图。
   - **局部特化 Detailer（`0.4`）**：仅补充眼眸多层高光或边缘细节，低权不抢脸部和衣物线稿。
5. **风格纯化减法原则（Prompt Reduction）**：
   - 挂强风格 LoRA（如 `aes_Stylemix`）时，**删掉底模向 IP 风格词**（如 `honkai star rail art`、`game cg`），只留角色本体特征，避免底模平滑风与 LoRA 手绘笔触打架变油腻。
6. **中远景防发糊**：角色/立绘向 LoRA 缺乏现代室内家具数据，中远景易把背景家具画糊。应对：① 将主风格 LoRA 降至 `0.6`；② 叠加 `*Ultimate Detailer*`（`0.4~0.5`）；③ 若用 `Tsubaki 3.5` 且无 HiRes，可交由 GPT 单轮精修衣物纹理。

---

## 二、已实测 LoRA 清单

### 1. Tsubaki 3.5（DiT.3 兼容；旧版 Tsubaki.3 沉淀通用）

| LoRA 名称 | 架构 | 触发词 | 推荐权重 | 风格特长与实战避坑 |
| --- | --- | --- | --- | --- |
| **`aes_Stylemix`**<br>（作者：Pyxis） | DiT.3 兼容 | `sketchy linework,` | **`0.7`** | 顶流手绘草线铅笔/墨水质感；配合二重影词组（`two shadow layers`）极佳；**需删掉冲突 IP 风格词**<br>**跨代备注（3.5）**：在 `Tsubaki 3.5 Flash / 3.5` 下以 `0.7` + 旧混写词实测，手绘草线明显减弱、观感更精致（旧 `Tsubaki.3` 结论不变）；详见 [PX-20261219-TSUBAKI3-VS-35-EVERNIGHT-AES](../cases/lora-styles/PX-20261219-TSUBAKI3-VS-35-EVERNIGHT-AES.md) |
| **`Beautiful Eyes - Anime / Douyin Eyes`**<br>（作者：Toki） | `DiT.3 / DiT.2 / XL` | `anime eyes, douyin eyes, detailed eyes, high detail eyes, multicolored iris, detailed iris, full lashes, dark lashes,` | **`0.3 ~ 0.5`**<br>（最佳 **`0.4`**） | 眼眸器官级特化（水晶反光、多层虹膜、浓密睫毛）；作局部 Detailer 叠在 `aes_Stylemix 0.7` 上不抢线稿 |
| **`ゆずソフト-Style`** | DiT.3 | `yuzusoft_label_detail` | **`0.45`** | 柚子社清透彩线稿与眉眼高光。**单开 0.8 易对称站桩与过曝**；实测 **`0.45` + 双画师串（`muririn:1.05, kobuichi:1.0`）** 最佳 |
| **`Detailed Anime style`**<br>（作者：イオ） | `DiT.3 / DiT.2 / XL` | `anime coloring, anime screencap, official art, smooth skin, sharp focus, (clean lines:1.1~1.15)` | **`0.6`** | 提锐线稿与明暗层次且保留柔和手绘感。**避坑**：作者卡写 `:2.0` 极端权重照搬进 `Tsubaki.3` 会过硬，务必去掉 `:2.0` |
| **`Honkai : Star Rail Eidolon screen illustration Style`** | DiT.3 | `honkai : star rail eidolon screen illustration style, honkai : star rail eidolon screen illustration art` | **`0.7 ~ 0.9`**<br>（`0.8` 最佳） | 暗调电影感（Low-Key）、深灰蓝暗底、强侧逆光轮廓光；极适合单人半身特写与严肃神态 |
| **`Honkai : Star Rail Art`** | DiT.3 | `honkai star rail art, honkai star rail game cg` | **`0.7 ~ 0.9`**<br>（中远景 **`0.6 ~ 0.7`**） | 明亮高调（High-Key）、水润渐变瞳、倾斜运镜，二游宣传画质感；中远景必须降权防背景糊 |
| **`*Ultimate Detailer*`** | DiT.3 兼容 | 见面板模型卡 | **`0.4 ~ 0.5`** | 补强中远景室内家具与边缘细节，防止角色 LoRA 拉糊背景 |

### 2. Haruka v2（SDXL 兼容）

- 可使用标准 SDXL 角色/画风 LoRA（如项目自训画风 LoRA `rpg立绘画风 V1`，触发词 `bottlevnstyle`）。
- 废弃记录：公共 `anime artstyle` LoRA 曾在本项目测试中因不稳定被放弃，不再优先推荐。

---

## 三、Recipe 使用指南

Recipe 相当于平台封装好的一键风格预设，**`Tsubaki 3.5` 与 `Haruka v2` 均提供**。

- **使用守则**：
  1. 先看面板标注的适用模型与分类，确认与当前所选模型一致。
  2. 探索构图/画风基准时先关闭；做 A/B 对照时固定提示词与画幅，每次只换一个 Recipe。
  3. 不要仅凭缩略图认为一定贴合目标画风。
- **已验证避坑**：
  - **16:9 横版远景剧情 CG 慎用 `Portrait` 类 Recipe**：实测在横版远景中套用 `Luminous Jewel Anime Portrait`（基于 `Haruka v2`）会强迫角色转头看镜头、裁断腿脚并幻听出湖面等无关元素，大幅降低远景精度。
