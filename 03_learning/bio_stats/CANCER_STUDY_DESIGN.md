# Designing a Cancer Study: From Research Question to Defensible Sample Size

[Statistics foundations](BREAST_CANCER_STATISTICS_FOUNDATIONS.md) · [Distribution and power guide](BREAST_CANCER_DISTRIBUTIONS_AND_POWER.md) · [Worked breast cancer tests](BREAST_CANCER_WORKED_TEST_ATLAS.md) · [Design calculator](../examples/breast_cancer_study_design.R) · [Synthetic validation](../tests/test_breast_cancer_study_design.R) · [Study protocol template](../../templates/study-protocol.md)

**Independent teaching chapter · November 2026.** Breast cancer is the running narrative; methods transfer to other cancer sites. All numerical assumptions and scenarios below are hypothetical, **not observed trial results or treatment recommendations**. Core probability, hypothesis testing and power foundations follow the [eighth-edition methodological references](../../02_biomedical_coding/METHODOLOGY_SOURCE_REFERENCES.md). Modern protocol/reporting standards and oncology endpoint guidance are cited at the end. This is a learning resource, not a complete protocol ready for human-participant recruitment.

## Worked end-to-end companion

The [frozen synthetic breast cancer protocol-to-results exercise](BREAST_CANCER_PROTOCOL_TO_RESULTS.md) translates this design framework into [cohort generation and prespecified analysis](../examples/breast_cancer_protocol_replay.R), a [knit-ready Methods/Results report](../examples/breast_cancer_protocol_report.Rmd), and [replay tests](../tests/test_breast_cancer_protocol_replay.R). Outcomes are deliberately synthetic and cannot support clinical claims.

## 1. Begin with the research question, not the test

**Motivating question:** Among adults with a defined breast cancer subtype beginning specified treatment, does an intervention change the risk of pathological response compared with standard care?

A research question must name (a) target population, (b) exposure/treatment, (c) comparator, (d) outcome, (e) time horizon, (f) scientific purpose and (g) the *unit* enrolled and analyzed. "Find a statistically significant difference" is **not** a meaningful study objective.

- **Descriptive:** What fraction of a registry's eligible tumors are HER2-positive? Start with a defined registry cross-section; address selection and assay completeness.
- **Etiologic association:** Is exposure associated with later breast cancer incidence? Consider a cohort or case-control design; address confounding and time-related bias.
- **Intervention effect:** Does randomized A versus B change pathological response? A parallel-group randomized trial may fit; address recruitment, adherence, and intercurrent events.
- **Prognostic:** Does baseline stage predict recurrence by five years? Use an inception cohort with follow-up; evaluate calibration and transportability.
- **Diagnostic accuracy:** How accurately does a test detect a defined pathology reference? Consider a paired diagnostic-accuracy study; address spectrum bias and reference-standard quality.
- **Translational:** Which genes change in paired tumor specimens? Use a paired molecular or assay experiment; address biological replication, batch, and multiplicity.
- **Feasibility:** Can patients complete serial blood draws? A pilot or feasibility study can assess this; it is not powered for efficacy claims.

Randomization addresses baseline confounding *in expectation* for eligible trial participants; it does not automatically solve loss to follow-up, measurement error, postrandomization selection, or transportability.

## 2. Study diagram and design family

**Design-selection sequence:**

1. Start with the cancer research objective.
2. If treatment is assigned, select an appropriate randomized experiment (parallel, factorial, cluster, or adaptive).
3. If treatment is not assigned, select by goal: longitudinal cohort for incidence or prognosis; case-control for rare outcomes; cross-sectional sampling for prevalence; paired specimens or diagnostic-accuracy design for assay comparisons.
4. Define the estimand and primary endpoint.
5. Plan sample size, precision or power, and feasibility.
6. Specify the analysis plan, monitoring, privacy, and reporting.

In cohort work, establish eligibility, treatment/exposure assignment and follow-up time zero coherently; avoid immortal time bias. In a case-control study, odds ratios are natural, but disease incidence usually cannot be read from case-control sampling fractions. In cross-sectional prevalence work, justify the sampling design and weights before population claims. Repeated tumor cells are not independent patients.

## 3. Define the estimand before choosing a model

The *estimand* specifies the scientific treatment effect or contrast of interest: population, treatment conditions, endpoint, strategy for postbaseline intercurrent events, and summary measure. In a hypothetical randomized neoadjuvant trial, consider:

- **Population:** all randomized eligible participants with a specified disease definition.
- **Treatment:** assigned intervention versus standard care.
- **Variable:** pathological complete response determined at prespecified surgery, with documented assessment rules.
- **Intercurrent events:** treatment discontinuation, switching, surgery not performed, progression or death before assessment. Define each handling strategy explicitly; do not silently exclude participants.
- **Summary:** difference in pCR probability (intervention minus control) at the prespecified endpoint.

Treatment-policy, composite, hypothetical, while-on-treatment and principal-stratum strategies answer different questions; no single strategy is universally correct. A treatment-policy approach is not synonymous with a naive complete-case analysis. Specify data collection and statistical method to actually target the estimand. [ICH E9(R1)](https://www.fda.gov/media/148473/download) and the [estimands primer](https://www.bmj.com/content/384/bmj-2023-076316) explain these distinctions.

## 4. Choose and operationalize the endpoint

- **Pathological complete response:** prespecify pathology definition, denominator, and surgery window; a binary proportion difference or logistic model may fit. Address missing surgery or assessment and definition drift.
- **Tumor-size change:** collect baseline and post-treatment size with units and timing; consider paired change, ANCOVA, or a mixed model. Check measurement reproducibility.
- **Adverse-event grade:** define the ordered grade and event window; consider an ordinal model or table. Account for unequal follow-up and grading-version changes.
- **Disease-free survival:** define time zero, qualifying events, and event/censor timestamps; use Kaplan–Meier or Cox methods with endpoint-specific rules. State the definition and assessment schedule.
- **Progression-free survival:** define progression/death criteria, scans, and censor rules; use time-to-event methods. Address informative scans and interval assessment.
- **Overall survival:** record death date or final known-alive date; use survival methods. Consider long follow-up and competing noncancer deaths for cause-specific aims.
- **Cumulative recurrence incidence:** define first recurrence, death without recurrence, and censoring; use competing-risk cumulative incidence. Death cannot simply be censored for a risk estimand.
- **Gene-expression contrast:** retain raw counts, person/specimen IDs, batches, and replicate structure; use assay-aware differential expression with FDR control. Avoid pseudoreplication and leakage.

The FDA's [Clinical Trial Endpoints for Approval of Cancer Drugs and Biologics](https://www.fda.gov/regulatory-information/search-fda-guidance-documents/clinical-trial-endpoints-approval-cancer-drugs-and-biologics) is a relevant regulatory resource, not a blanket endorsement of any endpoint in this hypothetical study. The FDA's [August 2025 overall survival assessment guidance](https://www.fda.gov/regulatory-information/search-fda-guidance-documents/approaches-assessment-overall-survival-oncology-clinical-trials) is explicitly a **draft**, not final implementation guidance.

For a breast cancer study, document the exact pathological complete response definition, whether residual in situ disease is allowed, the nodal component, and the surgery assessment window. For recurrence endpoints, list the component events and competing-death rule. The [clinical-data chapter](../../oncology/chapters/CO-02-clinical-oncology-data.md#5-endpoint-semantics-and-the-denominator) supplies the breast-specific endpoint and source-selection distinctions; an acronym alone is not an analysis specification.

## 5. Select the primary statistical family and reporting target

- **Continuous baseline-adjusted marker:** target an adjusted mean difference; consider ANCOVA or a linear model (Welch applies to unadjusted independent means). Distinguish individual SD from estimator SE.
- **Binary pCR:** define a risk difference, relative risk, or odds ratio; plan with a two-proportion design or logistic/binomial model. Do not conflate odds and risk ratios.
- **Repeated biomarker measurements:** target a mean trajectory difference; consider a linear mixed model or GEE. Repeated rows are not independent patients.
- **Count of encounters:** target an incidence-rate ratio; consider Poisson GLM with log(person-time) offset and assess negative-binomial alternatives. Counts are not rates.
- **Time to first recurrence/death:** target a hazard or survival contrast; consider log-rank, Cox, or RMST as appropriate. A hazard ratio is not an event probability.
- **Multiple transcripts:** prespecify gene-wise differences; use limma, edgeR, or DESeq2 with multiplicity control. Separate technical from biological replicates.

**Choose the estimand first**; the test is an estimation procedure tailored to it. Noninferiority/equivalence studies require justified margins and separate design rules—not merely a nonsignificant superiority test.

## 6. Sample-size principles: all assumptions must be visible

A well-documented plan specifies the primary effect size deemed clinically meaningful, underlying event rate or SD, alpha and sidedness, power, allocation, expected missingness, correlation/clustering, timing and feasibility. Use external defensible evidence for assumed control rate/variance, and distinguish an *assumption* from measured truth. Sample-size software, formula version and parameter source belong in the protocol. [SPIRIT 2025](https://www.bmj.com/content/389/bmj-2024-081477) and its [explanation](https://pmc.ncbi.nlm.nih.gov/articles/PMC12128891/) describe these expectations.

### 6.1 Continuous endpoint, two independent groups

Let $\Delta=\mu_T-\mu_C$ be the target treatment-minus-control mean difference, $\sigma$ a common **planning standard deviation**, $\alpha$ the two-sided Type I error probability, and $1-\beta$ the target power. Write $z_q=\Phi^{-1}(q)$ for the $q$th standard-normal quantile. With equal allocation and independent observations, $\mathrm{Var}(\bar X_T-\bar X_C)=2\sigma^2/n$; a normal approximation therefore gives the unrounded requirement per group:

$$
n_{\mathrm{per\,group}}\approx
\frac{2(z_{1-\alpha/2}+z_{1-\beta})^2\sigma^2}{\Delta^2}.
$$

For a hypothetical **5-unit clinically meaningful score difference**, planning SD $\sigma=12$, two-sided $\alpha=0.05$ and power $=0.80$, calculate in R with:

```r
stats::power.t.test(
  delta=5, sd=12, sig.level=.05, power=.80,
  type="two.sample", alternative="two.sided"
)
```

**Round up** the unrounded per-arm $n$. The t-test routine differs slightly from the normal approximation; the formula and implementation must be labeled accordingly. The assumption of equal *planning* variance for sample-size calculations does not require using pooled Student t at analysis; an unequal-variance sensitivity scenario should be investigated for planned Welch inference.

For allocation ratio $r=n_{\mathrm{treatment}}/n_{\mathrm{control}}$ and equal planning SD, an approximate control-arm size is

$$
n_C\approx (z_{1-\alpha/2}+z_{1-\beta})^2
\frac{\sigma^2}{\Delta^2}\left(1+\frac{1}{r}\right),
\qquad n_T\approx r n_C.
$$

**Independent numerical teaching reference:** For the hypothetical $\Delta=5$, $\sigma=12$, $\alpha=0.05$ and power $=0.80$, the **normal-approximation** equal-arm calculation is **91 analyzable participants per arm** (rounded up). Assuming 10% missing primary endpoints gives **102 enrolled per arm** under the simple inflation rule. These are not the exact t-test requirements; the R companion also calculates `power.t.test()`, which must be reported separately after execution. For the hypothetical hazard ratio $HR=0.75$ and balanced allocation, the asymptotic Schoenfeld expression gives approximately **380 observed events**; this is not 380 recruited patients.

### 6.2 Binary response endpoint

Let the *hypothetical planning* control pCR probability be $p_1=0.30$ and intervention probability $p_2=0.45$, with absolute difference $|p_2-p_1|=0.15$. Use this R calculation for a standard equal-arm approximate design:

```r
stats::power.prop.test(
  p1=.30, p2=.45, power=.80, sig.level=.05,
  alternative="two.sided"
)
```

**Round up** each arm. In a protocol, identify the effect scale (risk difference, OR, etc.) and justify the assumed probabilities; do not call them historical trial results unless verified. Exact, score, regression-adjusted and simulation-based designs may require different sample sizes.

### 6.3 Attrition and missing primary outcomes

If `n_analyzable` is needed and a hypothetical fraction $\mathrm{loss}=0.10$ is expected not to supply analyzable endpoint data, naive inflation is

$$
n_{\mathrm{enroll}}=
\left\lceil\frac{n_{\mathrm{analyzable}}}{1-\mathrm{loss}}\right\rceil.
$$

For $n_{\mathrm{analyzable}}=91$ and $\ell=.10$, $\lceil91/.90\rceil=102$. This arithmetic increases recruitment; it does not repair outcome-dependent missingness, define how discontinuation or death enters the endpoint, or guarantee that the selected estimator targets the intended effect. Prespecify intercurrent-event strategies and missing-data assumptions separately in the [protocol template](../../templates/study-protocol.md), following [ICH E9(R1), final FDA guidance, §A.3 and §A.5](https://www.fda.gov/media/148473/download).

### 6.4 Repeated measurements and clustering

For $m=4$ approximately equal observations per cluster and intraclass correlation $\mathrm{ICC}=0.15$, the simple equal-cluster design effect is $DE=1+(m-1)\mathrm{ICC}=1.45$. Effective information is reduced; roughly multiply an independent-observation requirement by $DE$ **only as an illustrative cluster sampling approximation**. When measurements repeat within an individual, model the actual within-person covariance, time effects and dropout rather than treating $DE$ as a universal longitudinal sample-size multiplier.

### 6.5 Survival event-driven sample size

For two-group log-rank/Cox planning under a proportional-hazards approximation, target hazard ratio $HR=0.75$, balanced allocation $p=0.5$, two-sided $\alpha=0.05$, and power $=0.80$:

$$
D\approx
\frac{(z_{1-\alpha/2}+z_{1-\beta})^2}
{p(1-p)(\log HR)^2}.
$$

For hypothetical $\mathrm{HR}=.75$, $q=.5$, two-sided $\alpha=.05$ and power $.80$, the expression gives $D\approx379.352$, rounded up to **380 observed events**. The logarithm is natural. The formula is an asymptotic planning approximation for the specified survival contrast; its foundation is the [original proportional-hazards sample-size paper](https://pubmed.ncbi.nlm.nih.gov/6354290/).

The event requirement must be translated into recruitment using an accrual schedule, entry times, follow-up, baseline event distribution, dropout and endpoint-specific competing events. **Events and recruited participants are different quantities.** A guessed event fraction does not establish an adequate clinical design.

Proportional hazards alone does not remove every approximation. A [2026 methodological analysis](https://doi.org/10.1177/09622802261427024) examines the risk-set proportionality assumption behind this formula and shows why simulation can be valuable when that approximation is weak. Evaluate planned follow-up, unequal risk sets and departures from proportional hazards in design-specific scenarios; do not label this single calculation a simulation-validated trial design.

### 6.6 Multiple primary endpoints and interim analyses

Prespecify the hypothesis family, alpha allocation, co-primary success rule (AND versus OR), and any group-sequential monitoring before data collection. Bonferroni alpha/m is a conservative example for m primary claims; it is not the unique or always optimal procedure. Repeated unplanned looks at outcomes can inflate Type I error. Stopping boundaries, independent monitoring and adaptations require specialist review.

## 7. Three complete worked hypothetical proposals

- **Proposal A — Parallel randomized intervention.** Endpoint: pCR at surgery. Planning inputs: $p_0=0.30$, $p_1=0.45$, $\alpha=0.05$, 80% power, 1:1 allocation, and 10% unavailable. Risks: intercurrent events, pathology assessment, adherence, and missing surgery. Report participant flow, estimand, and risk-difference interval.
- **Proposal B — Prospective observational cohort.** Endpoint: first recurrence by five years. Planning inputs: baseline event assumptions, clinically relevant hazard ratio, and required events. Risks: confounding, censoring, time-zero bias, and competing death. Report cohort methods and prognostic discrimination/calibration where relevant.
- **Proposal C — Paired tumor molecular study.** Endpoint: prespecified log-expression change or gene-level FDR. Planning inputs: patient pairs, variance of the **paired difference**, assay batch, and FDR plan. Risks: missing pairs, specimen purity, and high-dimensional testing. Report paired estimates, intervals, FDR, and provenance.

**Worked decision for Proposal A.** For binary pCR, enroll participants, randomize independently within a planned scheme, record eligible N and assigned groups, prespecify whether missing surgery is treated as composite nonresponse or another defensible strategy, and define the analysis denominator. Use `power.prop.test()` for transparent initial planning, then rerun under more conservative control response rates, smaller clinically meaningful differences and greater loss. The answer is an *assumption-driven design scenario*, not a clinical recommendation or proof of power for the implemented study.

**Worked decision for Proposal B.** At diagnosis/defined eligibility, construct an inception cohort and explicitly begin follow-up. Identify all-cause death or recurrence as competing versus composite outcomes as defined; plan follow-up sufficiently to observe the target number of events. A baseline hazard and projected recruitment schedule matter more than merely stating "80% power." A naive Cox model is not a calibrated prognosis tool without validation.

**Worked decision for Proposal C.** Power a paired patient-level contrast using **SD of within-patient differences** rather than the independent cross-sectional SD; see `power.t.test(type="paired")` with a clinically relevant difference. For thousands of transcripts, FDR-aware simulation and biological replicates are necessary; a single-gene t-test sample size is not a genome-wide guarantee.

## 8. Bias, missingness and analysis populations

- **Selection/confounding:** document eligibility, source population, treatment selection, and measured covariates; use randomization or defensible adjustment with stated causal assumptions.
- **Immortal time:** document eligibility, time zero, and exposure timing; align entry or assignment with follow-up.
- **Measurement error:** document assay validation, pathology consistency, and blinded reading; use calibration, adjudication, and replicate checks.
- **Postrandomization exclusions:** report every assigned, treated, and analyzed participant; use an estimand-consistent primary analysis and sensitivity checks.
- **Missingness:** report observed/expected counts by arm, timing, and reasons; use justified multiple-imputation or model-based sensitivity and MNAR scenarios.
- **Cluster dependence:** retain patient/site/batch IDs; consider random effects, GEE, or design-aware standard errors.
- **Multiple looks/tests:** define the family and interim schedule; prespecify alpha spending, adjusted intervals, and FDR procedures.

**Analysis population is not an estimand.** Intention-to-treat terminology does not by itself solve missing responses. An intercurrent event, such as treatment switching, affects the interpretation or existence of an outcome; failure to collect a relevant measurement creates a missing-data problem. A composite strategy can define progression or death before surgery as failure, while an unavailable pathology report still needs its stated handling rule. Complete-case analysis changes the analyzed set; counting every unavailable assessment as nonresponse changes the response definition unless that endpoint was explicitly chosen. These decisions belong in the protocol, following [ICH E9(R1), §A.3–A.5](https://www.fda.gov/media/148473/download).

## 9. Reproducibility, ethics and governance

Before prospective human research, complete scientific/ethical review, enrollment consent pathway, trial registration where applicable, data stewardship and privacy controls. This public repository stores only synthetic fixtures, aggregate literature evidence and executable methods, never restricted participant-level records. Lock analysis code, variable dictionary, randomization/stratification plan, protocol version, primary analysis and allowable deviations **before** accessing unblinded endpoint comparisons. Treat adaptive design and interim efficacy monitoring as specialist activities.

**Release gates:** G0 sources; G1 data permission; G2 schema, units/IDs; G3 design/estimand; G5 assumptions/power/sensitivity; G7 figures; G8 clean independent replay. Model prediction adds G4 split/leakage and G9 held-out validation. Failing a gate blocks clinical claims even when code passes tests.

## 10. Researcher study-design worksheet

Copy these fields to the [protocol template](../../templates/study-protocol.md): objective and PICO; design; primary endpoint and assessment window; population/eligibility; independent unit; comparator; estimand and intercurrent-event strategies; primary contrast/alpha/sidedness; analysis method; clinically meaningful effect and evidence for control distribution; variance/event assumptions; target power; sample size and allocation; missingness/attrition; clustering; accrual and survival follow-up; multiplicity/interim looks; safeguards and privacy; bias limitations; source citations; software versions; sensitivity scenarios; prospective registration and protocol freeze.

## References and guideline hierarchy

1. *Fundamentals of Biostatistics*, 8th ed. (2016): see the [canonical methodology bibliography](../../02_biomedical_coding/METHODOLOGY_SOURCE_REFERENCES.md) for full author attribution, edition and source-review scope.
2. [SPIRIT 2025 randomized trial protocol guidance](https://www.bmj.com/content/389/bmj-2024-081477); [explanation of sample-size reporting](https://pmc.ncbi.nlm.nih.gov/articles/PMC12128891/).
3. [CONSORT 2025 randomized trial reporting guidance](https://pmc.ncbi.nlm.nih.gov/articles/PMC11995449/), particularly endpoints, sample size, participant flow and missing data.
4. [ICH E9(R1), estimands and sensitivity analysis, final FDA guidance (May 2021)](https://www.fda.gov/media/148473/download); [2024 BMJ primer](https://www.bmj.com/content/384/bmj-2023-076316).
5. [FDA oncology endpoints guidance page](https://www.fda.gov/regulatory-information/search-fda-guidance-documents/clinical-trial-endpoints-approval-cancer-drugs-and-biologics); [FDA August 2025 overall survival draft guidance](https://www.fda.gov/regulatory-information/search-fda-guidance-documents/approaches-assessment-overall-survival-oncology-clinical-trials) (**draft**, not final).
6. [STROBE observational study reporting](https://www.strobe-statement.org/checklists/); [TRIPOD+AI predictive model reporting](https://www.tripod-statement.org/).

**Verification scope:** On 2026-11-21, the displayed normal-approximation, attrition and event-count arithmetic was independently replayed in Python. This is distinct from executing the [design R module](../examples/breast_cancer_study_design.R) and its [tests](../tests/test_breast_cancer_study_design.R), which require a working R installation. Guideline citations support design/reporting principles, not the hypothetical planning assumptions.
