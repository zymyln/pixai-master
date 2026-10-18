# GitHub 同步基础设施测试结果

日期：2026-10-18  
Skill 版本：0.1.1  
测试范围：临时本地 bare remote 与两个临时 clone；未在生产仓库执行破坏性测试。

## 已执行

`scripts/test_sync_safety.py` 使用临时 Git 仓库执行了 9 项检查：

| 检查 | 结果 |
| --- | --- |
| `status` 输出仓库、分支、远程和跟踪状态 | PASS |
| 干净 clone 的 fast-forward pull | PASS |
| 领先 clone 的安全 push | PASS |
| 另一 clone 回拉已推送提交 | PASS |
| 干净跟随 clone 的完整 sync | PASS |
| 分叉历史停止同步并保留本地提交/文件 | PASS |
| 工作区未提交时 pull 停止并保留本地修改 | PASS |
| 清理本地修改后恢复 pull | PASS |
| 本地提交 + 远程新提交时 push 停止并保留本地提交 | PASS |

汇总：

```text
TOTAL=9 PASS=9 FAIL=0
ALL_SYNC_SAFETY_TESTS_PASSED
```

## 远程仓库验证

- 私有仓库已创建：`https://github.com/zymyln/pixai-master`
- 默认分支：`main`
- `main` 已推送并可被 SSH clone
- `v0.1.1` 标签已推送
- 远程 clone 后 `scripts/validate_skill.py` 通过（49 个必要文件）
- 远程 clone 后 `scripts/test_sync_safety.py` 通过（9/9）
- GitHub Actions `validate-skill` 通过
- 生产仓库上的 `sync_skill.py status`、`pull`、`push`、`sync` 无变更路径均通过
- 本地 `main` 与 `origin/main` 一致，工作区干净

首次 Actions 运行失败的原因：Windows runner 的控制台编码为 cp1252，脚本打印中文时抛 `UnicodeEncodeError`。已通过强制 UTF-8 stdout/stderr 修复；后续运行通过。

## 权限与传输

- GitHub CLI 账号：`zymyln`
- CLI scopes：`repo`、`workflow`、`read:org`、`gist`
- 私有仓库：`zymyln/pixai-master`
- 本机 `github.com:443` 被网络阻断；使用 `ssh.github.com:443` + 独立 SSH Authentication Key
- Git remote：`git@github-pixai:zymyln/pixai-master.git`

## 实验保存验证

在一次性本地 clone 中执行 `scripts/save_experiment.py --commit`：

- 生成唯一实验编号
- 创建案例 Markdown
- 创建正向/负向提示词文本
- 追加实验 CSV
- 只提交本次实验相关文件
- 输出 `IMAGES_UPLOADED=NO`

该测试数据只存在于临时 clone，没有写入生产仓库。

## 安全行为

- 没有使用 `git push --force`。
- 分叉时没有自动 merge 或 rebase。
- 脏工作区不会执行 pull。
- 远程有新提交时不会覆盖远程。
- 失败后本地提交和文件保留。

## 未执行

- 尚未在两台实体 Windows 电脑上同时执行并发推送测试；并发与冲突行为已在临时 bare remote 中验证。
- 尚未在第二台实体 Windows 电脑上验证 Codex Skill 重新加载。

## 复现

```powershell
python scripts/test_sync_safety.py
```
