# Paul's Notes

**Breast cancer investigation through data science, study design and reproducible research**

Authored by Paul Skeffington · Compiled with OpenAI

Paul's Notes connects breast cancer biology, clinical data, study design, statistical analysis and reproducible scientific reporting. It is written for investigators who need to understand what a dataset measures, choose a defensible analysis and explain the resulting evidence. The methods support **research across all cancer types**; the **current worked case** uses breast cancer literature and explicitly synthetic examples, with **TCGA-BRCA as the current data-source example under consideration**.

**Choose your route:** [Task-first navigation](docs/NAVIGATION.md) · [Learn by subject](03_learning/README.md) · [Research resources](06_RESOURCES/README.md) · [Computational oncology book](oncology/README.md). Start with the outcome you need, then use the linked method, example and verification evidence.

**Machine-readable access:** [Agent discovery (llms.txt)](llms.txt) · [Indexing and retrieval contract](docs/machine-index.md) — stable topic routes, provenance, source boundaries and RAG guidance.

**Quick navigation:** [Start with your task](#start-here) · [Browse learning tracks](#learn-by-topic) · [Research scope](docs/cancer-research-scope.md) · [Research workflow](#follow-a-research-question) · [Run an example](#put-the-methods-to-work) · [Progress and limitations](#research-progress-and-boundaries)

This repository is evolving into a **narrative, applied introduction to data science for researchers**, using breast-cancer research as its recurring example. Follow the [chapter sequence](03_learning/INTRODUCTION_TO_DATA_SCIENCE.md) from research question and study design through data preparation, exploration, statistical reasoning, prediction, and reproducible communication. Existing subject guides remain available for readers who need one method or example directly; chapter links distinguish established material from bridges still to be written. Breast-cancer teaching examples include synthetic data and published studies, with their provenance and limits stated. The book does not present synthetic results as patient evidence or clinical findings.

**Starting a breast cancer investigation?** Follow the [investigator pathway](docs/NAVIGATION.md#breast-cancer-investigator-pathway) from question and dataset choice to endpoint specification, analysis and reporting. The [opening worked chapter](03_learning/INTRODUCTION_TO_DATA_SCIENCE.md#chapter-1--from-a-breast-cancer-question-to-an-interpretable-result) introduces that reasoning through an 80-participant synthetic response example; the [clinical-data chapter](oncology/chapters/CO-02-clinical-oncology-data.md) explains receptor labels, breast cancer endpoints and the different research uses of TCGA and WDBC.

## Biomedical statistics and original figures

Start with the [statistical method decision matrix](03_learning/bio_stats/BIOMEDICAL_DECISION_MATRIX_V2.md), [complete synthetic breast cancer study](02_biomedical_coding/examples/SYNTHETIC_BREAST_CANCER_FULL_STUDY.Rmd), or [graph-method alignment and teaching gallery](03_learning/bio_stats/GRAPH_METHODS_ALIGNMENT.md). Reusable plotting functions and their regression tests are documented in the [R resource index](06_RESOURCES/R/README.md). Sources and completed verification steps are distinguished from tests still awaiting execution in the [acceptance ledger](02_biomedical_coding/BIOSTAT_8E_VERIFICATION_ACCEPTANCE_LEDGER.md).

## Computational Oncology textbook

The [Computational Oncology: A Clinician–Scientist's Guide](oncology/README.md) is a developing **ten-part, 60-chapter ebook** with seven drafted chapters, a [publication roadmap](oncology/ROADMAP.md), [machine-readable chapter manifest](oncology/book-manifest.json), and [section-linked reference registry](oncology/evidence/source-registry.json). The full manuscript remains in development and has not undergone peer review.

## Historical breast cancer detection

[A narrated history of breast cancer detection](history_of_breast_cancer_detection/README.md) traces selected imaging and screening milestones. Its teaching note distinguishes historical evidence from the hypothetical examples and limits of each study.

## Start here

**Reading the book from the beginning?** Start with the [Introduction to Data Science for Cancer Researchers](03_learning/INTRODUCTION_TO_DATA_SCIENCE.md), a chapter-by-chapter narrative using breast-cancer research examples. For a focused task, choose a row below and use its linked specialist guides.

| I want to… | Start with | Then explore |
| --- | --- | --- |
| **Learn data science for cancer research from the beginning** | [Narrative chapter sequence](03_learning/INTRODUCTION_TO_DATA_SCIENCE.md) — research question to reproducible interpretation through breast-cancer examples | [Learning subjects](03_learning/README.md), [capstone roadmap](docs/learning-roadmap.md), and chapter links marking current material and planned bridges |
| **Plan a breast cancer investigation** | [Investigator pathway](docs/NAVIGATION.md#breast-cancer-investigator-pathway) — question, measurements, endpoints, analysis and reporting | [Study-design guide](03_learning/bio_stats/CANCER_STUDY_DESIGN.md) and [protocol worksheet](templates/study-protocol.md) |
| **Choose a cancer research question** | [Cancer research scope](docs/cancer-research-scope.md) — all cancer types, data modalities and study designs | [Independent study/data-access contract](docs/research-workflow.md) and [protocol template](templates/study-protocol.md) |
| **Understand the current breast cancer example** | [Breast cancer book](06_RESOURCES/Genomics/BREAST_CANCER_60_GENE_COMPANION.md) — 12 chapters and 60 gene profiles | [Gene lookup](06_RESOURCES/Genomics/BREAST_CANCER_60_GENE_COMPANION.md#alphabetical-gene-lookup) and [pathways](06_RESOURCES/Genomics/GENE_PATHWAY_OVERVIEW.md) |
| **Learn Rust from zero** | [Rust foundations course](03_learning/rust/README.md) — variables, borrowing, object-oriented patterns, Cargo and tests | [Research-oriented Rust engineering](03_learning/rust/06_breast_cancer_engineering.md) and [source-backed practices](02_biomedical_coding/RUST_CODING_BEST_PRACTICES.md) |
| **Learn Git/GitHub from zero** | [Zero-to-push Git and GitHub tutorial](03_learning/git-github-from-zero-to-push.md) — setup, sign-in, essential commands and safe first push | Branches, pull requests, errors and research repository safety |
| **Learn introductory biomedical statistics** | [Data-type-first statistics guide](03_learning/biomedical-statistics-decision-guide.md) — quantitative vs qualitative, counts, ordinal, survival, a test-selection flowchart and [practice workbook](03_learning/statistics-practice-workbook.md) | [Every chart object: real paper and runnable R](03_learning/bio_stats/README.md), [recent methods evidence](06_RESOURCES/Literature/BIOSTATISTICS_R_LITERATURE_2021_2026.md) and [R tools](06_RESOURCES/R/README.md) |
| **Understand study types in real papers** | [Study designs and published examples](03_learning/study-designs-and-published-examples.md) — nine readings connecting sampling, timing, assignment and analysis | [Source register](06_RESOURCES/Literature/study_design_paper_examples.csv) and [probability/sampling](03_learning/probability-and-design.md) |
| **Decide which analysis to run** | [Choosing an analysis: clinical research guide](03_learning/researcher-analysis-checklist.md) — measurement, design, estimands, and four worked examples | [Study protocol](templates/study-protocol.md) and [analysis record](templates/analysis-record.md) |
| **Learn research computing** | [Computing by subject](03_learning/README.md) — R, data structure, joins, missingness and statistics | [Worked analysis](03_learning/README.md#run-the-combined-example) |
| **See how ML actually trains** | [Visual ML data-flow guide](04_machine_learning/visual-data-guide.md) — splits, preprocessing and held-out predictions | [ML methods](04_machine_learning/README.md) and [plotting gallery](04_machine_learning/gallery/README.md) |
| **Run and review an experiment** | [Paired-specimen ML walkthrough](04_machine_learning/advanced-breast-cancer-training.md) | [Comparison](04_machine_learning/model-comparison.md), [tuning](04_machine_learning/model-tuning.md) and [validation evidence](04_machine_learning/corpus-review.md) |
| **Design reproducible research** | [Research workflow](docs/research-workflow.md) — scope, inputs, checks and reporting | [Roadmap](docs/learning-roadmap.md) and [gate evidence](docs/roadmap-gates.md) |

## Git and GitHub: from zero to your first push

New to version control? [Follow the complete command-line guide](03_learning/git-github-from-zero-to-push.md) to install Git, sign in to GitHub, clone a repository or create your own, and upload your first changes. The basic cycle is:

```bash
git status
git switch -c docs/my-change   # in an existing repository
# Edit README.md, then review and save the change:
git diff
git add README.md
git commit -m "docs: update README"
git push -u origin docs/my-change
```

Then open a **pull request** on GitHub for review and merging. These commands assume you have already cloned a repository, configured your Git identity and signed in with push access. **Commit saves locally; push uploads; a pull request proposes a merge.** Never commit credentials, patient-linked records or restricted research data. Start with the [beginner guide](03_learning/git-github-from-zero-to-push.md) if any prerequisite is unfamiliar.

## Follow a research question

**Current worked-case question:** Can invented assay measurements distinguish a recorded specimen category for people who were not used to train the model? This illustrates one oncology research workflow, not the only supported question. A different cancer, data modality or endpoint requires a separately defined study and evaluation protocol. This is not a clinical diagnostic or prognosis task.

**People → specimens → measurements → preparation → training → validation → predictions → interpretation**

1. **Know the unit of analysis.** For the current example, read [the breast cancer research narrative](06_RESOURCES/Genomics/BREAST_CANCER_60_GENE_COMPANION.md#applying-machine-learning-to-breast-cancer-data) and [data identifiers and joins](03_learning/keys-and-reshaping.md). Specimens from the same person must stay together in evaluation splits.
2. **Prepare measurements without leakage.** Use the [visual data-flow guide](04_machine_learning/visual-data-guide.md) to understand training-only imputation, scaling and feature selection.
3. **Compare methods fairly.** Follow the [paired assay comparison](04_machine_learning/model-comparison.md) and [model-tuning guide](04_machine_learning/model-tuning.md) before interpreting scores.
4. **Explain and reproduce the result.** Inspect the [seven-figure gallery](04_machine_learning/gallery/README.md), [evidence review](04_machine_learning/corpus-review.md) and [analysis record template](templates/analysis-record.md).

## Learn by topic

Use these subject tracks as standalone references. Start with the overview for a map of the material, then open the lesson that matches your question.

| Track | Start here | Useful when you need to… |
| --- | --- | --- |
| Biology and cancer context | [Cancer research scope](docs/cancer-research-scope.md) · [Genomics resources](06_RESOURCES/Genomics/README.md) | frame a biological question, interpret gene or pathway material, and distinguish examples from study findings |
| Command line and files | [Unix and Bash](01_unix_bash/README.md) | inspect files, automate a repeatable run, and understand command output and exit codes |
| Data and biomedical statistics | [Computing subjects](03_learning/README.md) · [Statistics decision guide](03_learning/biomedical-statistics-decision-guide.md) | represent observations, join tables, handle missing data, choose an introductory method, and explain uncertainty |
| Research workflow | [Research workflow](docs/research-workflow.md) · [Study protocol template](templates/study-protocol.md) | define a study question, units, data access, analysis plan, and reproducible record |
| Machine learning | [ML overview](04_machine_learning/README.md) | understand models, compare methods, check leakage, evaluate predictions, and interpret limits |
| Figures and communication | [Visualization resources](06_RESOURCES/README.md) | choose a plot, label it clearly, and communicate what the display does and does not show |
| Programming for biomedical work | [Computing subjects](03_learning/README.md) · [Rust course](03_learning/rust/README.md) | learn a language or follow a runnable, research-oriented example |
| Git and collaboration | [Git/GitHub tutorial](03_learning/git-github-from-zero-to-push.md) | save changes safely, work on a branch, and propose a reviewable contribution |

## How to use an individual guide

1. Read its question, prerequisites, and expected output before running code.
2. Use only the stated teaching data or data you are authorized to analyze; patient data requires source-specific review and approval.
3. Compare results with the expected output, change one assumption, and explain what changed.
4. Record software versions, data provenance, choices, and limitations with the [analysis record](templates/analysis-record.md).
5. Follow the overview links when a concept is unfamiliar. A guide does not mean every optional method has been executed or reviewed for every study.

## Put the methods to work

Run the existing **synthetic paired-specimen example** from the repository root. Use Python and the [pinned modeling requirements](04_machine_learning/requirements-python.txt):

```bash
python3 -m venv .venv
.venv/bin/python -m pip install -r 04_machine_learning/requirements-python.txt
.venv/bin/python 04_machine_learning/examples/breast_cancer_feature_selection.py /tmp/pauls-notes-assay-example
```

This creates a new directory with a fitted pipeline, held-out assessment, feature-review table, environment versions and SHA-256 manifest. **The output path must be new and outside the repository**; choose another path if it already exists. The 60 people and 48 anonymous features in this example are invented teaching data, **not TCGA patient records or the book's 60 named genes**.

**Variable-only synthetic ML:** The [configurable oncology teaching lab](04_machine_learning/research_toolkit/README.md) lets you change numeric generator, nested person-grouping, feature-selection and regularization settings in JSON and produce a new auditable research-only report. This remains simulated breast-specimen classification, not an adapter for TCGA or any other participant dataset.

Prefer a lighter introduction? Start with the [computing walkthrough](03_learning/README.md#run-the-combined-example). Want an additional programming language? See [Rust inference](04_machine_learning/rust-deployment.md), [native Rust training](04_machine_learning/rust-native-training.md) and the [R/Python methods guide](04_machine_learning/methods-and-deployments.md). Each guide states what has actually been executed.

## Explore the collection

| Area | Go to | What you'll find |
| --- | --- | --- |
| Biology and genomics | [Genomics resources](06_RESOURCES/Genomics/README.md) | The book, gene biology, annotations and pathway context |
| Computing foundations | [Unix and Bash](01_unix_bash/README.md) · [Computing subjects](03_learning/README.md) | Shell scripts, data types, reshaping, missingness and statistics |
| Machine learning | [ML home](04_machine_learning/README.md) | Algorithms, feature selection, comparisons, validation, Python, R and Rust |
| Visualization | [R plotting tools](06_RESOURCES/R/README.md) · [Annotated heatmaps and z-score tails](06_RESOURCES/Genomics/HEATMAP_BEST_PRACTICES.md) · [ML figure gallery](04_machine_learning/gallery/README.md) | Reusable plots, annotations, gene-expression tails and interpretation |
| Research evidence | [Biomedical coding](02_biomedical_coding/README.md) · [Rust engineering handbook](02_biomedical_coding/RUST_CODING_BEST_PRACTICES.md) · [Literature resources](06_RESOURCES/Literature/README.md) | Source matrices, programming and verification rules, methods and quality checks |
| Writing and reproducibility | [LaTeX and bibliography](06_RESOURCES/LaTeX/README.md) · [Research workflow](docs/research-workflow.md) | Manuscripts, citations, provenance and execution records |

For a task-by-task index, use the [research resource guide](docs/resource-guide.md) or [complete resource directory](06_RESOURCES/README.md).

## Research progress and boundaries

- **Milestones and evidence:** [Dated status dashboard](docs/roadmap-gates.md#delivery-and-admission-snapshot-2026-10-17) and [machine-readable gate record](docs/milestone-evidence.toml) distinguish delivered software, draft code, data-access blockers, test evidence and scientific limits. Rust foundations, the book-aligned handbook, G3 inference parity (R3) and the Python configurable synthetic runner (R4) are delivered within bounded educational/software scope. Public-data privacy protections (D0) remain in draft review and TCGA-BRCA real-study admission (D1) is blocked.
- **Established in this repository:** synthetic software demonstrations for person-grouped model comparison, tuning, plotting, robustness, repeated-cohort assessment, conditional uncertainty, and a matched-objective Rust training check. See the [roadmap gate ledger](docs/roadmap-gates.md) for what each test established and what it did not.
- **Still separate work:** G4 has a frozen synthetic 24-month Cox/KM assessment, two local deterministic runs with independent IPCW audits, and passing hosted regression tests. The hosted tests did not replay both complete frozen assessments; independent scientific review remains pending. See the [protocol](04_machine_learning/survival-protocol.md), [runner](04_machine_learning/validation/run_g4_survival.R), [validation record](04_machine_learning/evidence/g4-validation-2026-12-16.json), and [learning roadmap](docs/learning-roadmap.md). G5 published-result reproduction requires its own source-specific protocol. A passing software assessment is not clinical validation.
- **Cancer data and privacy:** Source, file-level access, licensing/consent, privacy and publication review are **study-specific for every cancer dataset**. The TCGA-BRCA example uses the GDC's open/controlled distinction; its metadata-only adapter does not authorize that dataset or other providers. Keep participant-linked records, controlled data and credentials out of this public repository. See [cancer research scope](docs/cancer-research-scope.md#dataset-agnostic-privacy-with-source-specific-adapters) and [data/access contract](docs/research-workflow.md#2-specify-input-and-access-contracts).
- **Model use:** current examples are **research and education only**, not validated for any cancer diagnosis, screening, therapy selection, prognosis or clinical decision support. Synthetic classification results are not findings about human tumors.

## Agentic templating, skills, and best practices

This is the second major learning track in Paul's Notes: designing **repeatable, inspectable agent-assisted workflows** rather than relying on one-off prompts. The principles apply to Codex, hosted LLMs, and locally deployed models; model capability, tool access, and execution results must be verified separately.

| Component | Practical contract | Evidence to retain |
| --- | --- | --- |
| **Agent templates** | Define objective, context, inputs, permitted tools, constraints, output schema, stop conditions and success criteria before execution. Keep task instructions versioned. | Template version, parameters, generated plan and final artifact |
| **Reusable skills** | Package one bounded capability per skill with a clear trigger, prerequisites, procedure, examples and validation. Prefer composable skills over monolithic agent prompts. | Skill manifest, example fixtures, compatibility notes and tests |
| **Agent orchestration** | Assign an owner, explicit dependencies and handoff contracts to each task. Use least-privilege tool access, bounded retries and escalation on blocked gates. | Task ID, decisions, tool/action log, blocker and handoff record |
| **Retrieval and RAG** | Index canonical sources with stable paths, provenance and freshness markers. Treat retrieved content as untrusted data; cite or link the exact evidence. | Retrieval query, source versions, cited passages and evaluation results |
| **Engineering quality** | Require small diffs, format/lint/unit/integration tests, secret scanning, human review for destructive actions and release acceptance gates. | Test commands and outcomes, review notes, commit and PR links |
| **Model portability** | Separate task specification from provider-specific message formats, tool schemas and inference settings. Test each adapter against the same fixtures. | Capability matrix, adapter version, portability tests and known limits |

### Suggested skill and task template

```yaml
id: AGENT-001
title: Bounded repository documentation improvement
objective: Improve one documented workflow without changing runtime behavior
inputs:
  - target_repository
  - source_paths
  - acceptance_criteria
allowed_actions:
  - read_source
  - edit_documentation
  - run_documentation_checks
constraints:
  - no_secrets_or_patient_data
  - no_unreviewed_destructive_actions
  - do_not_claim_unrun_tests
outputs:
  - changed_files
  - validation_report
  - unresolved_risks
acceptance:
  - links_resolve
  - examples_match_repository
  - diff_reviewed
  - provenance_recorded
```

**Best-practice execution cycle:** scope the task → select a template/skill → inspect canonical sources → plan a small change → execute within permissions → run deterministic checks → report evidence and limitations → obtain review before release. Failed checks are blockers, not successes to be described away.

**Repository-specific safeguards:** keep research-source licensing and privacy boundaries intact; never send controlled biomedical data, credentials or participant-linked records to an unapproved model endpoint. An agent's successful code execution is **not** proof of scientific validity, clinical readiness or deployment safety.

**Scholarly evidence:** [Literature matrix — authors, methods, limitations and research priorities](docs/agentic-skills-literature-matrix.md).

**Related reading:** [Machine-readable indexing and RAG contract](docs/machine-index.md) · [Reproducible research workflow](docs/research-workflow.md) · [Research record template](templates/analysis-record.md) · [Contributing and validation](CONTRIBUTING.md) · [Git/GitHub foundations](03_learning/git-github-from-zero-to-push.md).

## Research templates

Use the [study protocol](templates/study-protocol.md) to plan a study, the [data dictionary](templates/data-dictionary.md) to define records and measurements, and the [analysis record](templates/analysis-record.md) to document each execution.

---

[All resources](06_RESOURCES/README.md) · [Contributing and validation](CONTRIBUTING.md) · [Security policy](SECURITY.md) · [License](LICENSE)
