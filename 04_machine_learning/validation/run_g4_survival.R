#!/usr/bin/env Rscript
# G4 v1 frozen synthetic survival assessment. All row-level outputs go outside Git.

g4_source_frame <- if (length(sys.frames())) sys.frames()[[1L]] else list()
g4_script_arg <- grep("^--file=", commandArgs(), value = TRUE)
g4_script_candidate <- if (length(g4_source_frame$ofile) && nzchar(g4_source_frame$ofile)) {
  g4_source_frame$ofile
} else if (length(g4_script_arg)) {
  sub("^--file=", "", g4_script_arg[[1L]])
} else {
  stop("Cannot resolve G4 implementation source path")
}
g4_script_path <- normalizePath(g4_script_candidate, mustWork = TRUE)
g4_root <- normalizePath(file.path(dirname(g4_script_path), "../.."), mustWork = TRUE)
g4_contract_path <- file.path(g4_root, "04_machine_learning/evidence/survival-contract-v1.json")
g4_protocol_path <- file.path(g4_root, "04_machine_learning/survival-protocol.md")

g4_sha256 <- function(path) {
  tool <- if (Sys.info()[["sysname"]] == "Darwin") "shasum" else "sha256sum"
  args <- if (tool == "shasum") c("-a", "256", shQuote(path)) else c(shQuote(path))
  result <- system2(tool, args, stdout = TRUE, stderr = TRUE)
  status <- attr(result, "status")
  if (!is.null(status) && status != 0L) stop(paste(result, collapse = "\n"))
  sub("[[:space:]].*$", "", result[[1]])
}

g4_json <- function(value, path) {
  jsonlite::write_json(value, path, auto_unbox = TRUE, pretty = TRUE,
                       null = "null", na = "null", digits = 16)
}

g4_validate_data <- function(data) {
  required <- c("person_id", "age_years", "marker", "time_months", "event")
  if (!identical(names(data), required) || nrow(data) != 240L) stop("invalid exact synthetic schema or row count")
  if (anyNA(data) || anyDuplicated(data$person_id) ||
      !identical(data$person_id, sprintf("S%03d", seq_len(240L)))) stop("invalid/missing/duplicate synthetic person identity")
  if (any(!is.finite(data$age_years)) || any(data$age_years < 30 | data$age_years > 75) ||
      any(!is.finite(data$marker)) || any(!is.finite(data$time_months)) ||
      any(data$time_months <= 0 | data$time_months > 60) ||
      any(!data$event %in% c(0L, 1L)) || any(data$event != as.integer(data$event))) stop("invalid synthetic field value")
  invisible(TRUE)
}

g4_partition <- function(ids) {
  if (!identical(ids, sprintf("S%03d", seq_len(240L)))) stop("partition input IDs must be sorted S001..S240")
  set.seed(26102402)
  reserved <- ids[sample.int(240L)][seq_len(60L)]
  development <- sort(setdiff(ids, reserved))
  set.seed(26102403)
  shuffled <- development[sample.int(180L)]
  folds <- split(shuffled, rep(seq_len(3L), each = 60L))
  names(folds) <- sprintf("fold_%d", seq_along(folds))
  if (length(intersect(reserved, development)) ||
      anyDuplicated(unlist(folds, use.names = FALSE)) ||
      !setequal(unlist(folds, use.names = FALSE), development)) stop("person partition invariant failed")
  list(reserved = reserved, development = development, folds = folds)
}

g4_generate <- function() {
  RNGkind("Mersenne-Twister", "Inversion", "Rejection")
  set.seed(26102401)
  age_years <- runif(240L, min = 30, max = 75)
  marker <- rnorm(240L, mean = 0, sd = 1)
  u_event <- runif(240L)
  censor_time <- runif(240L, min = 12, max = 60)
  hazard <- 0.022 * exp(0.025 * (age_years - 50) + 0.50 * marker)
  event_time <- -log(u_event) / hazard
  data <- data.frame(
    person_id = sprintf("S%03d", seq_len(240L)), age_years = age_years,
    marker = marker, time_months = pmin(event_time, censor_time),
    event = as.integer(event_time <= censor_time), check.names = FALSE
  )
  g4_validate_data(data)
  data
}

g4_surv_at <- function(fit, horizon) {
  if (max(fit$time) < horizon) stop("follow-up does not support requested horizon")
  value <- summary(fit, times = horizon, extend = TRUE)$surv
  if (!length(value)) stop("survival estimate missing at horizon")
  as.numeric(value[[1]])
}

g4_surv_left <- function(fit, time) {
  eligible <- which(fit$time < time)
  if (!length(eligible)) return(1)
  as.numeric(tail(fit$surv[eligible], 1L))
}

g4_ipcw_contribution <- function(time, event, probability, g_fit, horizon = 24) {
  if (length(time) != length(event) || length(event) != length(probability) ||
      any(!is.finite(time)) || any(!is.finite(probability)) ||
      any(probability < 0 | probability > 1) || any(!event %in% c(0L, 1L))) stop("invalid Brier inputs")
  g_horizon <- g4_surv_at(g_fit, horizon)
  if (!is.finite(g_horizon) || g_horizon < 0.20) stop("Ghat(24) below frozen support threshold")
  contribution <- numeric(length(time))
  observed_event <- time <= horizon & event == 1L
  observed_free <- time > horizon
  if (any(observed_event)) {
    weights <- vapply(time[observed_event], function(t) g4_surv_left(g_fit, t), numeric(1))
    if (any(!is.finite(weights)) || any(weights <= 0)) stop("Ghat(t-) is nonpositive/nonfinite")
    contribution[observed_event] <- probability[observed_event]^2 / weights
  }
  contribution[observed_free] <- (1 - probability[observed_free])^2 / g_horizon
  contribution
}

g4_run <- function(output_dir) {
  if (!requireNamespace("survival", quietly = TRUE) || !requireNamespace("jsonlite", quietly = TRUE)) stop("R packages survival and jsonlite are required")
  data <- g4_generate()
  part <- g4_partition(data$person_id)
  write.csv(data, file.path(output_dir, "synthetic-input.csv"), row.names = FALSE, na = "")
  input_hash <- g4_sha256(file.path(output_dir, "synthetic-input.csv"))
  predictions <- list()
  fold_reports <- list()
  for (fold_name in names(part$folds)) {
    test_ids <- part$folds[[fold_name]]
    train_ids <- setdiff(part$development, test_ids)
    train <- data[match(train_ids, data$person_id), , drop = FALSE]
    test <- data[match(test_ids, data$person_id), , drop = FALSE]
    if (length(intersect(train$person_id, test$person_id)) ||
        any(test$person_id %in% part$reserved) || nrow(train) != 120L || nrow(test) != 60L) stop("outer fold leakage/size failure")
    events_train <- sum(train$event == 1L)
    events_test <- sum(test$event == 1L)
    events_test_horizon <- sum(test$event == 1L & test$time_months <= 24)
    if (events_train < 15L || events_test < 5L || events_test_horizon < 3L) stop(paste(fold_name, "failed frozen event feasibility gates"))
    fit_warnings <- character()
    fit <- withCallingHandlers(
      survival::coxph(survival::Surv(time_months, event) ~ age_years + marker,
                      data = train, ties = "efron", x = TRUE, y = TRUE),
      warning = function(w) {
        fit_warnings <<- c(fit_warnings, conditionMessage(w))
        invokeRestart("muffleWarning")
      }
    )
    null_fit <- survival::survfit(survival::Surv(time_months, event) ~ 1, data = train)
    censor_fit <- survival::survfit(survival::Surv(time_months, 1L - event) ~ 1, data = train)
    if (max(train$time_months) < 24) stop(paste(fold_name, "training follow-up does not support 24 months"))
    g24 <- g4_surv_at(censor_fit, 24)
    if (!is.finite(g24) || g24 < 0.20) stop(paste(fold_name, "Ghat(24) below frozen support threshold"))
    cox_sf <- survival::survfit(fit, newdata = test)
    cox_summary <- summary(cox_sf, times = 24, extend = TRUE)$surv
    cox_probability <- as.numeric(cox_summary)
    if (length(cox_probability) != nrow(test)) stop("Cox absolute survival predictions have invalid dimensions")
    null_probability <- rep(g4_surv_at(null_fit, 24), nrow(test))
    if (any(!is.finite(cox_probability)) || any(cox_probability < 0 | cox_probability > 1)) stop("invalid Cox survival probabilities")
    cox_contrib <- g4_ipcw_contribution(test$time_months, test$event, cox_probability, censor_fit)
    null_contrib <- g4_ipcw_contribution(test$time_months, test$event, null_probability, censor_fit)
    zph_warnings <- character()
    zph <- tryCatch(withCallingHandlers({
      z <- survival::cox.zph(fit)
      list(table = unclass(z$table), warnings = zph_warnings)
    }, warning = function(w) {
      zph_warnings <<- c(zph_warnings, conditionMessage(w))
      invokeRestart("muffleWarning")
    }), error = function(e) list(table = NULL, warnings = c(zph_warnings, conditionMessage(e))))
    conc <- survival::concordance(survival::Surv(test$time_months, test$event) ~ stats::predict(fit, newdata = test, type = "lp"), reverse = TRUE)
    predictions[[fold_name]] <- data.frame(
      person_id = test$person_id, time_months = test$time_months, event = test$event,
      cox_survival_24 = cox_probability, null_survival_24 = null_probability,
      cox_brier_contribution = cox_contrib, null_brier_contribution = null_contrib,
      stringsAsFactors = FALSE
    )
    fold_reports[[fold_name]] <- list(
      training_people = nrow(train), test_people = nrow(test),
      training_events = events_train, test_events = events_test,
      test_events_by_24_months = events_test_horizon,
      test_early_censoring = sum(test$event == 0L & test$time_months <= 24),
      censor_survival_24 = g24,
      cox_coefficients = stats::coef(fit), cox_fit_warnings = fit_warnings, cox_zph = zph,
      cox_brier = mean(cox_contrib), null_brier = mean(null_contrib),
      concordance = conc$concordance, concordance_counts = conc$count
    )
  }
  oof <- do.call(rbind, predictions)
  if (nrow(oof) != 180L || anyDuplicated(oof$person_id) || !setequal(oof$person_id, part$development)) stop("out-of-fold coverage invariant failed")
  bin_index <- pmin(findInterval(oof$cox_survival_24, c(0, .33, .66)), 3L)
  bins <- factor(bin_index, levels = seq_len(3L), labels = c("[0,.33)", "[.33,.66)", "[.66,1]"))
  calibration <- lapply(levels(bins), function(bin) {
    selected <- !is.na(bins) & bins == bin
    rows <- oof[selected, , drop = FALSE]
    observed_events <- sum(rows$event == 1L)
    if (nrow(rows) < 15L || observed_events < 5L || max(rows$time_months) < 24) {
      return(list(bin = bin, people = nrow(rows), events = observed_events, status = "unavailable"))
    }
    km <- survival::survfit(survival::Surv(time_months, event) ~ 1, data = rows)
    list(bin = bin, people = nrow(rows), events = observed_events,
         predicted_mean = mean(rows$cox_survival_24), observed_km_24 = g4_surv_at(km, 24), status = "descriptive")
  })
  write.csv(oof, file.path(output_dir, "out-of-fold-predictions.csv"), row.names = FALSE)
  allocation <- list(reserved_people = part$reserved, development_people = part$development,
                     outer_test_folds = part$folds)
  g4_json(allocation, file.path(output_dir, "person-allocation.json"))
  fold_brier_cox <- sum(vapply(predictions, function(x) sum(x$cox_brier_contribution), numeric(1))) / 180
  fold_brier_null <- sum(vapply(predictions, function(x) sum(x$null_brier_contribution), numeric(1))) / 180
  g4_json(list(protocol_id = "oncology-synthetic-survival-g4-v1", people = 240,
               event_count = sum(data$event), censor_count = sum(data$event == 0L),
               development_people = 180, reserved_people = 60,
               pooled_oof_cox_ipcw_brier_24 = fold_brier_cox,
               pooled_oof_null_ipcw_brier_24 = fold_brier_null,
               cox_minus_null = fold_brier_cox - fold_brier_null,
               calibration = calibration, folds = fold_reports,
               disclaimer = "SYNTHETIC RESEARCH AND EDUCATIONAL USE ONLY — NOT FOR CLINICAL USE"),
          file.path(output_dir, "assessment-summary.json"))
  invisible(list(input_sha256 = input_hash, summary = c(cox = fold_brier_cox, null = fold_brier_null)))
}

g4_main <- function() {
  args <- commandArgs(trailingOnly = TRUE)
  if (length(args) != 1L) stop("Usage: Rscript run_g4_survival.R NEW_OUTPUT_DIRECTORY_OUTSIDE_REPOSITORY")
  requested <- path.expand(args[[1]])
  parent <- normalizePath(dirname(requested), mustWork = TRUE)
  output_dir <- file.path(parent, basename(requested))
  if (dir.exists(output_dir) || file.exists(output_dir)) stop("output directory must be new")
  if (startsWith(paste0(output_dir, .Platform$file.sep), paste0(g4_root, .Platform$file.sep)) || output_dir == g4_root) stop("output directory must be outside the public repository")
  if (!dir.create(output_dir, recursive = FALSE)) stop("could not create output directory")
  freeze <- list(protocol_commit = "d53de90837342d661e5528e8d7c15995e5bccd01",
                 protocol_sha256 = g4_sha256(g4_protocol_path),
                 contract_sha256 = g4_sha256(g4_contract_path),
                 implementation_sha256 = g4_sha256(g4_script_path),
                 R_version = R.version.string,
                 survival_version = as.character(utils::packageVersion("survival")),
                 RNG_draw_order = "age_years, marker, U_event, censor_time; vectorized per field",
                 invoked_at_utc = format(Sys.time(), tz = "UTC", usetz = TRUE))
  g4_json(freeze, file.path(output_dir, "frozen-sources.json"))
  tryCatch({
    result <- g4_run(output_dir)
    g4_json(list(status = "complete", input_sha256 = result$input_sha256), file.path(output_dir, "run-status.json"))
    cat("G4 synthetic survival assessment completed; aggregate outputs only. NOT FOR CLINICAL USE.\n")
  }, error = function(e) {
    g4_json(list(status = "failed", stage = "analysis", message = conditionMessage(e),
                 timestamp_utc = format(Sys.time(), tz = "UTC", usetz = TRUE)),
            file.path(output_dir, "failure-record.json"))
    stop(e)
  })
}

if (sys.nframe() == 0L) {
  tryCatch(g4_main(), error = function(e) {
    message("G4 failed: ", conditionMessage(e))
    quit(status = 1L)
  })
}
