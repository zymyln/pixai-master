#!/usr/bin/env python3
"""Create a traceable PixAI experiment record without uploading images."""

from __future__ import annotations

import argparse
import csv
import secrets
import subprocess
import sys
from datetime import datetime
from pathlib import Path


if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")

CSV_HEADER = [
    "id",
    "date",
    "project",
    "task",
    "model",
    "mode",
    "aspect_ratio",
    "resolution",
    "seed",
    "positive_prompt_path",
    "negative_prompt_path",
    "reference_images",
    "reference_strength",
    "lora_and_weights",
    "changed_variable",
    "objective",
    "observed_result",
    "user_feedback",
    "scores",
    "status",
    "evidence_paths",
    "skill_version",
]


def repo_root(explicit: str | None) -> Path:
    candidate = Path(explicit).expanduser().resolve() if explicit else Path(__file__).resolve().parent
    result = subprocess.run(
        ["git", "-C", str(candidate), "rev-parse", "--show-toplevel"],
        text=True,
        encoding="utf-8",
        errors="replace",
        capture_output=True,
    )
    if result.returncode != 0:
        raise RuntimeError(f"不是 Git 仓库: {candidate}")
    return Path(result.stdout.strip()).resolve()


def read_text_arg(value: str | None, file_value: str | None) -> str:
    if file_value:
        return Path(file_value).expanduser().read_text(encoding="utf-8").strip()
    return (value or "").strip()


def run_git(repo: Path, args: list[str]) -> subprocess.CompletedProcess[str]:
    return subprocess.run(
        ["git", "-C", str(repo), *args],
        text=True,
        encoding="utf-8",
        errors="replace",
        capture_output=True,
    )


def write_prompt(repo: Path, experiment_id: str, suffix: str, text: str) -> str:
    if not text:
        return ""
    path = repo / "cases" / "prompts" / f"{experiment_id}.{suffix}.txt"
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(text + "\n", encoding="utf-8")
    return path.relative_to(repo).as_posix()


def write_case(repo: Path, experiment_id: str, args: argparse.Namespace, row: dict[str, str]) -> Path:
    path = repo / "cases" / args.category / f"{experiment_id}.md"
    path.parent.mkdir(parents=True, exist_ok=True)
    body = f"""# {experiment_id}

## 基本信息

```text
实验 ID: {experiment_id}
日期: {row['date']}
项目: {row['project']}
任务: {row['task']}
模型 / 模式: {row['model']} / {row['mode']}
Skill 版本: {row['skill_version']}
状态: {row['status']}
```

## 测试条件

```text
画幅 / 分辨率: {row['aspect_ratio']} / {row['resolution']}
Seed: {row['seed']}
参考图: {row['reference_images']}
参考图强度: {row['reference_strength']}
LoRA / 权重: {row['lora_and_weights']}
唯一改变项: {row['changed_variable']}
```

## 目标与结果

```text
目标: {row['objective']}
观察结果: {row['observed_result']}
用户反馈: {row['user_feedback']}
评分: {row['scores']}
```

## 提示词路径

```text
Positive: {row['positive_prompt_path']}
Negative: {row['negative_prompt_path']}
```

## 证据

```text
{row['evidence_paths'] or '未附加证据；图片默认不上传。'}
```

## 备注

{args.case_notes.strip() or '无。'}

## 可信等级说明

本记录默认是 `{row['status']}`。一次成功不能自动升级为通用规则；只有重复验证并由用户确认后，才能更新 `lessons-learned.md` 或核心工作流。
"""
    path.write_text(body, encoding="utf-8")
    return path


def main() -> int:
    parser = argparse.ArgumentParser(description="Save a PixAI experiment record")
    parser.add_argument("--repo", help="Git repository path; defaults to this skill directory")
    parser.add_argument("--project", required=True)
    parser.add_argument("--task", required=True)
    parser.add_argument("--model", default="unknown")
    parser.add_argument("--mode", default="unknown")
    parser.add_argument("--aspect-ratio", default="unknown")
    parser.add_argument("--resolution", default="unknown")
    parser.add_argument("--seed", default="unknown")
    parser.add_argument("--positive-prompt", default="")
    parser.add_argument("--positive-prompt-file")
    parser.add_argument("--negative-prompt", default="")
    parser.add_argument("--negative-prompt-file")
    parser.add_argument("--reference-images", default="")
    parser.add_argument("--reference-strength", default="")
    parser.add_argument("--lora", default="")
    parser.add_argument("--changed-variable", default="")
    parser.add_argument("--objective", default="")
    parser.add_argument("--observed-result", default="")
    parser.add_argument("--user-feedback", default="")
    parser.add_argument("--scores", default="")
    parser.add_argument(
        "--status",
        default="observed",
        choices=["hypothesis", "observed", "replicated", "approved", "deprecated"],
    )
    parser.add_argument("--evidence", default="", help="Comma-separated relative/external paths; files are not uploaded")
    parser.add_argument("--case-notes", default="")
    parser.add_argument(
        "--category",
        default="character-workflows",
        choices=["artist-benchmarks", "lora-styles", "character-workflows", "redraw-and-edits"],
        help="Target case subdirectory under cases/",
    )
    parser.add_argument("--commit", action="store_true", help="Commit only this experiment's files")
    parser.add_argument("--push", action="store_true", help="Push after commit; implies --commit")
    args = parser.parse_args()

    try:
        repo = repo_root(args.repo)
        experiment_id = datetime.now().strftime("PX-%Y%m%d-%H%M%S-") + secrets.token_hex(2).upper()
        positive = read_text_arg(args.positive_prompt, args.positive_prompt_file)
        negative = read_text_arg(args.negative_prompt, args.negative_prompt_file)
        skill_version = (repo / "VERSION").read_text(encoding="utf-8").strip()
        date = datetime.now().strftime("%Y-%m-%d")

        positive_path = write_prompt(repo, experiment_id, "positive", positive)
        negative_path = write_prompt(repo, experiment_id, "negative", negative)
        row = {
            "id": experiment_id,
            "date": date,
            "project": args.project,
            "task": args.task,
            "model": args.model,
            "mode": args.mode,
            "aspect_ratio": args.aspect_ratio,
            "resolution": args.resolution,
            "seed": args.seed,
            "positive_prompt_path": positive_path,
            "negative_prompt_path": negative_path,
            "reference_images": args.reference_images,
            "reference_strength": args.reference_strength,
            "lora_and_weights": args.lora,
            "changed_variable": args.changed_variable,
            "objective": args.objective,
            "observed_result": args.observed_result,
            "user_feedback": args.user_feedback,
            "scores": args.scores,
            "status": args.status,
            "evidence_paths": args.evidence,
            "skill_version": skill_version,
        }
        case_path = write_case(repo, experiment_id, args, row)
        csv_path = repo / "cases" / "experiment-log.csv"

        with csv_path.open("a", encoding="utf-8", newline="") as handle:
            writer = csv.DictWriter(handle, fieldnames=CSV_HEADER)
            writer.writerow(row)

        files = [case_path, csv_path]
        files.extend(path for path in [repo / positive_path if positive_path else None, repo / negative_path if negative_path else None] if path)

        print(f"EXPERIMENT_ID={experiment_id}")
        print(f"CASE={case_path.relative_to(repo).as_posix()}")
        print(f"CSV={csv_path.relative_to(repo).as_posix()}")
        print("IMAGES_UPLOADED=NO")

        commit = args.commit or args.push
        if commit:
            for path in files:
                result = run_git(repo, ["add", "--", str(path.relative_to(repo))])
                if result.returncode != 0:
                    raise RuntimeError((result.stderr or result.stdout).strip())
            result = run_git(repo, ["commit", "-m", f"experiment: {experiment_id} {args.task}"])
            if result.returncode != 0:
                raise RuntimeError((result.stderr or result.stdout).strip())
            print("COMMIT_OK")

        if args.push:
            result = subprocess.run(
                [sys.executable, str(repo / "scripts" / "sync_skill.py"), "push", "--repo", str(repo)],
                text=True,
                encoding="utf-8",
                errors="replace",
            )
            if result.returncode != 0:
                print("PUSH_NOT_COMPLETED: 本地提交已保留；请先处理远程更新或冲突。")
                return result.returncode

        return 0
    except (OSError, RuntimeError) as exc:
        print(f"SAVE_STOP: {exc}")
        return 1


if __name__ == "__main__":
    sys.exit(main())
