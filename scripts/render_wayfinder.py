#!/usr/bin/env python3
"""Render a Wayfinder Docs HTML file to PDF and optional per-page PNG previews.

Usage:
    python3 render_wayfinder.py \
      --html guide.html \
      --pdf output_v1.pdf \
      --preview-dir ./previews \
      --format Letter \
      --check-overflow
"""

from __future__ import annotations

import argparse
import sys
from pathlib import Path

from playwright.sync_api import sync_playwright

PAGE_SIZES = {
    "Letter": {"width": 816, "height": 1056},  # 8.5in x 11in at 96 CSS px/in
    "A4": {"width": 794, "height": 1123},      # 210mm x 297mm at 96 CSS px/in
}


def render_guide(
    html_path: Path,
    pdf_path: Path,
    preview_dir: Path | None = None,
    page_format: str = "Letter",
    scale: int = 2,
    check_overflow: bool = False,
) -> int:
    html_abs = html_path.resolve()
    pdf_abs = pdf_path.resolve()
    pdf_abs.parent.mkdir(parents=True, exist_ok=True)

    if not html_abs.is_file():
        print(f"ERROR: HTML file not found: {html_abs}", file=sys.stderr)
        return 1

    viewport = PAGE_SIZES[page_format]
    overflow_issues: list[str] = []

    with sync_playwright() as playwright:
        browser = playwright.chromium.launch()
        context = browser.new_context(
            viewport=viewport,
            device_scale_factor=scale,
        )
        page = context.new_page()
        page.goto(html_abs.as_uri(), wait_until="networkidle")

        # Verify zero clipping inside fixed-height .page containers
        page_metrics = page.evaluate(
            """() => Array.from(document.querySelectorAll('.page')).map((el, i) => ({
                index: i + 1,
                scrollHeight: el.scrollHeight,
                clientHeight: el.clientHeight,
                scrollWidth: el.scrollWidth,
                clientWidth: el.clientWidth,
            }))"""
        )

        for m in page_metrics:
            if m["scrollHeight"] > m["clientHeight"] + 2:
                overflow_issues.append(
                    f"Page {m['index']} vertical overflow: "
                    f"scrollHeight={m['scrollHeight']}px > clientHeight={m['clientHeight']}px"
                )
            if m["scrollWidth"] > m["clientWidth"] + 2:
                overflow_issues.append(
                    f"Page {m['index']} horizontal overflow: "
                    f"scrollWidth={m['scrollWidth']}px > clientWidth={m['clientWidth']}px"
                )

        # Render print-exact PDF
        page.pdf(
            path=str(pdf_abs),
            format=page_format,
            print_background=True,
            margin={"top": "0", "bottom": "0", "left": "0", "right": "0"},
        )
        print(f"Rendered PDF: {pdf_abs} ({pdf_abs.stat().st_size:,} bytes, {len(page_metrics)} pages)")

        # Optionally screenshot every .page element for visual QA & carousel previews
        if preview_dir is not None:
            preview_abs = preview_dir.resolve()
            preview_abs.mkdir(parents=True, exist_ok=True)
            page_nodes = page.locator(".page")
            count = page_nodes.count()
            for idx in range(count):
                out_png = preview_abs / f"page_{idx + 1}.png"
                page_nodes.nth(idx).screenshot(path=str(out_png))
                print(f"Saved preview: {out_png}")

        browser.close()

    if overflow_issues:
        print("OVERFLOW WARNINGS:", file=sys.stderr)
        for issue in overflow_issues:
            print(f"  - {issue}", file=sys.stderr)
        if check_overflow:
            return 2

    return 0


def main() -> int:
    parser = argparse.ArgumentParser(description="Render Wayfinder Docs HTML to PDF and PNG previews.")
    parser.add_argument("--html", required=True, type=Path, help="Path to self-contained Wayfinder HTML file")
    parser.add_argument("--pdf", required=True, type=Path, help="Output PDF path")
    parser.add_argument("--preview-dir", type=Path, default=None, help="Directory to write page_N.png previews")
    parser.add_argument("--format", choices=list(PAGE_SIZES.keys()), default="Letter", help="PDF page size")
    parser.add_argument("--scale", type=int, default=2, help="Device scale factor for PNG previews (default: 2)")
    parser.add_argument("--check-overflow", action="store_true", help="Exit non-zero if any .page overflows")
    args = parser.parse_args()

    return render_guide(
        html_path=args.html,
        pdf_path=args.pdf,
        preview_dir=args.preview_dir,
        page_format=args.format,
        scale=args.scale,
        check_overflow=args.check_overflow,
    )


if __name__ == "__main__":
    raise SystemExit(main())
