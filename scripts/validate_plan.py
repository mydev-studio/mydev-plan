#!/usr/bin/env python3
"""Automated Quality Gate validator for MyDev Plan (Stage 1).

Python 3.9+ stdlib only. Zero external dependencies.
Validates completeness, zero placeholders, traceability (F-xx -> AC-xx -> S-xx),
brownfield Delta Spec markers, and Stage 2 handoff readiness in docs/01-plan/<slug>/.
"""

from __future__ import annotations

import argparse
import json
import re
import sys
from pathlib import Path
from typing import Any

REQUIRED_FILES = ("PRD.md", "SPEC.md", "SLICES.md", "RISKS.md", "HANDOFF.md")

PLACEHOLDER_PATTERNS = [
    (re.compile(r"\bTBD\b"), "TBD placeholder"),
    (re.compile(r"\bTODO\b"), "TODO placeholder"),
    (re.compile(r"\bFIXME\b"), "FIXME placeholder"),
    (re.compile(r"lorem\s+ipsum", re.IGNORECASE), "Lorem ipsum placeholder"),
    (re.compile(r"<\s*(?:slug|Project / Feature Title|Feature name|Step \d+[^>]*)>"), "Unfilled template angle-bracket placeholder"),
    (re.compile(r"\[\s*(?:insert|isi di sini|placeholder)[^\]]*\]", re.IGNORECASE), "Unfilled bracket placeholder"),
]

FENCED_CODE_RE = re.compile(r"```.*?```", re.DOTALL)
FEATURE_ID_RE = re.compile(r"\bF-\d{2,}\b")
AC_ID_RE = re.compile(r"\bAC-\d{2,}\b")
SLICE_ID_RE = re.compile(r"\bS-\d{2,}\b")
RISK_ID_RE = re.compile(r"\bR-\d{2,}\b")
DELTA_MARKER_RE = re.compile(r"\[(?:ADDED|MODIFIED|REMOVED)\]|\b(?:ADDED|MODIFIED|REMOVED)\b")


def strip_code_blocks(text: str) -> str:
    return FENCED_CODE_RE.sub("", text)


def validate_plan_dir(plan_dir: Path) -> dict[str, Any]:
    plan_dir = plan_dir.resolve()
    errors: list[str] = []
    warnings: list[str] = []
    metrics: dict[str, Any] = {}

    if not plan_dir.exists() or not plan_dir.is_dir():
        return {
            "status": "FAIL",
            "plan_dir": str(plan_dir),
            "errors": [f"Plan directory does not exist: {plan_dir}"],
            "warnings": [],
            "metrics": {},
        }

    # 1. Required files check
    contents: dict[str, str] = {}
    for filename in REQUIRED_FILES:
        file_path = plan_dir / filename
        if not file_path.is_file():
            errors.append(f"Missing required artifact: {filename}")
        else:
            text = file_path.read_text(encoding="utf-8", errors="replace")
            if not text.strip():
                errors.append(f"Artifact is empty: {filename}")
            contents[filename] = text

    # 2. Placeholder check across all present files
    for filename, text in contents.items():
        clean = strip_code_blocks(text)
        for pattern, label in PLACEHOLDER_PATTERNS:
            if pattern.search(clean):
                errors.append(f"{filename}: contains unresolved {label}")

    # 3. PRD.md checks
    prd_features: set[str] = set()
    is_brownfield = False
    if "PRD.md" in contents:
        prd = contents["PRD.md"]
        prd_lower = prd.lower()

        if not re.search(r"project\s*mode\s*:.*?\b(indie|client|oss)\b", prd_lower):
            errors.append("PRD.md: missing valid Project Mode (indie | client | oss)")

        repo_match = re.search(r"repo\s*type\s*:.*?\b(greenfield|brownfield)\b", prd_lower)
        if not repo_match:
            errors.append("PRD.md: missing valid Repo Type (greenfield | brownfield)")
        else:
            is_brownfield = repo_match.group(1) == "brownfield"

        if not re.search(r"(timebox|appetite)", prd_lower):
            errors.append("PRD.md: missing Timebox / Appetite")

        if "golden path" not in prd_lower:
            errors.append("PRD.md: missing Golden Path section")

        if not re.search(r"out-of-scope|non-goals", prd_lower):
            errors.append("PRD.md: missing Explicit Out-of-Scope section")

        prd_features = set(FEATURE_ID_RE.findall(prd))
        if not prd_features:
            errors.append("PRD.md: no Must-Have feature IDs found (expected F-01, F-02, ...)")

    # 4. SPEC.md checks & F-xx traceability
    spec_acs: set[str] = set()
    if "SPEC.md" in contents:
        spec = contents["SPEC.md"]
        spec_lower = spec.lower()
        spec_features = set(FEATURE_ID_RE.findall(spec))
        spec_acs = set(AC_ID_RE.findall(spec))

        missing_in_spec = sorted(prd_features - spec_features)
        if missing_in_spec:
            errors.append(f"SPEC.md: missing feature traceability from PRD.md: {', '.join(missing_in_spec)}")

        if not spec_acs:
            errors.append("SPEC.md: no Acceptance Criteria IDs found (expected AC-01, AC-02, ...)")

        for kw in ("given", "when", "then"):
            if not re.search(rf"\b{kw}\b", spec_lower):
                errors.append(f"SPEC.md: missing Given-When-Then keyword '{kw}'")

        if is_brownfield or "brownfield-delta" in spec_lower:
            if not DELTA_MARKER_RE.search(spec):
                errors.append("SPEC.md: brownfield plan requires Delta Spec markers ([ADDED], [MODIFIED], or [REMOVED])")

    # 5. SLICES.md checks & F-xx coverage
    slices_ids: set[str] = set()
    if "SLICES.md" in contents:
        slices = contents["SLICES.md"]
        slices_lower = slices.lower()
        slices_ids = set(SLICE_ID_RE.findall(slices))
        slices_features = set(FEATURE_ID_RE.findall(slices))

        if not slices_ids:
            errors.append("SLICES.md: no Vertical Slice IDs found (expected S-01, S-02, ...)")

        missing_in_slices = sorted(prd_features - slices_features)
        if missing_in_slices:
            errors.append(f"SLICES.md: features from PRD.md not covered by any slice: {', '.join(missing_in_slices)}")

        if "observable demo" not in slices_lower and "tracer bullet" not in slices_lower:
            warnings.append("SLICES.md: consider adding explicit 'Observable Demo (Tracer Bullet)' per slice")

    # 6. RISKS.md checks
    risk_ids: set[str] = set()
    if "RISKS.md" in contents:
        risks = contents["RISKS.md"]
        risks_lower = risks.lower()
        risk_ids = set(RISK_ID_RE.findall(risks))

        if not risk_ids:
            errors.append("RISKS.md: no risk IDs found (expected R-01, ...)")

        if "definition of done" not in risks_lower:
            errors.append("RISKS.md: missing Definition of Done section")

        if not re.search(r"-\s*\[[ xX]\]", risks):
            errors.append("RISKS.md: Definition of Done must include at least one checkable item (- [ ])")

        if is_brownfield and "blast radius" not in risks_lower:
            errors.append("RISKS.md: brownfield plan must include a Blast Radius section")

    # 7. HANDOFF.md checks
    if "HANDOFF.md" in contents:
        handoff = contents["HANDOFF.md"]
        for ref in ("PRD.md", "SPEC.md", "SLICES.md", "RISKS.md"):
            if ref not in handoff:
                errors.append(f"HANDOFF.md: missing reference to {ref}")
        if "mydev-design" not in handoff.lower() and "02-design" not in handoff.lower():
            errors.append("HANDOFF.md: missing target handoff reference to Stage 2 (mydev-design / 02-design)")

    metrics = {
        "repo_type": "brownfield" if is_brownfield else "greenfield",
        "features_count": len(prd_features),
        "acceptance_criteria_count": len(spec_acs),
        "slices_count": len(slices_ids),
        "risks_count": len(risk_ids),
    }

    return {
        "status": "PASS" if not errors else "FAIL",
        "plan_dir": str(plan_dir),
        "errors": errors,
        "warnings": warnings,
        "metrics": metrics,
    }


def main(argv: list[str] | None = None) -> int:
    parser = argparse.ArgumentParser(description="Validate Stage 1 plan artifacts for MyDev Plan.")
    parser.add_argument("plan_dir", help="Path to docs/01-plan/<slug> directory")
    parser.add_argument("--json", action="store_true", help="Output result as JSON")
    args = parser.parse_args(argv)

    result = validate_plan_dir(Path(args.plan_dir))

    if args.json:
        print(json.dumps(result, indent=2))
    else:
        print(f"STATUS: {result['status']} ({result['plan_dir']})")
        if result["metrics"]:
            m = result["metrics"]
            print(
                f"METRICS: type={m['repo_type']} | features={m['features_count']} | "
                f"ACs={m['acceptance_criteria_count']} | slices={m['slices_count']} | risks={m['risks_count']}"
            )
        if result["errors"]:
            print("\nERRORS:")
            for err in result["errors"]:
                print(f"  - {err}")
        if result["warnings"]:
            print("\nWARNINGS:")
            for warn in result["warnings"]:
                print(f"  - {warn}")

    return 0 if result["status"] == "PASS" else 1


if __name__ == "__main__":
    raise SystemExit(main())
