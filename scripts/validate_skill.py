#!/usr/bin/env python3
"""Static validation for the refactored pixai-master skill package."""

from __future__ import annotations

import csv
import re
import sys
from pathlib import Path
from urllib.parse import unquote, urlparse


if hasattr(sys.stdout, "reconfigure"):
    sys.stdout.reconfigure(encoding="utf-8")
    sys.stderr.reconfigure(encoding="utf-8")

SKILL_ROOT = Path(__file__).resolve().parent.parent

REQUIRED_FILES = [
    "SKILL.md",
    "README.md",
    "VERSION",
    ".gitignore",
    ".gitattributes",
    "agents/openai.yaml",
    ".github/workflows/validate.yml",
    ".github/pull_request_template.md",
    "references/models-and-redraw.md",
    "references/artist-strings.md",
    "references/loras-and-recipes.md",
    "references/prompt-writing-and-workflows.md",
    "references/gpt-assist.md",
    "references/characters.md",
    "cases/README.md",
    "cases/experiment-log.csv",
    "cases/_case-template.md",
    "scripts/validate_skill.py",
    "scripts/sync_skill.py",
    "scripts/sync_gdrive.py",
    "scripts/save_experiment.py",
    "scripts/test_sync_safety.py",
]

EXPECTED_CSV_HEADER = [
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


def fail(message: str, errors: list[str]) -> None:
    errors.append(message)
    print(f"[FAIL] {message}")


def ok(message: str) -> None:
    print(f"[OK] {message}")


def strip_fenced_code(text: str) -> str:
    return re.sub(r"```.*?```", "", text, flags=re.DOTALL)


def check_required_files(errors: list[str]) -> None:
    missing = [rel for rel in REQUIRED_FILES if not (SKILL_ROOT / rel).is_file()]
    if missing:
        for rel in missing:
            fail(f"缺少必要文件: {rel}", errors)
    else:
        ok(f"必要文件齐全: {len(REQUIRED_FILES)} 个")


def check_skill_metadata(errors: list[str]) -> None:
    skill_md = (SKILL_ROOT / "SKILL.md").read_text(encoding="utf-8")
    if not skill_md.startswith("---\n"):
        fail("SKILL.md 缺少 YAML frontmatter", errors)
        return

    match = re.match(r"^---\n(.*?)\n---", skill_md, flags=re.DOTALL)
    if not match:
        fail("SKILL.md frontmatter 格式无效", errors)
        return

    frontmatter = match.group(1)
    if not re.search(r"^name:\s*pixai-master\s*$", frontmatter, flags=re.MULTILINE):
        fail("SKILL.md name 不是 pixai-master", errors)
    if not re.search(r"^description:\s*\S.+$", frontmatter, flags=re.MULTILINE):
        fail("SKILL.md description 为空", errors)
    if "[TODO:" in frontmatter:
        fail("SKILL.md frontmatter 仍有 TODO", errors)

    yaml_text = (SKILL_ROOT / "agents/openai.yaml").read_text(encoding="utf-8")
    for key in ("display_name", "short_description", "default_prompt"):
        if not re.search(rf"^\s*{key}:\s*\"[^\"]+\"\s*$", yaml_text, flags=re.MULTILINE):
            fail(f"agents/openai.yaml 缺少或格式错误: {key}", errors)
    if "$pixai-master" not in yaml_text:
        fail("agents/openai.yaml 的 default_prompt 未提及 $pixai-master", errors)

    if not errors:
        ok("Skill 元数据有效")


def check_version(errors: list[str]) -> None:
    version = (SKILL_ROOT / "VERSION").read_text(encoding="utf-8").strip()
    if not re.match(r"^\d+\.\d+\.\d+$", version):
        fail(f"VERSION 格式无效: {version}", errors)
    else:
        ok(f"VERSION = {version}")


def check_experiment_csv(errors: list[str]) -> None:
    path = SKILL_ROOT / "cases/experiment-log.csv"
    with path.open("r", encoding="utf-8-sig", newline="") as handle:
        rows = list(csv.reader(handle))
    if not rows:
        fail("cases/experiment-log.csv 为空，缺少表头", errors)
        return
    if rows[0] != EXPECTED_CSV_HEADER:
        fail("cases/experiment-log.csv 表头与规范不一致", errors)
        print("  actual: " + ",".join(rows[0]))
    else:
        ok("cases/experiment-log.csv 表头结构有效")


def check_relative_links(errors: list[str]) -> None:
    bad: list[str] = []
    evidence_dir = (SKILL_ROOT / "cases" / "evidence").resolve()
    for path in SKILL_ROOT.rglob("*.md"):
        if ".git" in path.parts:
            continue
        text = strip_fenced_code(path.read_text(encoding="utf-8"))
        for match in re.finditer(r"\[[^\]]+\]\(([^)]+)\)", text):
            raw = match.group(1).strip()
            if raw.startswith("<") and raw.endswith(">"):
                raw = raw[1:-1]
            parsed = urlparse(raw)
            if parsed.scheme in {"http", "https", "mailto"} or raw.startswith("#"):
                continue
            if raw.startswith("/"):
                bad.append(f"{path.relative_to(SKILL_ROOT)} -> {raw} (absolute path)")
                continue
            target = unquote(parsed.path)
            resolved = (path.parent / target).resolve()
            if resolved.is_relative_to(evidence_dir) and resolved.suffix.lower() in {".jpg", ".png", ".jpeg", ".webp"}:
                # evidence images are gitignored and stay local outside Git
                continue
            if not resolved.exists():
                bad.append(f"{path.relative_to(SKILL_ROOT)} -> {raw}")
    if bad:
        for item in bad:
            fail(f"相对链接失效: {item}", errors)
    else:
        ok("所有 Markdown 相对链接有效")


def check_no_absolute_user_paths(errors: list[str]) -> None:
    bad: list[str] = []
    for path in SKILL_ROOT.rglob("*"):
        if ".git" in path.parts or not path.is_file() or path.suffix.lower() not in {".md", ".csv", ".yaml"}:
            continue
        text = path.read_text(encoding="utf-8", errors="ignore")
        if re.search(r"C:\\Users\\|/Users/", text):
            bad.append(str(path.relative_to(SKILL_ROOT)))
    if bad:
        fail("发现机器专属绝对路径: " + ", ".join(bad), errors)
    else:
        ok("未发现机器专属绝对路径")


def check_no_pixel_leftovers(errors: list[str]) -> None:
    leftovers = [
        p for p in SKILL_ROOT.rglob("*")
        if ".git" not in p.parts and p.is_file() and "pixel" in p.name.lower()
    ]
    if leftovers:
        fail("Skill 内仍残留像素文件: " + ", ".join(str(p.relative_to(SKILL_ROOT)) for p in leftovers), errors)
    else:
        ok("已确认无像素残留文件")


def check_core_rules(errors: list[str]) -> None:
    skill_text = (SKILL_ROOT / "SKILL.md").read_text(encoding="utf-8")
    if "严禁擅自固定编号含义" not in skill_text:
        fail("SKILL.md 未声明参考图用途不得固定分配", errors)
    else:
        ok("核心规则检查通过")


def main() -> int:
    print(f"Validating: {SKILL_ROOT}")
    errors: list[str] = []
    check_required_files(errors)
    check_skill_metadata(errors)
    check_version(errors)
    check_experiment_csv(errors)
    check_relative_links(errors)
    check_no_absolute_user_paths(errors)
    check_no_pixel_leftovers(errors)
    check_core_rules(errors)

    if errors:
        print(f"\nFAILED: {len(errors)} issue(s)")
        return 1
    print("\nPASS: static validation complete")
    return 0


if __name__ == "__main__":
    sys.exit(main())
