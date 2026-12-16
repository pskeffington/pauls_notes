# CO-07 local validation record — 2026-12-16

**Validation basis:** source, code and documentation at `a6bef41e65723b051fc779c78a8f6cc7e329c905` on `codex/modernization-math-security-review`, based on public `main` `15234a4e63d30c33b6bc2f44e673c37bad3125a0`. The CO-07 Markdown source is byte-identical to the version captured by the GitHub math workflow on `1451eb2`; the subsequent code correction preserves unrounded fractional expectations.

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

- Source inspection and `scripts/test_oncology_math.py` passed; the regression suite reports 7 tests. The full scan found no ASCII control characters and accepted GitHub `$...$` / `$$...$$` delimiters and balanced math braces.
- Pandoc parsed 76 mathematical nodes in CO-07. The standalone HTML used `--math-method=mathjax`; the output contained 76 math-class nodes and the MathJax renderer. The generated HTML is a local GFM-compatible rendering check, not a browser inspection of GitHub's production renderer.
- XeLaTeX generated a five-page letter-size PDF. The compiler log had zero warnings. All five pages were visually inspected; displayed and inline equations, the expected-count table, percentages, likelihood ratios and posterior-odds calculation were legible without math clipping.
- Rendered files were created outside the repository under `/private/tmp/pauls-notes-render-current/co07/`; no generated PDF or page image is a source deliverable.
- Hosted GitHub math-render capture [run 49924002440](https://github.com/pskeffington/pauls_notes/actions/runs/49924002440) passed on `1451eb2`, with 317/317 expected math-renderer wrappers across the nine source pages and 77 screenshot segments. The CO-07 source has not changed since that capture. This records browser capture and source identity; the detailed cross-page screenshot inspection scope is in `docs/agent-tasking.md` and `docs/math-render-acceptance.json`.

## Scientific and review boundary

OpenStax links support probability definitions and event rules. FDA guidance supports diagnostic-study design context. The CDC HIV screening exercise is cited only as a general arithmetic/sequential-independence example; it provides no cancer-test performance evidence. Source links and the local calculation do not establish transportability, calibration, clinical utility or individual diagnosis. An independent scientific/numerical review recomputed the chapter's 1% and 5% prevalence examples, likelihood ratios, odds identities, conditional exercises and source-to-claim fit; it found no substantive issue within that scope. Full clinical, editorial and claim-by-claim source review remain pending.

## Remaining gates

- The all-green hosted PR checks on `41d389a` include the prior CO-07-related Python/R execution. On the current docs-only follow-up head `a6bef41`, the hosted manuscript build was still pending at the time this record was updated; the other observed hosted checks passed. See PR #45 for current exact-head status.
- The hosted GitHub math capture passed as recorded above; it is not a visual review of every expression on every repository page. Nine prose-math pages were captured, and the detailed visual review boundary remains recorded in the math acceptance log.
- Independent scientific/numerical review is complete only within its stated scope. Full clinical/editorial and corpus-wide reference review remain pending.
- Keep manifest status at `draft`, citation evidence at `section-linked-unreviewed`, and task `CO-07` at `in_progress` until those gates have evidence.
