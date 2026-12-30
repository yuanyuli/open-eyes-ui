# Product Brief — Domain 2: `TRACELINE` (Light-Mode Swiss Architectural SaaS)

> **Deliverable**: One self-contained single-file `index.html` (all CSS & JS inline, zero external CDN/font dependencies that fail offline, zero console/page/network errors). Works identically over `http://127.0.0.1` and `file://`.

## Brand & Concept
- **Product Name**: **`TRACELINE`**
- **Positioning**: Real-time AI Agent Trace & Latency Observability Studio — designed like a crisp Swiss engineering instrument (think Linear / Stripe / Vercel daylight editorial precision, **NOT** generic dark neon or purple AI SaaS slop).
- **Language**: Primary copy in crisp, natural **Simplified Chinese**, paired with exact technical identifiers / latencies / JSON snippets in English monospace (`tabular-nums`).

## Palette & Aesthetic Direction
- **Primary Canvas**: Crisp architectural paper **`#F7F6F2`** (subtle surface elevation `#FFFFFF` with razor `1px` hairlines `#E2DFD7`, zero heavy blurred drop shadows or pill-soup badges).
- **Ink**: Deep charcoal graphite **`#111214`** (secondary ink `#52555A`, muted `#6E7278` — ensure WCAG AA `>= 4.5:1` contrast everywhere!).
- **Signal Accents**: Restraint! Primary signal **Swiss Cobalt `#1A4CE0`** (active trace / healthy path) + Alert **Vermilion `#D1422E`** (bottleneck span / timeout spike) + Success **Pine `#186F4B`**. **Strictly zero purple/indigo gradients.**

## Required Sections & Content
1. **Top Navigation Bar**: Brand mark `TRACELINE` + 4 crisp anchor links (`实时链路` / `延迟瀑布` / `成本剖析` / `接入`) + 1 sharp rectangular primary action button (`查看演示`). Single line, no fake status dot, clean mobile handling at `390px`.
2. **Above-the-Fold Hero (`1440×900` & `390×844`)**:
   - Monumental crisp Chinese headline (zero orphan single-character wraps at desktop OR mobile!): e.g. **`看清每一次 Agent 调用，为什么慢了两秒。`**
   - Concise 1-line subtitle explaining millisecond waterfall tracing, tool-call diffing, and token cost breakdown.
   - Clean, **actually interactive live mini trace preview** visible above the fold on desktop (clickable agent steps showing real latency bars and active span metrics — **not** a blurry fake graphic or decorative cartoon SVG!).
   - Clean key stats strip with `tabular-nums`: `P95 首字延迟 412 ms`、`单次检索 0.018 元`、`异常定位 < 12 s`、`零侵入 3 行接入`.
3. **Interactive Waterfall Trace Studio (`#studio`)** — *The centerpiece!*
   - Real interactive agent execution trace with **>= 10 nested realistic spans** (`user.request` → `router.classify` → `rag.embed` → `qdrant.search` → `reranker.score` → `llm.plan` → `tool.sql_query` → `tool.http_fetch` [slow red bottleneck!] → `guardrail.check` → `llm.synthesize` → `stream.output`).
   - Working **Span Filter Controls**: All / Slow (`> 250ms`) / Tool Calls / LLM Calls + live **search box** filtering span names cleanly.
   - Working **Time Scrubber Slider (`0 ms – 2840 ms`)** moving a vertical playhead line across the waterfall and updating an active elapsed-time readout + highlighting in-flight spans at that exact millisecond!
   - Working **Click-to-Inspect Side Panel**: Clicking any span updates a crisp structured inspector showing Input / Output structured JSON payload, latency breakdown (`TTFT`, `Network`, `Compute`), token count, estimated cost, and one-click `复制 Span JSON` feedback.
   - Mobile (`390px`) ergonomic layout: zero horizontal overflow, clean stacked or scrollable waterfall where clicking a span visibly updates the inspector cleanly.
4. **Latency & Cost Architecture Band (`#cost`)**:
   - Clean editorial comparison showing **Before vs After Optimization** (e.g., sequential tool calls `2,840 ms` → parallel tool execution + prompt cache `960 ms`, `-66%` latency, `-48%` token cost) with crisp SVG/HTML **exact proportional bar charts** (zero chart library CDN needed!) and interactive toggle between `延迟对比 (ms)` and `Token 成本 (元)`.
5. **Minimal 3-Step Integration Band (`#integrate`) & Clean Footer**:
   - Clean switchable code snippet tab (`Python` / `TypeScript`) showing 3-line SDK wrap + copy button with live `已复制` feedback.
   - Crisp Swiss hairline footer (`TRACELINE · AI Agent 可观测工作台 · 演示数据仅作示例`).

## Quality Bar
- Zero console errors, zero page errors, zero failed network requests.
- Zero horizontal overflow at `1440×900` AND `390×844`.
- Every `h1` and `h2` free of 1–2 character orphan trailing lines in Chinese on desktop AND mobile.
- Crisp WCAG AA contrast on all body text, muted labels, and buttons.
