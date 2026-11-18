#!/usr/bin/env python3
"""Conflict-safe Git synchronization for the pixai-master skill.

Commands:
  status  Show local/remote state without changing files.
  pull    Fast-forward only; refuses dirty or diverged working trees.
  push    Push only when local is ahead and remote has no unseen commits.
  sync    Pull safely, then push safely.

The script never force-pushes and never silently discards local changes.
"""

from __future__ import annotations

import argparse
import shutil
import subprocess
import sys
from dataclasses import dataclass
from pathlib import Path


if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")

class GitError(RuntimeError):
    pass


@dataclass
class State:
    repo: Path
    branch: str
    remote_url: str
    ahead: int
    behind: int
    dirty: list[str]
    conflicts: list[str]


GIT = shutil.which("git") or "git"


def run_git(repo: Path, args: list[str], *, check: bool = True) -> subprocess.CompletedProcess[str]:
    command = [GIT, "-C", str(repo), *args]
    result = subprocess.run(
        command,
        text=True,
        encoding="utf-8",
        errors="replace",
        capture_output=True,
    )
    if check and result.returncode != 0:
        detail = (result.stderr or result.stdout).strip()
        raise GitError(f"git {' '.join(args)} failed: {detail}")
    return result


def resolve_repo(explicit: str | None) -> Path:
    if explicit:
        candidate = Path(explicit).expanduser().resolve()
    else:
        candidate = Path(__file__).resolve().parent
    result = run_git(candidate, ["rev-parse", "--show-toplevel"], check=False)
    if result.returncode != 0:
        raise GitError(f"不是 Git 仓库: {candidate}")
    return Path((result.stdout or "").strip()).resolve()


def current_branch(repo: Path) -> str:
    return (run_git(repo, ["rev-parse", "--abbrev-ref", "HEAD"]).stdout or "").strip()


def remote_url(repo: Path, remote: str) -> str:
    result = run_git(repo, ["remote", "get-url", remote], check=False)
    if result.returncode != 0:
        return "(未配置 remote)"
    return (result.stdout or "").strip()


def fetch(repo: Path, remote: str, branch: str) -> None:
    run_git(repo, ["fetch", remote, branch, "--prune"])


def ahead_behind(repo: Path, remote: str, branch: str) -> tuple[int, int]:
    target = f"{remote}/{branch}"
    result = run_git(repo, ["rev-list", "--left-right", "--count", f"HEAD...{target}"], check=False)
    if result.returncode != 0:
        return 0, 0
    values = (result.stdout or "").split()
    if len(values) != 2:
        return 0, 0
    return int(values[0]), int(values[1])


def dirty_files(repo: Path) -> list[str]:
    result = run_git(repo, ["status", "--porcelain=v1"], check=False)
    if result.returncode != 0:
        return []
    return [line for line in (result.stdout or "").splitlines() if line.strip()]


def conflict_files(repo: Path) -> list[str]:
    result = run_git(repo, ["diff", "--name-only", "--diff-filter=U"], check=False)
    if result.returncode != 0:
        return []
    return [line for line in (result.stdout or "").splitlines() if line.strip()]


def read_state(repo: Path, remote: str, branch: str, *, do_fetch: bool) -> State:
    fetch_warning = ""
    if do_fetch:
        try:
            fetch(repo, remote, branch)
        except GitError as exc:
            fetch_warning = str(exc)
    ahead, behind = ahead_behind(repo, remote, branch)
    if fetch_warning:
        print(f"[WARN] 远程状态获取失败，以下为本地可读状态: {fetch_warning}")
    return State(
        repo=repo,
        branch=current_branch(repo),
        remote_url=remote_url(repo, remote),
        ahead=ahead,
        behind=behind,
        dirty=dirty_files(repo),
        conflicts=conflict_files(repo),
    )


def print_state(state: State, remote: str, branch: str) -> None:
    print(f"仓库: {state.repo}")
    print(f"分支: {state.branch}")
    print(f"远程: {state.remote_url}")
    print(f"跟踪: {remote}/{branch}")
    print(f"本地领先: {state.ahead} 个提交；落后: {state.behind} 个提交")
    if state.ahead and state.behind:
        print("状态: 已分叉，禁止自动合并或强制推送")
    elif state.behind:
        print("状态: 落后远程，需要 pull")
    elif state.ahead:
        print("状态: 本地有新提交，可以 push")
    else:
        print("状态: 本地与远程一致或尚未建立跟踪")
    if state.conflicts:
        print("冲突文件:")
        for item in state.conflicts:
            print(f"  - {item}")
    if state.dirty:
        print(f"工作区有 {len(state.dirty)} 个未提交/未跟踪变更:")
        for item in state.dirty[:20]:
            print(f"  {item}")
        if len(state.dirty) > 20:
            print(f"  ... 另外 {len(state.dirty) - 20} 个")
    else:
        print("工作区: 干净")


def require_clean(state: State) -> None:
    if state.dirty:
        raise GitError("工作区有未提交或未跟踪文件；先确认并提交，或移走这些文件。同步脚本不会自动覆盖。")
    if state.conflicts:
        raise GitError("存在未解决冲突；先人工解决，脚本不会继续。")


def require_branch(state: State, branch: str) -> None:
    if state.branch != branch:
        raise GitError(f"当前分支是 {state.branch}，但同步目标是 {branch}；请先切换分支。")


def command_status(repo: Path, remote: str, branch: str) -> int:
    state = read_state(repo, remote, branch, do_fetch=True)
    print_state(state, remote, branch)
    return 0


def command_pull(repo: Path, remote: str, branch: str) -> int:
    state = read_state(repo, remote, branch, do_fetch=True)
    print_state(state, remote, branch)
    require_branch(state, branch)
    require_clean(state)
    if state.ahead and state.behind:
        raise GitError("本地和远程都有新提交，已分叉。请人工合并或 rebase，脚本不会强制处理。")
    if state.behind == 0:
        print("无需 pull：远程没有本地缺少的提交。")
        return 0
    run_git(repo, ["merge", "--ff-only", f"{remote}/{branch}"])
    print("PULL_OK: 已完成 fast-forward 更新。")
    return 0


def command_push(repo: Path, remote: str, branch: str) -> int:
    state = read_state(repo, remote, branch, do_fetch=True)
    print_state(state, remote, branch)
    require_branch(state, branch)
    require_clean(state)
    if state.behind:
        raise GitError("远程有本地没有的提交；先运行 pull，脚本不会覆盖远程。")
    if state.ahead == 0:
        print("无需 push：本地没有新提交。")
        return 0
    result = run_git(repo, ["push", remote, branch], check=False)
    if result.returncode != 0:
        detail = (result.stderr or result.stdout).strip()
        raise GitError(f"push 被拒绝，本地提交仍保留；请先检查远程状态。\n{detail}")
    print("PUSH_OK: 已安全推送，未使用 force。")
    return 0


def command_sync(repo: Path, remote: str, branch: str) -> int:
    print("== Sync 1/3: status ==")
    command_status(repo, remote, branch)
    print("== Sync 2/3: pull ==")
    command_pull(repo, remote, branch)
    print("== Sync 3/3: push ==")
    command_push(repo, remote, branch)
    print("SYNC_OK: 双向同步流程完成。")
    return 0


def maybe_sync_gdrive(repo: Path, enabled: bool) -> None:
    if not enabled:
        return
    gdrive_script = repo / "scripts" / "sync_gdrive.py"
    if not gdrive_script.is_file():
        return
    print("== Google Drive 核心文档同步 ==")
    subprocess.run([sys.executable, str(gdrive_script)], check=False)


def main() -> int:
    parser = argparse.ArgumentParser(description="PixAI Master safe Git synchronization")
    parser.add_argument("command", choices=["status", "pull", "push", "sync", "gdrive"])
    parser.add_argument("--repo", help="Git repository path; defaults to this skill directory")
    parser.add_argument("--remote", default="origin")
    parser.add_argument("--branch", default="main")
    parser.add_argument("--no-gdrive", action="store_true", help="Skip syncing core files to Google Drive")
    args = parser.parse_args()

    try:
        repo = resolve_repo(args.repo)
        if args.command == "gdrive":
            maybe_sync_gdrive(repo, True)
            return 0
        if args.command == "status":
            return command_status(repo, args.remote, args.branch)
        if args.command == "pull":
            rc = command_pull(repo, args.remote, args.branch)
            maybe_sync_gdrive(repo, not args.no_gdrive)
            return rc
        if args.command == "push":
            rc = command_push(repo, args.remote, args.branch)
            maybe_sync_gdrive(repo, not args.no_gdrive)
            return rc
        rc = command_sync(repo, args.remote, args.branch)
        maybe_sync_gdrive(repo, not args.no_gdrive)
        return rc
    except GitError as exc:
        print(f"\nSYNC_STOP: {exc}")
        print("未执行 force push，未静默覆盖本地或远程数据。")
        return 1


if __name__ == "__main__":
    sys.exit(main())
