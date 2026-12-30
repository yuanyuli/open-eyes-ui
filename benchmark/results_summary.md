# Multi-Domain Blind Benchmark Summary (`open-eyes-ui v1.1`)

All evaluations were run with the **same base model** inside isolated directories, anonymized (`Site-A..G`, `SaaS-X/Y`, `Editorial-X/Y`, `SaaS-P/Q`, `Editorial-P/Q`), and scored by strictly read-only independent design critics with zero access to source code, skill labels, or build history.

---

## Domain 1 — Hardware Flagship (`VECTRA-01`, Obsidian / Warm Bone)
*Brief: `benchmark/briefs/d1_vectra.md` | Calibration (Finals): Apple Pro / Teenage Engineering / Monogram*

| Build | Approach | Round 1 | Strict Finals | Apex Check | Key Observation |
| --- | --- | :---: | :---: | :---: | :--- |
| `ui-ux-pro-max-skill` | Search DB + `MASTER.md` | 61.2 | — | — | Broken CJK wrapping (`指 / 尖`, `俯 / 视`), tiny hero |
| `awesome-design-md` | Brand `DESIGN.md` (`dji`) | 66.4 | — | — | 10 low-contrast alerts, floating button overlaps `1.00x` |
| `hallmark` | Anti-slop rules + `sloplint` | 69.6 | — | — | `sloplint 0/0/0` missed broken `3+3+1+wide` 8-key grid |
| Bare baseline | No Skill | **72.6** | — | — | Beat 3 viral Skills |
| `frontend-design` | Art-direction `SKILL.md` | 79.8 | — | — | Best sculpture (`93`), orphan H1 wrap (`桌 / 面。`) |
| `impeccable` | Anti-template vocabulary | 84.2 | 62.0 | — | Best pure-code layout |
| `Visual Loop Craft v0.1` | 3-pass Chrome loop (code-only) | 82.4 | 70.8 | 75.4 | #1 typography & console craft |
| Draft (`C7`) | Studio assets + zero-box + loop | — | 81.2 | 70.8 | Crossed out of AI demo tier |
| **`open-eyes-ui` (`C7.1`)** | **Full 4-pillar + ID/mobile fixes** | — | — | **`87.2`** | **`88/87/86/86/89` — award-contender flagship** |

---

## Domain 2 — Light-Mode Swiss SaaS (`TRACELINE`, Architectural Paper)
*Brief: `benchmark/briefs/d2_traceline.md` | Calibration: Linear / Stripe / Vercel*

### Round 1 (`open-eyes-ui v1.0` — Honesty Log)
- **`D2_bare`**: **`81.0`** vs `D2_open_eyes`: `79.0` (`-2.0`)
- *Why `v1.0` lost R1*:
  - P0: Windows `Consolas` `11.5px` faux-bold caused a stray diagonal stroke over the CJK `重放轨迹` button label.
  - P0: Non-LLM REST `GET` span (`tool.http_fetch`) displayed `TTFT 320 ms`.
  - P1: Unstyled default range thumb + duplicated Section 02 delta bar.
- *Where `v1.0` already won*: Mobile (`83` vs `74`, `+9`) and CJK spacing (`76` vs `74`).

### Round 2 (`open-eyes-ui v1.1` — After 1 Surgical Polish Pass, Fresh Blind Critic)

| Dimension | `D2_bare` | **`D2_open_eyes`** | Delta |
| --- | :---: | :---: | :---: |
| Hero Impact & Composition | 79 | **88** | `+9` |
| Anti-AI-Slop & Restraint | 76 | **90** | `+14` |
| Typography & Chinese Spacing | 72 | **85** | `+13` |
| UI / Asset Craft & Cohesion | 75 | **84** | `+9` |
| Mobile Craft (`390x844`) | 67 | **86** | **`+19`** |
| **Overall** | **73.8** | **`86.6`** | **`+12.8`** |

*Remaining notes logged honestly*: reconcile TLS backoff duration wording (`286 + 2x500` vs `1,180 ms`), gate `TTFT` line inside inspector for non-LLM spans, fix `提 / 示词` wrap, add JSON scroll fade affordance.

---

## Domain 3 — Cultural / Editorial Exhibition (`SUQI`, Warm Daylight Plaster)
*Brief: `benchmark/briefs/d3_suqi.md` | Calibration: Aesop / Kinfolk / MUJI Architecture (identical local photography supplied to both builds)*

### Round 1 (`open-eyes-ui v1.0`)
- **`D3_open_eyes`**: **`88.2`** (Mobile **`91`**) vs `D3_bare`: `83.6` (**`+4.6`**)
- *R1 polish items*: spaced `1,260 ° C` degree glyph, North/South clerestory copy contradiction, honest silhouette distinction between tall vase (`01`) and squat jar (`04`), rosy dusk cast.

### Round 2 (`open-eyes-ui v1.1` — After 1 Surgical Polish Pass, Fresh Blind Critic)

| Dimension | `D3_bare` | **`D3_open_eyes`** | Delta |
| --- | :---: | :---: | :---: |
| Hero Impact & Composition | 86 | **91** | `+5` |
| Anti-AI-Slop & Restraint | 84 | **92** | `+8` |
| Typography & Chinese Spacing | 77 | **84** | `+7` |
| UI / Asset Craft & Cohesion | 72 | **88** | **`+16`** |
| Mobile Craft (`390x844`) | 78 | **85** | `+7` |
| **Overall** | **79.4** | **`88.0`** | **`+8.6`** |

*Note*: Both `D2` and `D3` Round 2 `open-eyes-ui` builds cleared `0` console/page/network errors, `0px` desktop/mobile overflow, `0` low-contrast warnings, `0` CJK orphan headings, `0` broken images, and `0` purple/indigo slop hits.
