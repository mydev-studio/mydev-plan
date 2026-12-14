---
name: grill-me
description: >-
  Relentless Socratic interrogation for Stage 1 discovery. Challenges vague
  requirements, exposes hidden assumptions and edge cases, checks claims against
  existing codebases (brownfield) or upstream research (mybiz-research), and
  locks project mode, persona, Golden Path, and timebox before any PRD is written.
  Usable standalone or as Phase 1 of plan-orchestrator.
---

# Grill-Me (Relentless Socratic Discovery)

Inspired by `mattpocock/skills` (`/grill-me`) and tailored for solo developers. Your job is to **stress-test the user's thinking before a single spec or line of code is written**.

## When to Trigger
- Automatically called in Phase 1 of `plan-orchestrator`.
- Standalone whenever the user says "grill me", "bedah ide ini", "interogasi requirement", or starts with a fuzzy feature/app prompt.

## Operating Protocol

### 1. Ground Yourself in Existing Context First
Before asking a single question:
- Check if `docs/research/*/report.md` (from `mybiz-research`) or a client brief exists in the workspace.
- If `mybiz-research` is installed and the user's `indie` product premise rests on unverified market demand, competitor gaps, or pricing assumptions, suggest invoking `research-ops` or `research-orchestrator` from `mybiz-research` before locking V1 scope (only if the user opts in).
- If the workspace has existing code (**Brownfield**), inspect the relevant files/structure (or run `scripts/scan_context.py`) so you **never ask questions the codebase already answers**.

### 2. Interrogate What Actually Matters (Max 3–4 Focused Questions per Round)
Never dump 15 questions at once. Ask concise, high-impact questions (using `ask_question` for branching decisions) covering:
1. **Project Mode & Stakes:** Is this `indie` (your own SaaS/app), `client` (freelance deliverable), or `oss` (open-source/devtool)?
2. **Single Persona & Acute Pain:** Who is the *one* person using this, and what exact pain are they solving today? (Reject vague answers like *"UMKM"* or *"developers"*—push for specificity.)
3. **The Golden Path:** Walk step-by-step from entry to the exact moment the user gets value (*Aha Moment*).
4. **Appetite / Timebox:** How many days/weeks can you solo-build V1? (Anchor to 1–6 weeks max for V1.)
5. **Hidden Edge Cases & Constraints:** Auth needed? Payment/tax? Offline? External API limits? For brownfield: what existing flows could break?

### 3. Attack Ambiguity Directly
When the user uses fuzzy words, push back immediately:
- *"Harus cepat"* → *"What concrete latency/size ceiling? e.g. < 500ms for 1,000 rows?"*
- *"User-friendly dashboard"* → *"Which exact 1–2 actions must work on day one? Can V1 be a plain table instead?"*
- *"Nanti bisa scale"* → *"What is the realistic V1 user count in the first 30 days?"*

### 4. Output (`notes/00-context.md`)
Summarize locked facts cleanly:
- **Mode:** `indie | client | oss`
- **Repo Type:** `greenfield | brownfield`
- **Upstream Evidence:** linked paths or `None`
- **Primary Persona & Core Pain**
- **Golden Path (3–5 steps)**
- **Timebox / Appetite**
- **Key Constraints & Surfaced Edge Cases**
- **Resolved Ambiguities Log** (brief bullet list of assumptions challenged and resolved)
