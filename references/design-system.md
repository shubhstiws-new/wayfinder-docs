# Wayfinder Docs Design System Reference

Use these exact visual tokens, component patterns, and accessibility standards
when building a Wayfinder guide.

---

## 1. WCAG AAA High-Contrast Color Tokens

Every foreground/background pairing below meets or exceeds **WCAG AAA (≥ 7:1)**
or large-text AAA contrast and stays legible on dim phone screens and printouts.

| Token Class | Background | Text Color | Recommended Meaning |
| :--- | :--- | :--- | :--- |
| `.c-navy` | `#0b1e3b` | `#ffffff` | Cover header, neutral anchor step, primary frame |
| `.c-blue` | `#0052a3` | `#ffffff` | Primary line/track, main action step |
| `.c-green` | `#15803d` | `#ffffff` | `✓ YES` / GO / correct platform / success |
| `.c-lime` | `#3f6212` | `#ffffff` | Secondary green transit line (darker AAA fill) |
| `.c-teal` | `#0f766e` | `#ffffff` | Arrival, destination, check-in, hotel/venue |
| `.c-red` | `#b91c1c` | `#ffffff` | `✗ NO` / STOP / wrong platform / avoid |
| `.c-orange` | `#c2410c` | `#ffffff` | Alternate route, caution, express branch |
| `.c-yellow` | `#facc15` | `#090d16` | High-attention pointer tag on dark photos |

### Soft Tinted Banner Fills (Always Paired with Thick `3.5px` Dark Border)
- **Blue Banner:** bg `#dbeafe`, border `#0052a3`, text `#0b2559`
- **Green Banner:** bg `#dcfce7`, border `#15803d`, text `#052e16`
- **Red Banner:** bg `#fee2e2`, border `#b91c1c`, text `#7f1d1d`
- **Teal Banner:** bg `#ccfbf1`, border `#0f766e`, text `#042f2e`
- **Yellow Banner:** bg `#fef9c3`, border `#a16207`, text `#422006`

---

## 2. Typography & Spacing Scale

- **Font Stack:** `"Inter", "Segoe UI", "Noto Sans CJK JP", "Noto Sans CJK KR", "Noto Sans", sans-serif`
- **Body Text Ink:** `#090d16` (near-black) on `#ffffff` pure white page canvas.
- **Hierarchy (Print Points):**
  - Cover Title: `23pt`, weight `900`, tight tracking `-0.3px`
  - KPI Big Number: `28pt`, weight `900`, line-height `1.05`
  - Step Header Title (`h1`): `20pt`, weight `900`, ALL CAPS
  - Step Number Pill: `16pt`, weight `900`
  - Single-Idea Action Banner: `14pt–16pt`, weight `900`
  - On-Photo Callout Tag (`.tag`): `13pt–15pt`, weight `900`, `3px` white border + drop shadow
  - Point-and-Show Local Script (`.jp` / `.local`): `17pt+`, weight `900`
  - Minimum Label / Footer Size: `10pt–11pt`, weight `800–900` (never light/thin weights!)
- **Page Box (US Letter):** `width: 8.5in; height: 11in; padding: 0.4in 0.42in 0.36in 0.42in; display: flex; flex-direction: column; gap: 14px; overflow: hidden;`
- **Print Color Fidelity:** Always set `-webkit-print-color-adjust: exact !important; print-color-adjust: exact !important;` on `*`.

---

## 3. Core Visual Components

1. **`.big-photo` + `.tag` (Annotated Real-World Photo):**
   - Full-width container with `4px` colored border and `16px` rounded corners.
   - Typical height: `4.5in–5.0in` for a single hero photo page; `2.8in–3.7in`
     each when stacking 2 photos on one page.
   - Place at most **2–3 `.tag` pills per photo** in open corners so the
     underlying signage stays unobstructed.
   - Use `style="object-position: center top;"` (or `center 60%`) whenever
     overhead station signs or storefront logos sit near an image edge.
2. **`.kpi-row` (3 Giant Stat Boxes):**
   - 3-column grid on Page 1 showing the three numbers the reader cares about
     most (e.g., Cost, Prep/Balance, Total Time).
3. **`.big-step` (Numbered Color Journey Cards):**
   - `76px` circular step number + bold headline/subline + right-aligned dark
     badge (duration/cost/ID). Limit to 3–5 steps on Page 1.
4. **`.stopbar` (Milestone / Station Progress Line):**
   - Horizontal connected dot line with `5–6` key stops/milestones:
     - Normal stops: white dot, colored border
     - Target stop (`.goal`): enlarged solid green dot + `★` label
     - Overshoot warning (`.bad`): light red dot + `✗ Too Far!`
5. **`.g2` GO vs. STOP Split:**
   - Left box `.banner.green` (`✓ YES: ...`) next to right box `.banner.red`
     (`✗ NO! DO NOT ...`). Ideal for platform forks, direction choices, or
     critical safety checks.
6. **`.walk-strip` (4-Block Arrow Flow):**
   - Four short colored landmark blocks separated by `→` arrows for short
     walking directions or 4-step physical sequences.
7. **`.jcard` (Large-Print Point-and-Show Cards):**
   - High-contrast bordered cards with an uppercase label, `17pt+` bold phrase
     in the local language (or big clear request), and plain English subtitle.

---

## 4. Inline SVG Icon Set

Always embed crisp inline SVGs (`class="ico"`, `width: 1.05em; height: 1.05em; vertical-align: -0.18em; fill: currentColor;`) instead of emojis:

```html
<!-- Check (YES) -->
<svg class="ico" viewBox="0 0 24 24" fill="currentColor"><path d="M12 2C6.48 2 2 6.48 2 12s4.48 10 10 10 10-4.48 10-10S17.52 2 12 2zm-2 15l-5-5 1.41-1.41L10 14.17l7.59-7.59L19 8l-9 9z"/></svg>

<!-- Stop / Cross (NO) -->
<svg class="ico" viewBox="0 0 24 24" fill="currentColor"><path d="M12 2C6.47 2 2 6.47 2 12s4.47 10 10 10 10-4.47 10-10S17.53 2 12 2zm5 13.59L15.59 17 12 13.41 8.41 17 7 15.59 10.59 12 7 8.41 8.41 7 12 10.59 15.59 7 17 8.41 13.41 12 17 15.59z"/></svg>

<!-- Train -->
<svg class="ico" viewBox="0 0 24 24" fill="currentColor"><path d="M12 2c-4 0-8 .5-8 4v9.5C4 17.43 5.57 19 7.5 19L6 20.5v.5h12v-.5L16.5 19c1.93 0 3.5-1.57 3.5-3.5V6c0-3.5-4-4-8-4zM7.5 17c-.83 0-1.5-.67-1.5-1.5S6.67 14 7.5 14s1.5.67 1.5 1.5S8.33 17 7.5 17zm3.5-6H6V6h5v5zm5.5 6c-.83 0-1.5-.67-1.5-1.5s.67-1.5 1.5-1.5 1.5.67 1.5 1.5-.67 1.5-1.5 1.5zm1.5-6h-5V6h5v5z"/></svg>

<!-- Elevator / Lift -->
<svg class="ico" viewBox="0 0 24 24" fill="currentColor"><path d="M19 3H5c-1.1 0-2 .9-2 2v14c0 1.1.9 2 2 2h14c1.1 0 2-.9 2-2V5c0-1.1-.9-2-2-2zm-8.5 14H8v-4H6.5V9.5c0-.83.67-1.5 1.5-1.5h2c.83 0 1.5.67 1.5 1.5V13H10v4h.5zm-1.5-10a1.25 1.25 0 1 1 0-2.5 1.25 1.25 0 0 1 0 2.5zm7 6l-2.5 3-2.5-3h5zm-5-2l2.5-3 2.5 3h-5z"/></svg>

<!-- Walk -->
<svg class="ico" viewBox="0 0 24 24" fill="currentColor"><path d="M13.5 5.5c1.1 0 2-.9 2-2s-.9-2-2-2-2 .9-2 2 .9 2 2 2zM9.8 8.9L7 23h2.1l1.8-8 2.1 2v6h2v-7.5l-2.1-2 .6-3C14.8 12 16.8 13 19 13v-2c-1.9 0-3.5-1-4.3-2.4l-1-1.6c-.4-.6-1-1-1.7-1-.3 0-.5.1-.8.1L6 8.3V13h2V9.6l1.8-.7z"/></svg>

<!-- Phone / Tap -->
<svg class="ico" viewBox="0 0 24 24" fill="currentColor"><path d="M17 1.01L7 1c-1.1 0-2 .9-2 2v18c0 1.1.9 2 2 2h10c1.1 0 2-.9 2-2V3c0-1.1-.9-1.99-2-1.99zM17 19H7V5h10v14z"/></svg>

<!-- Luggage / Bag -->
<svg class="ico" viewBox="0 0 24 24" fill="currentColor"><path d="M17 6h-2V3c0-.55-.45-1-1-1h-4c-.55 0-1 .45-1 1v3H7c-1.1 0-2 .9-2 2v11c0 1.1.9 2 2 2 0 .55.45 1 1 1s1-.45 1-1h6c0 .55.45 1 1 1s1-.45 1-1c1.1 0 2-.9 2-2V8c0-1.1-.9-2-2-2zM10.5 3.5h3V6h-3V3.5z"/></svg>

<!-- Wi-Fi -->
<svg class="ico" viewBox="0 0 24 24" fill="currentColor"><path d="M1 9l2 2c4.97-4.97 13.03-4.97 18 0l2-2C16.93 2.93 7.08 2.93 1 9zm8 8l3 3 3-3a4.237 4.237 0 0 0-6 0zm-4-4l2 2a7.074 7.074 0 0 1 10 0l2-2C15.14 9.14 8.87 9.14 5 13z"/></svg>

<!-- Hotel / Bed -->
<svg class="ico" viewBox="0 0 24 24" fill="currentColor"><path d="M7 13c1.66 0 3-1.34 3-3S8.66 7 7 7s-3 1.34-3 3 1.34 3 3 3zm12-6h-8v7H3V5H1v15h2v-3h18v3h2v-9c0-2.21-1.79-4-4-4z"/></svg>

<!-- Taxi / Car -->
<svg class="ico" viewBox="0 0 24 24" fill="currentColor"><path d="M18.92 6.01C18.72 5.42 18.16 5 17.5 5H15V3H9v2H6.5c-.66 0-1.21.42-1.42 1.01L3 12v8c0 .55.45 1 1 1h1c.55 0 1-.45 1-1v-1h12v1c0 .55.45 1 1 1h1c.55 0 1-.45 1-1v-8l-2.08-5.99zM6.5 16c-.83 0-1.5-.67-1.5-1.5S5.67 13 6.5 13s1.5.67 1.5 1.5S7.33 16 6.5 16zm11 0c-.83 0-1.5-.67-1.5-1.5s.67-1.5 1.5-1.5 1.5.67 1.5 1.5-.67 1.5-1.5 1.5zM5 11l1.5-4.5h11L19 11H5z"/></svg>
```

---

## 5. Human Language & Microcopy Guidelines

Short does **not** mean robotic. Every banner, tag, and companion bullet must
sound like a calm friend giving real-world cues — never a dispatch console.

| Avoid (Robotic / Cryptic) | Write Instead (Human / Scannable) |
| :--- | :--- |
| `WALK 6M SOUTH TO HACHIKO GATE` | `WALK 6 MIN PAST MODI → HACHIKO STATUE → GREEN GATE` + clickable Google Maps link |
| `TRK 1 • ARR 05:22 • 3 XFER` | `Platform 1 • Arrives 05:22 • 3 Easy Transfers` |
| `BOARD JY TO SHINJUKU` | `JR Yamanote Line (Light Green JY) • Local • Platform 1 • Heading toward "Shinjuku / Ikebukuro"` |
| `TRANSFER TO NAMBOKU LINE` | `TAP SUICA OUT at JR Akasaka Gate → walk 2 min indoors following Emerald Green (N) → TAP IN at Metro Gate` |
| `TRANSFER AT TACHIKAWA` | `STAY INSIDE JR TICKET GATES (do NOT tap out) → walk to Platform 5` |

### Clickable Walking Link Styling
Style all walking map links (`https://www.google.com/maps/dir/?api=1&origin=...&destination=...&travelmode=walking`)
inside `.banner` and `.tag` so readers immediately see they are tappable on mobile:

```css
.banner a { color: inherit; text-decoration: underline; text-underline-offset: 2px; }
.tag a { color: inherit; text-decoration: underline; text-underline-offset: 2px; }
```

---

## 6. Pre-Delivery Accessibility & Clarity Checklist

- [ ] **Word count per page:** Can a tired reader absorb the page in ≤ 5 seconds?
- [ ] **Plain human language:** Zero cryptic abbreviations (`6m`, `TRK`, `ARR`,
      `XFER`, `P1`) and zero naked compass directions (`walk south`) without a
      visible landmark cue.
- [ ] **Clickable walking maps:** Every outdoor street walk includes a live,
      underlined Google Maps walking link pinned to the exact gate or adjacent
      landmark (both in the PDF and any companion Markdown/Google Doc).
- [ ] **Four-part train signage:** Every transit boarding step names **Line +
      Color**, **Service Type (`Local` / `Rapid` / `Express`)**, **Exact
      Overhead Heading** (English + local script), and **Platform Number**.
- [ ] **Explicit gate action at every transfer:** Clearly states **STAY INSIDE
      GATES (do NOT tap out)** vs. **Tap ONCE at Transfer Gate** vs. **TAP OUT,
      walk [X min] indoors/outside, and TAP IN**.
- [ ] **Visual-first descriptions & "back-to / facing" anchors:** Describe
      color, shape, size, and material *before* local proper names (e.g., *"small
      bronze dog statue on a stone base"*), and anchor the last 30–50m with a
      clear back-to/facing landmark cue.
- [ ] **Construction & pin-drift check + Step-1 entrance card:** Warn when a
      station has active construction/scaffolding where Google Maps pins drift,
      anchor on unchanging overhead signs, and place a bold local-script
      *"Where is the gate?"* card directly on Step 1.
- [ ] **Real-world satellite overview map:** Include an offline stitched
      satellite route map (e.g., Esri World Imagery PNG embedded as base64)
      with real terrain/water anchors, N/E/S/W compass rose, numbered badges
      (`★`, `1`–`N`), dark-halo directional arrows, and dedicated top header +
      bottom legend bars.
- [ ] **No color-only instructions:** Every color cue also states a number,
      label, or `✓`/`✗` icon.
- [ ] **Short-turn & terminus check:** Every boarding page states the exact
      final destination in English + local script + **station code** (legible
      even when in-car LCDs cycle languages), warns that **short-turn trains
      can run back-to-back** (don't assume 1-for-1 alternating), and gives a
      clear **STAY ON vs. WAIT** rule based on the next 2–3 departures.
- [ ] **Passing/shared-track reassurance:** If express, non-stop, or other
      services pass through or share the same track, include a calm 1-line note
      normalizing it so the reader does not panic.
- [ ] **Same-direction dual-platform callout:** At terminus/airport stations
      where both platform sides depart in the same direction (e.g., Narita T1
      Tracks 2 & 3, SFO BART), explicitly state this exception to prevent
      directional disorientation.
- [ ] **Inside-the-train & door-screen check:** Where available, include an
      interior vehicle photo and an annotated overhead LCD/route-map photo
      showing what the screen **should** look like (line color, terminus code,
      target stop visible on the strip) vs. a mid-route short-turn screen.
- [ ] **Honest stop bars & number countdown:** Never connect non-consecutive
      stops with a plain solid line as if adjacent. Label skipped segments with
      the exact stop count (e.g., `┄ 11 stops ┄`) and state whether station
      numbers count **up** or **down** (noting Local/Rapid vs. Express stops).
- [ ] **Visual transfer bridges:** Every platform change or gate swap includes
      step-by-step photos and cues for leaving the arrival platform, tapping
      the exact transfer gate (vs. street exit), and following concourse signs
      to the next platform.
- [ ] **Real-world photo accuracy & zero tag collisions:** Every photo visually
      inspected; zero mismatched stock images, blocked signs, or overlapping
      `.tag` pills.
- [ ] **Zero overflow:** `render_wayfinder.py --check-overflow` passes cleanly.
- [ ] **Offline ready:** Images embedded as base64 data URIs; works offline on
      a phone in airplane mode.
- [ ] **Preview delivered:** Rendered `page_N.png` files inspected and shared
      alongside the versioned PDF.
