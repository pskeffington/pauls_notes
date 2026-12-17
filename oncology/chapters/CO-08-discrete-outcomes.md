# CO-08: Discrete outcomes

## Why the outcome scale determines the model

Many oncology questions produce integer counts: how many of a fixed group respond, how many marked records appear in a sample, or how many events occur during a defined amount of follow-up. A probability model must match how the observations were generated and what the denominator means. The word “count” alone does not select a distribution. [OpenStax's discrete-distribution review](https://openstax.org/books/introductory-statistics-2e/pages/4-chapter-review) summarizes the binomial, hypergeometric and Poisson settings; the [NIST binomial reference](https://www.itl.nist.gov/div898/handbook/eda/section3/eda366i.htm) gives the probability function and cumulative form.

All numeric cases in this chapter are invented teaching fixtures. They are not estimates of breast cancer response, recurrence, incidence, or an individual’s risk. A correct probability calculation cannot repair an incorrect unit of analysis, selected denominator, or study design.

**Section references:** [OpenStax: Discrete Distributions Review](https://openstax.org/books/introductory-statistics-2e/pages/4-chapter-review) · [NIST/SEMATECH: Binomial Distribution](https://www.itl.nist.gov/div898/handbook/eda/section3/eda366i.htm)

## Learning objectives and prerequisites



After this chapter, you should be able to select among binomial, hypergeometric and Poisson models from their sampling mechanisms; distinguish a point probability, an inclusive interval and an upper tail; calculate an event rate only after defining exposure; and check a result against a separately calculated reference. The examples continue the event and conditioning notation introduced in [CO-07](CO-07-randomness-and-probability.md). [OpenStax's binomial section](https://openstax.org/books/introductory-statistics-2e/pages/4-3-binomial-distribution) presents the fixed-trial assumptions and probability calculation.

**Section references:** [OpenStax: Binomial Distribution](https://openstax.org/books/introductory-statistics-2e/pages/4-3-binomial-distribution) · [OpenStax: Discrete Distributions Review](https://openstax.org/books/introductory-statistics-2e/pages/4-chapter-review)

## 1. Choose the model from the mechanism

Use a **binomial** model when there are exactly $n$ trials, each trial has two mutually exclusive outcomes for the count, trials are independent, and the success probability $p$ is constant. The count is the number of successes among those trials. If repeated measures, shared centers, varying probabilities, or a post hoc cohort selection break those assumptions, a binomial calculation may understate uncertainty or describe the wrong target. [OpenStax's binomial discussion](https://openstax.org/books/introductory-statistics-2e/pages/4-3-binomial-distribution) lists these conditions.

Use a **hypergeometric** model when drawing a fixed number without replacement from a finite population with a known number of marked members. The draws are dependent: after one member is drawn, the composition of the remaining population changes. It is not the default model for independent patients sampled from a much larger target population. [OpenStax's chapter review](https://openstax.org/books/introductory-statistics-2e/pages/4-chapter-review) describes the without-replacement setting.

Use a **Poisson** model for a count of events over a defined interval or exposure, with expected count $\lambda$. A common rate model writes $\lambda = rT$, where $r$ is an event rate per exposure unit and $T$ is the matching accumulated exposure. State the event definition, time origin, units, and population at risk. A recurrent-event count may count several events per person; it is not a proportion of people. Homogeneous rate and independent increments are substantive assumptions, not properties guaranteed by integer data. [OpenStax's chapter review](https://openstax.org/books/introductory-statistics-2e/pages/4-chapter-review) introduces the Poisson count model.

**Section references:** [OpenStax: Binomial Distribution](https://openstax.org/books/introductory-statistics-2e/pages/4-3-binomial-distribution) · [OpenStax: Discrete Distributions Review](https://openstax.org/books/introductory-statistics-2e/pages/4-chapter-review)

## 2. Probability mass, intervals and tails

For a binomial count $X$,

$$
P(X=k) = {n \choose k}p^k(1-p)^{n-k}, \qquad E(X)=np, \qquad Var(X)=np(1-p).
$$

For a hypergeometric count $X$, let $N$ be the population size, $M$ the number of marked members, and $d$ the number drawn. Then

$$
P(X=k) = \frac{{M \choose k}{N-M \choose d-k}}{{N \choose d}},
\qquad E(X)=d\frac{M}{N},
$$

$$
Var(X)=d\frac{M}{N}\left(1-\frac{M}{N}\right)\frac{N-d}{N-1}.
$$

The final factor is the finite-population correction to the variance. For a Poisson count $Y$,



$$
P(Y=k)=e^{-\lambda}\frac{\lambda^k}{k!}, \qquad E(Y)=Var(Y)=\lambda.
$$



These formulas define probabilities over integer support. A point probability $P(X=k)$ is different from an interval $P(a\le X\le b)$, which sums all included integer masses, and from the inclusive upper tail $P(X\ge c)$. In R's lower-tail CDF convention, calculate the last quantity as `pbinom(c - 1, ..., lower.tail = FALSE)` or `ppois(c - 1, ..., lower.tail = FALSE)`. The subtraction by one includes the boundary value $c$. NIST documents the binomial cumulative distribution alongside its mass function. [NIST/SEMATECH binomial reference](https://www.itl.nist.gov/div898/handbook/eda/section3/eda366i.htm)

**Section references:** [OpenStax: Discrete Distributions Review](https://openstax.org/books/introductory-statistics-2e/pages/4-chapter-review) · [NIST/SEMATECH: Binomial Distribution](https://www.itl.nist.gov/div898/handbook/eda/section3/eda366i.htm)

## 3. A fixed-trial response-count illustration

Suppose a fictional, fully specified set of 80 independent trials has an assumed success probability of 0.35. This is an arithmetic fixture, not a treatment-response estimate. Its expected count is 28 and variance is 18.2. The probability of exactly 36 successes is approximately 0.01638; the probability from 30 through 36, including both endpoints, is approximately 0.33414; and the probability of at least 36 is approximately 0.04107.

The denominator is 80 trials, not an implied number of people unless the study defines one independent trial per person. If the analysis instead contains multiple lesions or visits per person, the independence condition does not follow from the row count. Define response and the evaluation window before treating a row as a trial. [CO-04's data-literacy chapter](CO-04-data-literacy.md) develops explicit record units and denominators; the binomial assumptions are summarized in the [OpenStax binomial reference](https://openstax.org/books/introductory-statistics-2e/pages/4-3-binomial-distribution).

**Section references:** [OpenStax: Binomial Distribution](https://openstax.org/books/introductory-statistics-2e/pages/4-3-binomial-distribution)

## 4. A finite-population sampling illustration

Imagine a fictional finite roster of 50 records, exactly 8 of them marked, and a sample of 6 records selected without replacement. The expected marked count is 0.96. The probability of exactly 2 marked records is approximately 0.19722, and the probability of at least 2 is approximately 0.24162. Because selection is without replacement, the draws are dependent and the finite-population variance is approximately 0.72411.



The parameter “8 marked out of 50” is treated as known for this constructed roster. If the target is a larger population and the 50 records are a sample, uncertainty about the marked fraction requires a broader inferential model. Do not silently reinterpret a fixed roster calculation as population-level evidence. [OpenStax's discrete-distribution review](https://openstax.org/books/introductory-statistics-2e/pages/4-chapter-review) distinguishes the finite-population sampling mechanism.

**Section references:** [OpenStax: Discrete Distributions Review](https://openstax.org/books/introductory-statistics-2e/pages/4-chapter-review)

## 5. A rate and exposure illustration

Suppose a fictional event definition has an assumed rate of 40 events per 100,000 person-years and the accumulated exposure is 20,000 person-years. Under a constant-rate Poisson model, $\lambda=8$ expected events. The probability of exactly 10 is approximately 0.09926; the probability of 7 through 10 inclusive is approximately 0.50251; and the probability of at least 10 is approximately 0.28338.

Person-time is the sum of time each eligible unit is observed and at risk under the stated event definition. The rate’s numerator and denominator must use compatible event and exposure definitions. Competing events, unequal rate over time, dependence within people or centers, and excess variation can invalidate a simple homogeneous Poisson model. If the outcome is whether each person ever had an event, the estimand is different from a recurrent-event rate. [CDC's person-time description](https://archive.cdc.gov/www_cdc_gov/csels/dsepd/ss1978/lesson3/section2.html) provides context for rates and accumulated person-time; the Poisson distribution itself does not establish that its assumptions hold for a particular study.

**Section references:** [CDC: Principles of Epidemiology, Measures of Risk](https://archive.cdc.gov/www_cdc_gov/csels/dsepd/ss1978/lesson3/section2.html) · [OpenStax: Discrete Distributions Review](https://openstax.org/books/introductory-statistics-2e/pages/4-chapter-review)

## 6. Reproducible numerical lab



The paired [Python lab](../examples/oncology_discrete.py) and [base R lab](../examples/oncology_discrete.R) use only the fictional fixtures above. Both expose point, interval and upper-tail calculations, validate count and probability inputs, and print matching fixture values. The Python regression tests independently calculate reference masses using integer combinations and compare an explicit sum for the hypergeometric tail. The [R distribution functions](https://stat.ethz.ch/R-manual/R-devel/library/stats/html/Hypergeometric.html) document `dhyper`/`phyper`; corresponding `dbinom`/`pbinom` and `dpois`/`ppois` functions follow the same mass/CDF convention.

From the repository root, run each command:

- `python3 oncology/examples/oncology_discrete.py`
- `python3 -m unittest discover -s scripts -p 'test_oncology_discrete.py' -v`
- `Rscript --vanilla oncology/examples/oncology_discrete.R`

A successful execution verifies implementation against the listed synthetic references. It does not verify clinical assumptions, dataset provenance, calibration, or a scientific conclusion.

**Section references:** [R Stats: Hypergeometric Distribution](https://stat.ethz.ch/R-manual/R-devel/library/stats/html/Hypergeometric.html) · [NIST/SEMATECH: Binomial Distribution](https://www.itl.nist.gov/div898/handbook/eda/section3/eda366i.htm)

## 7. Original practice problems

1. A registry randomly samples 12 records from a fixed set of 90, of which 15 have a specified label. Which distribution describes the number of labeled records if sampling is without replacement? State the support and denominator.
2. A planned study enrolls 120 independent participants, each with the same stipulated probability of meeting a binary endpoint. Which model is a candidate, and what design features could break its assumptions?
3. A fictional cohort contributes 12,500 person-years under one event definition and an assumed rate of 24 events per 100,000 person-years. Find $\lambda$. Explain why dividing the event count by 12,500 estimates a rate rather than a participant-level probability.
4. In plain language, distinguish “exactly 5” from “at least 5.” Write the R lower-tail CDF expression for an inclusive upper tail.

**Section references:** [OpenStax: Discrete Distributions Review](https://openstax.org/books/introductory-statistics-2e/pages/4-chapter-review)

## 8. Worked answers with interpretation

1. Hypergeometric: $N=90$, $M=15$, $d=12$. The count ranges from 0 to 12; its denominator is the 90-member fixed roster from which records are selected.
2. Binomial, if the 120 are the defined independent trials, endpoint is binary, and the same probability applies. Clustering, repeated observations, changing probabilities, or selection after outcomes are seen can violate those conditions.
3. $\lambda=24/100000\times12500=3$ expected events. Person-years are exposure units; the event count may include recurrent events and is not the number of people with at least one event.
4. “Exactly 5” is one mass, $P(X=5)$; “at least 5” sums masses at 5 and every larger supported count. For a binomial count, use `pbinom(4, size = n, prob = p, lower.tail = FALSE)`.

**Section references:** [OpenStax: Discrete Distributions Review](https://openstax.org/books/introductory-statistics-2e/pages/4-chapter-review) · [CDC: Principles of Epidemiology, Measures of Risk](https://archive.cdc.gov/www_cdc_gov/csels/dsepd/ss1978/lesson3/section2.html)

## 9. Mastery gate and the road to inference

Before moving on, name the random variable and its unit, state its support and denominator or exposure, justify the sampling mechanism, and identify whether a requested result is a mass, inclusive interval or tail. Check at least one probability against an independent expression and verify that the event boundary matches the words. In the next chapter, continuous outcomes require a density-area interpretation rather than a point mass. This chapter supplies model-selection foundations only; it is not a clinical analysis plan or study-specific statistical review. [OpenStax's distribution review](https://openstax.org/books/introductory-statistics-2e/pages/4-chapter-review)

**Section references:** [OpenStax: Discrete Distributions Review](https://openstax.org/books/introductory-statistics-2e/pages/4-chapter-review)
