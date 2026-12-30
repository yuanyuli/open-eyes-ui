---
name: open-eyes-ui
description: Give your AI coding agent eyes. A domain-agnostic frontend craft and visual verification skill combining native asset cohesion, zero-slop editorial layout architecture, genuine interactive controls, and mandatory multi-pass headless Chrome inspection (including CJK orphan-heading, WCAG contrast, overflow, and console checks).
license: MIT
---

# open-eyes-ui (`v1.1`)

> **Why text-only frontend Skills plateau**: In our controlled blind benchmarks, top-ranked text-only Skills hit an aesthetic ceiling because the AI writes code *blind* — static regex linters reported `0 FAIL / 0 WARN` while missing broken 8-key grids, orphan CJK headline wraps (`桌 / 面。`, `指 / 尖`), `132px` mobile overflows, overlapping floating controls, and toy SVG illustrations.

**`open-eyes-ui` works across any web genre** — dark studio hardware launches, crisp light-mode Swiss SaaS workspaces, warm daylight cultural/editorial exhibitions, portfolios, and product sites. It replaces blind adjective checklists with **4 universal pillars**:

1. **Domain-Native Visual Assets & Surface Cohesion**
2. **Zero-Slop Editorial Architecture**
3. **Genuine Interactive Craft**
4. **Mandatory Multi-Pass Chrome "Open Eyes" Visual Loop**

---

## Pillar 1 — Domain-Native Visual Assets & Surface Cohesion
- **Match the aesthetic polarity to the domain** — do NOT force every site into dark obsidian or generic purple SaaS gradients:
  - *Hardware / Cinema / Studio*: deep matte obsidian ↔ warm bone paper;
  - *Developer / Analytics SaaS*: crisp architectural daylight paper (`#F7F6F2`–`#FFFFFF`), razor ink, disciplined single signal accent, live structured UI/data views;
  - *Cultural / Editorial / Craft*: warm plaster/linen tones (`#F3EFE6`), generous breathing space, daylight museum photography.
- **Stop hand-drawing toy SVG illustrations** where photography, editorial imagery, or real structured UI/data charts belong. Every photo/asset must share consistent lighting, color temperature, and physical/subject identity across hero, macro detail, and secondary views.
- **Sample exact perimeter RGB before styling**: Read the border median RGB of flat-lay or studio imagery and match the containing section background + subtle soft edge feathering (`mask-image`) so there is **0% visible rectangular image seam**.
- **Dedicated mobile framing (`390×844`)**: Do NOT blindly crop a wide right-aligned `16:9` desktop hero into portrait mobile. Use a `<picture>` portrait (`3:4`) source or re-composed centered framing so the entire primary subject sits cleanly above the fold.

## Pillar 2 — Zero-Slop Editorial Architecture
- **Monumental scale contrast & disciplined typography**: Pair confident display headlines (`clamp(42px, 5.8vw, 92px)`, tight tracking, `line-height: 1.05–1.12`) with crisp metadata (`11–13px`, `tabular-nums` on every counter/table/timestamp).
- **Adaptive bare navigation**: Single-line, breathable top bar (`<= 5` links, no floating pill container, no fake `● LIVE / READY` status dot). Automatically invert text/background polarity as the user scrolls across light/dark full-bleed bands, and pad sections so sticky nav never slices headlines or imagery.
- **Strict Anti-Slop Bans**:
  - Zero purple/indigo neon gradient slop or glowing SaaS hero blobs;
  - Zero pill-soup eyebrows (`border-radius: 999px` stacked above every heading);
  - Zero repetitive equal 3-column rounded card prisons with heavy blurred drop shadows;
  - Zero developer debug strings leaked into public copy (never expose `.webp`, `ImageData`, `Canvas`, `DOM`, `mock`, or `JSON` inside consumer headings/labels).
- **Zero CJK / Short-Word Orphan Headings**: Verify every `h1` and `h2` at both **`1440px`** and **`390px`** so no final line ever strands `1–2` orphaned Chinese characters (e.g., `桌 / 面。`, `指 / 尖。`, `俯 / 视。`). Tighten copy, apply `text-wrap: balance`, or insert deliberate semantic breaks.

## Pillar 3 — Genuine Interactive Craft
- Controls must manipulate **real state, real data, or real pixels** — never decorative dead toggles:
  - *Hardware / Visual*: live pixel grading, A/B wipe sliders, tactile `<canvas>` or pointer-driven dials;
  - *SaaS / Data*: live waterfall/timeline scrubbing, interactive filters/search, side-by-side span/state diff inspectors;
  - *Editorial / Exhibition*: real daylight/mood sliders, spatial chapter navigation, high-res detail inspection.
- Keep state switches mutually clean (decouple independent audio/theme toggles from exclusive mode switches).
- Ensure **mobile ergonomics** (`390px`): zero horizontal overflow, comfortable tap targets (`>= 36–44px`), and make live preview stages `position: sticky` or immediately visible near the interactive control so users see feedback without endless scrolling.
- Wrap browser APIs like `getImageData()` with graceful CSS/Canvas fallbacks so pages remain fully functional when opened directly via `file://`.

## Pillar 4 — Mandatory Multi-Pass Chrome "Open Eyes" Visual Loop
Never ship Pass 1 blind. After generating `index.html`, save a backup as `v1_index.html` and run:

```bash
python scripts/visual_audit.py --dir <site_dir> --out <site_dir>/audit
```

Then **actually open and visually inspect all 6 rendered screenshots** (`desktop_fold.png`, `desktop_band2.png`, `desktop_mid.png`, `desktop_full.png`, `mobile_fold.png`, `mobile_mid.png`) plus `audit/audit.json`.

Act as a demanding design director — look for seams, awkward spacing, cropped subjects, inconsistent typography, broken grids, visual clutter, weak hierarchy, and bad mobile framing. Fix every flaw in **Pass 2 (and Pass 3 if needed)**, re-running `visual_audit.py` each time until ALL objective gates pass:

- `console_errors = 0`, `page_errors = 0`, `failed_requests = 0`
- `broken_images_count = 0` (every `<img>` loaded with `naturalWidth >= 400`)
- `desktop_horizontal_overflow_px = 0`, `mobile_horizontal_overflow_px = 0`
- `low_contrast = 0`
- `chinese_orphan_headings = 0`
- `purple_indigo_count = 0`
- `interactive_alive = true`

### Human Design-Director Checklist (What Automated Metrics Miss!)
In our own 3-domain blind benchmarks, pages with `0` automated errors still lost points on these **6 human-eyes checks** — always inspect your screenshots for them explicitly:
1. **Body & caption widows + mid-word CJK splits**: `visual_audit.py` only checks `h1`/`h2`; scan paragraphs, subtitles, and captions for stranded trailing chars (`本。`, `率。`, `线。`) or ugly splits (`缓 / 存`, `载 / 荷`, `光 / 晕`).
2. **Domain-logic telemetry honesty**: Never display LLM streaming metrics (`TTFT`) on non-LLM REST/SQL spans, or promise "3 lines of code" while rendering 7 commented lines.
3. **Typography & glyph spacing**: Check degree/unit glyphs (`1,260℃` vs broken `1,260 ° C`), uppercase/lowercase unit consistency (`ms` vs `MS`), and comma-separated `tabular-nums`.
4. **Copy & asset silhouette consistency**: Ensure section directions, dates, nav order (`01 → 02 → 03 → 04`), and physical product/vessel silhouettes stay truthful across desktop, mobile, and catalogue views.
5. **Control & chart craft**: Replace unstyled default `<input type="range">` thumbs with crisp custom hairlines; never let vertical playhead lines cut straight through x-axis tick numerals; avoid repeating the exact same chart delta twice.
6. **Zero stray overlays or clipped JSON**: Confirm no SVG/CSS decoration intersects button labels, no opaque status pill stamps over hero photography, and scrollable code/JSON sub-boxes show a clear affordance rather than slicing mid-line.

---

## Quick Start
```bash
pip install playwright
# Auto-detects installed Chrome or Edge; otherwise run:
# playwright install chromium

python scripts/visual_audit.py --dir ./my-site --out ./my-site/audit
```

Inspect every screenshot in `./my-site/audit/` before declaring any frontend task complete.
