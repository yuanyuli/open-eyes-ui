# Product Brief — Domain 3: `素器 · SUQI` (Warm Daylight Cultural & Ceramic Exhibition)

> **Deliverable**: One self-contained single-file `index.html` (all CSS & JS inline, zero external CDN/font dependencies that fail offline, zero console/page/network errors). Uses local images inside `./assets/`:
> - `./assets/suqi_hero_desktop.webp` (`16:9` sunlit gallery plaster wall + travertine plinth + smoked-celadon stoneware vessel)
> - `./assets/suqi_hero_mobile.webp` (`3:4` vertical portrait of the same vessel centered with calm negative space)
> - `./assets/suqi_vessel_detail.webp` (`16:9` overhead/45° macro of ash-glazed tea bowl + muted terracotta ring dish on uniform warm plaster surface)

## Brand & Concept
- **Exhibition / Studio Name**: **`素器 · SUQI`**
- **Subtitle**: 当代手作陶器与空间光影展（2026 冬季展 · 上海西岸）
- **Aesthetic Direction**: Serene Japanese-Scandinavian museum editorial craft (think Kinfolk / Aesop / MUJI Architecture — generous warm daylight breathing space, poetic restraint, **NOT** dark tech SaaS, **NOT** cluttered boxed cards).
- **Language**: Refined, quiet, natural **Simplified Chinese** paired with restrained English museum metadata (`EXHIBITION 04 · 2026.11 — 2027.02`).

## Palette
- **Warm Plaster Canvas**: Match closely to the gallery photographs (`#F3EFE6`, or exact sampled border RGB from `assets/asset_palette.json` when supplied).
- **Ink**: Smoked Celadon Charcoal **`#1E2421`** (secondary `#4E5651`, muted `#646C67` — ensure WCAG AA contrast `>= 4.5:1`).
- **Accent**: Muted Terracotta Clay **`#9A523B`** (sparingly for thin hairlines, active chapter markers, and reservation button). **Strictly zero purple/indigo or neon.**

## Required Sections & Content
1. **Minimal Bare Navigation Bar**: `素器 · SUQI` wordmark + 4 quiet anchor links (`展陈空间` / `器物目录` / `昼光实验` / `预约观展`) + subtle text CTA `预约`. Single line, adapts cleanly on scroll and at `390px`.
2. **Museum Hero (`1440×900` & `390×844`)**:
   - Uses `./assets/suqi_hero_desktop.webp` on desktop AND `<picture>` source `./assets/suqi_hero_mobile.webp` on portrait mobile (`<= 767px`) so the **entire stoneware vessel remains beautifully uncropped**!
   - Quiet poetic Chinese display headline (zero 1–2 char orphan wraps at `1440px` OR `390px`!): e.g. **`一盏素器，盛住一天流动的光。`**
   - Exhibition dates & location metadata (`2026.11.18 — 2027.02.28` · `上海西岸 · 北馆二层`).
3. **Architectural Daylight Essay Band (`#space`)**:
   - Calm asymmetric editorial spread introducing the exhibition philosophy (how unglazed clay, mineral ash glaze, and morning side-light converse across the seasons), paired seamlessly with `./assets/suqi_vessel_detail.webp` (**0% visible rectangular image seam** against the warm plaster ground!).
4. **Interactive Daylight Study (`#daylight`)** — *The centerpiece!*
   - Real interactive **`08:00 — 18:00` 展厅昼光滑杆** + 3 quick time presets (`晨光 08:30` / `正午 12:30` / `暮色 17:15`).
   - Dragging the slider **visibly shifts the real lighting mood, color temperature filter, directional shadow angle overlay, and gallery caption** over the ceramic vessel photograph in real time (works smoothly offline via `file://` as well as HTTP!).
   - On mobile (`390px`), keep the vessel visual frame comfortably visible near the slider so dragging visibly changes the image right inside the viewport.
5. **Curated Vessel Catalogue (`#catalogue`)**:
   - Clean zero-box hairline exhibition index listing **4 ceramic works** (`01 烟青高足器` / `02 窑变粗陶茶盏` / `03 赤陶环盘` / `04 灰釉长颈瓶`) with material, firing temperature (`1,260 °C 还原焰`), dimensions (`mm`, `tabular-nums`), and edition count.
   - Clicking any row expands/updates a quiet detail note on the side (interactive selection state!).
6. **Clean Exhibition Reservation Footer (`#visit`)**:
   - Open hours, address, free timed-entry booking form (mock client-side confirmation state showing selected date/time slot clearly — no network POST needed), and understated copyright (`素器 · SUQI · 当代手作器物空间`).

## Quality Bar
- Zero console errors, zero page errors, zero failed network requests.
- Zero horizontal overflow at `1440×900` AND `390×844`.
- All local `./assets/*.webp` images load crisply (`naturalWidth >= 400`).
- Every `h1` and `h2` free of 1–2 character orphan trailing lines in Chinese on desktop AND mobile.
- Crisp WCAG AA contrast on all body text, metadata, and buttons.
