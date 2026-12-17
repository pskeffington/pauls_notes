script <- normalizePath("04_machine_learning/validation/run_g4_survival.R", mustWork = TRUE)
source(script, local = TRUE)

expect <- function(condition, message) {
  if (!isTRUE(condition)) stop(message, call. = FALSE)
}
expect_error <- function(expr, pattern) {
  result <- tryCatch({ force(expr); NULL }, error = function(e) conditionMessage(e))
  expect(!is.null(result) && grepl(pattern, result, fixed = TRUE),
         paste("expected error containing:", pattern, "got:", result))
}

synthetic <- g4_generate()
expect(nrow(synthetic) == 240L, "generator row count changed")
expect(identical(names(synthetic), c("person_id", "age_years", "marker", "time_months", "event")),
       "generator schema changed")
again <- g4_generate()
expect(identical(synthetic, again), "fixed generator did not replay identically")

allocation <- g4_partition(synthetic$person_id)
expect(length(allocation$reserved) == 60L && length(allocation$development) == 180L,
       "reserved/development counts changed")
expect(all(vapply(allocation$folds, length, integer(1)) == 60L), "outer fold size changed")
expect(!length(intersect(allocation$reserved, unlist(allocation$folds))), "reserved person leaked into a fold")

bad <- synthetic
bad$event[1] <- 2L
expect_error(g4_validate_data(bad), "invalid synthetic field value")
bad <- synthetic
bad$person_id[2] <- bad$person_id[1]
expect_error(g4_validate_data(bad), "invalid/missing/duplicate synthetic person identity")

# Hand-computed Brier oracle: no censoring in the censor-model training set,
# so Ghat(t-) = Ghat(24) = 1 and the two observed contributions are 0.04.
g_no_censor <- survival::survfit(survival::Surv(c(10, 30), c(0L, 0L)) ~ 1)
contrib <- g4_ipcw_contribution(c(10, 30, 12), c(1L, 0L, 0L), c(.2, .8, .6), g_no_censor)
expect(isTRUE(all.equal(contrib, c(.04, .04, 0))), "hand-computed IPCW Brier oracle mismatch")
expect(isTRUE(all.equal(mean(contrib), .08 / 3)), "Brier denominator must include zero-weight early censoring")

# Reverse-KM left limit excludes a censoring jump at the event time.
g_data <- data.frame(time = c(10, 20, 30), event = c(0L, 1L, 1L))
g_fit <- survival::survfit(survival::Surv(time, 1L - event) ~ 1, data = g_data)
expect(isTRUE(all.equal(g4_surv_left(g_fit, 10), 1)), "Ghat(t-) must exclude censoring at t")
expect(isTRUE(all.equal(g4_surv_at(g_fit, 10), 2 / 3)), "Ghat(t) post-jump fixture mismatch")

low_support <- data.frame(time = c(rep(1, 5), 30), event = c(rep(0L, 5), 1L))
low_fit <- survival::survfit(survival::Surv(time, 1L - event) ~ 1, data = low_support)
expect_error(g4_ipcw_contribution(30, 1L, .5, low_fit), "Ghat(24) below frozen support threshold")

cat("PASS: G4 deterministic generator/partition, schema rejection, left-limit IPCW oracle and support failure\n")
