# CO-08 validation record — 2026-12-16

**Component:** [CO-08 — Discrete outcomes](../chapters/CO-08-discrete-outcomes.md)
**Status:** Draft; local Python/R execution and PDF equation rendering completed.
**Scope:** Synthetic computational teaching fixtures only. This record is not clinical validation, external statistical review, or publication acceptance.

## Source and method scope

The chapter cites OpenStax's discrete distributions and binomial sections, NIST's binomial reference, the official R Stats manual, and the existing CDC person-time source. Source identifiers and claim scope are in [source-registry.json](source-registry.json); each chapter section is mapped in [section-citations.json](section-citations.json). The binomial example assumes fixed independent trials with common probability; the finite-roster case samples without replacement; the Poisson example defines an event rate and matching person-time exposure. Whether those assumptions are suitable for any real oncology question is outside this record.

## Executable fixtures

The Python and base-R labs use the same constructed values: binomial \(n=80,p=0.35\); hypergeometric \(N=50,M=8,d=6\); and Poisson \(\lambda=40/100000\times20000=8\). Python regression expectations are independently computed from integer combinations and explicit finite sums. R uses the standard `stats` distribution functions and checks matched reference values.

Expected selected results:

| Model | Point | Inclusive interval or upper tail | Mean / variance |
| --- | --- | --- | --- |
| Binomial | \(P(X=36)=0.0163768554194\) | \(P(30\le X\le36)=0.334137512574\); \(P(X\ge36)=0.0410688542507\) | 28 / 18.2 |
| Hypergeometric | \(P(X=2)=0.197224791859\) | \(P(X\ge2)=0.241623717017\) | 0.96 / 0.724114285714 |
| Poisson | \(P(Y=10)=0.0992615338315\) | \(P(7\le Y\le10)=0.502511515022\); \(P(Y\ge10)=0.283375741273\) | 8 / 8 |

The inclusive-tail values include their stated lower endpoint. No participant-level data or external clinical rates were used.

## Observed validation and outstanding gates

- Local Python command: `python3 scripts/test_oncology_discrete.py` — **5 tests passed** on 2026-12-16.
- `python3 oncology/examples/oncology_discrete.py` — completed; output parsed as valid JSON.
- `Rscript --vanilla oncology/examples/oncology_discrete.R` — completed; all embedded assertions passed.
- Rendered with Pandoc and XeLaTeX to a four-page PDF; all pages visually inspected on 2026-12-16. Equations rendered correctly and command lists remain legible.
- Hosted CI is pending; source/blob hashes will be recorded after the integrating commit.
- Independent scientific/statistical and visual review are pending. Formula/source citation coverage is structural evidence, not review.
- No claims are made about cancer incidence, response, recurrence, risk prediction, or model calibration.
