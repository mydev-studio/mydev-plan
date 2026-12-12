# SPEC: <Project / Feature Title>

- **Slug:** `<slug>`
- **Spec Style:** `<greenfield | brownfield-delta>`
- **Traces To:** `PRD.md` (`F-01..F-xx`)

---

## 1. Functional Requirements & Acceptance Criteria

<!--
For BROWNFIELD projects, group or tag every requirement with Delta Spec markers:
  [ADDED]    - Brand new behavior introduced by this change
  [MODIFIED] - Existing behavior being changed (state BEFORE -> AFTER)
  [REMOVED]  - Existing behavior being deprecated or deleted
-->

### `F-01` — `<Feature Title>` `[ADDED]`
- **User Story:** As a `<persona>`, I want `<capability>`, so that `<outcome>`.
- **Behavior / Delta:** `<For brownfield: Before -> After. For greenfield: concise behavior statement.>`

#### Acceptance Criteria
- **`AC-01` (Happy Path):**
  - **Given** `<initial state>`
  - **When** `<user/system action>`
  - **Then** `<observable verifiable result>`
- **`AC-02` (Error / Edge Case):**
  - **Given** `<invalid input / failure condition>`
  - **When** `<user/system action>`
  - **Then** `<graceful error handling & recovery>`

---

## 2. Edge Cases & Failure Modes
| ID | Scenario | Expected System Behavior |
| :--- | :--- | :--- |
| `EC-01` | `<Empty state / zero data>` | `<Clear empty state + primary action>` |
| `EC-02` | `<Network / external API failure>` | `<Clear error message + retry path, no silent data loss>` |
| `EC-03` | `<Unauthorized / invalid input>` | `<Explicit rejection with actionable feedback>` |

## 3. Non-Functional Requirements (NFR — Solo-Lean)
- **Target Platform:** `<Web / Mobile / CLI / API>`
- **Auth & Security Baseline:** `<e.g., Magic link / OAuth, input validation, least privilege>`
- **Performance & Scale Ceiling:** `<Realistic V1 ceiling, e.g., < 500ms p95 for < 1,000 daily users>`
- **Budget & Hosting Constraint:** `<e.g., < $20/month managed PaaS / free tier>`
