---
name: wayfinder-docs
description: Creates ultra-accessible, picture-first, low-text PDF guides and visual walkthroughs for any real-world directions — subway, train, bus, transit transfers, walking routes, airports, campuses, venues, or everyday step-by-step instructions (WCAG AAA contrast, giant bold/caps cues, verified real-world photos with on-image callouts, inline SVG icons, and zero walls of text). Use whenever the user wants easy-to-follow visual directions, transit/subway/train guides with real photos, kid- or elder-friendly walkthroughs, or low-cognitive-load annotated PDF documentation.
---
# Wayfinder Docs — Accessible Picture-First Visual Guides

Build print-ready and phone-friendly visual guides for **any real-world
directions or step-by-step journey** — subway transfers, commuter trains, buses,
walking routes, airports, hospitals, campuses, or venue check-ins — that anyone
(a 12-year-old, an older adult, or a tired traveler) can scan in **5 seconds per
page** and match directly to the real world.

## Core Design Rules (Non-Negotiable)

1. **Picture-First, Short Human Language (Never Cryptic Shorthand):** Every
   step page centers on **1–2 large real-world photos** (occupying 55–75% of
   the page) with high-contrast floating callout tags. Cut prose aggressively,
   but keep phrases **warm, plain-English, and human-readable** — never
   compress text into unreadable telegram abbreviations (`6m south`, `TRK 1`,
   `ARR`, `3 XFER`).
2. **Triple-Encoded Accessibility (WCAG AAA):** Never rely on color alone.
   Encode every critical cue using **Color + Shape/Badge + Number/Symbol**
   (e.g., `✓ RIGHT = PLATFORM 11 (GREEN)` vs. `✗ LEFT = PLATFORM 12 (NO!)`).
   Target ≥ 7:1 text contrast.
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
   disoriented (*"BOTH PLATFORMS GO THE SAME WAY — CHECK OVERHEAD BOARD FOR
   WHICH SIDE BOARDS NEXT"*).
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
13. **Human Language Only — Zero Robotic Shorthand or Naked Compass Guesswork:**
    Write like a calm friend walking beside the traveler, not a dispatch code:
    - **Ban cryptic abbreviations:** Write `"6 min"` (not `6m`), `"Platform 1"`
      (not `TRK 1` or `P1`), `"Arrives 07:25"` (not `ARR 07:25`), `"Transfer"`
      (not `XFER`), `"2 hrs 20 min"` (not `2h20m`).
    - **Ban naked compass directions as primary navigation:** Never tell someone
      stepping out of a hotel or station to *"walk 6m south to Gate X"* —
      real people rarely know which way is south. Anchor every walk to
      **visible landmarks + plain turns** (*"walk downhill past Shibuya MODI,
      cross toward the Hachiko Statue, enter the green gate 20 steps behind
      it"*).
    - **Actionable bullets over dense prose:** For companion Markdown / Google
      Docs (and multi-item boxes in the PDF), use short chronological action
      bullets (*Walk + Map Link → Enter/Transfer Gate → Board Line/Platform →
      Get Off*) instead of long narrative paragraphs.
14. **Clickable Google Maps Walking Link on Every Street Walk:** Never leave a
    street-level walk without a tap-to-navigate map link. For every outdoor
    walk (hotel → first station gate, exit → shop/café/trailhead, final exit →
    hotel):
    - Embed a live clickable walking URL
      (`https://www.google.com/maps/dir/?api=1&origin=...&destination=...&travelmode=walking`)
      directly inside the PDF banner/tag (styled with a clear underline so phone
      readers immediately recognize it is tappable) and in any companion doc.
    - Pin the **exact station entrance or adjacent street landmark** (e.g.,
      `"Hachiko Statue"` right outside JR Hachiko Gate) rather than a vague
      station polygon or city block.
15. **Explicit "Four-Part Train Signage" + "Inside vs. Outside Gate" Rule on
    Every Transit Leg:** Never assume the reader knows how to spot the right
    train or whether two lines share a fare zone.
    - Every boarding step MUST explicitly name all **4 overhead-sign cues**:
      1. **Line Name + Color** (e.g., `JR Yamanote Line — Light Green (JY)`),
      2. **Service / Train Type** (`Local` / `Rapid` / `Express` / `Limited
         Express` + local script like `普通` / `快速` / `急行`),
      3. **Exact Heading / Direction on overhead signs** (English + local
         script, e.g., `Heading toward "Shinjuku / Ikebukuro" (新宿・池袋方面)`),
      4. **Platform Number** (e.g., `Platform 1 (1番線)`).
    - Every transfer MUST state explicitly in plain English what happens at the
      ticket gates:
      - **Stay inside:** `"STAY INSIDE THE TICKET GATES (do NOT tap your card
        out)"`, OR
      - **Transfer gate:** `"Tap your card ONCE at the Transfer Gate (skip the
        street exit)"`, OR
      - **Outside-gate swap:** `"TAP OUT at Gate A, walk 2 min indoors/outside
        following [Color/Sign], and TAP IN at Gate B"`.
16. **Describe What the Eye Sees Before Proper Names + "Back-to / Facing"
    Anchors:** Travelers rarely know what a local proper noun looks like (e.g.,
    "Hachiko Statue" means nothing unless you already know Hachiko is a small
    bronze dog).
    - **Visual description first:** Describe **color, shape, size, and
      material** *before* the name — e.g., *"small bronze dog statue on a stone
      base (called Hachiko)"* instead of *"Hachiko Statue."*
    - **"Back-to / Facing" final-turn anchor:** For the last 30–50 meters,
      anchor the turn to something huge and unmistakable (*"Put the giant
      crosswalk and TV screens behind your back → walk straight forward 20 steps
      under the covered roof"*).
17. **Active Construction Warnings, Drifting Map Pins & "Final 50 Meters"
    Check:** Major stations (e.g., Shibuya, Shinjuku) constantly shift
    temporary walls and detours, causing Google Maps pins to point at an old
    doorway or the middle of the building.
    - **Flag construction zones explicitly:** Warn readers to expect white
      temporary walls/scaffolding and to **trust the unchanging overhead line
      code & sign** (e.g., glowing green `JR` + `JY`) over the blue map dot.
    - **Prefer recent photos** showing current scaffolding/temporary overhangs
      when available, and where practical use a **3-shot "Final 50 Meters"
      strip**: (1) street/crosswalk view, (2) exact doorway/overhang, (3) first
      sign seen inside the gate.
18. **Put a "Stuck at the Entrance" Card Right on Step 1:** Don't bury local
    help phrases solely on the last page. Include a compact, bold local-script
    question right on **Step 1** (e.g., `JR山手線の改札はどこですか？` — *Where
    is the JR Yamanote Line ticket gate?*) so a stuck traveler can show their
    screen immediately without flipping to the back.
19. **Always Include a Real-World Satellite Route Overview Map (Never Pure
    Abstract Diagrams):** Following step-by-step instructions blindly makes
    travelers lose their sense of direction. Every Wayfinder guide MUST include
    a **real-world satellite overview map** (stitched offline from real imagery
    such as Esri World Imagery tiles and embedded as a base64 PNG so it loads
    reliably offline with zero external CDN/CSP blocks):
    - **Real terrain & city anchors:** Show recognizable physical geography
      (mountains, rivers, bays, parks, urban grid) + a clear **N/E/S/W compass
      rose** so readers immediately understand where they are heading.
    - **WCAG AAA route overlay:** Use **numbered badges (`★`, `1`–`N`)**,
      high-contrast colored route lines with **dark halos**, and **directional
      arrowheads** showing outbound vs. return movement.
    - **Dedicated header & legend bars:** Keep the top title bar and bottom
      line/transfer legend bar outside the map terrain so zero labels collide
      with the route.

## Standard Page Architecture

Structure guides using these reusable archetypes (see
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

## Companion Text Guides (Markdown / Google Docs)

When producing a text guide alongside a Wayfinder PDF, follow the exact same
human-language bullet pattern instead of dense paragraphs or terse shorthand:

- **Walk (~6 min):** `[Open Walking Map]` + plain landmark cue (*"walk downhill
  past Shibuya MODI, cross toward Hachiko Statue, enter the green gate 20 steps
  behind it"* — never *"walk 6m south"*).
- **Gate / Transfer:** State explicitly whether to **stay inside the ticket
  gates (do not tap out)**, **tap once at a Transfer Gate**, or **tap out, walk
  [X min] indoors/outside following [Sign/Color], and tap back in**.
- **Board:** **Line Name + Color · Local / Rapid / Express · Platform # ·
  Heading toward "[Overhead Sign Text]" (Local Script)**.
- **Get off:** **Stop Name (Station Code) · Exact Exit Name**.

## Step-by-Step Workflow

### 1. Gather Facts & Constraints
- Collect exact verified details first: line names + colors, **service type**
  (`Local` / `Rapid` / `Express`), **exact overhead-sign headings** (English +
  local script), **platform numbers**, exact gate/transfer rules (inside vs.
  outside ticket gates), fees, accessibility needs (elevators/wide gates/heavy
  luggage), and **universal station/line codes**.
- Prepare a **Google Maps walking URL**
  (`https://www.google.com/maps/dir/?api=1&origin=...&destination=...&travelmode=walking`)
  pinned to the exact entrance or adjacent street landmark for every outdoor
  walking segment.
- Identify the **top 2–3 confusion traps** (e.g., **short-turn trains on the
  same platform that end early**, wrong direction platform, express vs. local
  skip-stop or surcharge, hidden entrance, double-tap gate) — these MUST become
  explicit `✓ YES` / `✗ NO` annotated photos or callouts.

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
  and follow the tokens, language guidelines, and rules in
  [references/design-system.md](./references/design-system.md).
- Style clickable Google Maps walking links inside `.banner` and `.tag` with
  high-contrast underlines (`text-decoration: underline; text-underline-offset:
  2px;`) so phone users immediately spot tappable maps.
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

### 5. Mandatory Visual & Language QA Pass
Before sharing the guide with the user:
1. Check `--check-overflow` output to ensure zero vertical clipping.
2. **Visually inspect every rendered `page_N.png`** to verify:
   - No `.tag` covers critical real-world signage **or overlaps a neighboring
     `.tag`** (adjust tag corner, width, or `object-position` if needed).
   - No Japanese/Korean/local characters render as missing boxes (`□`).
   - Every page passes the **5-second squint test**: clear visual hierarchy,
     generous breathing room, and zero walls of text.
3. **Human-Language Sanity Check:** Scan every page (and any companion doc) to
   confirm zero robotic shorthand (`6m south`, `TRK`, `ARR`, `XFER`), clickable
   Google Maps links on every street walk, all 4 train-signage cues on every
   boarding step, and explicit inside-gate vs. exit-and-walk transfer rules.
4. Share both the versioned PDF and a scannable page-by-page preview (e.g., an
   image carousel) so the user can review immediately without hunting for a
   downloaded file.