# RISKS & FEASIBILITY: <Project / Feature Title>

- **Slug:** `<slug>`
- **Repo Type:** `<greenfield | brownfield>`
- **Scope Critic Verdict:** `<FIT | OVER-SCOPED | NEEDS-SPIKE>`

---

## 1. Technical Feasibility & Risk Spikes
> Identify the top 1–3 unknowns that could blow up the timebox. Resolve spikes *before* full implementation.

| Risk ID | Risk / Unknown | Impact | Likelihood | Mitigation / Timeboxed Spike (max 2–4h) |
| :--- | :--- | :---: | :---: | :--- |
| `R-01` | `<e.g., Third-party API rate limit or auth flow>` | High | Med | `<Concrete spike or fallback plan>` |
| `R-02` | `<e.g., Scope drift on UI polish>` | Med | High | `<Enforce Out-of-Scope list & standard UI kit>` |

## 2. Blast Radius (Brownfield Only — Write `N/A (Greenfield)` if New Repo)
- **Existing Modules Touched:** `<List affected modules/flows>`
- **Regression Watchlist:** `<Existing behaviors that MUST NOT break>`

## 3. Pre-Mortem (Why Could V1 Fail?)
1. `<Most realistic failure scenario & preventive guardrail>`
2. `<Second failure scenario & preventive guardrail>`

## 4. Definition of Done (DoD)
V1 is considered **DONE** only when ALL of the following are true:
- [ ] All `Must-Have` features (`F-01..`) pass their `SPEC.md` Acceptance Criteria (`AC-01..`).
- [ ] Zero items from `Explicit Out-of-Scope` leaked into V1.
- [ ] All Vertical Slices (`S-01..`) are demoable end-to-end on the target environment.
- [ ] Critical edge cases (`EC-01..`) are handled gracefully without silent data loss.
- [ ] `<Mode-specific DoD: e.g., Client sign-off / Live production URL + error monitoring / README + quickstart>`
