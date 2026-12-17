# Biomedical coding: evidence-to-code acceptance gates

**Purpose:** Turn reference literature into measurable code-quality requirements. These are design gates, **not a validation certificate** for any archived script or clinical model.

| Stage | Required artifact | Pass condition | Common failure |
| --- | --- | --- | --- |
| G0 — Bibliography | Publication, DOI/primary page, source type, methodological role | Citation is traceable and distinguishes software from reporting | Fabricated or misclassified method |
| G1 — Data permission | Data agreement, lawful use, access restrictions, retention rule | No unauthorized study records, identifiers or credentials in repo | PHI or restricted-source publication |
| G2 — Schema | Record unit, sample IDs, variable types, missingness, units | Input schema and key uniqueness checked | Silent type, ID, unit mismatch |
| G3 — Study design | Estimand, predictors, outcomes, timing, replicates, clusters | Model matches observational or experimental structure | Pseudoreplication, immortal time |
| G4 — Model selection | Deterministic split plan, seed, tuning/nesting | Every learned transformation is trained only in correct partition | Leakage through imputation and feature selection |
| G5 — Inferential validity | Assumptions, diagnostics, multiplicity, effect/uncertainty reporting | Numeric and statistical guards pass on known fixtures | Anti-conservative discoveries |
| G6 — Omics semantics | Count scale, normalization, annotation, batch and sample design | All assay/sample ID contracts pass, design and contrasts reviewed | Inappropriate count model, confounded batch correction |
| G7 — Manuscript figures | Reproducible plotting code, labels, legends, uncertainty | Output inspected at publication dimensions and reference group mapping checked | Overlapping annotations, misleading scale |
| G8 — Computational replay | Lockfile, environment, metadata log, source checksums | Clean environment regenerates synthetic output | Hidden local dependency |
| G9 — Predictive validity | Independent/outer held-out assessment, calibration, subgroup checks | No tuning leak; discrimination and uncertainty jointly assessed | Inflated AUC or invalid probabilities |
| G10 — Clinical claims | Applicable reporting standard, bias appraisal, intended-use decision | Study design matched to the right guideline and reviewed | Equating checklist completion with patient safety |

## R and biomedical statistics

- Keep factor reference levels, data types and model formulas explicit.
- Separate preprocessing from assessment in `caret` or another modeling framework; confirm current API syntax in official documentation.
- For repeated measures, model clusters rather than assuming independent rows; inspect singular fits and convergence.
- Declare the exact hypothesis family used for FDR adjustment; report effect estimates and confidence/credible intervals when appropriate.

## Gene expression and figures

- Do not feed TPM, log counts or otherwise transformed expression directly into raw-count models intended for counts.
- Require sample/feature identity checks before each matrix or metadata join.
- Assess batch/condition confounding; correction can erase the scientific effect if the design is not identifiable.
- Preserve sample-group order, readable labels, uncertainty, colour scales, and complete legends in heatmaps, violins, volcano/MA and other manuscript figures.

## Public-source omics acquisition and R compilation

Apply these study-neutral requirements when moving public molecular data into a reproducible analysis. Public catalog visibility is not proof of file-level access or permission to publish derivatives. Verify both before admission; restricted or unresolved files cannot enter a public-only workflow. Cite original study and data accession, release, applicable terms and modifications. Preserve raw inputs locally; do not redistribute participant-linked records or credentials.

| Stage | R / data practice | Acceptance evidence |
| --- | --- | --- |
| Source admission | Pin file URL, accession, version, expected bytes and upstream checksum when provided; log local SHA-256 and retrieval date. Distinguish catalog, downloaded and admitted records. | File manifest, source terms, transfer log; no HTML error page mistaken for data. |
| Import | Parameterize roots; use explicit parsers and types; check archive contents, key uniqueness, feature/barcode alignment and expected dimensions. | Schema and unmatched-key counts; fail closed on ambiguous identities. |
| Measurement | Preserve original assay units and raw count layer separately from transformed layers; verify reference build, feature annotation and coordinate convention. | Nonnegative integral values for claimed count layers; no count-model use of log-normalized values. |
| Memory | Prefer sparse Matrix or disk-backed Bioconductor objects; inspect H5/H5AD assay/layer semantics before import. Use SingleCellExperiment/SummarizedExperiment when suitable; avoid unbounded as.matrix() or dense copies. | Assay dimensions and storage class; peak memory check on pilot; no silent densification. |
| Biological replication | Retain study, donor, specimen, library and cell keys separately. For condition-level scRNA-seq DE, aggregate validated counts by biological sample and cell type with donor-aware design (or justify another replicate-aware model). | Reconciled donor counts, per-group cell/sample counts, count-sum checks, paired/clustered design when required. |
| Composition | Keep expression state separate from cell-type abundance; record selection, sorting and sampling. A missing compartment is not a measured zero-expression profile. | Denominators and exclusions, cell-type annotation provenance, appropriate composition model if testing fractions. |
| Replication | Audit original versus derivative data, donor overlap and reused atlases before defining validation. Learn annotations, scores and transformations on discovery only unless using an independent frozen reference. | Source lineage map, fixed feature/score definition, independent evaluation partitions. |
| Model | Predefine contrast, estimand, covariates, minimum usable donors, filtering and multiplicity family; verify design rank and sample-level variance. | Donor-level precision, effect/CI, model diagnostics and sensitivity analysis; no unsupported fit. |
| Manuscript | Separate local ETL scripts and accepted analysis outputs from the R Markdown presentation layer. Use named chunks and computed tables/figures; refuse stale outputs with incompatible input/code versions. | Dependency lock, sessionInfo(), exact commands, input/output checksums, clean replay and visual acceptance. |

For a pseudobulk analysis, use a grouping key that retains the relevant biological sample and cell type. Repeated specimens from the same donor are not new independent replicates; combine technical replicates only when justified, or account for donor in the model. Require a prespecified minimum cell count for each usable sample-cell-type combination, count eligible donors after exclusions, and validate aggregation against original count totals. Do not apply an arbitrary universal cell-count threshold. For normalized-only input, use an appropriate alternative estimand or block count-based analysis. Keep a separately frozen feature dictionary and record unmapped/duplicated features. Do not infer causation or longitudinal progression from a cross-sectional atlas or pseudotime.

**Primary methodological evidence:** Squair et al. (2021), [Confronting false discoveries in single-cell differential expression](https://doi.org/10.1038/s41467-021-25960-2), demonstrates the importance of accounting for biological replicate variability. **Implementation reference:** [Bioconductor OSCA multi-sample comparisons, version 3.21, section 4.3](https://bioconductor.org/books/3.21/OSCA.multisample/multi-sample-comparisons.html) documents count aggregation by sample and cell type. Verified citation details and scope are recorded in [methodology source references](METHODOLOGY_SOURCE_REFERENCES.md#additional-method-sources--public-molecular-data). Match actual package APIs and versions to the pinned environment; these references do not certify a new adapter or research result. These gates are requirements, not evidence of execution.

## Biomedical AI, models and RAG

- Choose the independent unit of evaluation: **patient, donor, time, site, sequence family**, or another true independence level.
- Avoid using evaluation data for hyperparameter search, feature selection, normalization or imputation.
- Include calibration and precision-recall where class prevalence and clinical decisions require them.
- Use TRIPOD+AI for applicable prediction model reports and PROBAST+AI for bias/applicability appraisal; use STARD-AI for diagnostic accuracy and CONSORT-AI/SPIRIT-AI for applicable trials/protocols.
- For LLM/RAG experiments, freeze retrieval-corpus versions and model configuration; test citation entailment, nonanswers, subgroup errors and human oversight.
- The foundational RAG literature is not evidence that an LLM is safe for patient care.

## Readiness labels

**Source-linked** means a publication is traceable. **Code tested** means a specified implementation passed a stated fixture. **Scientifically reviewed** requires study-level appraisal. **Manuscript-ready** requires presentation and reporting review. **Clinically deployable** needs independent governance, safety evidence, authorizations and monitoring. Never silently promote one label into the next.


[Return to matrix](BIOMEDICAL_CODING_LITERATURE_MATRIX.md).

## Scientific report compilation and visual acceptance

Apply the [R Markdown PDF presentation acceptance workflow](RMARKDOWN_PDF_PRESENTATION_ACCEPTANCE.md) when a report contains mathematical notation, statistical tables, figures, or visible executable code. This extends G7 (manuscript figures) and G8 (computational replay) with explicit source, execution, knit, and page-image review stages. A successful source lint or knit alone does not certify publication-ready layout. Keep this method guidance study-neutral.

## Descriptive figure regression checks

For manuscript-oriented descriptive plots, apply [descriptive figure regression standards](DESCRIPTIVE_FIGURE_REGRESSION_STANDARDS.md) before clearing G2/G7/G8. These document observed ggplot2 manual-scale key collisions caused by named palette subsetting, in-panel legends obscuring data, and skewed violin densities requiring explicit axis transformations and original-scale estimator markers. The paired synthetic fixtures are in `scripts/test_descriptive_figure_contracts.R`. Screenshots are diagnostic inputs only; do not commit figures or participant-level records. Distinguish a *test specified* from a *test executed and passed*.
