# PixAI Master GitHub 同步流程

## 核心原则

- 私有仓库是唯一共享历史。
- 任何电脑都可以读写。
- 不 force push。
- 不静默覆盖本地或远程修改。
- 冲突时保留双方数据并停止自动处理。
- 图片默认不自动上传。
- 未经验证的经验不自动晋升为通用规则。

## 同步脚本

```powershell
python scripts/sync_skill.py status
python scripts/sync_skill.py pull
python scripts/sync_skill.py push
python scripts/sync_skill.py sync
```

### status

显示当前分支、远程地址、领先/落后提交数、工作区变更和冲突文件。

### pull

只做 fast-forward：

- 工作区必须干净
- 本地领先和远程领先同时存在时停止
- 不自动 merge 或 rebase

### push

- 工作区必须干净
- 远程有本地没有的提交时停止
- 只在本地领先且远程没有新提交时推送
- 不使用 `--force`

## 远程传输

如果本机 `github.com:443` 可达，可以继续使用 HTTPS remote。  
如果 HTTPS 超时但 `ssh.github.com:443` 可达，使用每台电脑独立的 SSH key，并把 remote 设置为：

```text
git@github-pixai:zymyln/pixai-master.git
```

SSH 配置样例和完整部署步骤见 `MULTI_PC_SETUP.md`。不要在不同电脑之间复制私钥。

### sync

依次执行 `status -> pull -> push`。任何一步失败都会停止。

## 日常创作保存

用户确认保存后，使用：

```powershell
python scripts/save_experiment.py `
  --project "伊蕾娜 RPG CG" `
  --task "黄昏山坡、侧脸、扫帚" `
  --model "Tsubaki.3" `
  --mode "Flash" `
  --aspect-ratio "3:4" `
  --resolution "M" `
  --seed "待填" `
  --positive-prompt-file "D:\prompts\elaina-hill.txt" `
  --reference-images "@image1=角色; @image2=服装" `
  --reference-strength "0.35" `
  --changed-variable "光线方向" `
  --objective "比较侧逆光与正面光" `
  --observed-result "待用户回传出图结果" `
  --user-feedback "待确认" `
  --status observed `
  --commit --push
```

脚本会：

1. 生成唯一实验编号。
2. 写入 `experiments/prompts/`。
3. 写入 `experiments/cases/`。
4. 追加 `experiments/experiment-log.csv`。
5. 只提交本次实验相关文件。
6. 执行安全 push。

图片默认不进入仓库。`--evidence` 只记录路径，不复制或上传文件。

## 自然语言操作

| 用户说法 | 应执行 |
| --- | --- |
| 同步 PixAI Skill | `python scripts/sync_skill.py sync` |
| 保存本次 PixAI 实验并上传 | `save_experiment.py ... --commit --push` |
| 查看其他电脑新增的经验 | `sync_skill.py pull`，然后查看 `experiments/cases/` 和 `git log` |
| 检查 Skill 当前版本与 GitHub 是否一致 | `sync_skill.py status` |
| 根据本次结果提出 Skill 优化方案 | 新分支 + 修改 + 验证 + PR，不直接改 `main` |

## 核心 Skill 修改

核心规则、模型参数、工作流和角色稳定设定使用独立分支：

```powershell
git switch main
python scripts/sync_skill.py pull
git switch -c feature/your-change
# 编辑
python scripts/validate_skill.py
python scripts/test_sync_safety.py
git add <files>
git commit -m "feat: describe the change"
git push -u origin feature/your-change
gh pr create --draft --base main --head feature/your-change --title "..." --body "..."
```

未经用户明确批准，不合并 PR。

## 版本升级

1. 更新 `VERSION`。
2. 更新 `CHANGELOG.md`。
3. 跑静态验证和同步安全测试。
4. 创建 PR 并等待批准。
5. 合并后创建带注释标签：

```powershell
git switch main
python scripts/sync_skill.py pull
git tag -a v0.1.2 -m "pixai-master v0.1.2"
git push origin v0.1.2
```

## 冲突处理

如果 `sync` 报告分叉或冲突：

1. 不执行 `git reset --hard`。
2. 不执行 `git push --force`。
3. 查看 `git status` 和 `git log --graph --oneline --all`。
4. 保留双方修改，人工合并。
5. 解决后运行验证脚本，再提交和推送。

## 检查远程更新

```powershell
python scripts/sync_skill.py status
git log --oneline --decorate HEAD..origin/main
git log --oneline --decorate origin/main..HEAD
```

## 安全边界

- 不把账号令牌、浏览器凭据或私钥提交到仓库。
- 不把私人参考图或大图自动提交。
- 不把一次实验直接写进 `lessons-learned.md`。
- 不自动合并未经批准的 PR。
- 不在生产仓库做破坏性 Git 测试；破坏性测试只在临时仓库执行。
