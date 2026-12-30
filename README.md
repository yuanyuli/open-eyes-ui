# open-eyes-ui

**Give your AI coding agent eyes.**  
An MIT-licensed frontend craft Skill + headless Chrome visual verification loop — **open real Chrome, inspect desktop & mobile pixels, fix what looks wrong, repeat.**

> **Why we built this**: Viral text-only frontend Skills (`73k–213k★`) still write code *blind*. Static regex linters reported `0 FAIL / 0 WARN` while missing broken 8-key grids, orphan CJK headline wraps (`桌 / 面。`, `指 / 尖`), `132px` mobile overflows, overlapping floating controls, and domain-logic bugs.

---

## 3-Domain Blind Benchmark Proof (Every Genre Clears `85+`)

We tested `open-eyes-ui` across **3 completely different web aesthetics** using the exact same model, anonymized screenshots, and independent read-only design critics calibrated to **Apple Pro / Teenage Engineering**, **Linear / Stripe / Vercel**, and **Aesop / Kinfolk / MUJI Architecture**.

| Genre | Brief & Aesthetic | Baseline / Viral Skills | `open-eyes-ui` | Delta |
| --- | --- | :---: | :---: | :---: |
| **1. Hardware Launch** | `VECTRA-01` (Obsidian / Warm Bone) | Bare `72.6` *(5 viral Skills: `61.2–84.2`)* | **`87.2`** | **`+14.6`** *(vs Bare)* |
| **2. Light-Mode SaaS** | `TRACELINE` (Swiss Architectural Paper) | Bare `73.8` *(R1: `81.0`)* | **`86.6`** *(R1: `79.0`)* | **`+12.8`** *(Mobile `+19`)* |
| **3. Cultural Editorial** | `SUQI` (Warm Daylight Plaster) | Bare `79.4` *(R1: `83.6`)* | **`88.0`** *(R1: `88.2`)* | **`+8.6`** *(UI/Asset `+16`)* |

### Domain 1 — Hardware Launch (`VECTRA-01`: `69.6` → `87.2`)
![Domain 1 Hardware Launch Blind Proof](assets/proof_d1_vectra.webp)

### Domain 2 — Light-Mode Swiss SaaS (`TRACELINE`: `73.8` → `86.6`, Mobile `+19`)
![Domain 2 SaaS Blind Proof](assets/proof_d2_traceline.webp)

### Domain 3 — Cultural Editorial (`SUQI`: `79.4` → `88.0`, UI/Asset `+16`)
![Domain 3 Editorial Blind Proof](assets/proof_d3_suqi.webp)

> **Honesty note (how `v1.1` got better)**: In Round 1 of Domain 2 (`TRACELINE`), our `open-eyes-ui v1.0` build actually **lost** `79.0 vs 81.0` because of two subtle issues an automated `0`-error linter missed (a `Consolas` faux-bold CJK glyph stroke bug at `11.5px` and showing LLM `TTFT` on a REST `GET` span). We captured all 6 real blind-audit misses directly into [`SKILL.md`](SKILL.md) `v1.1` as a mandatory **Human Design-Director Checklist** — and Round 2 jumped to **`86.6 vs 73.8` (`+12.8`)**. Full breakdown in [`benchmark/results_summary.md`](benchmark/results_summary.md).

---

## What `open-eyes-ui` Actually Does (4 Pillars)

1. **Domain-Native Visual Assets & Surface Cohesion** — Match aesthetic polarity to the domain (never force every project into dark neon or purple SaaS gradients), stop hand-drawing toy SVG illustrations, sample exact image perimeter RGB for `0%` seams, and supply dedicated `3:4` mobile framing.
2. **Zero-Slop Editorial Architecture** — Ban pill-soup eyebrows, repetitive 3-column rounded card prisons, purple gradient blobs, and leaked dev debug strings; enforce scroll-adaptive bare nav and zero CJK/short-word orphan headings.
3. **Genuine Interactive Craft** — Every dial, timeline scrubber, filter, and daylight slider mutates real pixels, real data, or real state — with mobile-ergonomic layouts and offline `file://` fallbacks.
4. **Mandatory Multi-Pass Chrome Visual Loop (`scripts/visual_audit.py`)** — Captures 6 views (`desktop_fold`, `desktop_band2`, `desktop_mid`, `desktop_full`, `mobile_fold`, `mobile_mid`) and objectively checks:
   - Console, page, and failed network errors (`0`)
   - Desktop & mobile horizontal overflow (`0px`)
   - Image health (`complete && naturalWidth >= 400`)
   - WCAG contrast warnings (`0`)
   - **Chinese orphan headings** via `Range.getClientRects()` (`0`)
   - Purple/indigo slop hits & live interactive probe (`true`)

---

## Install & Quick Start

### 1. Add the Skill to your agent directory
```bash
git clone https://github.com/yuanyuli/open-eyes-ui.git

# Claude Code / Cursor / Codex / Antigravity
mkdir -p ~/.agents/skills/open-eyes-ui
cp -r open-eyes-ui/SKILL.md open-eyes-ui/scripts ~/.agents/skills/open-eyes-ui/
```

### 2. Run the Visual Audit Verifier
```bash
pip install playwright
# Auto-detects installed Google Chrome or Microsoft Edge; otherwise:
# playwright install chromium

python scripts/visual_audit.py --dir ./your-site --out ./your-site/audit
```

Open `audit/audit.json` **and visually inspect all 6 PNGs** against the checklist in `SKILL.md` before finishing Pass 2 / Pass 3.

---

## Repository Structure
- `SKILL.md` — Domain-agnostic `open-eyes-ui v1.1` Skill + 6-item Human Design-Director Checklist
- `scripts/visual_audit.py` — Standalone Playwright screenshot + objective DOM/WCAG/CJK-orphan verifier
- `assets/proof_*.webp` — Side-by-side blind benchmark proof boards across 3 web genres
- `benchmark/briefs/` — All 3 reproducible briefs (`d1_vectra.md`, `d2_traceline.md`, `d3_suqi.md`)
- `benchmark/results_summary.md` — Full transparent multi-round blind scores (including R1 misses)
- `LICENSE` — MIT

---

## Honest Limitations
- Benchmarks cover **1 brief per genre** (`3` genres total); results can vary with different prompts, models, or component libraries.
- `scripts/visual_audit.py` checks static rendered states + basic interactive probe; it does not replace human testing of drag inertia, audio feedback, or 60fps animation feel.
- Automated `chinese_orphan_headings` checks `h1`/`h2` only; body/caption widows and domain-logic accuracy still require the human-eyes inspection checklist inside `SKILL.md`.
- Pure 2D studio photography still trails true same-source 3D CAD/WebGL renders for complex multi-angle mechanical symmetry.

## License
MIT © 2026 Ty
