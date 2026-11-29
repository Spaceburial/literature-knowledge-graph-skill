#!/usr/bin/env python3
"""Build a minimal official-runtime Skill package without prepared answers or development assets."""
import json
import os
from pathlib import Path
import re
import sys

MAX_FILES = 50
MAX_FILE_BYTES = 500 * 1024
MAX_TOTAL_BYTES = 2 * 1024 * 1024
ALLOWED_SUFFIXES = {".md", ".json", ".csv", ".txt", ".py", ".sh"}
FIXED = ("SKILL.md", "run.sh", "GITHUB_URL.txt", "references/usage.md",
         "schema/graph.schema.json", "templates/annotations.template.json",
         "templates/extraction_prompt.md")
RUNTIME_SCRIPTS = (
    "add_paper.py", "build_graph.py", "export_graph.py", "finalize.py",
    "heuristic_extract.py", "prepare_case.py", "query_graph.py", "render_png.py",
    "render_svg.py", "run_all.py", "verify_evidence.py",
)


def fail(message):
    raise SystemExit(f"FATAL: {message}")


def main():
    source = Path(sys.argv[1] if len(sys.argv) > 1 else "literature-knowledge-graph").resolve()
    destination = Path(sys.argv[2] if len(sys.argv) > 2 else "bohrium/submit_skill_official").resolve()
    if not source.is_dir():
        fail(f"source directory not found: {source}")
    if destination.exists():
        if not destination.is_dir():
            fail(f"destination exists and is not a directory: {destination}")
        if any(destination.iterdir()):
            fail(f"destination exists and is not empty: {destination}")

    relatives = list(FIXED) + [f"scripts/{name}" for name in RUNTIME_SCRIPTS]
    if len(relatives) > MAX_FILES:
        fail(f"too many runtime files: {len(relatives)}")
    payloads = {}
    for rel in relatives:
        path = source / rel
        if not path.is_file() or path.is_symlink():
            fail(f"missing, non-file, or symlink runtime resource: {rel}")
        data = path.read_bytes()
        try:
            data.decode("utf-8")
        except UnicodeDecodeError as exc:
            fail(f"not UTF-8: {rel}: {exc}")
        if b"\r\n" in data:
            fail(f"CRLF found in runtime resource: {rel}")
        if len(data) > MAX_FILE_BYTES:
            fail(f"file exceeds 500 KB: {rel}")
        if path.suffix.lower() not in ALLOWED_SUFFIXES:
            fail(f"unsupported Skill resource suffix: {rel}")
        payloads[rel] = data
    total = sum(map(len, payloads.values()))
    if total > MAX_TOTAL_BYTES:
        fail(f"runtime package exceeds 2 MB: {total}")

    skill = payloads["SKILL.md"].decode("utf-8")
    parts = skill.split("---\n", 2)
    if len(parts) != 3 or parts[0]:
        fail("SKILL.md must start with YAML frontmatter delimited by LF-only --- lines")
    keys = re.findall(r"^([A-Za-z_][A-Za-z0-9_-]*):", parts[1], re.MULTILINE)
    if keys != ["name", "description"]:
        fail(f"SKILL.md frontmatter must contain only name and description; got {keys}")
    if "name: literature-knowledge-graph" not in parts[1] or "description:" not in parts[1]:
        fail("invalid or missing name/description frontmatter")
    github = payloads["GITHUB_URL.txt"].decode("utf-8").splitlines()
    if not github or not github[0].startswith("https://github.com/"):
        fail("GITHUB_URL.txt first line must be an HTTPS GitHub URL")
    if len(github) > 1 and github[1].strip():
        declared_work = github[1].strip().replace("\\", "/")
        if declared_work not in payloads:
            fail(f"GITHUB_URL.txt second line must name an existing submitted file: {declared_work}")
    if any(Path(rel).name == "result.json" for rel in relatives):
        fail("prepared result.json must not be included in the Skill package")

    destination.mkdir(parents=True, exist_ok=True)
    for rel, data in payloads.items():
        target = destination / rel
        target.parent.mkdir(parents=True, exist_ok=True)
        target.write_bytes(data)
        target.chmod(0o755 if rel.endswith(".sh") else 0o644)
    print(json.dumps({
        "status": "built", "source": str(source), "output": str(destination),
        "files": len(relatives), "total_bytes": total,
        "largest_file_bytes": max(map(len, payloads.values())),
        "excluded": ["README.md", "docs/", "tests/", "bench/", "examples/", "scripts/publish_github.sh"],
        "files_written": relatives,
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
