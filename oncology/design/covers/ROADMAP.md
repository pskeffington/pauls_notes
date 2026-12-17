# Applied Computational Oncology — Cover evolution roadmap

Updated 2026-12-17. Baseline: c62ff71dcc7982b9bd92f141f914a88c833c39f6. User reports autoplay working; independent browser and generator validation remain pending.

## Objective
Depict one illustrative trajectory of breast carcinoma development and computational characterization in a layered, automatically repeating SVG. Preserve the existing static cover, typography, reduced-motion fallback and working animation until replacement acceptance. This is not clinical imagery, a predictive model, or a universal disease trajectory.

## Pass register
| ID | Status | Dependency | Deliverable and acceptance gate |
|---|---|---|---|
| AC-04 | REVIEW | Existing implementation | User-confirmed autoplay; independent browser and generator checks outstanding. |
| AC-05 | REVIEW | AC-04 baseline | storyboard.md and source crosswalk; primary/authoritative evidence for each depicted feature; distinguish in situ and invasive disease, and avoid universal progression claims. |
| AC-06 | REVIEW | AC-05 | Editable normal mammary duct SVG group; lumen, epithelial organization, myoepithelial boundary and basement membrane visually distinguished. |
| AC-07 | NOT STARTED | AC-06 | Atypia and clonal expansion groups; heterogeneous morphology, coherent spatial transitions, no claim that morphology alone proves mutation. |
| AC-08 | NOT STARTED | AC-07 | In situ lesion group; preserved boundary before invasion; no claim that all lesions progress. |
| AC-09 | NOT STARTED | AC-08 | Invasive and stromal groups; localized boundary breach; heterogeneous microenvironment; existing spheroid illustration not misrepresented as universal histology. |
| AC-10 | NOT STARTED | AC-09 | Analytical contours; clearly illustrative, not measured or inferred clinical data. |
| AC-11 | NOT STARTED | AC-06–10 | Separate candidate SVG and deterministic generator; 24-second loop; stationary typography; static fallback; visual reset rather than reverse biological progression. |
| AC-12 | NOT STARTED | AC-11 | Evidence report: reproducible builds, XML/ID checks, sampled frame renders, browser autoplay/replay, reduced motion, readability, scientific review and performance comparison against baseline. |
| AC-13 | NOT STARTED | AC-12 | Update preview and README after acceptance; retain baseline via Git; merge/release only after authorization. |

## Proposed timeline
0–3 s normal epithelium; 3–6 s atypia; 6–10 s clonal expansion; 10–13 s in situ lesion; 13–17 s invasion and microenvironment; 17–22 s computational characterization; 22–24 s visual reset. Timing is illustrative, not biological. Avoid flashing and maintain a stop control in the HTML preview.

## Governance
Implementation owner: cover engineering role. Scientific reviewer: oncology subject-matter reviewer (not yet assigned). Acceptance authority: repository owner. No independent review is claimed. Record exact source links, commits, render outputs and test results per pass. Keep the existing artwork and README playback unchanged until AC-12 passes. On failure, retain the working baseline and log defects. No new clinical claims or publication authorization implied.

## Active pass
AC-05: storyboard and evidence crosswalk drafted in [storyboard.md](storyboard.md), commit c448246a5a40a3f96f9b6ac9e0d2c9c0f38e810e. The opening frame now cites S6–S8 for normal human duct anatomy and stromal context.

AC-06 produced the [editable opening frame](evolution/normal-duct.svg) and [labeled proof](evolution/normal-duct-proof.png) in [204276d](https://github.com/pskeffington/pauls_notes/commit/204276d2ec4f4227d235845d048ddb52b2a81165). [Build, tests and review notes](evolution/AC-06.md) cover this static study. Independent scientific assessment and owner acceptance remain open. Existing playback is unchanged.

AC-07 is the next construction pass. Reuse the AC-06 coordinate system, retain the outer boundaries and confine the first cell changes to a local sector.
