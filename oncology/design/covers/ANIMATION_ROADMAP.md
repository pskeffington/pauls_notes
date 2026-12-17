# Applied Computational Oncology — animated front cover

**AC-00 · Proposed design brief**  
[Editable R03 cover](applied-computational-oncology.svg) · [Source revision](https://github.com/pskeffington/pauls_notes/commit/34d1057970b06274ef02115a8b42c2e9ff5aba3a)

## Creative direction

Let readers see the computation in the illustration. The existing contour lines catch the light in sequence, then the emphasis moves from the outer cells toward the center. The reader sees the complete book title and the entire spheroid from the first frame. End on the original cover and hold.

The illustration represents a synthetic section through a large avascular tumor spheroid. The timing directs attention around a single section. It carries no biological time scale. Keep every cell, nucleus and fragment fixed. Avoid growth, pulsing, particle drift, implied treatment response and a moving necrotic boundary. Preserve the [scientific context](https://pmc.ncbi.nlm.nih.gov/articles/PMC7718236/) and explain that the exterior lines are decorative.

## Proposed 4.8-second sequence

Use smooth ease-in-out curves. Times are measured from playback start. Each cue returns to baseline by its end, with no accumulated changes.

| Seconds | R03 target | Motion |
| --- | --- | --- |
| 0.00–0.40 | Entire cover | Hold the R03 artwork. |
| 0.40–2.20 | outline | Highlight the 13 curves from outside inward. Start one every 0.10 s, each lasting 0.60 s. Increase stroke opacity by at most 0.18 above each curve’s own baseline. |
| 2.00–2.90 | rim | Briefly brighten the cell bodies with a translucent mint overlay at 8% peak opacity. |
| 2.60–3.50 | quiescent | Carry the emphasis inward with the same tint at 6%. |
| 3.20–4.10 | transition | Finish with a warm tint at 6% along the irregular inner margin. |
| 4.10–4.80 | Entire cover | Hold the exact R03 frame. Replay only on request. |

Static throughout: `Ground`, `light`, `core`, `fragments`, `nuclei`, `detail`, `applied`, `computational`, `oncology`, `Subtitle` and `Author`. Keep `guides` hidden. Preserve the navy field, coral center, type positions and 600 × 900 viewBox.

## Implementation sequence

All proposed paths below are relative to this directory. Complete each gate before starting its dependent stage.

| Task | Responsibility | Deliverable and exit condition |
| --- | --- | --- |
| AC-01 | SVG engineering | Build `build_motion.py` using local XML processing. Validate the source fingerprint, IDs, counts and hidden guides. Generate `applied-computational-oncology.motion.svg` deterministically. Two builds must match byte for byte and leave R03 untouched. |
| AC-02 | Motion design | Implement the timeline in embedded CSS with one iteration. Sort outlines by enclosed area, largest first. Use local references to tint cell paths beneath the nuclei. Preserve the original geometry and avoid per-cell animations. Check the cue peaks at full size and thumbnail size. |
| AC-03 | Accessibility and integration | Build `preview.html` with a static poster and a keyboard-operable Play/Replay button outside the art. Start only on activation in the preview. Stop restores the poster. Disable motion under reduced-motion preferences, including changes during playback. Supply a visible caption and accessible image description. |
| AC-04 | Independent QA | Run the checks below. Save browser versions, source hash, frame comparisons and results in `motion-review.md`. Obtain visual and scientific review before proposing integration. |
| AC-05 | Repository maintenance | Test the generated asset in a branch Markdown preview. If animation or reduced-motion handling fails, keep the static SVG and link to a verified accessible preview when available. Run repository navigation and documentation checks before changing reader routes. Submit for review separately. |

### Delivery rules

- The editable SVG remains the only artwork source and the print/PDF cover. Never overwrite it with generated motion.
- The standalone motion SVG plays once when allowed. Default all content to its final static appearance. Enable CSS animation only inside `@media (prefers-reduced-motion: no-preference)`. Unsupported CSS must leave a complete cover.
- The HTML preview renders R03 when scripting is disabled. Keep playback code local to the preview. No scripts inside SVG, external resources, tracking, network requests or new hosting assumptions.
- Use the caption “Illustrative tumor spheroid section. Sequential highlights identify tissue regions within one synthetic image.” Include the title and author in the accessible name.
- Roll back by restoring the static reference. No manuscript, book manifest, release status or publication changes belong to the design pass.

## Acceptance checks

1. Parse both SVGs. Verify unique IDs, resolved local references, unchanged text and geometry, and no visible guides. Verify 13 contour polygons, 245 rim cells, 219 interior cells, 52 transition cells and 516 intact nuclei.
2. Compare paused frames at 0, 4.8 and 10 seconds to R03 in the same browser with the same fonts. Require pixel equality. During motion require zero changed pixels in the title, subtitle and author regions.
3. Inspect cue peaks at 180, 600 and 1800 pixels wide. Check the outer curves for clipping artifacts and the inner margin for unintended flashes. Inspect Chromium, Firefox and WebKit with motion enabled and reduced.
4. Confirm keyboard playback, stop, replay, visible focus, static fallback, no automatic restart after 10 seconds and no external requests. Test the actual Markdown rendering separately from the local preview.
5. Have a second reviewer confirm the sequence reads as selective highlighting of fixed tissue. Record unresolved rendering or interpretation issues before integration.

## AC-00 handoff

Scope and evidence: this roadmap alone. Base `34d1057970b06274ef02115a8b42c2e9ff5aba3a`. Head is the commit introducing this file. Source classification: original synthetic vector illustration, no patient data. R03 matched the repository copy byte for byte. XML inspection confirmed 16 layers and the counts above. SHA-256 `45d7defa7a10d8eede1793ecccb5952d7a3300cef63c6ac2addbd7ab945c6848`.

No motion build, browser checks, repository-wide tests, indexing, publication or status changes were performed in AC-00. Next task is AC-01.
