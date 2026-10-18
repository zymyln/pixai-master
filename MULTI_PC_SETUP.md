# PixAI Master 多电脑部署

## 目标

所有 Windows 电脑都克隆同一个私有 GitHub 仓库，并直接让 Codex 从各自的 Git 工作副本加载 Skill。没有主电脑，也没有只读副电脑。

推荐结构：

```text
GitHub private repo: zymyln/pixai-master
        |
        +-- PC-A: %USERPROFILE%\.codex\skills\pixai-master
        +-- PC-B: %USERPROFILE%\.codex\skills\pixai-master
        +-- PC-C: %USERPROFILE%\.codex\skills\pixai-master
```

每个目录本身就是 Git 工作副本，不再额外维护一份“开发副本 + 安装副本”。

## 前置条件

- Git for Windows
- GitHub CLI
- Python 3.10+
- 已登录同一个 GitHub 账号，且该账号对私有仓库有写权限

安装 GitHub CLI：

```powershell
winget install --id GitHub.cli -e --source winget
```

登录：

```powershell
gh auth login --hostname github.com --git-protocol https --web
gh auth status
```

要求 `gh auth status` 显示 `repo` 权限。创建 PR、读取私有仓库和推送都需要该权限。

## 确定 Codex Skill 路径

```powershell
$codexHome = if ($env:CODEX_HOME) { $env:CODEX_HOME } else { Join-Path $env:USERPROFILE ".codex" }
$skillPath = Join-Path $codexHome "skills\pixai-master"
$skillPath
```

## 第一台电脑

本机生产 Skill 路径通常是：

```text
%USERPROFILE%\.codex\skills\pixai-master
```

初始化后，这个目录会直接成为 `main` 分支的 Git 工作副本。

## 新电脑首次部署

### 1. 先备份已有 Skill

如果 `$skillPath` 已存在，先备份，不要直接覆盖：

```powershell
$backup = Join-Path $env:USERPROFILE ("pixai-master-backup-" + (Get-Date -Format "yyyyMMdd-HHmmss") + ".zip")
Compress-Archive -Path $skillPath -DestinationPath $backup
$backup
```

确认 ZIP 可打开后，把旧目录改名保留：

```powershell
Rename-Item -LiteralPath $skillPath -NewName ("pixai-master.backup-" + (Get-Date -Format "yyyyMMdd-HHmmss"))
```

### 2. 克隆仓库到 Skill 路径

HTTPS 可用时：

```powershell
git clone https://github.com/zymyln/pixai-master.git $skillPath
```

如果本机网络阻断了 `github.com:443`，使用 SSH over 443。每台电脑生成自己的 key，不要共享私钥：

```powershell
ssh-keygen -t ed25519 -C "pixai-master@<这台电脑名>" -f "$env:USERPROFILE\.ssh\pixai_master_ed25519" -N ""
Get-Content "$env:USERPROFILE\.ssh\pixai_master_ed25519.pub"
```

把公钥添加到 `https://github.com/settings/keys`，Key type 选择 **Authentication Key**。

在 `$env:USERPROFILE\.ssh\config` 中添加：

```text
Host github-pixai
    HostName ssh.github.com
    Port 443
    User git
    IdentityFile ~/.ssh/pixai_master_ed25519
    IdentitiesOnly yes
```

然后：

```powershell
ssh -T git@github-pixai
git clone git@github-pixai:zymyln/pixai-master.git $skillPath
```

如果 GitHub 用户名或仓库名发生变化，以实际私有仓库地址为准。

### 3. 设置本机 Git 身份

每台电脑都应使用自己的提交身份：

```powershell
git -C $skillPath config user.name "你的 GitHub 名称"
git -C $skillPath config user.email "你的 GitHub 邮箱"
```

### 4. 验证

```powershell
git -C $skillPath status
git -C $skillPath log -1 --oneline
python "$skillPath\scripts\validate_skill.py"
python "$skillPath\scripts\test_sync_safety.py"
```

### 5. 让 Codex 重新发现 Skill

新开一轮 Codex 对话，然后调用：

```text
$pixai-master
```

Skill 安装路径必须实际包含 `SKILL.md`。

## 可选的目录链接方式

如果希望 Git 工作副本放在其他磁盘，例如 `D:\work\pixai-master`，而 Codex 仍从 `.codex\skills` 加载，可以使用目录链接。先确认目标路径不存在，绝不覆盖现有目录：

```powershell
$target = "D:\work\pixai-master"
$skillPath = Join-Path $env:USERPROFILE ".codex\skills\pixai-master"
if (Test-Path -LiteralPath $skillPath) { throw "Skill 路径已存在，先备份并移走" }
New-Item -ItemType Junction -Path $skillPath -Target $target
```

Junction 只是目录入口。实际 Git 操作要在真实工作副本目录中执行。

## 没有主电脑

每台电脑都可以：

- 创建实验记录
- 更新角色档案
- 提交 Skill 修复
- 推送 `main` 上的实验和文档
- 通过独立分支和 PR 提出核心规则修改

约定：

1. 开始工作前先运行 `python scripts/sync_skill.py pull`。
2. 实验和角色记录可以按小批次提交到 `main`。
3. 核心规则、模型参数和工作流改动使用独立分支和 PR。
4. 任何电脑都不得 force push。
5. 冲突时保留双方数据，停止自动同步，人工解决。

## 更新和回滚

更新：

```powershell
python "$skillPath\scripts\sync_skill.py" pull
python "$skillPath\scripts\validate_skill.py"
```

回滚到某个标签：

```powershell
git -C $skillPath fetch --tags
git -C $skillPath switch --detach v0.1.1
```

回滚会形成 detached HEAD，适合临时检查。要恢复跟踪分支：

```powershell
git -C $skillPath switch main
```

## 注意

- 不要提交 GitHub token、密码、私钥、`.env` 或浏览器凭据。
- 每台电脑使用自己的 SSH key；私钥不进入 Git，也不在电脑之间复制。
- 图片默认不上传；只记录相对路径或外部证据位置。
- 如果 Codex 仍加载旧 Skill，检查是否还有第二份同名目录，或新开一轮对话。
