# PRD: <Project / Feature Title>

- **Slug:** `<slug>`
- **Project Mode:** `<indie | client | oss>`
- **Repo Type:** `<greenfield | brownfield>`
- **Timebox / Appetite:** `<e.g., 2 weeks solo / 40 hours>`
- **Upstream Input:** `<e.g., docs/research/<topic>/report.md | Client Brief | Raw Idea>`
- **Status:** `DRAFT | VALIDATED`

---

## 1. One-Sentence Pitch
> `<Product/Feature>` helps `<single specific persona>` solve `<acute core pain>` by `<core mechanism>`, without `<primary friction of current workaround>`.

## 2. Target Persona & Problem
- **Primary Persona:** `<Specific person/role — never "everyone" or "businesses">`
- **Core Pain (Painkiller):** `<Concrete, frequent pain point>`
- **Current Workaround:** `<How they solve it today and why it hurts>`

## 3. Golden Path (Core Loop)
1. `<Step 1: Entry / Trigger>`
2. `<Step 2: Core Action>`
3. `<Step 3: Value / Aha Moment>`
4. `<Step 4: Retention / Conversion / Completion>`

## 4. Must-Have Scope (V1 — In-Scope)
| ID | Feature | Why It Is Essential for Golden Path |
| :--- | :--- | :--- |
| `F-01` | `<Feature name>` | `<Direct link to Golden Path>` |
| `F-02` | `<Feature name>` | `<Direct link to Golden Path>` |

## 5. Explicit Out-of-Scope (V1 Ban List)
> Downstream agents (`mydev-design`, `mydev-build`) MUST NOT implement any item listed here during V1.

- `<Excluded feature 1 — reason why it is cut>`
- `<Excluded feature 2 — reason why it is cut>`

## 6. Icebox (V2+ Parking Lot)
- `<Good idea deferred until after V1 ships>`

## 7. Success Metrics
- **Primary Metric:** `<Measurable target tailored to mode: indie (30-day active/revenue), client (deliverable sign-off), oss (installs/DX benchmark)>`
- **Guardrail Metric:** `<e.g., core flow completes in < 2 minutes, zero critical P0 bugs>`
