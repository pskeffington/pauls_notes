#!/usr/bin/env Rscript
# CO-07 base R counterpart to oncology_probability.py.
# Synthetic teaching values only; no diagnostic or clinical use.

probability <- function(value, label="value") {
  if (!is.numeric(value) || is.logical(value) || length(value)!=1L ||
      !is.finite(value) || value<0 || value>1)
    stop(sprintf("%s must be one finite probability in [0, 1]",label),call.=FALSE)
  as.numeric(value)
}

positive_size <- function(n) {
  if (!is.numeric(n) || is.logical(n) || length(n)!=1L ||
      !is.finite(n) || n!=floor(n) || n<1 || n>1000000)
    stop("n must be an integer between 1 and 1000000",call.=FALSE)
  as.integer(n)
}

conditional <- function(joint,given) {
  a<-probability(joint,"joint"); b<-probability(given,"given")
  if(b==0 || a>b)stop("conditional probability requires 0 < given and joint <= given",call.=FALSE)
  a/b
}

union_probability <- function(p_a,p_b,p_joint) {
  a<-probability(p_a,"P(A)"); b<-probability(p_b,"P(B)")
  i<-probability(p_joint,"P(A and B)")
  if(i>min(a,b) || i<max(0,a+b-1))
    stop("intersection is incompatible with marginal probabilities",call.=FALSE)
  a+b-i
}

screening_probabilities <- function(prevalence,sensitivity,specificity) {
  pi<-probability(prevalence,"prevalence")
  se<-probability(sensitivity,"sensitivity")
  sp<-probability(specificity,"specificity")
  tp<-pi*se; fn<-pi*(1-se); fp<-(1-pi)*(1-sp); tn<-(1-pi)*sp
  positive<-tp+fp; negative<-tn+fn
  if(positive==0 || negative==0)
    stop("PPV or NPV undefined when one test-result group is empty",call.=FALSE)
  c(p_true_positive=tp,p_false_positive=fp,p_false_negative=fn,
    p_true_negative=tn,p_test_positive=positive,p_test_negative=negative,
    ppv=tp/positive,npv=tn/negative)
}

expected_screening_counts <- function(n,prevalence,sensitivity,specificity) {
  size<-positive_size(n)
  p<-screening_probabilities(prevalence,sensitivity,specificity)
  counts<-size*p[c("p_true_positive","p_false_positive",
                   "p_false_negative","p_true_negative")]
  names(counts)<-sub("^p_","expected_",names(counts))
  counts
}

probabilities_from_table <- function(tp,fp,fn,tn) {
  cells<-list(tp=tp,fp=fp,fn=fn,tn=tn)
  valid<-vapply(cells,function(x) is.numeric(x) && !is.logical(x) &&
                  length(x)==1L && is.finite(x) && x>=0 && x==floor(x),logical(1))
  if(!all(valid))stop("contingency cells must be nonnegative integers",call.=FALSE)
  tp<-as.numeric(tp); fp<-as.numeric(fp); fn<-as.numeric(fn); tn<-as.numeric(tn)
  if(tp+fn==0 || fp+tn==0 || tp+fp==0 || fn+tn==0)
    stop("all four conditional denominators must be positive",call.=FALSE)
  c(sensitivity=tp/(tp+fn),specificity=tn/(fp+tn),
    ppv=tp/(tp+fp),npv=tn/(fn+tn))
}

simulate_screening <- function(n,prevalence,sensitivity,specificity,seed=711L) {
  n<-positive_size(n)
  pi<-probability(prevalence,"prevalence")
  se<-probability(sensitivity,"sensitivity")
  sp<-probability(specificity,"specificity")
  if(!is.numeric(seed) || is.logical(seed) || length(seed)!=1L ||
     !is.finite(seed) || seed!=floor(seed) || seed<0 || seed>.Machine$integer.max)
    stop("seed must be a nonnegative integer",call.=FALSE)
  set.seed(as.integer(seed))
  disease<-stats::runif(n)<pi
  test_positive<-stats::runif(n)<ifelse(disease,se,1-sp)
  c(tp=sum(disease & test_positive),fp=sum(!disease & test_positive),
    fn=sum(disease & !test_positive),tn=sum(!disease & !test_positive))
}

fixture <- function() {
  list(low_prevalence=screening_probabilities(.01,.9,.95),
       higher_prevalence=screening_probabilities(.05,.9,.95),
       expected_screening_counts=expected_screening_counts(10000,.01,.9,.95),
       table_check=probabilities_from_table(90,495,10,9405),
       seeded_simulated_counts=simulate_screening(10000,.01,.9,.95))
}

expect_error <- function(expr) {
  did_error<-tryCatch({force(expr);FALSE},error=function(e)TRUE)
  if(!did_error)stop("invalid input was accepted",call.=FALSE)
}

if(sys.nframe()==0L) {
  a<-fixture()
  stopifnot(isTRUE(all.equal(a$low_prevalence[["ppv"]],90/585)),
            isTRUE(all.equal(a$low_prevalence[["npv"]],9405/9415)),
            isTRUE(all.equal(a$higher_prevalence[["ppv"]],450/925)),
            isTRUE(all.equal(unname(a$expected_screening_counts),c(90,495,10,9405))),
            isTRUE(all.equal(unname(a$table_check),c(.9,.95,90/585,9405/9415))),
            isTRUE(all.equal(conditional(.1,.25),.4)),
            is.numeric(a$low_prevalence),
            !is.list(a$low_prevalence),
            identical(names(a$expected_screening_counts),
                      c("expected_true_positive","expected_false_positive",
                        "expected_false_negative","expected_true_negative")),
            isTRUE(all.equal(union_probability(.2,.25,.1),.35)),
            isTRUE(all.equal(union_probability(p_a=.2,p_b=.25,p_joint=.1),.35)),
            identical(union(c("a"),c("b")),c("a","b")),
            sum(a$seeded_simulated_counts)==10000L)
  expect_error(probability(TRUE))
  expect_error(probability(NA_real_))
  expect_error(conditional(.2,0))
  expect_error(conditional(.6,.4))
  expect_error(union_probability(.2,.2,.3))
  expect_error(screening_probabilities(0,1,1))
  expect_error(expected_screening_counts(0,.01,.9,.95))
  tiny<-expected_screening_counts(1,1e-13,.9,.95)
  stopifnot(tiny[["expected_true_positive"]]>0,
            isTRUE(all.equal(tiny[["expected_true_positive"]],9e-14)))
  expect_error(probabilities_from_table(0,0,0,0))
  expect_error(simulate_screening(10,.1,.9,.9,seed=TRUE))
  print(a)
  cat("CO-07 R probability fixtures and negative checks passed\n")
}
