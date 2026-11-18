#!/usr/bin/env python3
"""Sync core PixAI skill documents to Google Drive for Gemini Web Skills."""

from __future__ import annotations

import argparse
import hashlib
import sys
from pathlib import Path


if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")

SKILL_ROOT = Path(__file__).resolve().parent.parent
DEFAULT_DEST = Path(r"G:\我的云端硬盘\pixai-skill")

# Exactly 7 core documents (within Gemini Web Skill's 10-file limit)
CORE_FILES: list[tuple[str, str]] = [
    ("SKILL.md", "00-SKILL"),
    ("references/models-and-redraw.md", "01-models-and-redraw"),
    ("references/artist-strings.md", "02-artist-strings"),
    ("references/loras-and-recipes.md", "03-loras-and-recipes"),
    ("references/prompt-writing-and-workflows.md", "04-prompt-writing-and-workflows"),
    ("references/gpt-assist.md", "05-gpt-assist"),
    ("references/characters.md", "06-characters"),
]


def sha256_bytes(data: bytes) -> str:
    return hashlib.sha256(data).hexdigest()


def sync_to_gdrive(
    repo: Path,
    dest: Path,
    ext: str = ".md",
    dry_run: bool = False,
) -> int:
    drive_root = dest.anchor
    if drive_root and not Path(drive_root).exists():
        print(f"[SKIP] 目标盘符不存在（未挂载 Google Drive?）: {dest}")
        return 1

    if not dry_run:
        dest.mkdir(parents=True, exist_ok=True)

    ext = ext if ext.startswith(".") else f".{ext}"
    expected_names: set[str] = set()
    updated = 0
    unchanged = 0

    for rel_src, target_stem in CORE_FILES:
        src = repo / rel_src
        if not src.is_file():
            print(f"[FAIL] 缺少核心文件: {src}")
            return 1

        target_name = f"{target_stem}{ext}"
        expected_names.add(target_name)
        dst = dest / target_name
        src_bytes = src.read_bytes()

        if dst.is_file() and sha256_bytes(dst.read_bytes()) == sha256_bytes(src_bytes):
            unchanged += 1
            print(f"[OK]   未变更: {target_name}")
            continue

        if dry_run:
            print(f"[PLAN] 将更新: {rel_src} -> {dst}")
        else:
            dst.write_bytes(src_bytes)
            print(f"[SYNC] 已更新: {rel_src} -> {dst}")
        updated += 1

    # Clean stale files in destination folder so Gemini attachment list stays clean
    removed = 0
    if dest.exists():
        for item in dest.iterdir():
            if item.is_file() and item.name not in expected_names:
                if dry_run:
                    print(f"[PLAN] 将清理旧文件: {item.name}")
                else:
                    item.unlink()
                    print(f"[DEL]  已清理旧文件: {item.name}")
                removed += 1

    print(
        f"\nGDRIVE_SYNC_DONE: total={len(CORE_FILES)}, updated={updated}, "
        f"unchanged={unchanged}, removed={removed}, dest={dest}"
    )
    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Sync PixAI core skill files to Google Drive")
    parser.add_argument("--repo", default=str(SKILL_ROOT), help="Path to pixai-master repo")
    parser.add_argument("--dest", default=str(DEFAULT_DEST), help="Google Drive target folder")
    parser.add_argument("--ext", default=".md", choices=[".md", ".txt"], help="Output extension in Drive")
    parser.add_argument("--dry-run", action="store_true", help="Show planned changes without writing")
    args = parser.parse_args()

    return sync_to_gdrive(
        repo=Path(args.repo).resolve(),
        dest=Path(args.dest),
        ext=args.ext,
        dry_run=args.dry_run,
    )


if __name__ == "__main__":
    sys.exit(main())
