# CO-08 validation record — 2026-12-16

**Component:** [CO-08 — Discrete outcomes](../chapters/CO-08-discrete-outcomes.md)
**Status:** Draft; local Python/R execution, PDF equation rendering and hosted checks completed.
**Scope:** Synthetic computational teaching fixtures only. This record is not clinical validation, external statistical review, or publication acceptance.

## Source and method scope

The chapter cites OpenStax's discrete distributions and binomial sections, NIST's binomial reference, the official R Stats manual, and the existing CDC person-time source. Source identifiers and claim scope are in [source-registry.json](source-registry.json); each chapter section is mapped in [section-citations.json](section-citations.json). The binomial example assumes fixed independent trials with common probability; the finite-roster case samples without replacement; the Poisson example defines an event rate and matching person-time exposure. Whether those assumptions are suitable for any real oncology question is outside this record.

## Executable fixtures

The Python and base-R labs use the same constructed values: binomial $n=80,p=0.35$; hypergeometric $N=50,M=8,d=6$; and Poisson $\lambda=40/100000\times20000=8$. Python regression expectations are independently computed from integer combinations and explicit finite sums. R uses the standard `stats` distribution functions and checks matched reference values.

Expected selected results:

- **Binomial:** point mass $P(X=36)=0.0163768554194$; inclusive interval $P(30\le X\le36)=0.334137512574$; upper tail $P(X\ge36)=0.0410688542507$; mean 28 and variance 18.2.
- **Hypergeometric:** point mass $P(X=2)=0.197224791859$; upper tail $P(X\ge2)=0.241623717017$; mean 0.96 and variance 0.724114285714.
- **Poisson:** point mass $P(Y=10)=0.0992615338315$; inclusive interval $P(7\le Y\le10)=0.502511515022$; upper tail $P(Y\ge10)=0.283375741273$; mean and variance 8.

The inclusive-tail values include their stated lower endpoint. No participant-level data or external clinical rates were used.

## Observed validation and outstanding gates

- Local Python command: `python3 scripts/test_oncology_discrete.py` — **5 tests passed** on 2026-12-16.
- `python3 oncology/examples/oncology_discrete.py` — completed; output parsed as valid JSON.
- `Rscript --vanilla oncology/examples/oncology_discrete.R` — completed; all embedded assertions passed.
- Rendered with Pandoc and XeLaTeX to a four-page PDF; all pages visually inspected on 2026-12-16. Equations rendered correctly and command lists remain legible.
- Hosted CI first ran at commit `c73efe54f12baea80811c25a4c9605d98b0c61d0`; source SHA-256 values below identify the original executed and rendered materials at that commit; the test module was subsequently adjusted for cross-platform floating-point tolerance. The first synthetic merge exposed an author-attribution hygiene violation in a newer upstream ROC section; its credit is now centralized in the bibliography. The next hosted run exposed platform-level `lgamma` variation of up to 9.4e-15 against 14-place assertions. Probability checks now use a 1e-13 absolute tolerance while retaining independent combination and tail-sum references. The corrected version passed hosted checks.

- Source SHA-256 values at the original execution/render commit `c73efe5`:
- `oncology/chapters/CO-08-discrete-outcomes.md` SHA-256:
  `135fac10d02370b9973de7803b8daa17822608a4edda0aa651428eba9e5fd8a8`
- `oncology/examples/oncology_discrete.py` SHA-256:
  `efc9eceb31df47733cb35bdbc66bcbe22e5fdb337eb7ae8707128322ab000418`
- `oncology/examples/oncology_discrete.R` SHA-256:
  `b266c5c6ce2990b4e6926e0fd17900ba781c8c598758dcf604eb4f1195366953`
- `scripts/test_oncology_discrete.py` at `c73` SHA-256:
  `214fa7763b6faf129b4deae64a22099155f3a2f3ca9dc2aaf094fca3966b8a92`
- Cross-platform tolerance correction is in commit `dbb03ef8b1e6ba5c151e79614ec1dc700f04a609`; updated test-module SHA-256:
  `45391b2483badb05cb3c348a2eaa33f7a33bd9616bd0e73400c99a53bacc4ac9`.
- All triggered hosted checks passed on integration head `3e398aa7a534871c88ab53e98a2bba5c0add8a92`: [Machine documentation index](https://github.com/pskeffington/pauls_notes/actions/runs/49968996254), [Biomedical learning case](https://github.com/pskeffington/pauls_notes/actions/runs/49968996010), [Documentation navigation](https://github.com/pskeffington/pauls_notes/actions/runs/49968995998), [Biomedical literature integrity](https://github.com/pskeffington/pauls_notes/actions/runs/49968995997), [Rust book teaching example](https://github.com/pskeffington/pauls_notes/actions/runs/49968996139), and [Unix and Bash validation](https://github.com/pskeffington/pauls_notes/actions/runs/49968996204). The machine-index checks execute both CO-08 language examples.
- Independent scientific/statistical review remains pending. Formula/source citation coverage and AI/code review are not substitutes for external review.
- No claims are made about cancer incidence, response, recurrence, risk prediction, or model calibration.
