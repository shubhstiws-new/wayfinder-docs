# Wayfinder Docs

**An Agent Skill for creating ultra-accessible, picture-first, low-text PDF guides modeled on airport wayfinding signage.**

Designed for travelers, kids, older adults, or anyone who needs to match a document directly to the real world in **5 seconds per page** — with zero walls of text.

---

## What Makes a Wayfinder Doc?

- **Picture-First, Minimal Text:** 1–2 giant real-world photos per page with high-contrast floating callout tags (`✓ YES` / `✗ NO` / `↓ WALK HERE`).
- **WCAG AAA Triple-Encoded Accessibility:** Never relies on color alone — combines **Color + Shape/Badge + Number/Symbol** with ≥ 7:1 contrast and heavy bold/ALL-CAPS headlines (`14pt–28pt`).
- **5-Second Cover Summary:** Page 1 delivers the whole journey at a glance with 3 giant KPI boxes and 3–5 color-coded numbered step cards.
- **Error-Proof Decision Splits & Stop Bars:** Side-by-side `✓ YES` vs. `✗ NO` cards for confusing forks, plus visual milestone progress bars that flag the exact exit and overshoot stop.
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
git clone https://github.com/<your-username>/wayfinder-docs.git .agents/skills/wayfinder-docs

# Or global skill (available across all workspaces)
mkdir -p ~/.gemini/config/skills
git clone https://github.com/<your-username>/wayfinder-docs.git ~/.gemini/config/skills/wayfinder-docs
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

- *"Using `wayfinder-docs`, create a visual train guide from Haneda Airport to Shinjuku with real photos of the platforms and signs."*
- *"Turn these Wi-Fi router setup instructions into a `wayfinder-docs` PDF my grandparents can follow easily."*
- *"Make a `wayfinder-docs` museum arrival and parking guide with giant bold directions and show-to-staff cards."*

---

## License

MIT — see [LICENSE](./LICENSE).
