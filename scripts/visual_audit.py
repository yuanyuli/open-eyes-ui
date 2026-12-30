from __future__ import annotations

import argparse
import functools
import http.server
import json
import os
import re
import socketserver
import threading
import time
from pathlib import Path
from typing import Any

from playwright.sync_api import sync_playwright

PURPLE_SLOP_RE = re.compile(
    r"#(?:6366f1|4f46e5|7c3aed|8b5cf6|a855f7|9333ea|6d28d9|5b21b6|4c1d95|c084fc|a78bfa|818cf8)\b",
    re.IGNORECASE,
)


class QuietHandler(http.server.SimpleHTTPRequestHandler):
    def do_GET(self) -> None:
        if self.path == "/favicon.ico":
            self.send_response(204)
            self.end_headers()
            return
        super().do_GET()

    def log_message(self, format: str, *args: Any) -> None:
        return


class ThreadingTCPServer(socketserver.ThreadingMixIn, socketserver.TCPServer):
    allow_reuse_address = True
    daemon_threads = True


def start_server(directory: Path) -> tuple[ThreadingTCPServer, int]:
    handler = functools.partial(QuietHandler, directory=str(directory))
    server = ThreadingTCPServer(("127.0.0.1", 0), handler)
    port = server.server_address[1]
    thread = threading.Thread(target=server.serve_forever, daemon=True)
    thread.start()
    return server, port


def audit_target(target_dir: Path, out_dir: Path, wait_ms: int = 900) -> dict[str, Any]:
    index_path = target_dir / "index.html"
    if not index_path.exists():
        raise FileNotFoundError(f"Missing index.html in {target_dir}")

    out_dir.mkdir(parents=True, exist_ok=True)
    html_src = index_path.read_text(encoding="utf-8", errors="replace")
    purple_hex_hits = sorted(set(m.group(0).lower() for m in PURPLE_SLOP_RE.finditer(html_src)))

    server, port = start_server(target_dir)
    url = f"http://127.0.0.1:{port}/index.html"

    console_errors: list[str] = []
    page_errors: list[str] = []
    failed_requests: list[str] = []

    try:
        with sync_playwright() as p:
            launch_kwargs: dict[str, Any] = {"headless": True}
            for cand_exe in (
                r"C:\Program Files\Google\Chrome\Application\chrome.exe",
                r"C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe",
            ):
                if Path(cand_exe).exists():
                    launch_kwargs["executable_path"] = cand_exe
                    break
            browser = p.chromium.launch(**launch_kwargs)

            # Desktop 1440x900
            dctx = browser.new_context(viewport={"width": 1440, "height": 900}, device_scale_factor=1)
            dpage = dctx.new_page()
            dpage.on("console", lambda msg: console_errors.append(msg.text) if msg.type == "error" else None)
            dpage.on("pageerror", lambda err: page_errors.append(str(err)))
            dpage.on("requestfailed", lambda req: failed_requests.append(f"{req.url} ({req.failure})"))

            dpage.goto(url, wait_until="domcontentloaded", timeout=25000)
            dpage.wait_for_timeout(wait_ms)

            # Capture desktop above the fold
            dpage.screenshot(path=str(out_dir / "desktop_fold.png"), full_page=False)

            # Measure DOM & slop signals on desktop
            desktop_metrics = dpage.evaluate(
                r"""() => {
                    const docEl = document.documentElement;
                    const body = document.body;
                    const overflowX = Math.max(0, docEl.scrollWidth - window.innerWidth);
                    const pageH = Math.max(docEl.scrollHeight, body ? body.scrollHeight : 0);

                    const h1 = document.querySelector('h1');
                    const h1Style = h1 ? getComputedStyle(h1) : null;
                    const bodyStyle = body ? getComputedStyle(body) : null;
                    const h1Rect = h1 ? h1.getBoundingClientRect() : null;

                    // Hero focal graphics (svg / canvas inside top 900px)
                    let focalArea = 0;
                    let svgCount = 0;
                    let canvasCount = 0;
                    document.querySelectorAll('svg, canvas').forEach(el => {
                        const r = el.getBoundingClientRect();
                        if (el.tagName.toLowerCase() === 'svg') svgCount++;
                        if (el.tagName.toLowerCase() === 'canvas') canvasCount++;
                        if (r.top < 900 && r.bottom > 0 && r.width >= 160 && r.height >= 120) {
                            focalArea += Math.min(r.width, 1440) * Math.min(r.height, 900);
                        }
                    });

                    // Detect simple equal 3-column grids
                    let threeColGrids = 0;
                    document.querySelectorAll('div, section, ul').forEach(el => {
                        const cs = getComputedStyle(el);
                        if (cs.display === 'grid' && cs.gridTemplateColumns) {
                            const cols = cs.gridTemplateColumns.trim().split(/\s+/);
                            if (cols.length === 3 && el.children.length >= 3) {
                                threeColGrids++;
                            }
                        }
                    });

                    // Basic contrast audit on visible text nodes (skip tiny/decorative)
                    function parseRgb(str) {
                        const m = str && str.match(/rgba?\((\d+),\s*(\d+),\s*(\d+)(?:,\s*([\d.]+))?\)/);
                        if (!m) return null;
                        return { r: +m[1], g: +m[2], b: +m[3], a: m[4] === undefined ? 1 : +m[4] };
                    }
                    function relLum(c) {
                        const f = v => { v /= 255; return v <= 0.03928 ? v / 12.92 : Math.pow((v + 0.055) / 1.055, 2.4); };
                        return 0.2126 * f(c.r) + 0.7152 * f(c.g) + 0.0722 * f(c.b);
                    }
                    function effectiveBg(el) {
                        let cur = el;
                        while (cur) {
                            const c = parseRgb(getComputedStyle(cur).backgroundColor);
                            if (c && c.a > 0.75) return c;
                            cur = cur.parentElement;
                        }
                        return { r: 255, g: 255, b: 255, a: 1 };
                    }
                    const lowContrast = [];
                    const els = Array.from(document.querySelectorAll('h1,h2,h3,h4,p,a,button,span,li,td,th,label'));
                    for (const el of els.slice(0, 260)) {
                        if (el.children.length > 0 && el.tagName !== 'BUTTON' && el.tagName !== 'A') continue;
                        const txt = (el.innerText || '').trim();
                        if (!txt || txt.length > 60) continue;
                        const r = el.getBoundingClientRect();
                        if (r.width < 16 || r.height < 10) continue;
                        const cs = getComputedStyle(el);
                        if (parseFloat(cs.opacity) < 0.6 || cs.visibility === 'hidden' || cs.display === 'none') continue;
                        const fg = parseRgb(cs.color);
                        const bg = effectiveBg(el);
                        if (!fg || !bg || fg.a < 0.6) continue;
                        const l1 = Math.max(relLum(fg), relLum(bg));
                        const l2 = Math.min(relLum(fg), relLum(bg));
                        const ratio = (l1 + 0.05) / (l2 + 0.05);
                        const fs = parseFloat(cs.fontSize) || 14;
                        const need = fs >= 24 ? 3.0 : 4.5;
                        if (ratio < need && lowContrast.length < 10) {
                            lowContrast.push({ tag: el.tagName, text: txt.slice(0, 28), ratio: Number(ratio.toFixed(2)), fontSize: fs });
                        }
                    }

                    // Body bg + backdrop/purple check
                    const bgBody = bodyStyle ? bodyStyle.backgroundColor : '';
                    const usesInterOrRoboto = /inter|roboto/i.test((h1Style?.fontFamily || '') + ' ' + (bodyStyle?.fontFamily || ''));

                    // Image assets health check
                    const imgs = Array.from(document.querySelectorAll('img'));
                    const imgDetails = imgs.map(img => ({
                        src: img.getAttribute('src') || '',
                        complete: img.complete,
                        naturalWidth: img.naturalWidth,
                        naturalHeight: img.naturalHeight,
                        ok: img.complete && img.naturalWidth >= 400
                    }));
                    const brokenImagesCount = imgDetails.filter(i => !i.ok).length;

                    // Chinese orphan heading detector (Range.getClientRects per character)
                    const orphanHeadings = [];
                    document.querySelectorAll('h1, h2').forEach(h => {
                        const txt = (h.innerText || '').trim();
                        if (!txt || h.offsetParent === null) return;
                        const walker = document.createTreeWalker(h, NodeFilter.SHOW_TEXT, null);
                        const lines = [];
                        let node;
                        while ((node = walker.nextNode())) {
                            const val = node.nodeValue || '';
                            for (let i = 0; i < val.length; i++) {
                                const ch = val[i];
                                if (!ch.trim()) continue;
                                const range = document.createRange();
                                range.setStart(node, i);
                                range.setEnd(node, i + 1);
                                const rects = range.getClientRects();
                                if (!rects.length) continue;
                                const top = Math.round(rects[0].top / 6) * 6;
                                let line = lines.find(l => Math.abs(l.top - top) <= 10);
                                if (!line) { line = { top, text: '' }; lines.push(line); }
                                line.text += ch;
                            }
                        }
                        if (lines.length >= 2) {
                            lines.sort((a, b) => a.top - b.top);
                            const lastRaw = lines[lines.length - 1].text.trim();
                            const lastCore = lastRaw.replace(/[。，！？、；：.,!?;:'"”’）)》]/g, '');
                            if (lastCore.length > 0 && lastCore.length <= 2) {
                                orphanHeadings.push({ tag: h.tagName, text: txt.slice(0, 40), lastLine: lastRaw });
                            }
                        }
                    });

                    // Collect clickable mode keywords
                    const buttons = Array.from(document.querySelectorAll('button, [role="tab"]'))
                        .map(b => (b.innerText || '').trim())
                        .filter(Boolean);

                    return {
                        overflowX: Math.round(overflowX),
                        pageHeightPx: Math.round(pageH),
                        heroVisible: !!(h1 && h1Rect && h1Rect.width > 0 && h1Rect.top < 900),
                        h1Text: h1 ? h1.innerText.trim().slice(0, 80) : '',
                        h1Font: h1Style ? h1Style.fontFamily : '',
                        h1Size: h1Style ? h1Style.fontSize : '',
                        bodyFont: bodyStyle ? bodyStyle.fontFamily : '',
                        bodyBg: bgBody,
                        heroFocalGraphicArea: Math.round(focalArea),
                        svgCount,
                        canvasCount,
                        imgCount: imgs.length,
                        brokenImagesCount,
                        imgDetails: imgDetails.slice(0, 12),
                        orphanHeadings,
                        threeColGrids,
                        usesInterOrRoboto,
                        lowContrastSamples: lowContrast,
                        lowContrastCount: lowContrast.length,
                        buttonLabelsSample: buttons.slice(0, 18),
                    };
                }"""
            )

            # Capture editorial band 2 (~22-24% scroll)
            band2_y = dpage.evaluate("() => Math.round(document.documentElement.scrollHeight * 0.22)")
            dpage.evaluate(f"window.scrollTo(0, {int(band2_y)})")
            dpage.wait_for_timeout(400)
            dpage.screenshot(path=str(out_dir / "desktop_band2.png"), full_page=False)

            # Scroll to ~35-42% (try playground section first if present, else 38% height)
            playground_y = dpage.evaluate(
                """() => {
                    const kw = ['playground', '操控', '模式', '剪辑时间轴', '电影调色', 'AI 出图'];
                    const secs = Array.from(document.querySelectorAll('section, main > div'));
                    for (const s of secs) {
                        const t = (s.id + ' ' + (s.innerText || '').slice(0, 300));
                        if (kw.some(k => t.includes(k)) && s.getBoundingClientRect().top > 250) {
                            return Math.max(0, s.getBoundingClientRect().top + window.scrollY - 60);
                        }
                    }
                    return Math.round(document.documentElement.scrollHeight * 0.30);
                }"""
            )
            dpage.evaluate(f"window.scrollTo(0, {int(playground_y)})")
            dpage.wait_for_timeout(450)
            dpage.screenshot(path=str(out_dir / "desktop_mid.png"), full_page=False)

            # Interactive probe: click mode switches and range input
            before_state = dpage.evaluate("() => (document.body.innerText || '').slice(0, 6000)")
            clicked_modes: list[str] = []
            for label in ["电影调色", "AI 出图", "AI 出图参数", "Studio", "工作室版"]:
                loc = dpage.locator("button, [role='tab'], label").filter(has_text=label).first
                try:
                    if loc.count() > 0 and loc.is_visible():
                        loc.click(timeout=1500)
                        dpage.wait_for_timeout(200)
                        clicked_modes.append(label)
                except Exception:
                    pass
            # Adjust first visible range input if any
            range_changed = False
            try:
                rloc = dpage.locator("input[type='range']").first
                if rloc.count() > 0 and rloc.is_visible():
                    val_before = rloc.input_value()
                    rloc.evaluate(
                        """el => {
                            const mn = parseFloat(el.min || '0');
                            const mx = parseFloat(el.max || '100');
                            const target = String(Math.round(mn + (mx - mn) * 0.82));
                            el.value = target;
                            el.dispatchEvent(new Event('input', { bubbles: true }));
                            el.dispatchEvent(new Event('change', { bubbles: true }));
                        }"""
                    )
                    dpage.wait_for_timeout(200)
                    val_after = rloc.input_value()
                    range_changed = val_before != val_after
            except Exception:
                pass
            after_state = dpage.evaluate("() => (document.body.innerText || '').slice(0, 6000)")
            interactive_alive = (before_state != after_state) or range_changed

            # Full page screenshot (capped safely via height check)
            full_h = desktop_metrics["pageHeightPx"]
            if full_h <= 12000:
                dpage.evaluate("window.scrollTo(0, 0)")
                dpage.wait_for_timeout(250)
                dpage.screenshot(path=str(out_dir / "desktop_full.png"), full_page=True)
            dctx.close()

            # Mobile 390x844
            mctx = browser.new_context(viewport={"width": 390, "height": 844}, device_scale_factor=1)
            mpage = mctx.new_page()
            mpage.goto(url, wait_until="domcontentloaded", timeout=25000)
            mpage.wait_for_timeout(wait_ms)
            mpage.screenshot(path=str(out_dir / "mobile_fold.png"), full_page=False)
            mobile_overflow = int(
                mpage.evaluate("() => Math.max(0, document.documentElement.scrollWidth - window.innerWidth)")
            )
            m_mid_y = int(
                mpage.evaluate("() => Math.round(Math.min(document.documentElement.scrollHeight * 0.28, 1200))")
            )
            mpage.evaluate(f"window.scrollTo(0, {m_mid_y})")
            mpage.wait_for_timeout(350)
            mpage.screenshot(path=str(out_dir / "mobile_mid.png"), full_page=False)
            mctx.close()
            browser.close()
    finally:
        server.shutdown()
        server.server_close()

    result = {
        "target_dir": str(target_dir),
        "audited_at": time.strftime("%Y-%m-%dT%H:%M:%S"),
        "console_errors": console_errors,
        "page_errors": page_errors,
        "failed_requests": failed_requests,
        "desktop_horizontal_overflow_px": desktop_metrics["overflowX"],
        "mobile_horizontal_overflow_px": mobile_overflow,
        "page_height_px": desktop_metrics["pageHeightPx"],
        "hero_visible": desktop_metrics["heroVisible"],
        "h1_text": desktop_metrics["h1Text"],
        "h1_font": desktop_metrics["h1Font"],
        "h1_size": desktop_metrics["h1Size"],
        "body_font": desktop_metrics["bodyFont"],
        "body_bg": desktop_metrics["bodyBg"],
        "hero_focal_graphic_area_px2": desktop_metrics["heroFocalGraphicArea"],
        "svg_count": desktop_metrics["svgCount"],
        "canvas_count": desktop_metrics["canvasCount"],
        "img_assets_health": {
            "img_count": desktop_metrics["imgCount"],
            "broken_images_count": desktop_metrics["brokenImagesCount"],
            "details": desktop_metrics["imgDetails"],
        },
        "chinese_orphan_headings": {
            "count": len(desktop_metrics["orphanHeadings"]),
            "items": desktop_metrics["orphanHeadings"],
        },
        "slop_signals": {
            "purple_indigo_hex_hits": purple_hex_hits,
            "purple_indigo_count": len(purple_hex_hits),
            "uses_inter_or_roboto": desktop_metrics["usesInterOrRoboto"],
            "three_col_grid_count": desktop_metrics["threeColGrids"],
        },
        "contrast_warnings": {
            "count": desktop_metrics["lowContrastCount"],
            "samples": desktop_metrics["lowContrastSamples"],
        },
        "interactive_probe": {
            "interactive_alive": interactive_alive,
            "clicked_modes": clicked_modes,
            "range_changed": range_changed,
            "button_labels_sample": desktop_metrics["buttonLabelsSample"],
        },
        "html_bytes": index_path.stat().st_size,
        "screenshots": {
            "desktop_fold": str(out_dir / "desktop_fold.png"),
            "desktop_band2": str(out_dir / "desktop_band2.png") if (out_dir / "desktop_band2.png").exists() else None,
            "desktop_mid": str(out_dir / "desktop_mid.png"),
            "desktop_full": str(out_dir / "desktop_full.png") if (out_dir / "desktop_full.png").exists() else None,
            "mobile_fold": str(out_dir / "mobile_fold.png"),
            "mobile_mid": str(out_dir / "mobile_mid.png"),
        },
    }
    (out_dir / "audit.json").write_text(json.dumps(result, ensure_ascii=False, indent=2), encoding="utf-8")
    return result


def main() -> None:
    parser = argparse.ArgumentParser(description="Playwright visual & interactive audit for frontend skill bench")
    parser.add_argument("--dir", required=True, help="Directory containing index.html")
    parser.add_argument("--out", default=None, help="Output directory for screenshots and audit.json (default: <dir>/audit)")
    parser.add_argument("--wait-ms", type=int, default=900)
    args = parser.parse_args()

    target_dir = Path(args.dir).resolve()
    out_dir = Path(args.out).resolve() if args.out else (target_dir / "audit")
    res = audit_target(target_dir, out_dir, wait_ms=args.wait_ms)
    print(json.dumps({
        "dir": str(target_dir),
        "console_errors": len(res["console_errors"]),
        "page_errors": len(res["page_errors"]),
        "failed_requests": len(res["failed_requests"]),
        "desktop_overflow": res["desktop_horizontal_overflow_px"],
        "mobile_overflow": res["mobile_horizontal_overflow_px"],
        "hero_visible": res["hero_visible"],
        "hero_focal_area": res["hero_focal_graphic_area_px2"],
        "interactive_alive": res["interactive_probe"]["interactive_alive"],
        "purple_hits": res["slop_signals"]["purple_indigo_count"],
        "low_contrast": res["contrast_warnings"]["count"],
        "broken_images": res["img_assets_health"]["broken_images_count"],
        "orphan_headings": res["chinese_orphan_headings"]["count"],
        "html_bytes": res["html_bytes"],
    }, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
