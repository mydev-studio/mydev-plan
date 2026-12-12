---
name: lean-prd
description: >-
  Writes a crisp, solo-friendly Lean PRD (1-3 pages, zero enterprise bloat)
  at docs/01-plan/<slug>/PRD.md with One-Sentence Pitch, Single Persona, Golden
  Path, Must-Have Scope (F-01..), Explicit Out-of-Scope Ban List, Icebox, and
  mode-appropriate Success Metrics.
---

# Lean PRD Writer (`PRD.md`)

Write a **1–3 page Lean PRD** that serves as the durable anchor for both the solo developer and downstream AI agents (`mydev-design`, `mydev-build`). Never produce 20-page corporate SRS bloat.

## Required Inputs
- `notes/00-context.md` (locked from `grill-me`)
- `notes/01-scope-triage.md` (locked from `mvp-scoping` & `scope-critic`)
- Template: `templates/PRD.template.md`

## Authoring Rules
1. **Metadata Header Required:** Include `Slug`, `Project Mode` (`indie | client | oss`), `Repo Type` (`greenfield | brownfield`), `Timebox / Appetite`, `Upstream Input`, and `Status`.
2. **One-Sentence Pitch:** Crisp formula — *who*, *what pain*, *how*, *without what friction*.
3. **Golden Path (Core Loop):** Numbered 3–5 step concrete flow from trigger to *Aha Moment*. No abstract buzzwords.
4. **Must-Have Scope Table:** Every V1 feature MUST have a unique sequential ID (`F-01`, `F-02`, ...) and a 1-line justification tying it directly to the Golden Path.
5. **Explicit Out-of-Scope (V1 Ban List):** Minimum 2 concrete items explicitly forbidden in V1 with short reasons. This section is read by Stage 2 & Stage 3 agents to prevent over-engineering.
6. **Mode-Aligned Success Metrics:**
   - `indie`: measurable 30-day usage/retention/revenue target.
   - `client`: measurable deliverable acceptance & sign-off target.
   - `oss`: measurable adoption/DX/benchmark target.
7. **Zero Placeholders:** No `TBD`, `TODO`, or template brackets left behind.

## Output
Save to `<workspace-root>/docs/01-plan/<slug>/PRD.md`.
