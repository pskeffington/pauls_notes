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
| AC-07 | REVIEW | AC-06 | Atypia and clonal expansion groups; heterogeneous morphology, coherent spatial transitions, no claim that morphology alone proves mutation. |
| AC-08 | REVIEW | AC-07 | In situ lesion group; preserved boundary before invasion; no claim that all lesions progress. |
| AC-09 | REVIEW | AC-08 | Invasive and stromal groups; localized boundary breach; heterogeneous microenvironment; existing spheroid illustration not misrepresented as universal histology. |
| AC-10 | REVIEW | AC-09 | Analytical contours; clearly illustrative, not measured or inferred clinical data. |
| AC-11 | REVIEW | AC-06–10 | Separate candidate SVG and deterministic generator; 24-second loop; stationary typography; static fallback; visual reset rather than reverse biological progression. |
| AC-12 | IN PROGRESS | AC-11 | Evidence report: reproducible builds, XML/ID checks, sampled frame renders, browser autoplay/replay, reduced motion, readability, scientific review and performance comparison against baseline. |
| AC-13 | NOT STARTED | AC-12 | Update preview and README after acceptance; retain baseline via Git; merge/release only after authorization. |

## Proposed timeline
0–3 s normal epithelium; 3–6 s atypia; 6–10 s clonal expansion; 10–13 s in situ lesion; 13–17 s invasion and microenvironment; 17–22 s computational characterization; 22–24 s visual reset. Timing is illustrative, not biological. Avoid flashing and maintain a stop control in the HTML preview.

## Governance
Implementation owner: cover engineering role. Scientific reviewer: oncology subject-matter reviewer (not yet assigned). Acceptance authority: repository owner. No independent review is claimed. Record exact source links, commits, render outputs and test results per pass. Keep the existing artwork and README playback unchanged until AC-12 passes. On failure, retain the working baseline and log defects. No new clinical claims or publication authorization implied.

## Active pass
AC-05: storyboard and evidence crosswalk drafted in [storyboard.md](storyboard.md), commit c448246a5a40a3f96f9b6ac9e0d2c9c0f38e810e. The opening frame now cites S6–S8 for normal human duct anatomy and stromal context.

AC-06 produced the [editable opening frame](evolution/normal-duct.svg) and [labeled proof](evolution/normal-duct-proof.png) in [204276d](https://github.com/pskeffington/pauls_notes/commit/204276d2ec4f4227d235845d048ddb52b2a81165). [Build, tests and review notes](evolution/AC-06.md) cover this static study. Independent scientific assessment and owner acceptance remain open. Existing playback is unchanged.

AC-07 produced [two editable overlays](evolution/intraductal.svg) and a [three-frame proof](evolution/intraductal-proof.png) on 2026-12-17. Base `c33bbe941a0884eaae149d2462eb9436e7961922` and [artwork commit](https://github.com/pskeffington/pauls_notes/commit/3b946ff8b5d5e7798d19445c38b8e9e2942a0558) identify the synthetic study. See [storyboard source S9](storyboard.md). Independent scientific review remains open.

From `evolution`, run `python3 -B build_expansion.py --check` to verify the SVG and `python3 -B build_expansion.py --proof` to reproduce the two outputs. Use the [AC-06 environment](evolution/AC-06.md). The byte comparison and all five tests in `python3 -B -m unittest -v test_duct test_expansion` passed. Checks include restoration of the original groups, sampled cell outlines, nuclear containment and confinement of the additions to the lumen. Inkscape rendered the proof and 380 px cover with GTK and Pango wrapper warnings. This pass covers static keyframes only. Playback, navigation and indexing are unchanged.

AC-08 added the [in situ study](evolution/in-situ.svg) and [four-frame proof](evolution/in-situ-proof.png) on 2026-12-17. The [artwork commit](https://github.com/pskeffington/pauls_notes/commit/9d01adfbbce758169835c42219504873b0a700c0) extends `d9f5a172c2ea4a5c7c2b121725c4574830886137`. See [storyboard S10](storyboard.md) for the cribriform pattern. This is a synthetic static frame pending scientific review. Playback and indexing remain unchanged.

From `evolution`, use the [AC-06 environment](evolution/AC-06.md). Run `python3 -B build_insitu.py --proof` to regenerate both files. The shared proof renderer now accepts the fourth frame. The byte comparison with `python3 -B build_insitu.py --check` and all seven tests with `python3 -B -m unittest -v test_duct test_expansion test_insitu` passed. The checks include restoration of AC-07 and sampled containment of 69 intraluminal nuclei. Inkscape rendered at 380 and 1800 px wide with GTK and Pango wrapper warnings. At 1800 px, a Pillow RGB comparison against AC-07 found zero changed pixels outside the membrane. The first three proof panels differed only along the new divider at column 1499.

AC-09 added a [localized invasive focus](evolution/invasion.svg) and [comparison with AC-08](evolution/invasion-proof.png) on 2026-12-17. The [artwork commit](https://github.com/pskeffington/pauls_notes/commit/d7c1fd8957f7696908f2f1f19c15ea9cf053a427) extends `7ebbed84b736197ff639f95829078c3a3a0655aa`. The [storyboard](storyboard.md) describes the synthetic scene and its limitations. Scientific review remains open. No change to playback or indexing.

From `evolution` in the [AC-06 environment](evolution/AC-06.md), run `python3 -B build_invasion.py --proof` to regenerate both files. The byte check `python3 -B build_invasion.py --check` and all nine tests in `python3 -B -m unittest -v test_duct test_expansion test_insitu test_invasion` passed. The final clip intersects the sampled membrane at two ends of one gap. The 12 new cell shapes clear the duct lining and each other. Inkscape rendered at 380 and 1800 px wide with GTK and Pango wrapper warnings. At 1800 px, outside the lower-right edit region (x ≥ 1250, y 1790–2309), 719 pixels differed by one RGB level at most.

AC-10 added an [editable overlay](evolution/analysis.svg) and [comparison proof](evolution/analysis-proof.png) on 2026-12-17. The [artwork commit](https://github.com/pskeffington/pauls_notes/commit/f7ef89bd80b75636094c7feca75f28f5df2918f5) extends `342c69c51d404f01b97667a80737c031bab0ee9f`. See the [storyboard](storyboard.md) for synthetic drawing rules. Scientific review remains open. Playback and indexing are unchanged.

From `evolution`, use the [AC-06 test environment](evolution/AC-06.md) with SciPy 1.17.0 and ContourPy 1.3.3. Run `python3 -B build_analysis.py --proof` to regenerate the SVG and comparison. The byte check `python3 -B build_analysis.py --check` and all 12 tests in `python3 -B -m unittest -v test_analysis test_duct test_expansion test_insitu test_invasion` passed. The checks cover contour nesting, 16 links between 12 centers and exact AC-09 source restoration after removing the overlay. Inkscape and Pillow RGB comparisons at 180, 380 and 1800 px wide found zero changed pixels with the overlay hidden. The shared proof renderer reproduced the AC-09 proof pixel for pixel. Inkscape emitted GTK and Pango wrapper warnings and exited successfully.

AC-11 assembled the [24-second candidate](evolution/evolution.svg), [offline preview](evolution/preview.html) and [video proof](evolution/evolution-proof.mp4) in [67decde](https://github.com/pskeffington/pauls_notes/commit/67decde979fca2ff89766bf52f512a58a322ab0e). All 15 local tests passed. The [verification record](evolution/AC-11.md) separates sampled rendering from live browser testing.

AC-12 is in progress. Owner reports the AC-11 candidate is working; independent browser checks remain open.

### AC-12A — Morphology review and revision gate

The owner supplied TACS-1/2/3 microscopy panels for visual comparison. TACS-3 shows collagen oriented approximately normal to the tumor–stroma interface; TACS-2 shows tangential alignment and TACS-1 local collagen accumulation. These images do not establish a ductal basement-membrane breach or a temporal mechanism. Exact image provenance and reuse rights remain unverified; do not commit the supplied images.

Primary reference for follow-up: Provenzano et al., Collagen reorganization at the tumor-stromal interface facilitates local invasion, BMC Medicine 4:38 (2006), https://doi.org/10.1186/1741-7015-4-38. Verify figure identity before attribution.

Source inspection of `evolution/build_invasion.py` finds 11 similarly curved stromal paths and 12 invasive epithelial sites. The current paths do not explicitly distinguish tangential and radial collagen sectors. Next revision: preserve the focal opening and existing cell geometry; add separately editable, heterogeneous collagen orientation sectors, with radial alignment near the invasive front and tangential fibers elsewhere. Depict local invasion without implying obligatory detachment, distant metastasis, or a palpability threshold. Keep the analytical overlay explicitly synthetic.

Acceptance: compare original and revised static frames, inspect fiber orientation relative to local interface normals, check cell/nuclear visibility and unchanged typography, regenerate downstream pinned inputs and candidate in isolation, rerun regression and browser gates. Independent pathology review and image provenance remain open. Do not replace working playback before acceptance.

### AC-12C — Collagen-sector source checkpoint (2026-12-17)

The isolated `evolution/build_invasion_tacs.py` candidate retains the focal opening and 12 synthetic invasive cell sites of AC-09. It replaces the single family of similarly curved stromal lines with three separately editable groups: `tacs-1` (14 locally accumulated paths), `tacs-2` (8 tangential paths), and `tacs-3` (10 outward-oriented paths). These are design analogies to collagen orientation patterns, **not** quantified TACS measurements, confirmed pathologic grades, histologic tracings, or evidence of a particular invasion mechanism.

A new `evolution/test_invasion_tacs.py` performs source-bound structural assertions on the unchanged in situ pin, opening geometry, invasive sites, candidate sector counts and ID uniqueness. The candidate generator remains isolated from `build_invasion.py`, `build_analysis.py`, `build_loop.py`, and the reader-facing cover. The candidate SVG and comparison PNG are **not present** in this branch as of this checkpoint; the regression test was committed but not executed in this connector session.

Next acceptance execution, from `oncology/design/covers/evolution`:

```sh
python3 -B build_invasion_tacs.py --proof
python3 -B build_invasion_tacs.py --check
python3 -B -m unittest -v test_invasion_tacs test_invasion test_analysis test_loop
```

The generator needs Python and the existing pinned AC-08 source; the `--proof` path additionally needs Inkscape. Review the generated image at both 380 and 1800 px and check orientation against the local tumor–stroma interface, including visibility of the breach, cell outlines, and nuclei. Then independently inspect the resulting SVG in a browser before updating downstream source pins. Do not replace the working AC-11 loop or publish the candidate without those checks, reduced-motion review, and scientific assessment. The cited Provenzano study supplies conceptual morphology context only; its photographs have not been copied into the repository.
