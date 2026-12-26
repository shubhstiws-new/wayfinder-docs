---
name: wayfinder-docs
description: >-
  Creates ultra-accessible, picture-first, low-text PDF guides and visual
  walkthroughs for any real-world directions — subway, train, bus, transit
  transfers, walking routes, airports, campuses, venues, or everyday step-by-step
  instructions (WCAG AAA contrast, giant bold/caps cues, verified real-world
  photos with on-image callouts, inline SVG icons, and zero walls of text). Use
  whenever the user wants easy-to-follow visual directions, transit/subway/train
  guides with real photos, kid- or elder-friendly walkthroughs, or low-cognitive-load
  annotated PDF documentation.
---

# Wayfinder Docs — Accessible Picture-First Visual Guides

Build print-ready and phone-friendly visual guides for **any real-world
directions or step-by-step journey** — subway transfers, commuter trains, buses,
walking routes, airports, hospitals, campuses, or venue check-ins — that anyone
(a 12-year-old, an older adult, or a tired traveler) can scan in **5 seconds per
page** and match directly to the real world.

## Core Design Rules (Non-Negotiable)

1. **Picture-First, Minimal Text:** Every step page centers on **1–2 large
   real-world photos** (occupying 55–75% of the page) with high-contrast
   floating callout tags. Cut prose aggressively; replace paragraphs with
   **3–7 word bold/ALL-CAPS action phrases**.
2. **Triple-Encoded Accessibility (WCAG AAA):** Never rely on color alone.
   Encode every critical cue using **Color + Shape/Badge + Number/Symbol**
   (e.g., `✓ RIGHT = 11 (GREEN)` vs. `✗ LEFT = 12 (NO!)`). Target ≥ 7:1 text
   contrast.
3. **One Clear Job Per Page:** Fixed US Letter (`8.5in × 11in`, or A4) pages
   with `overflow: hidden` so nothing awkwardly spills across page breaks.
4. **Crisp Inline SVG Icons:** Use clean inline SVG icons instead of relying on
   system emoji fonts (which render inconsistently in headless PDF engines).
5. **Real-World Photo Verification:** Always **visually inspect every fetched
   photo** before embedding it. Reject stock photos, wrong trains/entrances,
   watermarks, or cropped signs. Set `object-position` explicitly when signs
   sit near the top or bottom edge of a photo.
6. **Versioned Deliverables & Visual Previews:** When iterating, always bump
   the output filename (`_v2`, `_v3`, etc.) so viewers never show a cached old
   file, and render per-page PNG previews to visually inspect every page before
   delivering.
7. **Always Verify Final Destination & Give a "Stay On vs. Wait" Rule for
   Short-Turn Trains:** Same platform + same line color + right direction does
   **not** guarantee the train reaches the user's stop. Many subway/rail lines
   run **short-turn trains** that terminate halfway — and **they do NOT always
   alternate 1-for-1** (two or more short-turns can depart back-to-back during
   evening/peak schedules). Every boarding step MUST call out:
   - The **exact destination / terminus** in **English + local script +
     universal station code** (e.g., `MUST SAY: UENO / 上野 / KS01`) — station
     codes stay readable even when overhead LCD screens cycle to another
     language.
   - **Check the next 2–3 departures on the overhead board** (not just the
     train in front of you) + a clear **"STAY ON vs. WAIT" rule**:
     - If a direct train departs in ≤ 10 min → wait for it.
     - If the next 2+ trains are short-turns (or the direct train is 15+ min
       away) → **just board the short-turn!** It goes the right direction for
       zero extra fare; ride to its last stop (everyone exits — impossible to
       miss) and step across the platform onto a frequent full-route train.
8. **Console Readers Against Other/Passing Trains on the Same Track:** Seeing
   a fast express, non-stop train (e.g., airport express/Skyliner), or
   different service roll past or stop on the same track causes panic. Whenever
   express/non-stop or mixed services share a track or platform, add a calm,
   reassuring cue: *"OTHER TRAINS PASS OR SHARE THIS TRACK — NORMAL! STAY
   CALM & WAIT FOR YOUR SIGN."*
9. **Flag Same-Direction Dual-Platform Exceptions:** Passengers naturally
   assume two sides of a platform = two opposite directions. **Terminus and
   airport stations** (e.g., Narita T1 Tracks 2 & 3, SFO BART) break this rule:
   **both platforms depart in the SAME direction** and trains alternate tracks.
   Whenever this exception applies, state it explicitly so the reader isn't
   disoriented (*"BOTH TRACKS GO THE SAME WAY — CHECK OVERHEAD BOARD FOR WHICH
   SIDE BOARDS NEXT"*).
10. **Include Inside-the-Train & Overhead Door-Screen Verification Photos:**
    Confidence shouldn't stop at the platform. Whenever real photos are
    available, include:
    - **An interior photo of the vehicle** (seats, colors, handrails, commuter
      bench vs. reserved seating) so readers feel 100% confident they boarded
      the right train/service.
    - **An overhead door-screen / LCD photo** annotated with what the screen
      **SHOULD** show (line color bar, final terminus + universal station code,
      next stop confirming direction, and your target exit appearing on the
      route strip) vs. what signals a **short-turn trap** (route strip ending
      before your exit stop, even when cycling through non-English languages).
11. **Honest Stop Bars & Station-Number Countdown (Never Hide Intermediate
    Stops!):** First-time riders read a solid `O — O — O` stop bar literally as
    consecutive stops — and panic when the train makes unlisted stops in
    between. Whenever a stop bar summarizes milestones instead of every stop:
    - **Never connect non-consecutive stops with a plain solid line.** Use a
      **dashed/dotted gap labeled with the exact intermediate stop count**
      (e.g., `KS41 ┄┄ 11 STOPS (KS40–KS30) ┄┄ KS29`).
    - Explicitly state the **station-number direction** (*"NUMBERS COUNT DOWN:
      KS42 → KS29 → KS02"* or *"NUMBERS COUNT UP: JY07 → JY20"*) and note that
      Local/Rapid trains stop at more stations than Limited Express trains.
12. **Visual Transfer Bridges for Every Platform / Gate Swap (Never Jump
    Straight to the Next Platform!):** A platform change or operator transfer
    is the single highest-stress moment for a first-time rider. **Never skip
    from "exit Train A" straight to "board Platform B."** For every transfer,
    include a photo-backed step-by-step bridge showing:
    - **Off-platform movement:** Exact floor change (up/down, elevator
      location) and overhead sign color/text to follow.
    - **Gate action:** Real photo of the **Transfer Gate** (distinct from the
      street Exit Gate) with explicit tap instructions (*tap once at transfer
      gate* vs. *tap out here, walk, tap in there*).
    - **Concourse-to-platform path:** Overhead signs/platform numbers passed
      along the corridor and the exact stairs/elevator down or up to the target
      platform.

## Standard Page Architecture

Structure guides using these four reusable page archetypes (see
[references/design-system.md](./references/design-system.md) and
[references/starter-template.html](./references/starter-template.html)):

1. **Page 1 — "The Whole Flow in 5 Seconds" (Cover Summary):**
   - Dark navy header bar with title + key badge (time/date/goal).
   - **3 giant KPI boxes** (e.g., Total Cost, Prep/Balance, Total Time).
   - **3–5 numbered color-coded horizontal step cards** summarizing the entire
     journey at a glance.
   - Single reassurance footer banner (accessibility, luggage/elevators, or key
     safety note).
2. **Middle Pages — Visual Step Pages (1 Major Action Per Page):**
   - Bold top step header (`STEP N` colored pill + giant ALL-CAPS verb title +
     short context badge).
   - **1–2 huge bordered real-world photos** (`3in–5in` tall) with positioned
     high-contrast on-photo tags (`.tag.yellow`, `.tag.green`, `.tag.red`,
     `.tag.blue`).
   - One single-idea `.banner` OR a visual `.stopbar` (station/milestone
     progress line) OR a `.walk-strip` (4-block arrow flow) OR a side-by-side
     **YES (`✓`) vs. NO (`✗`)** split box for error-prone decisions.
3. **Final Page — Backups & Giant "Point-and-Show" Cards:**
   - 1–2 simple fallback options (visual photo + 2-line rule).
   - **Large-print Point-and-Show cards** (17pt+ bold local-language text with
     plain English translation below) so the reader can simply hold up their
     phone screen to staff, drivers, or helpers without speaking.

## Step-by-Step Workflow

### 1. Gather Facts & Constraints
- Collect exact verified details first (names, platform/room numbers, fees,
  accessibility needs such as elevators/wide gates/heavy luggage, local scripts
  and **universal station/line codes** for signage).
- Identify the **top 2–3 confusion traps** (e.g., **short-turn trains on the
  same platform that end early**, wrong direction platform, express vs. local
  surcharge, hidden entrance, double-tap gate) — these MUST become explicit
  `✓ YES` / `✗ NO` annotated photos or callouts.

### 2. Source & Visually Verify Real Photos
- Fetch high-resolution, real-world photos matching what the user will actually
  see (e.g., Wikimedia Commons for transit stations, trains, signs, and
  landmarks; official venue photos for street-level entrances).
- **Mandatory QA:** Inspect every downloaded image before embedding to confirm:
  - It depicts the exact line, vehicle, gate, or storefront (not a similar
    express train or interior lounge).
  - Key signage is legible and won't be covered by `.tag` overlays.
- Base64-encode local images into the HTML (`data:image/jpeg;base64,...`) so the
  HTML is 100% self-contained and renders reliably offline in Playwright.

### 3. Build the Self-Contained HTML
- Start from [references/starter-template.html](./references/starter-template.html)
  and follow the tokens and rules in
  [references/design-system.md](./references/design-system.md).
- Keep body/callout font sizes large:
  - Page titles: `20pt–23pt` (`font-weight: 900`)
  - KPI values: `26pt–28pt`
  - Primary banners & photo tags: `13pt–16pt`
  - Supporting labels: `10.5pt–12.5pt` minimum (never tiny 8pt footnotes)
- Ensure CJK / non-Latin fallback fonts (e.g., `Noto Sans CJK JP`,
  `Noto Sans CJK KR`, `Noto Sans`) are declared in `font-family` when using
  local scripts.

### 4. Render PDF + Per-Page PNG Previews
Run the bundled renderer script (requires Python 3 + `playwright` with Chromium):

```bash
python3 scripts/render_wayfinder.py \
  --html guide.html \
  --pdf My_Guide_v1.pdf \
  --preview-dir ./previews \
  --format Letter
```

Options:
- `--format Letter` (default) or `--format A4`
- `--preview-dir <dir>` renders `page_1.png`, `page_2.png`, ... at crisp 2× DPI
- `--check-overflow` verifies that no `.page` container overflows its fixed
  height and exits non-zero if any content is clipped

### 5. Mandatory Visual QA Pass
Before sharing the guide with the user:
1. Check `--check-overflow` output to ensure zero vertical clipping.
2. **Visually inspect every rendered `page_N.png`** to verify:
   - No `.tag` covers critical real-world text in a photo (adjust tag corner or
     `object-position` if needed).
   - No Japanese/Korean/local characters render as missing boxes (`□`).
   - Every page passes the **5-second squint test**: clear visual hierarchy,
     generous breathing room, and zero walls of text.
3. Share both the versioned PDF and a scannable page-by-page preview (e.g., an
   image carousel) so the user can review immediately without hunting for a
   downloaded file.
