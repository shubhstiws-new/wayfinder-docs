# Changelog

All notable changes to **wayfinder-docs** are documented here following Semantic Versioning (`MAJOR.MINOR.PATCH`).

---

## [1.9.0] — 2026-12-27

### Features
- **Real-World Satellite Route Overview Map (Rule 19):** Every Wayfinder guide now requires an offline stitched real-world satellite overview map (e.g., Esri World Imagery PNG embedded as base64 — zero CDN/CSP loading failures) featuring real terrain/water anchors, N/E/S/W compass rose, triple-encoded numbered badges (`★`, `1`–`N`), dark-halo directional arrows, and dedicated top header + bottom legend bars.

### Improvements
- **Pre-Delivery Accessibility Checklist:** Added a satellite overview map verification check to [`references/design-system.md`](./references/design-system.md).

---

## [1.8.0] — 2026-12-27

### Features
- **Visual Descriptions Before Proper Names & "Back-to / Facing" Anchors (Rule 16):** Describe color, shape, size, and material before naming a local landmark (e.g., *"small bronze dog statue on a stone base (called Hachiko)"*), and anchor the final 30–50 meters using *"put [big landmark] behind your back → walk straight forward"* cues.
- **Active Construction Warnings & "Final 50 Meters" Check (Rule 17):** Explicitly warn about temporary walls/scaffolding where Google Maps pins drift, instruct readers to trust unchanging overhead signs/codes over the blue dot, and prefer recent photos or a 3-shot street → doorway → first-sign strip.
- **Step-1 "Stuck at the Entrance" Card (Rule 18):** Place a compact, bold local-script *"Where is the ticket gate?"* phrase right on Step 1 so travelers don't have to flip to the final page when stuck outside.

### Fixes
- Fixed real-world confusion reported live at Shibuya Station (05:00 AM) where proper-noun-only instructions (*"Hachiko Statue"*) and construction-shifted entrances caused the final 30 meters not to match the Google Maps pin.

---

## [1.7.0] — 2026-12-27

### Features
- **Human Language Guidelines & Zero Cryptic Shorthand (Rule 13):** Bans machine/telegram abbreviations (`6m south`, `TRK 1`, `ARR`, `3 XFER`, `P1`) and naked compass directions as primary navigation. Requires plain everyday words anchored to visible landmarks and turns, plus clean chronological action bullets for companion Markdown/Google Docs instead of verbose prose essays.
- **Clickable Google Maps Walking Links on Every Street Walk (Rule 14):** Requires a live, underlined `google.com/maps/dir/?api=1&...&travelmode=walking` link pinned to the exact station gate or adjacent street landmark for every outdoor walking leg inside both the PDF and companion text docs.
- **Explicit "Four-Part Train Signage" + "Inside vs. Outside Gate" Rule (Rule 15):** Every transit leg must explicitly name **Line + Color**, **Service Type** (`Local` / `Rapid` / `Express`), **Exact Overhead-Sign Heading** (English + local script), and **Platform Number** — and every transfer must explicitly state whether to **stay inside the ticket gates (do not tap out)**, **tap once at a Transfer Gate**, or **tap out, walk [X min] indoors/outside, and tap back in**.

### Improvements
- **Design System & Microcopy Reference:** Added Section 5 (*Human Language & Microcopy Guidelines* with a Robotic vs. Human comparison table and clickable link CSS) and updated the Pre-Delivery Checklist in [`references/design-system.md`](./references/design-system.md) (including checking for overlapping `.tag` pills).
- **Starter Template:** Updated [`references/starter-template.html`](./references/starter-template.html) with tappable underlined link styles and human-language boarding/gate/walking examples.

### Fixes
- Fixed real-world usability friction where terse abbreviations (`walk 6m south`, `TRK 1`, `XFER`), missing walking map links, and omitted train types/overhead-sign headings made directions feel robotic and left travelers guessing which way to walk or whether to exit the ticket gates.

---

## [1.6.0] — 2026-12-26

### Features
- **Visual Transfer Bridges for Every Platform / Gate Swap (Rule 12):** Prohibits jumping directly from "exit Train A" to "board Platform B." Every transfer now requires a photo-backed step-by-step bridge covering: (1) off-platform floor change & sign color to follow, (2) exact transfer gate photo vs. street exit gate with tap instructions (tap once vs. tap out + tap in), and (3) concourse-to-platform signs and elevator/stairs to the next track.

### Improvements
- **Pre-Delivery Accessibility Checklist:** Added a visual transfer-bridge verification check to [`references/design-system.md`](./references/design-system.md).

### Fixes
- Fixed a critical real-world navigation gap during multi-operator transfers (e.g., Keisei `KS02 Nippori` → JR Transfer Gate → JR Yamanote Platform 11) where jumping straight to the destination platform left riders unsure how to navigate between gates and concourses.

---

## [1.5.0] — 2026-12-26

### Features
- **Honest Stop Bars & Station-Number Countdown (Rule 11):** Prohibits drawing a plain solid line between non-consecutive milestone stops (which misleads first-time riders into thinking stops are adjacent). Stop bars must now use a **dashed/dotted gap labeled with the exact intermediate stop count** (e.g., `KS41 ┄┄ 11 STOPS (KS40–KS30) ┄┄ KS29`) and explicitly state whether station numbers **count UP or DOWN** (plus noting that Local/Rapid trains stop at more stations than Limited Express).

### Improvements
- **Pre-Delivery Accessibility Checklist:** Added an honest stop-bar & number-countdown verification check to [`references/design-system.md`](./references/design-system.md).

### Fixes
- Fixed a real-world navigation mismatch where an abbreviated milestone stop bar made a 12-stop segment look like only 1–2 stops, causing confusion when passing unlisted intermediate stations (`KS39`, `KS38`, etc.).

---

## [1.4.0] — 2026-12-26

### Features
- **Back-to-Back Short-Turn Warning & "STAY ON vs. WAIT" Decision Rule (Rule 7):** Explicitly warns that short-turn trains do **not** always alternate 1-for-1 with full-route trains (2+ short-turns can depart back-to-back during evening/peak schedules). Guides now instruct readers to check the **next 2–3 departures** on the overhead board and apply a simple rule: wait if a direct train leaves within ≤ 10 min, otherwise **board the short-turn** (zero extra fare, ride to its last stop where everyone exits, and step across onto a frequent full-route train).

### Improvements
- **Pre-Delivery Accessibility Checklist:** Updated [`references/design-system.md`](./references/design-system.md) to verify back-to-back short-turn coverage and the STAY ON vs. WAIT rule.

### Fixes
- Fixed a real-world boarding trap where getting off a short-turn train expecting the next train to alternate to a full-route train led directly onto a second back-to-back short-turn train.

---

## [1.3.0] — 2026-12-26

### Features
- **Inside-the-Train Interior Photo Verification (Rule 10):** Recommends embedding a real photo of the vehicle's interior (seat style/color, handrails, commuter bench vs. reserved seating) so readers get instant post-boarding confidence that they entered the right train/service.
- **Overhead Door-Screen / LCD Visual Guide (Rule 10):** Recommends annotated photos of the in-car overhead LCD/LED display showing exactly what the screen **SHOULD** display (line color bar, final terminus + universal station code, next stop, and target stop on the route strip) vs. how to spot a mid-route **short-turn trap** even while the screen cycles through non-English languages.

### Improvements
- **Pre-Delivery Accessibility Checklist:** Added an inside-the-train & overhead door-screen verification check to [`references/design-system.md`](./references/design-system.md).

### Fixes
- Closed the post-boarding uncertainty gap where passengers already inside the car couldn't visually confirm from interior cues or the overhead route-map screen whether their train went all the way to their transfer/exit stop.

---

## [1.2.0] — 2026-12-26

### Features
- **Passing & Shared-Track Train Reassurance (Rule 8):** Explicitly normalizes and consoles readers when express, non-stop, or other services (e.g., Skyliner or airport express trains) roll past or share the same track/platform — reducing platform anxiety and preventing accidental boarding.
- **Same-Direction Dual-Platform Exception Callout (Rule 9):** Explicitly flags terminus and airport stations (e.g., Narita T1 Tracks 2 & 3, SFO BART) where **both sides of an island platform depart in the same direction**, counteracting the common assumption that opposite platform sides mean opposite directions.

### Improvements
- **Pre-Delivery Accessibility Checklist:** Added dedicated QA checks in [`references/design-system.md`](./references/design-system.md) for passing/shared-track reassurance and same-direction dual-platform notices.

### Fixes
- Addressed two real-world platform disorientation triggers observed during live transit use: non-stopping express trains appearing on the same track and alternating same-direction departures across dual terminus tracks.

---

## [1.1.0] — 2026-12-26

### Features
- **Short-Turn Train & Terminus Verification Rule:** Every boarding step now requires calling out the exact final destination in **English + local script + universal station code** (e.g., `UENO / 上野 / KS01`) so travelers can verify the train even when overhead LCD screens cycle through non-English languages.
- **Same-Platform Short-Turn Warnings & Recovery:** Added explicit `✗ SKIP` callouts for mid-route short-turn trains sharing the same platform and line color, plus a 1-line calm recovery instruction if the doors already closed.

### Improvements
- **All-Directions Scope:** Broadened skill trigger metadata, instructions, and examples beyond airport arrivals to cover subways, commuter trains, buses, transit transfers, walking routes, campuses, venues, and everyday step-by-step guides.
- **Pre-Delivery Accessibility Checklist:** Added a mandatory short-turn & universal station-code verification check to [`references/design-system.md`](./references/design-system.md).

### Fixes
- Fixed a real-world transit ambiguity where matching platform number and line color alone could still lead a traveler onto a short-turn rapid train terminating before their transfer stop.

---

## [1.0.0] — 2026-12-26

### Features
- Initial release of **`wayfinder-docs`** skill (`SKILL.md`).
- **WCAG AAA Design System (`references/design-system.md`):** High-contrast color tokens (≥ 7:1), triple-encoded accessibility (Color + Shape/Badge + Number/Symbol), typography scale (`14pt–28pt`), and crisp inline SVG icon set.
- **Reusable Starter Template (`references/starter-template.html`):** 3-page layout covering 5-second overview KPIs, annotated real-world photo + YES/NO decision split + stop progress bar, and walk strip + large-print Point-and-Show cards.
- **Playwright Renderer (`scripts/render_wayfinder.py`):** Renders self-contained HTML to print-exact Letter/A4 PDFs, 2× DPI per-page PNG previews, and automated `--check-overflow` validation.
