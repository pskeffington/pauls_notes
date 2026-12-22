# CO-07 — Randomness and Probability

*Computational Oncology: A Clinician–Scientist's Guide · Part II · Draft 0.1*
[Book home](../README.md) · [Introduction](../INTRODUCTION.md) · [CO-06 calculus and matrices](CO-06-essential-mathematics-ii.md) · [Roadmap](../ROADMAP.md) · [Evidence policy](../evidence/README.md)

## Why probability belongs in cancer research

Cancer studies observe only a finite set of people, tumors, specimens, images or events. Probability gives a language for events and uncertainty under a stated sampling or measurement model. It also explains why a test's sensitivity is not the probability that a person with a positive result has the condition: those are different conditional probabilities, and the latter depends on the condition's prevalence in the tested population. OpenStax introduces event rules and Bayes' theorem; FDA guidance treats sensitivity and specificity as distinct test-performance quantities and emphasizes the intended-use population and reference standard.

This chapter uses a **hypothetical test in a wholly synthetic population**. Its prevalence and test characteristics are arithmetic inputs, not evidence about any cancer, assay, screening program or patient. No individual diagnosis or clinical recommendation follows from the calculations.

**Guiding question:** When a result is observed, how should a prior event probability and the test's error rates combine—and what assumptions are needed before the resulting probability means anything useful?

**Section references:** [OpenStax: Two Basic Rules of Probability](https://openstax.org/books/introductory-statistics-2e/pages/3-3-two-basic-rules-of-probability) · [OpenStax: Probability Theory and Bayes' Theorem](https://openstax.org/books/principles-data-science/pages/3-4-probability-theory) · [FDA: Statistical Guidance on Reporting Diagnostic Test Results (2007)](https://www.fda.gov/regulatory-information/search-fda-guidance-documents/statistical-guidance-reporting-results-studies-evaluating-diagnostic-tests-guidance-industry-and-fda)

## Learning outcomes and prerequisites

After this chapter, a learner can (1) define an event and its conditioning event; (2) distinguish joint, conditional, marginal and complementary probabilities; (3) use the addition, multiplication and total-probability rules; (4) distinguish independence from mutual exclusivity; (5) derive and use Bayes' theorem; (6) reconstruct sensitivity, specificity, PPV and NPV from a two-by-two table; (7) show how a changed prevalence shifts predictive values while sensitivity and specificity are held fixed; and (8) reproduce the synthetic examples in base R and Python.

Read [CO-06](CO-06-essential-mathematics-ii.md) for notation and reproducible arithmetic. This chapter assumes only fractions, ratios and algebra. Its example uses a single binary condition and a single binary test result; multiple categories and count distributions follow in later chapters.

**Section references:** [OpenStax: Introductory Statistics Probability Terminology](https://openstax.org/books/introductory-statistics-2e/pages/3-key-terms) · [OpenStax: Probability Theory and Bayes' Theorem](https://openstax.org/books/principles-data-science/pages/3-4-probability-theory)

## 1. Events, complements and probability

A **sample space** lists the possible outcomes for a defined experiment or sampling procedure. An **event** is a set of outcomes. For a hypothetical one-person test, let $D$ mean “the defined target condition is present” and let $T^+$ mean “the test result is positive.” The complements are $D^c$ and $T^-$. Define the person, condition, assay result, reference standard, setting and time window before assigning probabilities.

For any event $A$, $0\leq P(A)\leq1$ and $P(A^c)=1-P(A)$. A value of 0.2 means a one-fifth probability under the stated model; it is not a fractional person. With a fully enumerated finite sample space in which outcomes are equally likely, $P(A)$ is the number of outcomes in $A$ divided by the number in the sample space. Outcomes are not automatically equally likely, and records, visits, cells and specimens are not interchangeable sampling units.

**Section references:** [OpenStax: Introductory Statistics Probability Terminology](https://openstax.org/books/introductory-statistics-2e/pages/3-key-terms) · [OpenStax: Probability Theory and Bayes' Theorem](https://openstax.org/books/principles-data-science/pages/3-4-probability-theory)

## 2. Joint, union and independent events

$P(A\cap B)$ is the probability that both events occur. $P(A\cup B)$ is the probability that at least one occurs:

$$
P(A\cup B)=P(A)+P(B)-P(A\cap B).
$$

The intersection is subtracted once because it appears in both marginal probabilities. If $A$ and $B$ are **mutually exclusive**, $P(A\cap B)=0$, so the union reduces to a sum. If they are **independent**, $P(A\cap B)=P(A)P(B)$; knowing one occurred does not change the probability of the other. These terms are not synonyms. Two mutually exclusive events with nonzero probabilities cannot be independent.

For a test and condition, the events $D$ and $T^+$ are generally dependent: the test is intended to perform differently by condition status. Do not multiply their marginal probabilities unless independence is justified. The [OpenStax event rules](https://openstax.org/books/introductory-statistics-2e/pages/3-3-two-basic-rules-of-probability) provide worked examples of joint events, unions and independence.

**Section references:** [OpenStax: Two Basic Rules of Probability](https://openstax.org/books/introductory-statistics-2e/pages/3-3-two-basic-rules-of-probability)

## 3. Conditional probability

Conditional probability changes the reference set. For $P(B)>0$,

$$
P(A\mid B)=\frac{P(A\cap B)}{P(B)},\qquad
P(A\cap B)=P(A\mid B)P(B).
$$

Read $P(A\mid B)$ as “the probability of $A$ among cases where $B$ is known to hold.” Direction matters: $P(D\mid T^+)$ asks how often the condition is present among positive results; $P(T^+\mid D)$ asks how often the test is positive among people who have the condition. Both probabilities have the same numerator, $P(D\cap T^+)$. Positive predictive value divides it by $P(T^+)$, while sensitivity divides it by $P(D)$.

Conditional probability also gives a test of independence: where $P(B)>0$, events are independent exactly when $P(A\mid B)=P(A)$. A probability conditioned on an impossible event is undefined. An empty table denominator therefore cannot be silently converted to zero.

**Section references:** [OpenStax: Two Basic Rules of Probability](https://openstax.org/books/introductory-statistics-2e/pages/3-3-two-basic-rules-of-probability) · [OpenStax: Introductory Statistics Probability Terminology](https://openstax.org/books/introductory-statistics-2e/pages/3-key-terms)

## 4. Partitions and the law of total probability

Events $B_1,\ldots,B_k$ form a partition when they are pairwise disjoint and together cover the sample space. For any event $A$,

$$
P(A)=\sum_{j=1}^{k}P(A\mid B_j)P(B_j).
$$

For the binary condition example, $D$ and $D^c$ partition the population. Thus a positive test can arise from a true positive or a false positive:

$$
P(T^+)=P(T^+\mid D)P(D)+P(T^+\mid D^c)P(D^c).
$$

This denominator is essential in Bayes' theorem. A test-positive probability includes both pathways; it is not the sensitivity alone. For multiple strata, the partition must include every mutually exclusive group relevant to the target population, with probabilities that sum to one.

**Section references:** [OpenStax: Probability Theory and Bayes' Theorem](https://openstax.org/books/principles-data-science/pages/3-4-probability-theory) · [CDC-EIS: HIV Antibody Screening Case Study 871-703 (2003 guide)](https://www.cdc.gov/eis/downloads/xscreening-hiv-student-871-703.pdf)

## 5. Bayes' theorem updates a conditional probability

Using the definition of conditional probability and the total-probability denominator gives:

$$
P(D\mid T^+)=
\frac{P(T^+\mid D)P(D)}
{P(T^+\mid D)P(D)+P(T^+\mid D^c)P(D^c)}.
$$

The prior is $P(D)$ for the specified target population before conditioning on this test result. The likelihood terms describe the test-result probabilities conditional on condition status. The posterior is $P(D\mid T^+)$ within the population represented by the inputs. “Prior,” “likelihood” and “posterior” name roles in this probability calculation; they do not turn assumed or borrowed inputs into observed evidence.

For a negative result, the corresponding condition probability is:

$$
P(D\mid T^-)=
\frac{P(T^-\mid D)P(D)}
{P(T^-\mid D)P(D)+P(T^-\mid D^c)P(D^c)}.
$$

The negative predictive value is its complement, $P(D^c\mid T^-)=1-P(D\mid T^-)$. The [OpenStax derivation](https://openstax.org/books/principles-data-science/pages/3-4-probability-theory) and [CDC historical HIV screening exercise](https://www.cdc.gov/eis/downloads/xscreening-hiv-student-871-703.pdf) show how base frequency and test characteristics enter the calculation.

**Section references:** [OpenStax: Probability Theory and Bayes' Theorem](https://openstax.org/books/principles-data-science/pages/3-4-probability-theory) · [CDC-EIS: HIV Antibody Screening Case Study 871-703 (2003 guide)](https://www.cdc.gov/eis/downloads/xscreening-hiv-student-871-703.pdf)

## 6. A hypothetical screening table and the base-rate effect

Assume, solely for arithmetic, a population of 10,000, prevalence $P(D)=0.01$, sensitivity $P(T^+\mid D)=0.90$, and specificity $P(T^-\mid D^c)=0.95$. Therefore the false-positive probability among those without the condition is 0.05. Expected counts are:

| Synthetic expected cell | Count |
| --- | ---: |
| True positive | $10{,}000(0.01)(0.90)=90$ |
| False negative | $10{,}000(0.01)(0.10)=10$ |
| False positive | $10{,}000(0.99)(0.05)=495$ |
| True negative | $10{,}000(0.99)(0.95)=9{,}405$ |

These are **expected counts under the hypothetical probability model**, not an observed cohort. The test is positive for 585 people in expectation, 90 of whom belong to the target-condition group. Consequently:

$$
\mathrm{PPV}=P(D\mid T^+)=\frac{90}{90+495}=0.1538.
$$

This predictive value is 15.38%.

$$
\mathrm{NPV}=P(D^c\mid T^-)=\frac{9{,}405}{9{,}405+10}=0.9989.
$$

This predictive value is 99.89%.

Sensitivity is 90%, but only about 15% of positive results correspond to the condition under these specific assumptions. The statements differ because they condition on different events. The same sensitivity and specificity at a hypothetical 5% prevalence yield $450$ expected true positives and $475$ expected false positives per 10,000; PPV is $450/(450+475)=0.4865$, or 48.65%. The prevalence changed; the assumed test characteristics did not.

FDA guidance describes sensitivity and specificity together and calls for studies representative of the test's intended-use population and comparison to an appropriate reference standard. Predictive values calculated from assumed population prevalence cannot repair biased sampling, an unsuitable reference standard, or test-performance estimates that fail to transport to the target setting. Neither this synthetic example nor a high NPV demonstrates clinical benefit.

**Section references:** [FDA: Statistical Guidance on Reporting Diagnostic Test Results (2007)](https://www.fda.gov/regulatory-information/search-fda-guidance-documents/statistical-guidance-reporting-results-studies-evaluating-diagnostic-tests-guidance-industry-and-fda) · [CDC-EIS: HIV Antibody Screening Case Study 871-703 (2003 guide)](https://www.cdc.gov/eis/downloads/xscreening-hiv-student-871-703.pdf)

## 7. Likelihood ratios and sequential evidence

When sensitivity and specificity are strictly between zero and one, a positive likelihood ratio is $LR^+=\mathrm{sensitivity}/(1-\mathrm{specificity})$ and a negative likelihood ratio is $LR^-=(1-\mathrm{sensitivity})/\mathrm{specificity}$. In the synthetic example, $LR^+=18$ and $LR^-=0.1053$. These ratios describe how the test result changes the relative odds under the assumed test properties; they are not probabilities of disease and do not eliminate the need for a starting probability.

For prior odds $P(D)/P(D^c)$, the posterior odds after a positive test are the prior odds multiplied by $LR^+$. At 1% prevalence the prior odds are $1/99$; multiplying by 18 gives posterior odds $18/99$, equivalent to posterior probability $18/(18+99)=0.1538$, or 15.38%.

For two sequential tests, multiplying likelihood ratios requires conditional independence of the test results within both condition groups, or another justified joint model. Repeated assays can share cross-reactivity, specimen handling, readers or biological signal. The [CDC historical HIV sequential-testing exercise](https://www.cdc.gov/eis/downloads/xscreening-hiv-student-871-703.pdf) explicitly poses independence as an assumption, not an automatic property.

**Section references:** [OpenStax: Probability Theory and Bayes' Theorem](https://openstax.org/books/principles-data-science/pages/3-4-probability-theory) · [CDC-EIS: HIV Antibody Screening Case Study 871-703 (2003 guide)](https://www.cdc.gov/eis/downloads/xscreening-hiv-student-871-703.pdf) · [FDA: Statistical Guidance on Reporting Diagnostic Test Results (2007)](https://www.fda.gov/regulatory-information/search-fda-guidance-documents/statistical-guidance-reporting-results-studies-evaluating-diagnostic-tests-guidance-industry-and-fda)

## 8. From a model probability to a scientific claim

Probability calculations depend on the defined population, event, time window, sampling scheme and assumptions. Sensitivity and specificity may vary with case mix, threshold, reference-standard quality, measurement setting and missing or indeterminate results. PPV and NPV depend on prevalence in the population to which the result is applied. A probability is not an individual's certainty, a guarantee of an outcome, an estimate of treatment effect, or evidence that using a test improves health.

For a real diagnostic-accuracy study, define the intended use, participant-level unit, reference standard, threshold, enrollment/sampling procedure and handling of indeterminate results. Report the two-by-two table and uncertainty, not just a single accuracy number. Distinguish diagnostic performance from clinical utility and decisions. The [FDA guidance](https://www.fda.gov/regulatory-information/search-fda-guidance-documents/statistical-guidance-reporting-results-studies-evaluating-diagnostic-tests-guidance-industry-and-fda) discusses representative study populations and reference standards; the synthetic code here validates arithmetic only.

**Section references:** [FDA: Statistical Guidance on Reporting Diagnostic Test Results (2007)](https://www.fda.gov/regulatory-information/search-fda-guidance-documents/statistical-guidance-reporting-results-studies-evaluating-diagnostic-tests-guidance-industry-and-fda) · [CDC-EIS: HIV Antibody Screening Case Study 871-703 (2003 guide)](https://www.cdc.gov/eis/downloads/xscreening-hiv-student-871-703.pdf)

## 9. Reproducible laboratory

The companion [Python implementation](../examples/oncology_probability.py) and [base R implementation](../examples/oncology_probability.R) calculate conditional and union probabilities, expected screening cells, predictive values from a table, and seeded synthetic samples. Expected cell counts can be fractional for other inputs; they describe model expectations, not exact people. A seeded simulation produces one random realization; it should vary across seeds and need not equal the expected counts. The two languages use different random-number generators, so their simulated cell values are not expected to match row by row.

Run from the repository root:

```sh
python3 oncology/examples/oncology_probability.py
python3 scripts/test_oncology_probability.py -v
Rscript --vanilla oncology/examples/oncology_probability.R
```

The tests compare exact identities and expected counts, verify that changing prevalence changes predictive values when test properties are fixed, check deterministic replay within each implementation, and reject impossible probabilities and empty conditional denominators. Passing them verifies code behavior on fabricated inputs, not an assay, clinical validity, or model calibration.

**Section references:** [OpenStax: Two Basic Rules of Probability](https://openstax.org/books/introductory-statistics-2e/pages/3-3-two-basic-rules-of-probability) · [OpenStax: Probability Theory and Bayes' Theorem](https://openstax.org/books/principles-data-science/pages/3-4-probability-theory)

## 10. Original practice problems

Use only the definitions in each problem. Do not treat the numbers as clinical estimates.

**A. Joint and conditional.** In a hypothetical group, $P(A)=0.20$, $P(B)=0.25$ and $P(A\cap B)=0.10$. Find $P(A\cup B)$ and $P(A\mid B)$.

**B. Predictive value.** For the 1%-prevalence example above, identify the false-positive and true-positive expected counts. Explain why sensitivity is not PPV.

**C. Base-rate comparison.** Keep sensitivity at 0.90 and specificity at 0.95 but change prevalence to 5%. Compute expected true and false positives per 10,000 and the new PPV.

**D. Independence.** If $P(A)=0.20$, $P(B)=0.25$ and $P(A\cap B)=0.05$, are $A$ and $B$ independent? Are they mutually exclusive?

**E. Sequential tests.** What extra condition is needed before multiplying likelihood ratios from two tests? Give one reason repeated assays might violate it.

**Section references:** [OpenStax: Two Basic Rules of Probability](https://openstax.org/books/introductory-statistics-2e/pages/3-3-two-basic-rules-of-probability) · [CDC-EIS: HIV Antibody Screening Case Study 871-703 (2003 guide)](https://www.cdc.gov/eis/downloads/xscreening-hiv-student-871-703.pdf)

## 11. Worked answers and mastery gate

**A:** $P(A\cup B)=0.20+0.25-0.10=0.35$; $P(A\mid B)=0.10/0.25=0.40$.

**B:** Expected true positives are 90 and expected false positives are 495. Both calculations count the same 90 true positives. Sensitivity is 90% (90 of 100) among people with the condition. PPV is approximately 15.38% (90 of 585) among people with positive results. With a low prevalence, the non-condition group is large enough that its 5% false-positive fraction contributes many positive results.

**C:** Expected true positives are $10{,}000(0.05)(0.90)=450$. Expected false positives are $10{,}000(0.95)(0.05)=475$. PPV is $450/925=0.4865$, or 48.65%.

**D:** The events are independent because $P(A)P(B)=0.05=P(A\cap B)$. They are not mutually exclusive because their intersection has positive probability.

**E:** The second result must be conditionally independent of the first within each condition group, or the joint conditional distribution must be modeled. Shared cross-reactivity can make the errors dependent.

A learner should be able to define the conditioning population, derive Bayes' rule from conditional probability, reconstruct a two-by-two table, calculate predictive values, and state the assumptions and limits of every interpretation. Continue to [CO-08: Discrete Outcomes](../ROADMAP.md) for binomial and Poisson models; do not replace this event-probability foundation with a distribution-specific formula.

**Source and editorial boundary:** The prose and examples are original. Open educational and official technical references support the probability definitions and diagnostic-study context. Code tests establish reproducible synthetic arithmetic only; no clinical data, expert peer review or real-test performance claim is present.

[Return to the book](../README.md) · [Inspect cited source register](../evidence/SOURCES.md) · [Continue via roadmap](../ROADMAP.md)

**Section references:** [OpenStax: Probability Theory and Bayes' Theorem](https://openstax.org/books/principles-data-science/pages/3-4-probability-theory) · [FDA: Statistical Guidance on Reporting Diagnostic Test Results (2007)](https://www.fda.gov/regulatory-information/search-fda-guidance-documents/statistical-guidance-reporting-results-studies-evaluating-diagnostic-tests-guidance-industry-and-fda)
