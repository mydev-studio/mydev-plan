---
name: delta-spec
description: >-
  Brownfield Spec-Driven Development skill inspired by OpenSpec. Writes
  docs/01-plan/<slug>/SPEC.md as an explicit Delta Spec using [ADDED],
  [MODIFIED], and [REMOVED] markers against existing codebase behavior,
  ensuring safe incremental evolution without breaking live features.
---

# Delta Spec (`SPEC.md` — Brownfield)

Use this skill whenever `Repo Type` is **Brownfield** (adding, changing, or deprecating features in an existing codebase). Inspired by **OpenSpec**, a Delta Spec documents *exact behavioral changes* relative to current system truth rather than rewriting the whole product spec from scratch.

## Required Inputs
- `docs/01-plan/<slug>/PRD.md`
- `notes/00-context.md` (including `scan_context.py` / `discovery-interrogator` codebase findings)
- Template: `templates/SPEC.template.md`

## Authoring Rules
1. **Explicit Delta Markers Mandatory:** Tag every `F-xx` section and requirement with one of:
   - **`[ADDED]`** — New behavior that does not exist yet.
   - **`[MODIFIED]`** — Existing behavior being altered. MUST state **`Before:`** (current verified behavior in codebase) and **`After:`** (new desired behavior).
   - **`[REMOVED]`** — Existing behavior being deprecated or deleted. MUST state migration/fallback impact.
2. **Evidence-Grounded `Before` State:** Never guess how the existing app works. Cite actual observed behavior/routes/modules from `notes/00-context.md`.
3. **Testable Acceptance Criteria (`AC-01..`):**
   - Every `F-xx` MUST have `Given / When / Then` criteria covering both the new/modified behavior AND **non-regression** of adjacent existing flows.
4. **Edge Cases (`EC-01..`) & Compatibility:**
   - Explicitly cover backward compatibility (existing user data, existing API callers, existing config/env vars).
5. **Solo-Lean NFRs:** State only constraints introduced or tightened by this delta.

## Output
Save to `<workspace-root>/docs/01-plan/<slug>/SPEC.md` with `Spec Style: brownfield-delta`.
