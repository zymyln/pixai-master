#!/usr/bin/env python3
"""Exercise sync safety in disposable local Git repositories."""

from __future__ import annotations

import shutil
import subprocess
import sys
import tempfile
from pathlib import Path


if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")

ROOT = Path(__file__).resolve().parent.parent
SYNC = ROOT / "scripts" / "sync_skill.py"
GIT = shutil.which("git") or "git"


def git(repo: Path, *args: str, check: bool = True) -> subprocess.CompletedProcess[str]:
    result = subprocess.run(
        [GIT, "-C", str(repo), *args],
        text=True,
        encoding="utf-8",
        errors="replace",
        capture_output=True,
    )
    if check and result.returncode != 0:
        raise RuntimeError(f"git {' '.join(args)} failed in {repo}:\n{result.stderr}{result.stdout}")
    return result


def sync(repo: Path, command: str) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        [sys.executable, str(SYNC), command, "--repo", str(repo)],
        text=True,
        encoding="utf-8",
        errors="replace",
        capture_output=True,
    )


def configure(repo: Path) -> None:
    git(repo, "config", "user.name", "Sync Test")
    git(repo, "config", "user.email", "sync-test@example.invalid")


def make_pair(tmp: Path, name: str) -> tuple[Path, Path, Path]:
    remote = tmp / f"{name}-remote.git"
    seed = tmp / f"{name}-seed"
    a = tmp / f"{name}-a"
    b = tmp / f"{name}-b"
    subprocess.run([GIT, "init", "--bare", "--initial-branch=main", str(remote)], check=True, capture_output=True)
    subprocess.run([GIT, "clone", str(remote), str(seed)], check=True, capture_output=True)
    configure(seed)
    (seed / "README.md").write_text("seed\n", encoding="utf-8")
    git(seed, "add", "README.md")
    git(seed, "commit", "-m", "seed")
    git(seed, "push", "-u", "origin", "main")
    subprocess.run([GIT, "clone", str(remote), str(a)], check=True, capture_output=True)
    subprocess.run([GIT, "clone", str(remote), str(b)], check=True, capture_output=True)
    configure(a)
    configure(b)
    return remote, a, b


def ordinary_change(repo: Path, filename: str, text: str, message: str) -> None:
    path = repo / filename
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text, encoding="utf-8")
    git(repo, "add", filename)
    git(repo, "commit", "-m", message)


def main() -> int:
    checks: list[tuple[str, bool, str]] = []

    def record(name: str, passed: bool, detail: str = "") -> None:
        checks.append((name, passed, detail))
        print(f"{'PASS' if passed else 'FAIL'} {name}" + (f" :: {detail}" if detail else ""))

    with tempfile.TemporaryDirectory(prefix="pixai-sync-test-") as temp:
        tmp = Path(temp)

        # Status and happy-path pull.
        _, a, b = make_pair(tmp, "basic")
        result = sync(a, "status")
        record("status-command", result.returncode == 0 and "仓库" in result.stdout, result.stdout[-300:])
        ordinary_change(a, "updates/from-a.txt", "A\n", "A update")
        git(a, "push", "origin", "main")
        result = sync(b, "pull")
        record("pull-fast-forward", result.returncode == 0 and (b / "updates/from-a.txt").exists(), result.stdout[-300:])

        # Happy-path push from the second clone.
        ordinary_change(b, "updates/from-b.txt", "B\n", "B update")
        result = sync(b, "push")
        record("push-safe", result.returncode == 0, result.stdout[-300:])

        # Sync with a clean follower.
        result = sync(a, "pull")
        record("pull-back-to-first-clone", result.returncode == 0 and (a / "updates/from-b.txt").exists(), result.stdout[-300:])
        ordinary_change(a, "updates/from-a-2.txt", "A2\n", "A update 2")
        git(a, "push", "origin", "main")
        result = sync(b, "sync")
        record("sync-clean-follower", result.returncode == 0 and (b / "updates/from-a-2.txt").exists(), result.stdout[-300:])

        # Diverged histories must stop and preserve both commits/files.
        _, a2, b2 = make_pair(tmp, "diverge")
        ordinary_change(a2, "shared.txt", "A\n", "A shared")
        ordinary_change(b2, "shared.txt", "B\n", "B shared")
        git(a2, "push", "origin", "main")
        result = sync(b2, "sync")
        local_text = (b2 / "shared.txt").read_text(encoding="utf-8")
        record(
            "diverged-stop-preserve-local",
            result.returncode != 0 and "分叉" in result.stdout and local_text == "B\n",
            result.stdout[-400:],
        )

        # Dirty working tree must block pull and retain the local edit.
        _, a3, b3 = make_pair(tmp, "dirty")
        ordinary_change(a3, "remote.txt", "remote\n", "remote update")
        git(a3, "push", "origin", "main")
        (b3 / "README.md").write_text("local dirty edit\n", encoding="utf-8")
        result = sync(b3, "pull")
        record(
            "dirty-pull-stop",
            result.returncode != 0 and "未提交" in result.stdout and "local dirty edit" in (b3 / "README.md").read_text(encoding="utf-8"),
            result.stdout[-400:],
        )

        # Failure recovery: restore the local file, then pull succeeds.
        git(b3, "restore", "README.md")
        result = sync(b3, "pull")
        record("failure-recovery-after-clean", result.returncode == 0 and (b3 / "remote.txt").exists(), result.stdout[-300:])

        # Local commit + unseen remote commit must block push and keep the local commit.
        _, a4, b4 = make_pair(tmp, "push-behind")
        ordinary_change(a4, "remote-only.txt", "remote\n", "remote-only")
        git(a4, "push", "origin", "main")
        ordinary_change(b4, "local-only.txt", "local\n", "local-only")
        local_head = git(b4, "rev-parse", "HEAD").stdout.strip()
        result = sync(b4, "push")
        after_head = git(b4, "rev-parse", "HEAD").stdout.strip()
        record(
            "push-behind-stop-preserve-commit",
            result.returncode != 0 and local_head == after_head and (b4 / "local-only.txt").exists(),
            result.stdout[-400:],
        )

    failed = [name for name, passed, _ in checks if not passed]
    print(f"\nTOTAL={len(checks)} PASS={len(checks)-len(failed)} FAIL={len(failed)}")
    if failed:
        print("FAILED: " + ", ".join(failed))
        return 1
    print("ALL_SYNC_SAFETY_TESTS_PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
