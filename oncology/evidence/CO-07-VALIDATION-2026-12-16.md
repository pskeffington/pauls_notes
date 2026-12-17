# CO-07 local validation record — 2026-12-16

## Current-head follow-up — 2026-12-17

At consolidation head `7fbdf01e3e8cde2e3af2376df9a8cc3f6b2d2006`, the CO-07 Markdown and both companion examples retain the source hashes recorded below/currently in Git: chapter `c3e51dd2d02cbb257e12605201e67dc1375846c062ae1fd35e3bc8c25a87863c`, Python `25cf05841447d19b13c1a497679646bb0edc9089a1c16205a1871ff5a6689900`, and R `8426c0228ff6eb6bf0cfe449e165ef09245a2c4face37a8340055b0fdce6b860`. Re-ran the base-R example, six Python tests, book-manifest validator, and section-citation validator; all passed. Hosted [Machine documentation index run 49958538364](https://github.com/pskeffington/pauls_notes/actions/runs/49958538364) passed its `verify` job on this exact head, including the named CO-07 Python and base-R calculation steps.

An independent scientific review agent examined the chapter's probability identities, Bayes calculations, likelihood ratios, expected counts, base-rate comparison, worked answers, and source-to-claim fit. It found no material scientific or arithmetic defect within that scope. The reviewer did not verify every bibliographic detail in the CDC guide or conduct clinical/editorial peer review. Thus the bounded review is recorded as complete; clinical/editorial review and corpus-wide reference validation remain pending. No chapter claim, method, code, result, or citation was changed in this follow-up.

**Validation basis:** CO-07 source SHA-256 `c3e51dd2d02cbb257e12605201e67dc1375846c062ae1fd35e3bc8c25a87863c` is unchanged since commit `38f10ff6d6f1ddfabebdd0533d3b68ce5a2246f0` on `codex/modernization-math-security-review`, based on public `main` `15234a4e63d30c33b6bc2f44e673c37bad3125a0`. Current-source GitHub capture and visual acceptance are recorded below. Hosted exact-head CI passed on consolidation commit `c478049b02255308eb92902200e65927ff382551`; later documentation-only changes do not alter the CO-07 source, code or rendering inputs.

**Scope and data class:** source, citations, arithmetic, executable teaching examples and mathematical rendering for [CO-07](../chapters/CO-07-randomness-and-probability.md). The example uses invented population and test-performance assumptions only; no patient, specimen, controlled-access or clinical data were used. This is a local technical check, not chapter peer review, clinical validation or publication acceptance.

## Reproducible code checks

| Command | Observed result |
| --- | --- |
| `python3 -m unittest discover -s scripts -p 'test_oncology_probability.py' -v` | 6 tests passed: probability identities, expected counts, preservation of a `9e-14` fractional expectation, base-rate shift, deterministic replay and invalid inputs |
| `python3 oncology/examples/oncology_probability.py` | Completed; expected counts for 10,000 synthetic people were TP 90, FN 10, FP 495, TN 9,405; PPV 15.38%, NPV 99.89% |
| `Rscript --vanilla oncology/examples/oncology_probability.R` | Completed; built-in arithmetic and input assertions passed with the same expected cells and predictive values |
| `python3 scripts/validate_oncology_book.py` | 0 manifest errors; 60 chapter IDs and declared artifact paths valid |
| `python3 scripts/validate_oncology_citations.py` | 0 citation-structure issues; each CO-07 H2 section maps to registered links |

The Python and R expected-count helpers no longer round values to 12 decimal places. This preserves the manuscript's stated expected-count interpretation for very small valid probabilities. The new Python and R fixtures verify a true-positive expectation of `9e-14`; the standard 10,000-person example is unchanged within floating-point precision.

The 5% prevalence comparison yields TP 450 and FP 475 per 10,000, with PPV 48.65% and NPV 99.45% under the unchanged hypothetical sensitivity/specificity assumptions. Seeded simulation outputs are reproducible within each language; Python and R use different random-number generators, so their random draws need not match.

## Typesetting and visual checks

- Source inspection and `scripts/test_oncology_math.py` passed; the regression suite now reports 9 tests. The full scan found no ASCII control characters and accepted GitHub `$...$` / `$$...$$` delimiters and balanced math braces.
- Pandoc parsed 77 mathematical nodes in CO-07. The standalone HTML used the local math renderer. The generated HTML is a local GFM-compatible rendering check, not a browser inspection of GitHub's production renderer.
- GitHub production-renderer review: current source commit `38f10ff6d6f1ddfabebdd0533d3b68ce5a2246f0`, workflow run [49931922887](https://github.com/pskeffington/pauls_notes/actions/runs/49931922887), artifact `17059678123`. All five CO-07 screenshot segments were inspected within the nine-page, 391-expression capture; the PPV and NPV displays and adjacent prose percentages render visibly without clipping or fallback.
- XeLaTeX generated a five-page letter-size PDF (`c90df554758dfae891900a0de719c59e1d82af5a4583a052483114927278f2fa`). All five pages were visually inspected; displayed and inline equations, the expected-count table, percentages, likelihood ratios and posterior-odds calculation were legible without math clipping.
- Rendered files were created outside the repository under `/private/tmp/pauls-notes-render-current/co07/`; no generated PDF or page image is a source deliverable.
- Historical hosted capture [run 49924002440](https://github.com/pskeffington/pauls_notes/actions/runs/49924002440) passed on `1451eb2`, with 317/317 expected math-renderer wrappers across nine source pages and 77 screenshot segments. Review found formatting corrections for CO-05, CO-06 and CO-07. The superseding current-source capture [run 49931922887](https://github.com/pskeffington/pauls_notes/actions/runs/49931922887), artifact `17059678123`, passed on `38f10ff`; all nine pages and 78 screenshot segments covering 391 expressions were visually inspected and accepted, as recorded in `docs/math-render-acceptance.json`.

## Scientific and review boundary

OpenStax links support probability definitions and event rules. FDA guidance supports diagnostic-study design context. The CDC HIV screening exercise is cited only as a general arithmetic/sequential-independence example; it provides no cancer-test performance evidence. Source links and the local calculation do not establish transportability, calibration, clinical utility or individual diagnosis. An independent scientific/numerical review recomputed the chapter's 1% and 5% prevalence examples, likelihood ratios, odds identities, conditional exercises and source-to-claim fit; it found no substantive issue within that scope. Full clinical, editorial and claim-by-claim source review remain pending.

## Remaining gates

- The Python and R checks listed above passed locally for the source revision. Hosted exact-head CI passed on `c478049`; the R and Python workflow, Rust inference, native training, manuscript build, synthetic R acceptance, and machine-index verification jobs passed. The conditionally excluded `full` job was skipped.
- The hosted GitHub math capture passed as recorded above. It covers all nine prose-math pages in the current manifest; it does not assert math expressions exist in other repository files beyond the source census.
- Independent scientific/numerical review is complete only within its stated scope. Full clinical/editorial and corpus-wide reference review remain pending.
- Keep manifest status at `draft`, citation evidence at `section-linked-unreviewed`, and task `CO-07` at `in_progress` until those gates have evidence.
