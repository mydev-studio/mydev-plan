---
name: mvp-scoping
description: >-
  Ruthless MVP scoping and anti-scope-creep triage for solo developers. Enforces
  Timebox/Appetite boundaries, separates Painkillers from Vitamins, assigns stable
  feature IDs (F-01..), and produces a mandatory Explicit Out-of-Scope (V1 Ban List)
  plus Icebox (V2+) parking lot.
---

# MVP Scoping (Ruthless Scope Triage)

For a solo developer, scope creep is self-inflicted. This skill enforces **Appetite-first scoping** (fixed timebox, variable scope) so V1 ships instead of stalling at 80%.

## Protocol

### 1. Anchor to the Timebox (Solo 1–6 Week Rule)
- Treat the user's timebox from `notes/00-context.md` as a **hard budget**, not an estimate.
- Rule of thumb for 1 solo developer:
  - **1–2 weeks:** 1–3 core features (`F-01..F-03`)
  - **3–4 weeks:** 3–5 core features (`F-01..F-05`)
  - **5–6 weeks:** max 6–7 core features (`F-01..F-07`)
- If the user asks for 10+ features in 2 weeks, **refuse to fit them**—cut ruthlessly or ask to split into V1 and V2.

### 2. Apply the Painkiller vs. Vitamin Filter
Evaluate every candidate feature against one test:
> *"If we delete this feature, does the Golden Path completely break?"*

- **YES → `Must-Have (V1)`:** Assign a stable ID (`F-01`, `F-02`, ...).
- **NO, but tempting → `Explicit Out-of-Scope (V1 Ban List)`:** Default cuts for V1 unless they ARE the core product:
  - Dark mode / custom themes
  - Multi-tenant team roles & granular RBAC
  - Custom email/notification template builders
  - Complex analytics dashboards (use a raw table/export first)
  - Social login matrix (pick 1 auth method for V1)
- **Good future idea → `Icebox (V2+)`:** Park it explicitly so the solo dev feels heard without bloating V1.

### 3. Mode-Specific Scoping Lens
- **`indie`:** Keep only auth + core loop + activation/payment hook. Ask if any step can be manual/concierge in V1.
- **`client`:** Align `Must-Have` strictly to signed deliverables; make `Explicit Out-of-Scope` the **Change-Request Boundary** to protect against unpaid revisions.
- **`oss`:** Keep only the core CLI/API contract + 1 working quickstart example; ban plugin systems or config matrices in V1.

### 4. Red-Team Handoff (`scope-critic`)
- Pass the draft scope to the **`scope-critic`** subagent to challenge optimistic assumptions and write `notes/01-scope-triage.md`.
- Only lock the scope after resolving any `OVER-SCOPED` verdict with the user.
