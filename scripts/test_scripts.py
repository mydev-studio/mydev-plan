#!/usr/bin/env python3
"""Unit tests for MyDev Plan scripts (scan_context.py & validate_plan.py)."""

from __future__ import annotations

import tempfile
import unittest
from pathlib import Path

from scan_context import format_markdown, scan_workspace
from validate_plan import validate_plan_dir


def _write_valid_plan(base: Path, *, brownfield: bool = False) -> None:
    repo_type = "brownfield" if brownfield else "greenfield"
    spec_style = "brownfield-delta" if brownfield else "greenfield"
    delta_tag = " [ADDED]" if brownfield else ""

    (base / "PRD.md").write_text(
        f"""# PRD: Solo Invoice Tracker

- **Slug:** `invoice-tracker`
- **Project Mode:** `indie`
- **Repo Type:** `{repo_type}`
- **Timebox / Appetite:** `2 weeks solo`

## Golden Path
1. Freelancer enters client email and amount.
2. App generates payment link.
3. Client pays and status updates to Paid.

## Must-Have Scope
- `F-01`: Create invoice and generate payment link
- `F-02`: Track paid/unpaid status

## Explicit Out-of-Scope
- Multi-tenant team roles
- Custom email template builder
""",
        encoding="utf-8",
    )

    (base / "SPEC.md").write_text(
        f"""# SPEC: Solo Invoice Tracker

- **Spec Style:** `{spec_style}`

### `F-01` — Create Invoice{delta_tag}
- **`AC-01` (Happy Path):**
  - **Given** an authenticated freelancer
  - **When** they submit a valid invoice amount
  - **Then** the system persists the invoice and returns a shareable link

### `F-02` — Track Status{delta_tag}
- **`AC-02` (Payment Update):**
  - **Given** an unpaid invoice
  - **When** payment webhook succeeds
  - **Then** invoice status changes to Paid
""",
        encoding="utf-8",
    )

    (base / "SLICES.md").write_text(
        """# SLICES: Solo Invoice Tracker

### `S-01` — Invoice Creation Walking Skeleton
- **Covers:** `F-01`
- **Acceptance Criteria:** `AC-01`
- **Observable Demo (Tracer Bullet):** Freelancer creates an invoice and opens the link.

### `S-02` — Payment Status Sync
- **Covers:** `F-02`
- **Acceptance Criteria:** `AC-02`
- **Observable Demo (Tracer Bullet):** Webhook marks invoice Paid in list view.
""",
        encoding="utf-8",
    )

    (base / "RISKS.md").write_text(
        """# RISKS: Solo Invoice Tracker

- `R-01`: Stripe webhook signature mismatch during local testing -> 2h spike with Stripe CLI.

## Blast Radius
- Touches billing webhook handler only.

## Definition of Done
- [ ] All Must-Have features pass AC-01 and AC-02.
- [ ] Zero Explicit Out-of-Scope items leaked into V1.
""",
        encoding="utf-8",
    )

    (base / "HANDOFF.md").write_text(
        """# HANDOFF: Stage 1 -> Stage 2 (`mydev-design`)

Read `PRD.md`, `SPEC.md`, `SLICES.md`, and `RISKS.md` before designing `docs/02-design/invoice-tracker/`.
""",
        encoding="utf-8",
    )


class TestScanContext(unittest.TestCase):
    def test_greenfield_detection(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "README.md").write_text("# New Project\n", encoding="utf-8")
            result = scan_workspace(root)
            self.assertEqual(result["repo_type"], "greenfield")
            self.assertEqual(result["detected_stacks"], [])
            self.assertIn("README.md", result["reference_docs"])
            md = format_markdown(result)
            self.assertIn("`greenfield`", md)

    def test_brownfield_and_research_detection(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            root = Path(tmp)
            (root / "package.json").write_text('{"name": "demo"}', encoding="utf-8")
            (root / "src").mkdir()
            (root / "src" / "index.ts").write_text("export const x = 1;\n", encoding="utf-8")
            research_dir = root / "docs" / "research" / "saas-idea"
            research_dir.mkdir(parents=True)
            (research_dir / "report.md").write_text("# Report\n", encoding="utf-8")

            result = scan_workspace(root)
            self.assertEqual(result["repo_type"], "brownfield")
            self.assertEqual(len(result["detected_stacks"]), 1)
            self.assertEqual(result["upstream_research_reports"], ["docs/research/saas-idea/report.md"])

    def test_companion_mybiz_research_detection(self) -> None:
        with tempfile.TemporaryDirectory() as tmp_ws, tempfile.TemporaryDirectory() as tmp_home:
            ws = Path(tmp_ws)
            home = Path(tmp_home)
            res_absent = scan_workspace(ws, home_dir=home)
            self.assertFalse(res_absent["companions"]["mybiz_research"]["installed"])

            mybiz_dir = home / ".gemini" / "config" / "plugins" / "mybiz-research"
            mybiz_dir.mkdir(parents=True)
            (mybiz_dir / "plugin.json").write_text('{"name":"mybiz-research"}', encoding="utf-8")

            res_present = scan_workspace(ws, home_dir=home)
            self.assertTrue(res_present["companions"]["mybiz_research"]["installed"])
            self.assertIn("`yes`", format_markdown(res_present))


class TestValidatePlan(unittest.TestCase):
    def test_valid_greenfield_plan_passes(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            plan_dir = Path(tmp)
            _write_valid_plan(plan_dir, brownfield=False)
            res = validate_plan_dir(plan_dir)
            self.assertEqual(res["status"], "PASS", res["errors"])
            self.assertEqual(res["metrics"]["features_count"], 2)
            self.assertEqual(res["metrics"]["slices_count"], 2)

    def test_valid_brownfield_delta_plan_passes(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            plan_dir = Path(tmp)
            _write_valid_plan(plan_dir, brownfield=True)
            res = validate_plan_dir(plan_dir)
            self.assertEqual(res["status"], "PASS", res["errors"])
            self.assertEqual(res["metrics"]["repo_type"], "brownfield")

    def test_missing_file_fails(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            plan_dir = Path(tmp)
            _write_valid_plan(plan_dir)
            (plan_dir / "HANDOFF.md").unlink()
            res = validate_plan_dir(plan_dir)
            self.assertEqual(res["status"], "FAIL")
            self.assertTrue(any("HANDOFF.md" in e for e in res["errors"]))

    def test_placeholder_detection_fails(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            plan_dir = Path(tmp)
            _write_valid_plan(plan_dir)
            prd = (plan_dir / "PRD.md").read_text(encoding="utf-8")
            (plan_dir / "PRD.md").write_text(prd + "\nExtra note: TBD\n", encoding="utf-8")
            res = validate_plan_dir(plan_dir)
            self.assertEqual(res["status"], "FAIL")
            self.assertTrue(any("TBD" in e for e in res["errors"]))

    def test_traceability_mismatch_fails(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            plan_dir = Path(tmp)
            _write_valid_plan(plan_dir)
            prd = (plan_dir / "PRD.md").read_text(encoding="utf-8")
            (plan_dir / "PRD.md").write_text(prd + "\n- `F-03`: Unmapped feature\n", encoding="utf-8")
            res = validate_plan_dir(plan_dir)
            self.assertEqual(res["status"], "FAIL")
            self.assertTrue(any("SPEC.md" in e and "F-03" in e for e in res["errors"]))
            self.assertTrue(any("SLICES.md" in e and "F-03" in e for e in res["errors"]))

    def test_brownfield_without_delta_markers_fails(self) -> None:
        with tempfile.TemporaryDirectory() as tmp:
            plan_dir = Path(tmp)
            _write_valid_plan(plan_dir, brownfield=True)
            spec = (plan_dir / "SPEC.md").read_text(encoding="utf-8").replace(" [ADDED]", "")
            (plan_dir / "SPEC.md").write_text(spec, encoding="utf-8")
            res = validate_plan_dir(plan_dir)
            self.assertEqual(res["status"], "FAIL")
            self.assertTrue(any("Delta Spec markers" in e for e in res["errors"]))


if __name__ == "__main__":
    unittest.main()
