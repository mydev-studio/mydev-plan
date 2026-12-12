---
name: spec-authoring
description: >-
  Greenfield Spec-Driven Development authoring skill. Converts PRD.md features
  (F-01..) into testable User Stories, Given-When-Then Acceptance Criteria
  (AC-01..), Edge Cases (EC-01..), and Solo-Lean Non-Functional Requirements
  at docs/01-plan/<slug>/SPEC.md.
---

# Spec Authoring (`SPEC.md` — Greenfield)

Use this skill for **Greenfield** projects (new repositories/products). For **Brownfield** changes on an existing codebase, use `delta-spec` instead.

## Required Inputs
- `docs/01-plan/<slug>/PRD.md`
- `notes/00-context.md`
- Template: `templates/SPEC.template.md`

## Authoring Rules
1. **100% Feature Traceability:** Every feature ID `F-01..F-xx` in `PRD.md` MUST have its own dedicated section (`### F-xx — <Title>`) in `SPEC.md`.
2. **Testable Acceptance Criteria (`Given / When / Then`):**
   - Assign sequential IDs (`AC-01`, `AC-02`, ...).
   - Every `F-xx` MUST have at least **1 Happy Path** and **1 Error/Edge Case** criterion.
   - Every `Then` clause must be **objectively verifiable** (observable UI state, HTTP/CLI output, persisted record, or error message) so Stage 4 (`mydev-test`) can turn it directly into automated tests.
   - Ban vague adjectives (*"fast"*, *"nice"*, *"intuitive"*, *"secure"*) without concrete thresholds.
3. **Edge Cases Table (`EC-01..`):** Explicitly specify behavior for:
   - Empty / zero-data state
   - Invalid / unauthorized input
   - External failure / network error (no silent data loss)
4. **Solo-Lean NFRs:** Keep NFRs grounded in solo reality — target platform, minimal secure auth baseline, realistic V1 scale ceiling, and monthly hosting/API budget cap.
5. **No Implementation Leakage:** Describe *observable behavior*, not internal file paths, SQL DDL, or framework-specific code (those belong to Stage 2 `mydev-design`).

## Output
Save to `<workspace-root>/docs/01-plan/<slug>/SPEC.md` with `Spec Style: greenfield`.
