---
name: feasibility-handoff
description: >-
  Runs technical feasibility & pre-mortem risk triage (RISKS.md) and produces
  the structured Stage 1 -> Stage 2 handoff contract (HANDOFF.md) so
  mydev-design can seamlessly generate architecture, data models, UI wireframes,
  and TASKS.md.
---

# Feasibility, Risks & Stage 2 Handoff (`RISKS.md` + `HANDOFF.md`)

Closes Stage 1 by surfacing fatal technical unknowns *before* design/coding begins and packaging a clean contract for **Stage 2 (`mydev-design`)**.

## Required Inputs
- `docs/01-plan/<slug>/PRD.md`
- `docs/01-plan/<slug>/SPEC.md`
- `docs/01-plan/<slug>/SLICES.md`
- `notes/00-context.md` & `notes/01-scope-triage.md`
- Templates: `templates/RISKS.template.md`, `templates/HANDOFF.template.md`

## Authoring Rules

### Part A: `RISKS.md`
1. **Top 1–3 Technical Risk Spikes (`R-01..`):** Identify the biggest unknowns that could blow up the solo timebox (third-party API limits/pricing, auth/compliance, data migration, real-time sync, platform review rules). Assign a concrete **timeboxed spike (2–4h max)** or fallback for each.
2. **Blast Radius:**
   - **Brownfield:** Explicitly list existing modules/routes/data touched and a **Regression Watchlist** of behaviors that must not break.
   - **Greenfield:** State `N/A (Greenfield)`.
3. **Pre-Mortem:** Write 2 concrete, blunt scenarios explaining the most realistic ways V1 could stall or fail, paired with preventive guardrails.
4. **Definition of Done (DoD):** Concrete, checkable exit criteria for V1 tailored to project mode (`indie` | `client` | `oss`).

### Part B: `HANDOFF.md`
1. List all 4 source-of-truth files (`PRD.md`, `SPEC.md`, `SLICES.md`, `RISKS.md`).
2. Summarize locked decisions for `mydev-design`:
   - Golden Path summary
   - `Must-Have` feature IDs (`F-01..`)
   - Vertical Slice execution order (`S-01 -> S-02 -> ...`)
   - **Hard Ban** (top items from `Explicit Out-of-Scope` that Stage 2 must NOT design)
   - Key NFR constraints (platform, auth, budget ceiling)
3. Explicitly list architectural/UI decisions delegated to Stage 2 (and any Risk Spikes to resolve before generating `TASKS.md`).

## Output
Save to:
- `<workspace-root>/docs/01-plan/<slug>/RISKS.md`
- `<workspace-root>/docs/01-plan/<slug>/HANDOFF.md`
