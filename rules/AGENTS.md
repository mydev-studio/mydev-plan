# Scoped Rules: `mydev-plan` (MyDev Studio — Stage 1: Discovery & Spec-Driven Planning)

> **Scope Boundary:** These rules apply **only** when running Stage 1 planning, problem framing, `grill-me`, MVP scoping, PRD/Spec authoring, Delta Spec, or vertical slicing workflows from `mydev-plan`. Do **not** let these rules interfere with unrelated coding, debugging, or deployment sessions.

---

## 1. Deterministic Output Contract (`docs/01-plan/`)

All Stage 1 planning deliverables MUST be written to the active project root under:

```text
<workspace-root>/docs/01-plan/<slug>/
├── notes/
│   ├── 00-context.md          # Intake, mode, grill-me findings, codebase scan
│   └── 01-scope-triage.md     # Scope Critic red-team & appetite check
├── PRD.md                     # Lean PRD (1–3 pages) + Scope Lock (F-01..)
├── SPEC.md                    # Greenfield Testable Spec OR Brownfield Delta Spec
├── SLICES.md                  # Vertical Slices / Tracer Bullets (S-01..)
├── RISKS.md                   # Technical Feasibility, Risk Spikes & DoD
└── HANDOFF.md                 # Structured contract for Stage 2 (mydev-design)
```

Fallback order:
1. Active project/workspace root: `<workspace-root>/docs/01-plan/<slug>/`
2. Explicit user path override if specified in the prompt
3. No active workspace fallback: `~/.gemini/antigravity/scratch/docs/01-plan/<slug>/`

---

## 2. Hard Planning Guardrails

1. **No-Code Gate:** Never write production application code, database migrations, or UI components during `mydev-plan` execution. Stage 1 ends at validated specifications (`validate_plan.py` PASS) and explicit user sign-off.
2. **Anti-Sycophancy Scope Guard:** Never blindly approve every feature the user asks for. Challenge *vitamin* features, flag anything exceeding the solo developer's stated **Timebox / Appetite**, and push non-core ideas into `Explicit Out-of-Scope` or `Icebox (V2)`.
3. **Explicit Out-of-Scope Mandatory:** Every `PRD.md` MUST contain an explicit **Out-of-Scope (V1 Ban List)** section so downstream AI agents in Stage 2 (`mydev-design`) and Stage 3 (`mydev-build`) do not over-engineer.
4. **Traceability Invariant:**
   - Every `Must-Have` feature in `PRD.md` has a stable ID (`F-01`, `F-02`, ...).
   - Every `F-xx` MUST map to at least one testable Acceptance Criterion (`AC-xx`, `Given / When / Then`) in `SPEC.md`.
   - Every `F-xx` MUST be covered by at least one Vertical Slice (`S-xx`) in `SLICES.md`.
   - For **Brownfield** projects, `SPEC.md` MUST use explicit Delta Spec markers (`ADDED`, `MODIFIED`, `REMOVED`).
5. **No Technical Tasking Prematurely:** Stage 1 produces **Vertical Feature Slices (`SLICES.md`)** (What to deliver), NOT file-level implementation tasks (`TASKS.md`), which belong to Stage 2 (`mydev-design`) once architecture and data models exist.
6. **Zero Placeholders:** Never leave `TBD`, `TODO`, `[insert here]`, or `Lorem ipsum` in final Stage 1 artifacts.
7. **Companion Auto-Bridge (`mybiz-research`):** If `scan_context.py` detects `mybiz-research` is installed and an `indie` commercial idea lacks `docs/research/*/report.md`, proactively offer (via `ask_question`) to run `mybiz-research` before locking V1 scope; never force it for client/OSS/already-validated work.
8. **Bilingual Adaptive:** Write all conversations and generated planning artifacts in the same language as the user's prompt (Indonesian or English).
