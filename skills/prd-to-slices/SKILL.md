---
name: prd-to-slices
description: >-
  Decomposes PRD.md and SPEC.md into small, independently demoable Vertical
  Slices (Tracer Bullets) at docs/01-plan/<slug>/SLICES.md (S-01, S-02..).
  Prevents AI context rot and bridges Stage 1 (What) cleanly into Stage 2
  mydev-design (How -> TASKS.md).
---

# PRD to Vertical Slices (`SLICES.md`)

Inspired by `mattpocock/skills` (`/prd-to-issues`) and *Tracer Bullet* delivery. Instead of horizontal layers ("build all DB tables, then all APIs, then all UI") or premature file-level tasks, decompose V1 into **Vertical Slices** (`S-01`, `S-02`, ...).

## What Makes a Good Vertical Slice?
- **End-to-End Observable Value:** When a slice is done, a human can actually run and demo a real flow (even a thin "walking skeleton").
- **Small & Focused:** Fits comfortably inside 1–4 days of solo dev effort (or 1–2 AI build sessions) without blowing up context windows.
- **Independent & Sequenced:** Clear dependency order (`S-01` → `S-02` → `S-03`) with zero circular dependencies.
- **Tech-Agnostic (Level 1 Slicing):** Focus on *what user/system capability* is delivered, NOT exact filenames, SQL columns, or framework boilerplate — Stage 2 (`mydev-design`) converts `SLICES.md` + architecture into file-level `TASKS.md`.

## Authoring Rules
1. **100% Feature Coverage:** Every `F-xx` in `PRD.md` MUST be covered by at least one slice `S-xx` in `SLICES.md`.
2. **Acceptance Criteria Mapping:** Each slice lists the exact `AC-xx` IDs from `SPEC.md` that prove the slice is complete.
3. **Walking Skeleton First (`S-01`):** Always make `S-01` the thinnest working end-to-end slice (e.g., core input → core processing → core output) so integration risks surface early.
4. **Observable Demo Required:** Every slice MUST state a concrete *"Observable Demo (Tracer Bullet)"* sentence.
5. **Explicit Slice Boundary:** State what is *not* in the slice so Stage 3 agents stay strictly inside the slice perimeter.

## Output
Save to `<workspace-root>/docs/01-plan/<slug>/SLICES.md` using `templates/SLICES.template.md`.
