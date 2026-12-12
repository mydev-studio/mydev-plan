# MyDev Plan (`mydev-plan`)

> **Part of [MyDev Studio](https://github.com/mydev-studio)** — 6 Modular AI Agent Plugins for Solo Software Developers.

`mydev-plan` adalah plugin **Tahap 1 (Discovery, Scoping & Spec-Driven Planning)** untuk **Antigravity** dan **Claude Code** (`plugin.json` + `.claude-plugin/plugin.json`). Dirancang khusus untuk **solo developer** agar tidak terjebak *vibe coding*, *self-inflicted scope creep*, atau dokumen SRS korporat yang bertele-tele.

Mendukung otomatis:
- **3 Mode Proyek:** `indie` (SaaS/App sendiri), `client` (Freelance/Client Work), `oss` (Open-Source/DevTool)
- **2 Jalur Repo:** `greenfield` (proyek baru / lanjutan `mybiz-research`) & `brownfield` (fitur baru di codebase eksisting menggunakan **Delta Spec**)
- **Zero-MCP Core:** 100% jalan tanpa API key menggunakan Python 3.9+ stdlib scripts (tersedia `mcp_config.optional.json` untuk GitHub/Linear/Notion jika dibutuhkan)

---

## Ekosistem 6 Plugin MyDev Studio

| Tahap | Plugin | Output di Repo | Fokus |
| :---: | :--- | :--- | :--- |
| **1** | **`mydev-plan`** *(Plugin ini)* | `docs/01-plan/<slug>/` | Discovery (`grill-me`), MVP Scope, Lean PRD, Spec/Delta Spec, Vertical Slices (`SLICES.md`), Risks & Handoff |
| 2 | `mydev-design` | `docs/02-design/<slug>/` | Architecture, Data Model, UI Wireframe & Technical `TASKS.md` |
| 3 | `mydev-build` | `docs/03-build/<slug>/` | Minimalist Implementation & Self-Review dari `TASKS.md` |
| 4 | `mydev-test` | `docs/04-test/<slug>/` | Targeted QA & Critical-Path E2E Testing |
| 5 | `mydev-deploy` | `docs/05-deploy/<slug>/` | Zero-Ops CI/CD & Production Launch |
| 6 | `mydev-ops` | `docs/06-ops/<slug>/` | Monitoring, Feedback & Build-Measure-Learn |

---

## Apa yang Ada di Dalam `mydev-plan`?

### 1. 8 Skills Modular (`skills/`)
1. **`plan-orchestrator`** *(Entry Point Utama)* — Menjalankan 5 fase penuh (*Intake → Grill-Me → Scope Triage → Spec/Delta & Slicing → Automated Quality Gate*).
2. **`grill-me`** — Interogasi Socratic tanpa ampun (bisa dipakai mandiri) untuk membongkar asumsi, bahasa ambigu, dan *edge case* tersembunyi.
3. **`mvp-scoping`** — Mengunci *Timebox/Appetite*, memisahkan *Painkiller* vs *Vitamin*, dan memaksa daftar `Explicit Out-of-Scope (V1 Ban List)`.
4. **`lean-prd`** — Menulis `PRD.md` ringkas (1–3 halaman) dengan *Golden Path* dan *Success Metrics* sesuai mode.
5. **`spec-authoring`** — *(Greenfield)* Mengubah setiap fitur `F-xx` menjadi *User Stories* + `Given–When–Then` Acceptance Criteria (`AC-xx`), *Edge Cases*, & *NFR*.
6. **`delta-spec`** — *(Brownfield)* Menulis `SPEC.md` dengan marker `[ADDED]`, `[MODIFIED]` (`Before -> After`), dan `[REMOVED]` terhadap perilaku codebase eksisting.
7. **`prd-to-slices`** — Memecah PRD/Spec menjadi **Vertical Slices / Tracer Bullets** (`S-01`, `S-02`, ...) di `SLICES.md` tanpa *premature technical tasking*.
8. **`feasibility-handoff`** — Menyusun `RISKS.md` (*Risk Spikes*, *Blast Radius*, *Pre-Mortem*, *DoD*) dan `HANDOFF.md` siap baca untuk `mydev-design`.

### 2. 3 Subagents Spesialis (`agents/`)
- **`discovery-interrogator`** — Memindai repo (`scan_context.py`), `docs/research/*/report.md`, atau brief klien sebelum `grill-me`.
- **`scope-critic`** — Gerbang red-team anti-sycophancy penantang *scope creep* (`FIT` / `OVER-SCOPED` / `NEEDS-SPIKE`).
- **`spec-auditor`** — Mengaudit ambiguitas dan konsistensi lintas `PRD.md` ↔ `SPEC.md` ↔ `SLICES.md` ↔ `RISKS.md`.

### 3. Scoped Rules (`rules/AGENTS.md`)
Aktif hanya saat fase planning: menegakkan **No-Code Gate**, anti-sycophancy, wajib `Explicit Out-of-Scope`, traceability `F-xx → AC-xx → S-xx`, dan adaptif bahasa ID/EN.

### 4. Automated Scripts (`scripts/` — Python 3.9+ Stdlib Only)
- **`scan_context.py`** — Deteksi otomatis `greenfield` vs `brownfield`, stack manifest, dan laporan `mybiz-research`.
- **`validate_plan.py`** — Quality Gate deterministik untuk memverifikasi kelengkapan 5 file wajib, 0 placeholder, traceability `F-xx → AC-xx → S-xx`, dan marker Delta Spec pada proyek brownfield.

---

## Konvensi Output di Project (`docs/01-plan/`)

```text
<project-root>/docs/01-plan/<slug>/
├── notes/
│   ├── 00-context.md
│   └── 01-scope-triage.md
├── PRD.md
├── SPEC.md
├── SLICES.md
├── RISKS.md
└── HANDOFF.md
```

---

## Instalasi

### Windows (PowerShell)
```powershell
irm https://raw.githubusercontent.com/mydev-studio/mydev-plan/main/install.ps1 | iex
```

### macOS / Linux / WSL / Git Bash
```bash
curl -fsSL https://raw.githubusercontent.com/mydev-studio/mydev-plan/main/install.sh | bash
```

### Verifikasi Script Lokal
```bash
python -m unittest discover -s scripts -p "test_*.py" -v
```
