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
- Hosted CI first ran at commit `c73efe54f12baea80811c25a4c9605d98b0c61d0`; source SHA-256 values below identify the original executed and rendered materials at that commit; the test module was subsequently adjusted for cross-platform floating-point tolerance. The first synthetic merge also exposed an author-attribution hygiene violation in an upstream ROC section; its credit is now centralized in the bibliography. The next hosted run exposed platform-level `lgamma` variation of up to 9.4e-15 against 14-place assertions. Probability checks now use a 1e-13 absolute tolerance while retaining independent combination and tail-sum references; rerun pending.

| Artifact at `c73efe5` | SHA-256 |
| --- | --- |
| `oncology/chapters/CO-08-discrete-outcomes.md` | `135fac10d02370b9973de7803b8daa17822608a4edda0aa651428eba9e5fd8a8` |
| `oncology/examples/oncology_discrete.py` | `efc9eceb31df47733cb35bdbc66bcbe22e5fdb337eb7ae8707128322ab000418` |
| `oncology/examples/oncology_discrete.R` | `b266c5c6ce2990b4e6926e0fd17900ba781c8c598758dcf604eb4f1195366953` |
| `scripts/test_oncology_discrete.py` | `214fa7763b6faf129b4deae64a22099155f3a2f3ca9dc2aaf094fca3966b8a92` |
- Independent scientific/statistical and visual review are pending. Formula/source citation coverage is structural evidence, not review.
- No claims are made about cancer incidence, response, recurrence, risk prediction, or model calibration.
