# Wayfinder Docs (`v1.8.0`)

**An Agent Skill for creating ultra-accessible, picture-first, plain-English PDF guides for any real-world directions — subways, trains, buses, transfers, walking routes, airports, campuses, and everyday walkthroughs.**

Designed for commuters, travelers, kids, older adults, or anyone who needs to match a document directly to real-world signs, platforms, exits, and landmarks in **5 seconds per page** — in warm human language, with zero walls of text and zero robotic shorthand.

> See [CHANGELOG.md](./CHANGELOG.md) for full release notes (`1.8.0`).

---

## What Makes a Wayfinder Doc?

- **Picture-First, Human Language (Zero Cryptic Shorthand):** 1–2 giant real-world photos per page with plain-English action cues — never cryptic abbreviations (`6m south`, `TRK 1`, `XFER`) or naked compass directions.
- **Clickable Google Maps Walking Links & Four-Part Train Signage:** Every outdoor walk includes a tappable walking map pinned to the exact entrance, every train leg names **Line + Color + Local/Rapid/Express + Overhead Heading + Platform #**, and every transfer states **stay inside gates** vs. **tap out & walk**.
- **WCAG AAA Triple-Encoded Accessibility:** Never relies on color alone — combines **Color + Shape/Badge + Number/Symbol** with ≥ 7:1 contrast and heavy bold/ALL-CAPS headlines (`14pt–28pt`).
- **5-Second Cover Summary:** Page 1 delivers the whole journey at a glance with 3 giant KPI boxes and 3–5 color-coded numbered step cards.
- **Error-Proof Decision Splits & Stop Bars:** Side-by-side `✓ YES` vs. `✗ NO` cards for confusing forks, plus honest visual milestone progress bars that flag intermediate stop counts, exact exit, and overshoot stop.
- **Large-Print Point-and-Show Cards:** Final page includes giant bold local-language cards so you can simply hold up your phone screen to staff or drivers.
- **Built-In Visual QA Pipeline:** Includes a Playwright renderer that outputs print-exact US Letter / A4 PDFs, 2× DPI PNG page previews, and automated page-overflow detection.

---

## Repository Structure

```text
wayfinder-docs/
├── SKILL.md                       # Main Agent Skill instructions
├── references/
│   ├── design-system.md           # WCAG AAA color tokens, typography scale, SVG icons & QA checklist
│   └── starter-template.html      # Ready-to-adapt 3-page starter template
├── scripts/
│   └── render_wayfinder.py        # Playwright HTML → PDF + PNG preview + overflow checker
├── README.md
└── LICENSE
```

---

## Installation

### Antigravity / Agent Workspaces

Clone or copy this folder into your workspace or global skills directory:

```bash
# Project-level skill
mkdir -p .agents/skills
git clone https://github.com/shubhstiws-new/wayfinder-docs.git .agents/skills/wayfinder-docs

# Or global skill (available across all workspaces)
mkdir -p ~/.gemini/config/skills
git clone https://github.com/shubhstiws-new/wayfinder-docs.git ~/.gemini/config/skills/wayfinder-docs
```

### Dependencies for Rendering PDFs

```bash
pip install playwright
playwright install chromium
```

### Quick Test Render

```bash
python3 scripts/render_wayfinder.py \
  --html references/starter-template.html \
  --pdf /tmp/wayfinder_sample.pdf \
  --preview-dir /tmp/wayfinder_previews \
  --format Letter \
  --check-overflow
```

---

## Example Prompts

- *"Using `wayfinder-docs`, create a visual subway transfer guide from Penn Station to Brooklyn with real photos of the platforms, exits, and line colors."*
- *"Make a `wayfinder-docs` commuter rail + bus guide from Kyoto Station to Arashiyama with giant bold directions and show-to-staff cards."*
- *"Turn these hospital campus & parking directions into a `wayfinder-docs` PDF an older parent can scan easily on their phone."*
- *"Create a `wayfinder-docs` walking & metro guide from my hotel to the conference center using elevator-first routes."*

---

## License

MIT — see [LICENSE](./LICENSE).
