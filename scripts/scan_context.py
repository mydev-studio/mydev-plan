#!/usr/bin/env python3
"""Lightweight workspace context scanner for MyDev Plan (Stage 1).

Python 3.9+ stdlib only. Zero external dependencies.
Detects greenfield vs brownfield repositories, tech stack manifests,
upstream mybiz-research reports, existing Stage 1 plans, and a compact
2-level directory tree.
"""

from __future__ import annotations

import argparse
import json
import sys
from pathlib import Path
from typing import Any

IGNORE_DIRS = {
    ".git",
    "node_modules",
    ".venv",
    "venv",
    "__pycache__",
    ".pytest_cache",
    "dist",
    "build",
    ".next",
    ".nuxt",
    ".svelte-kit",
    "target",
    "vendor",
    ".idea",
    ".vscode",
}

STACK_MANIFESTS = {
    "package.json": "Node.js / JavaScript / TypeScript",
    "pyproject.toml": "Python (pyproject)",
    "requirements.txt": "Python (requirements)",
    "go.mod": "Go",
    "Cargo.toml": "Rust",
    "composer.json": "PHP",
    "pubspec.yaml": "Flutter / Dart",
    "Gemfile": "Ruby",
    "pom.xml": "Java (Maven)",
    "build.gradle": "Java / Kotlin (Gradle)",
    "build.gradle.kts": "Kotlin / Java (Gradle KTS)",
}

CODE_DIRS = {"src", "app", "lib", "pkg", "cmd", "pages", "components", "server", "api"}
CODE_EXTS = {
    ".py", ".ts", ".tsx", ".js", ".jsx", ".go", ".rs", ".php", ".dart",
    ".rb", ".java", ".kt", ".cs", ".swift", ".c", ".cpp",
}


def scan_workspace(root: Path, home_dir: Path | None = None) -> dict[str, Any]:
    root = root.resolve()
    if not root.exists() or not root.is_dir():
        raise FileNotFoundError(f"Workspace path does not exist or is not a directory: {root}")

    home = (home_dir or Path.home()).resolve()

    detected_stacks: list[dict[str, str]] = []
    for filename, label in STACK_MANIFESTS.items():
        if (root / filename).is_file():
            detected_stacks.append({"manifest": filename, "stack": label})

    top_entries: list[str] = []
    second_level: dict[str, list[str]] = {}
    has_code_dir = False
    has_code_file = False

    for entry in sorted(root.iterdir(), key=lambda p: (not p.is_dir(), p.name.lower())):
        if entry.name in IGNORE_DIRS:
            continue
        if entry.is_dir():
            top_entries.append(f"{entry.name}/")
            if entry.name.lower() in CODE_DIRS:
                has_code_dir = True
            children: list[str] = []
            try:
                for child in sorted(entry.iterdir(), key=lambda p: (not p.is_dir(), p.name.lower()))[:20]:
                    if child.name in IGNORE_DIRS:
                        continue
                    children.append(f"{child.name}/" if child.is_dir() else child.name)
                    if child.is_file() and child.suffix.lower() in CODE_EXTS:
                        has_code_file = True
            except PermissionError:
                children.append("<permission-denied>")
            second_level[entry.name] = children
        else:
            top_entries.append(entry.name)
            if entry.suffix.lower() in CODE_EXTS:
                has_code_file = True

    repo_type = "brownfield" if (detected_stacks or has_code_dir or has_code_file) else "greenfield"

    research_reports: list[str] = []
    research_dir = root / "docs" / "research"
    if research_dir.is_dir():
        for report in sorted(research_dir.glob("*/report.md")):
            research_reports.append(report.relative_to(root).as_posix())

    existing_plans: list[str] = []
    plans_dir = root / "docs" / "01-plan"
    if plans_dir.is_dir():
        for plan_folder in sorted(plans_dir.iterdir()):
            if plan_folder.is_dir():
                existing_plans.append(plan_folder.relative_to(root).as_posix())

    reference_docs: list[str] = []
    for doc_name in ("README.md", "BRIEF.md", "CONTEXT.md", "CLAUDE.md", "AGENTS.md"):
        if (root / doc_name).is_file():
            reference_docs.append(doc_name)

    mybiz_candidates = [
        root / ".agents" / "plugins" / "mybiz-research",
        home / ".gemini" / "config" / "plugins" / "mybiz-research",
    ]
    mybiz_path: Path | None = None
    for cand in mybiz_candidates:
        if cand.is_dir() and ((cand / "plugin.json").is_file() or (cand / ".claude-plugin" / "plugin.json").is_file()):
            mybiz_path = cand
            break

    return {
        "workspace": str(root),
        "repo_type": repo_type,
        "detected_stacks": detected_stacks,
        "upstream_research_reports": research_reports,
        "existing_stage1_plans": existing_plans,
        "reference_docs": reference_docs,
        "companions": {
            "mybiz_research": {
                "installed": mybiz_path is not None,
                "path": str(mybiz_path) if mybiz_path else None,
            }
        },
        "top_level_entries": top_entries[:30],
        "second_level_preview": second_level,
    }


def format_markdown(data: dict[str, Any]) -> str:
    lines = [
        "# Workspace Context Scan",
        f"- **Workspace:** `{data['workspace']}`",
        f"- **Detected Repo Type:** `{data['repo_type']}`",
    ]

    if data["detected_stacks"]:
        stack_str = ", ".join(f"{s['stack']} (`{s['manifest']}`)" for s in data["detected_stacks"])
    else:
        stack_str = "None detected"
    lines.append(f"- **Detected Stack:** {stack_str}")

    if data["upstream_research_reports"]:
        lines.append("- **Upstream `mybiz-research` Reports:**")
        for r in data["upstream_research_reports"]:
            lines.append(f"  - `{r}`")
    else:
        lines.append("- **Upstream `mybiz-research` Reports:** None")

    if data["existing_stage1_plans"]:
        lines.append("- **Existing Stage 1 Plans (`docs/01-plan/`):**")
        for p in data["existing_stage1_plans"]:
            lines.append(f"  - `{p}`")

    if data["reference_docs"]:
        docs_str = ", ".join(f"`{d}`" for d in data["reference_docs"])
        lines.append(f"- **Root Reference Docs:** {docs_str}")

    mybiz = data.get("companions", {}).get("mybiz_research", {})
    if mybiz.get("installed"):
        lines.append(f"- **Companion `mybiz-research` Installed:** `yes` (`{mybiz['path']}`)")
    else:
        lines.append("- **Companion `mybiz-research` Installed:** `no`")

    lines.append("\n## Directory Preview (Depth 2)")
    if not data["top_level_entries"]:
        lines.append("*(Empty directory)*")
    else:
        for entry in data["top_level_entries"]:
            lines.append(f"- `{entry}`")
            dir_key = entry.rstrip("/")
            if entry.endswith("/") and dir_key in data["second_level_preview"]:
                for child in data["second_level_preview"][dir_key][:10]:
                    lines.append(f"  - `{child}`")
    return "\n".join(lines)


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Scan workspace context for MyDev Plan (Stage 1).")
    parser.add_argument("path", nargs="?", default=".", help="Workspace root directory (default: .)")
    parser.add_argument("--home", default=None, help="Optional home directory override")
    parser.add_argument("--format", choices=("markdown", "json"), default="markdown", help="Output format")
    args = parser.parse_args(argv)

    try:
        result = scan_workspace(
            Path(args.path),
            home_dir=Path(args.home) if args.home else None,
        )
    except FileNotFoundError as exc:
        print(f"ERROR: {exc}", file=sys.stderr)
        return 1

    if args.format == "json":
        print(json.dumps(result, indent=2))
    else:
        print(format_markdown(result))
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
