---
name: pulsar-screen-audit
description: Capture UI screens across viewports, platforms, and states, then build an interactive HTML gallery with numbered callout markers, leader lines, and a clickable legend. Read-only; never edit product code.
---

# Pulsar Screen Audit

Audit an app's UI by capturing real screens and producing a self-contained interactive HTML gallery where every visible control or state is numbered and cross-referenced. This is a read-only audit; never modify product source code.

## Boundaries

- Preserve the user's checkout and uncommitted work. Use disposable or isolated sample data when realistic populated states are needed.
- Store screenshots, scripts, and generated HTML outside the source tree (e.g., `/tmp/<audit-name>/`).
- Report unavailable platforms, viewports, or states as blockers instead of fabricating screenshots.

## Capture screens and coordinates

1. Cover the requested flows, screens, platforms (web, desktop, mobile), viewports (desktop, compact, tablet, phone), and key states (populated, empty, open dialogs/menus, validation/error).
2. Save each screenshot alongside measured element bounding boxes (`[box=x,y,w,h]` from accessibility snapshots or `getBoundingClientRect()`). Divide physical image dimensions by device pixel ratio when converting Retina screenshots to CSS coordinates.
3. Wait for fonts, images, and transitions to settle before capturing. Label shared shell controls once or consistently across screens.

## Build the interactive gallery

Generate a single self-contained HTML file (base64-embed PNGs so it opens anywhere) with:

- **Screen tabs** (`A`, `B`, `C`, ...) and a **Markers on/off** toggle button (`aria-pressed`).
- **Stage & overlay** per screen: title, label count, brief context note (viewport, platform, state), and a responsive screenshot container (`aspect-ratio: width/height`).
- **Measured callouts**: for each element, place a leader line (`.leader` dot + rotated line) from the element's measured anchor point to a collision-avoided numbered badge (`.marker`, e.g., `01`, `02`, positioned in `%` of CSS width/height).
- **Grouped legend**: categorized sections (`<h3>Group</h3>`) listing clickable rows with `ID` (`A01`, `A02`), concise label, and optional `<small>` note for behavior, destination, or defect.
- **Bidirectional selection**: clicking a marker or legend row toggles active styling on both the marker and its leader line, updates a live status readout (`ID · label — detail`), re-enables markers if hidden, and scrolls the marker into view.

## Verify and present

1. Open the generated HTML and verify tab switching, the markers toggle, marker/legend selection, and that callouts are legible and not clipped.
2. In T3 Code, render the gallery inline with `html_preview` and `html_render`. Always provide a clickable link to the full-size HTML file.
3. Summarize findings by screen/platform using callout IDs (e.g., **A11**), and list any untested states or blockers.
