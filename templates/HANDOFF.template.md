# HANDOFF: Stage 1 (`mydev-plan`) → Stage 2 (`mydev-design`)

- **Slug:** `<slug>`
- **Project Mode:** `<indie | client | oss>`
- **Repo Type:** `<greenfield | brownfield>`
- **Timebox / Appetite:** `<e.g., 2 weeks solo>`
- **Quality Gate (`validate_plan.py`):** `PASS`

---

## 1. Source-of-Truth Artifacts
Stage 2 (`mydev-design`) MUST read these files before designing architecture, data models, UI wireframes, or generating `TASKS.md`:
1. `docs/01-plan/<slug>/PRD.md`
2. `docs/01-plan/<slug>/SPEC.md`
3. `docs/01-plan/<slug>/SLICES.md`
4. `docs/01-plan/<slug>/RISKS.md`

## 2. Locked Decisions & Constraints for Stage 2
- **Golden Path Summary:** `<1–2 line summary of core loop>`
- **Must-Have Feature IDs:** `<F-01, F-02, ...>`
- **Vertical Slice Order:** `<S-01 -> S-02 -> ...>`
- **Hard Ban (Explicit Out-of-Scope):** `<Key items Stage 2 MUST NOT design>`
- **Non-Functional Constraints:** `<Platform, Auth baseline, Budget/Hosting ceiling>`

## 3. Open Questions / Spikes for Stage 2 (`mydev-design`)
- `<Decision explicitly delegated to Stage 2, e.g., DB schema normalization, auth provider pick, UI layout>`
- `<Any Risk Spike R-xx that must be resolved before generating TASKS.md>`

## 4. Expected Next Stage Output (`docs/02-design/<slug>/`)
- Architecture & Data Model aligned to `PRD.md` + `SPEC.md`
- UI Wireframes / Interface Contracts for the Golden Path
- `TASKS.md` derived directly from `SLICES.md` (`S-01..`)
