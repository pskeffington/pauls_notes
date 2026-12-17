# CO-08 validation record — refreshed 2026-12-17

**Component:** [CO-08 — Discrete outcomes](../chapters/CO-08-discrete-outcomes.md)

**Status:** Draft; local Python/R execution, PDF equation rendering and hosted checks completed.

**Scope:** Synthetic computational teaching fixtures only. This record is not clinical validation, independent statistical review, or publication acceptance.

## Source and method scope

The chapter cites OpenStax discrete-distribution and binomial material, NIST's binomial reference, the official R Stats manual, and the CDC's archived person-time description. Source identifiers and claim scope are in [source-registry.json](source-registry.json); chapter sections map through [section-citations.json](section-citations.json). The binomial example assumes fixed independent trials with common probability; the finite-roster case samples without replacement; and the Poisson example defines an event rate and matching person-time exposure. These assumptions are not asserted to fit a real oncology study.

## Executable fixtures

The Python and base-R labs use the same constructed values: binomial $n=80,p=0.35$; hypergeometric $N=50,M=8,d=6$; and Poisson $\lambda=40/100000\times20000=8$. Python regression expectations are independently computed from integer combinations and explicit finite sums. R uses the standard `stats` distribution functions and checks matched reference values.

Expected selected results:

- **Binomial:** point mass $P(X=36)=0.0163768554194$; inclusive interval $P(30\le X\le36)=0.334137512574$; upper tail $P(X\ge36)=0.0410688542507$; mean 28 and variance 18.2.
- **Hypergeometric:** point mass $P(X=2)=0.197224791859$; upper tail $P(X\ge2)=0.241623717017$; mean 0.96 and variance 0.724114285714.
- **Poisson:** point mass $P(Y=10)=0.0992615338315$; inclusive interval $P(7\le Y\le10)=0.502511515022$; upper tail $P(Y\ge10)=0.283375741273$; mean and variance 8.

The inclusive-tail values include the stated lower endpoint. No participant-level data or external clinical rates were used.

## Observed validation and outstanding gates

- `python3 scripts/test_oncology_discrete.py` — **5 tests passed** after the cross-platform floating-point tolerance correction.
- `python3 oncology/examples/oncology_discrete.py` — completed; output parsed as valid JSON.
- `Rscript --vanilla oncology/examples/oncology_discrete.R` — completed; all embedded assertions passed.
- Rendered with Pandoc and XeLaTeX to a four-page PDF; all pages were visually inspected. Equations rendered correctly and command lists remained legible.
- Hosted CI on exact head `bd971c7d192747c5435c139617cbd79ebf7760a8` passed all triggered checks. The [Machine documentation index run](https://github.com/pskeffington/pauls_notes/actions/runs/49989748476) executed both CO-08 language examples and captured the GitHub math pages. Its current chapter source hash matches the value below.

Current source SHA-256 values:

- `oncology/chapters/CO-08-discrete-outcomes.md`

  SHA-256:

  `14bae68e312318a5b3b40927691c136183a97200b3f541c911dc7b26bfb0cbca`

- `oncology/examples/oncology_discrete.py`

  SHA-256:

  `efc9eceb31df47733cb35bdbc66bcbe22e5fdb337eb7ae8707128322ab000418`

- `oncology/examples/oncology_discrete.R`

  SHA-256:

  `b266c5c6ce2990b4e6926e0fd17900ba781c8c598758dcf604eb4f1195366953`

- `scripts/test_oncology_discrete.py`

  SHA-256:

  `45391b2483badb05cb3c348a2eaa33f7a33bd9616bd0e73400c99a53bacc4ac9`

The chapter's corrected CDC archive link and the matching source hash are current. Independent scientific/statistical review remains pending. No claims are made about cancer incidence, response, recurrence, risk prediction, or model calibration.
