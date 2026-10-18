# 实验、复盘与经验晋升

## 探索与验证

先记录本轮是探索还是验证。自由造型探索可同时变更多个设计项并随机取样；如实登记变化范围，不强行要求用户立即固定主图。只有受控验证才遵循下面的单变量原则。

用户截图、实际生成记录优先于建议值。区分实际确认、会话建议、未知三类，Seed 逐张记录。提示词按当时原文保存，观察到发饰或服装变色后，不反向改写历史提示词。

## 验证轮的单变量原则

每轮只改一个变量：

- 提示词结构
- 模型/模式
- 画幅/分辨率
- Seed
- Steps
- CFG
- Sampler
- VAE
- LoRA/权重
- 参考图/强度
- 风格积木/Recipe/Palette

基线缺项则标未知，仍可保存观察，但不得声称是严格对照或保证复现。

## 实验记录

索引写入 `experiments/experiment-log.csv`。字段：

```text
id,date,project,task,model,mode,aspect_ratio,resolution,seed,
positive_prompt_path,negative_prompt_path,reference_images,
reference_strength,lora_and_weights,changed_variable,objective,
observed_result,user_feedback,scores,status,evidence_paths,skill_version
```

无法获得的字段留空或写 `unknown`，禁止编造。

单个案例写到 `experiments/cases/`，说明：

- 背景
- 原始目标
- 测试条件
- 失败/成功表现
- 修改方式
- 前后差异
- 用户主观反馈
- 结论可信等级
- 何时不应复用

## 评分维度

0–5 分：

- 主体忠实度
- 构图
- 角色一致性
- 表情准确性
- 光线
- 自然度
- 编辑外溢
- 完成度

可根据测试类型标 N/A，不能伪造分数。

## 经验等级

| 等级 | 含义 |
| --- | --- |
| `hypothesis` | 尚未试验的推测 |
| `observed` | 一次或少量案例出现 |
| `replicated` | 相近条件下重复出现，有记录可追踪 |
| `approved` | 用户确认，可用于限定场景 |
| `deprecated` | 已过时、无效或与新模型不兼容 |

只有 `replicated` 且用户确认后，才写入 `experiments/lessons-learned.md` 或核心工作流。

## 更新规则

- 用户说“复盘并记录”：写案例，不改核心规则。
- 用户说“更新技能”：先跑固定测试，再改核心规则。
- 记录版本号、变化原因、依据和回滚方式。
- 失败实验保留，不删除。
- 一次成功不升级为通用规律。
