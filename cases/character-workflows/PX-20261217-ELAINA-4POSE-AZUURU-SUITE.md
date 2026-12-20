# PX-20261217-ELAINA-4POSE-AZUURU-SUITE · 伊蕾娜四姿势立绘纯文生模板与反 `@image` 注意力验证

## 基本信息

```text
实验 ID: PX-20261217-ELAINA-4POSE-AZUURU-SUITE
日期: 2026-12-17
项目: 循环小镇／主角立绘重制
任务: 统一伊蕾娜冷银灰发色、原案+动画内搭服设与 RPG 立绘画风，连续产出四套核心动作基座（站姿微笑、托肘思考、托手闭眼自信、扶额晕眩）
Skill 版本: 0.1.14
可信等级: approved
```

## 目标

```text
用户想表达什么：彻底解决旧伊蕾娜立绘全员发色偏粉、A/B 批次画风与配件割裂的问题；回归あずーる（azuuru）经典原案黑袍帽 + TV 动画内搭（白衬衫、深蓝领结、三扣深灰马甲、黑百褶短裙、光腿）并做出 4 套高度统一的 16 岁少女 RPG 立绘基座。
最重要的视觉信号：纯正冷调银灰长发（非粉发）、单侧金环细发束、宽檐缺口黑帽+双道柔粉帽带+金坠、对称双层金叶披肩+暗酒红内衬+暗墨绿几何袖口、左胸金色六芒星三滴青蓝坠胸针、清晰细腻赛璐璐线稿与 2:3 统一头身占比。
成功判据：四套动作并排叠 10% 网格眼线与服设高度对齐；放进 16:9 实机对话画布按眼线对齐（戴帽角色 ×1.13 补偿）与莉迪娅同框比例协调。
```

## 测试条件

```text
模型 / 模式: Tsubaki.3 Flash (V2 开启；对比过 V2 关闭对照批)
UI 版本 / 面板备注: 无独立负面词框；V2 开启表现稳定
画幅 / 分辨率: 2:3 (1152×1744)，品质档 XL（此前 3:5 1104×1824 因宽帽檐迫使人物缩小至莉迪娅头脸的 ~65%，改为 2:3 后头身占比完全拉平）
生成数量: 4 张/轮
Seed: random
正向提示词路径:
  - ../prompts/PX-20261217-ELAINA-STANDING-BASE.positive.txt
  - ../prompts/PX-20261217-ELAINA-THINKING-CHIN.positive.txt
  - ../prompts/PX-20261217-ELAINA-CONFIDENT-CLOSED-EYES.positive.txt
  - ../prompts/PX-20261217-ELAINA-DIZZY-FOREHEAD.positive.txt
负向提示词路径: none
参考图: none（经三轮对照后彻底撤掉 @image1）
参考图职责: n/a
参考图强度: n/a
LoRA / 权重: none
Recipe: none
画师标签: (artist: azuuru:0.6)
品质标签: high-precision 2D Japanese fantasy JRPG dialogue character sprite, crisp pure black ink lineart, sharp clean outlines, refined thin inner lines, high-clarity anime cel shading, two crisp shadow layers, clear vivid harmonious colors, smooth skin, sharp focus
提示词助手: 关闭
自动补全: 关闭
唯一改变项: 四套基座保持完全同源的画风、人设、服设与 2:3 构图段，仅替换 POSE 与 EXPRESSION 段
```

## 关键对照与避坑记录

1. **单挂无帽莉迪娅 `@image1` 翻车**：因莉迪娅原图无帽且服装极简平涂，单挂它控画风不仅导致宽帽檐爆框、老气御姐脸与白衬衫长袖穿帮，还拉低全图信息密度（帽带变黑布、双层披肩与袖纹全丢、六芒星崩成粗五角星）。
2. **过度拆词 vs 信任原生角色数据**：早期把帽子丝带和黑袍拆成几十个零散布料名词（如 `geometric patterned`、`short shoulder capelet`），反而画出修女斗篷和土褐织带；改回 `elaina (majo no tabitabi), official anime design` 精简锚点后服设立刻 98% 对味。
3. **无负面词框严禁反向召唤词**：在 Tsubaki.3 写 `rather than hazy brown`、`zero atmospheric fog` 反而召出暖棕雾黑袍；彻底删除 `brown / hazy / fog / no sweat` 等否定提及后，黑袍与线稿立刻通透纯正。
4. **挂自己定稿母图 `@image1` 改大姿势仍会注意力涣散降质**：连续 3 轮 12 张对照证实，即使挂自己最高清的站姿母图作 `@image1` 改“托肘抵下颌”，渲染锐度、紫瞳灵气、16 岁少女感与双层金叶披肩完整度都会系统性掉档；**彻底撤掉 `@image1`、沿用同源纯文生模板只换姿势段后，精度、少女感与全套服设一致性立刻满血复活！**
5. **画幅与宽帽占比规律**：戴宽檐大帽角色在窄高 `3:5` 里会被迫拉远镜头缩小头脸；切到 **`2:3`（`1152×1744`）** 且下缘切在裙摆下方露出极短大腿上段后，头脸与肩宽直接对齐无帽角色莉迪娅；实机 16:9 对话框里戴帽伊蕾娜仅需约 `×1.13` 眼线对齐缩放即可完美平视。
6. **年龄感词分寸**：不要用 `slender / sharp chin`（拉老成御姐），也不要堆 `cute / petite / large head / rounded cheeks`（用力过猛滑向幼态萝莉）；直接保持 `16-year-old youthful anime face` 与双臂穿回宽大黑袍袖即可自然停在 16 岁少女黄金点。

## 结果

```text
观察到的表现:
- 四套姿势（站姿微笑、托肘随意思考、托手闭眼自信、扶额晕眩）零参考图直出，并排叠 10% 红线网格核验：前三套眼线稳定落在 ~26.5%~27%、裙摆下缘 ~93%，第四套因发晕低头微倾眼线自然沉至 ~33%，实机切换无跳帧。
- 全套服设（缺口帽、柔粉双道帽带、帽尖星坠、冷银灰发、单侧金环细发束、对称双层金叶披肩、暗墨绿几何袖口、六芒星三滴蓝坠胸针、蓝领结、深灰马甲、黑百褶短裙、光腿）跨四套动作高度统一。
- 轻微可控小瑕：托手闭眼版马甲为 2 扣（其余为 3 扣）且垂落左手藏于实机对白框后；扶额晕眩版最右侧外伸左手背略贴红内衬角，必要时可单遮左手局部精修。
失败或成功: 成功
与基线的差异: 彻底根治旧伊蕾娜立绘发粉与 A/B 批割裂问题，建立“大姿势基座走零参考纯文生模板 + 同姿势表情走画布局部重绘”的标准管线。
用户主观反馈: 站姿、随意思考、闭眼托手自信均获用户认可；撤掉 @image 后的思考批评价“效果很好，这证明我是对的，不应该用大量@image去摧毁注意力”；扶额晕眩选出倾斜失衡最自然的一张。
评分: 9/10
```

## 结论

```text
可以复用的条件:
- 在 PixAI Tsubaki.3 Flash 上对强原生数据角色（如伊蕾娜）制作多姿势系列立绘，优先用 (artist: azuuru:0.6) + 清晰二重赛璐璐词 + 2:3 1152×1744 XL (V2 开启) 纯文生模板，每换一个姿势仅改 POSE 与 EXPRESSION 段。
- 宽袖角色做抬手/交叉臂动作时，必须显式写明双臂穿在宽黑袍袖内（both arms worn properly inside wide sleeves），否则易漏出紧身白衬衫长袖破坏版型与头身比。
- 动态倾斜姿势（如晕眩失衡）应删除 standing 词改写明确躯干/帽檐倾斜与另一手找平衡动态。
不应复用的场景:
- 不应直接把本模板里的 azuuru:0.6 强套到无原生数据的原创角色跨姿势纯文生（原创角色缺少底模角色先验，仍需借助原设图或分阶段管线）。
- 不应在已靠纯文生就能稳定复现服设时再叠加 @image1 做大动作重绘，以免分走注意力导致画质与灵气掉档。
下一步:
- 基于四套定稿大姿势基座，进入 PixAI 画布「局部重绘（仅遮五官）」批量补齐零漂移同姿势表情差分（站立平常闭口/无语/惊讶/正色、思考严肃等）。
```

## 证据

```text
图片路径: 本地下载归档 4 张无损 PNG 原图（已同步入库至 StyleAtlas 绘藏 azuuru 案例库）
  - 基座① 站姿微笑: from-PixAI-2090195649065677068.png (1152×1744)
  - 基座② 托肘随意思考: from-PixAI-2090220729060248299.png (1152×1744)
  - 基座③ 托手闭眼自信: from-PixAI-2090230169616897193.png (1152×1744)
  - 基座④ 扶额晕眩: from-PixAI-2090257899956861186.png (1152×1744)
提示词路径:
  - ../prompts/PX-20261217-ELAINA-STANDING-BASE.positive.txt
  - ../prompts/PX-20261217-ELAINA-THINKING-CHIN.positive.txt
  - ../prompts/PX-20261217-ELAINA-CONFIDENT-CLOSED-EYES.positive.txt
  - ../prompts/PX-20261217-ELAINA-DIZZY-FOREHEAD.positive.txt
其他记录: 另见同日莉迪娅局部重绘对齐画风案例 ../redraw-and-edits/PX-20261217-LYDIA-INPAINT-STYLE-ALIGN.md
```
