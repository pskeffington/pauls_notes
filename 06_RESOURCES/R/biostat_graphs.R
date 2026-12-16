# Original instructional figures for biomedical data.
# No actions run on sourcing; this module does not modify historical plots.
# Source-linked method details: 02_biomedical_coding/METHODOLOGY_SOURCE_REFERENCES.md
# Numeric values in teaching examples are synthetic.
#
# Box: the five-number display uses explicit R quantile type 2 for Q1/Q3;
# median is an independent horizontal line and mean is a '+' marker. Whiskers
# terminate at observed values within 1.5*IQR. They are NOT confidence limits.

biostat_graph_validate_numeric <- function(x, label = "value") {
  if (!is.numeric(x) || !is.null(dim(x)) || is.complex(x) ||
      any(is.infinite(x)) || any(is.nan(x)))
    stop(label, " must be a numeric vector with finite observed values.", call. = FALSE)
  invisible(TRUE)
}

biostat_graph_require_ggplot2 <- function() {
  if (!requireNamespace("ggplot2", quietly = TRUE))
    stop("ggplot2 is required for this figure.", call. = FALSE)
  invisible(TRUE)
}

biostat_graph_box_stats <- function(data, value, group) {
  if (!is.data.frame(data) || anyDuplicated(names(data)) ||
      !all(c(value, group) %in% names(data)) || identical(value, group))
    stop("data must contain distinct, named value and group columns.", call. = FALSE)
  biostat_graph_validate_numeric(data[[value]], value)
  g <- data[[group]]
  if (!(is.factor(g) || is.character(g)))
    stop("group must be character or factor.", call. = FALSE)
  observed_groups <- if (is.factor(g)) levels(droplevels(g)) else
    sort(unique(as.character(g[!is.na(g)])), method = "radix")
  if (!length(observed_groups) || anyNA(observed_groups))
    stop("At least one nonmissing group is required.", call. = FALSE)
  results <- lapply(seq_along(observed_groups), function(i) {
    level <- observed_groups[i]
    raw <- data[[value]][!is.na(g) & as.character(g) == level]
    x <- raw[!is.na(raw)]
    if (!length(x))
      stop("Group has no observed numeric values: ", level, call. = FALSE)
    q <- unname(stats::quantile(x, c(.25, .50, .75), type = 2))
    iqr <- q[3] - q[1]
    kept <- x[x >= q[1] - 1.5*iqr & x <= q[3] + 1.5*iqr]
    if (!length(kept))
      stop("No observations within whisker limits.", call. = FALSE)
    unusual <- x < q[1]-1.5*iqr | x > q[3]+1.5*iqr
    extreme <- x < q[1]-3*iqr | x > q[3]+3*iqr
    data.frame(group = level, x = i, n_total = length(raw),
      n_observed = length(x), n_missing = sum(is.na(raw)),
      n_outlying = sum(unusual & !extreme), n_extreme = sum(extreme),
      whisker_low = min(kept), q1 = q[1], median = q[2],
      q3 = q[3], whisker_high = max(kept), mean = mean(x),
      stringsAsFactors = FALSE)
  })
  result <- do.call(rbind, results)
  rownames(result) <- NULL
  result
}

biostat_graph_box <- function(data, value, group, unit,
                              title = "Distribution by group",
                              points = TRUE, palette = NULL) {
  biostat_graph_require_ggplot2()
  if (!is.character(unit) || length(unit) != 1L ||
      is.na(unit) || !nzchar(trimws(unit)))
    stop("unit must be a documented nonempty string.", call. = FALSE)
  stats <- biostat_graph_box_stats(data, value, group)
  if (is.null(palette)) {
    defaults <- c("#0072B2", "#D55E00", "#009E73", "#CC79A7",
                  "#E69F00", "#56B4E9", "#000000", "#F0E442")
    if (nrow(stats) > length(defaults))
      stop("More than eight groups: specify a vetted palette or facet.",
           call. = FALSE)
    palette <- stats::setNames(defaults[seq_len(nrow(stats))], stats$group)
  }
  if (!is.character(palette) || anyNA(palette) ||
      !all(stats$group %in% names(palette)))
    stop("palette must be a named character vector covering every group.",
         call. = FALSE)
  palette <- palette[stats$group]
  raw <- data.frame(
    group = factor(as.character(data[[group]]), levels = stats$group),
    value = data[[value]]
  )
  raw <- raw[!is.na(raw$group) & !is.na(raw$value), , drop = FALSE]
  group_summary <- stats[match(as.character(raw$group), stats$group),,drop=FALSE]
  group_iqr <- group_summary$q3 - group_summary$q1
  unusual <- raw$value < group_summary$q1 - 1.5*group_iqr |
             raw$value > group_summary$q3 + 1.5*group_iqr
  extreme <- raw$value < group_summary$q1 - 3*group_iqr |
             raw$value > group_summary$q3 + 3*group_iqr
  mild <- raw[unusual & !extreme,,drop=FALSE]
  strong <- raw[extreme,,drop=FALSE]
  xlabels <- stats::setNames(
    paste0(stats$group, "\n(n=", stats$n_observed, "; missing=", stats$n_missing, ")"),
    seq_len(nrow(stats))
  )
  p <- ggplot2::ggplot(stats) +
    ggplot2::geom_rect(
      ggplot2::aes(xmin = .data$x - .24, xmax = .data$x + .24,
                   ymin = .data$q1, ymax = .data$q3,
                   fill = .data$group),
      colour = "#222222", linewidth = .5
    ) +
    ggplot2::geom_segment(
      ggplot2::aes(x = .data$x - .24, xend = .data$x + .24,
                   y = .data$median, yend = .data$median),
      colour = "#111111", linewidth = .85
    ) +
    ggplot2::geom_segment(
      ggplot2::aes(x = .data$x, xend = .data$x,
                   y = .data$whisker_low, yend = .data$q1),
      linewidth = .5
    ) +
    ggplot2::geom_segment(
      ggplot2::aes(x = .data$x, xend = .data$x,
                   y = .data$q3, yend = .data$whisker_high),
      linewidth = .5
    ) +
    ggplot2::geom_segment(
      ggplot2::aes(x = .data$x - .10, xend = .data$x + .10,
                   y = .data$whisker_low, yend = .data$whisker_low),
      linewidth = .5
    ) +
    ggplot2::geom_segment(
      ggplot2::aes(x = .data$x - .10, xend = .data$x + .10,
                   y = .data$whisker_high, yend = .data$whisker_high),
      linewidth = .5
    )
  if (isTRUE(points))
    p <- p + ggplot2::geom_point(
      data = raw,
      ggplot2::aes(x = as.numeric(.data$group), y = .data$value),
      position = ggplot2::position_jitter(width = .055, height = 0, seed = 711),
      alpha = .28, colour = "#D55E00", size = .8,
      inherit.aes = FALSE
    )
  if (nrow(mild))
    p <- p + ggplot2::geom_point(
      data=mild, ggplot2::aes(x=as.numeric(.data$group),y=.data$value),
      shape=1,size=2.6,colour="#000000",inherit.aes=FALSE
    )
  if (nrow(strong))
    p <- p + ggplot2::geom_point(
      data=strong,ggplot2::aes(x=as.numeric(.data$group),y=.data$value),
      shape=8,size=2.6,colour="#000000",inherit.aes=FALSE
    )
  p <- p +
    ggplot2::scale_fill_manual(values = palette, guide = "none") +
    ggplot2::geom_point(
      ggplot2::aes(x = .data$x, y = .data$mean),
      shape = 3, size = 3.8, stroke = .95, colour = "#000000"
    ) +
    ggplot2::scale_x_continuous(
      breaks = stats$x, labels = xlabels, expand = ggplot2::expansion(add = .45)
    ) +
    ggplot2::labs(title = title, x = group,
      y = paste0(value, " (", unit, ")"),
      caption = paste0(
        "Box: Q1 to Q3 (quantile type 2); line: median; +: mean.\n",
        "Whiskers: observed values within 1.5 times IQR; open circle: ",
        "1.5 to 3 times IQR outlier; *: over 3 times IQR extreme.\n",
        "Whiskers and boxes are not confidence intervals."
      )) +
    ggplot2::theme_classic(base_size = 12) +
    ggplot2::theme(plot.caption = ggplot2::element_text(hjust = 0))
  attr(p, "figure_statistics") <- stats
  p
}

biostat_graph_bar <- function(data, category, title = "Category frequencies",
                              show_missing = TRUE) {
  biostat_graph_require_ggplot2()
  if (!is.data.frame(data) || !is.character(category) ||
      length(category) != 1L || is.na(category) || !category %in% names(data))
    stop("category must be one data.frame column name.", call. = FALSE)
  values <- data[[category]]
  if (!(is.factor(values) || is.character(values)))
    stop("Categorical bar graphs require character or factor values.", call. = FALSE)
  labels <- as.character(values)
  if (any(labels[!is.na(labels)] == "(Missing)"))
    stop("The literal '(Missing)' label is reserved.", call. = FALSE)
  if (show_missing) labels[is.na(labels)] <- "(Missing)"
  else labels <- labels[!is.na(labels)]
  if (!length(labels)) stop("No categories to display.", call. = FALSE)
  counts <- as.data.frame(table(labels), stringsAsFactors = FALSE)
  names(counts) <- c("category", "n")
  counts$pct_total <- 100 * counts$n / nrow(data)
  counts$category <- factor(counts$category, levels = counts$category)
  p <- ggplot2::ggplot(counts,
         ggplot2::aes(x = .data$category, y = .data$n)) +
    ggplot2::geom_col(width = .64, fill = "#0072B2") +
    ggplot2::geom_text(ggplot2::aes(label = .data$n),
                       vjust = -.35, size = 3.5) +
    ggplot2::scale_y_continuous(
      limits = c(0, max(counts$n) * 1.18),
      expand = ggplot2::expansion(mult = c(0, .01))
    ) +
    ggplot2::labs(title = title, x = category, y = "Number of observations",
      caption = sprintf(
        "Total N=%d; observed categories=%d; missing=%d; counts are per category.",
        nrow(data), sum(!is.na(values)), sum(is.na(values))
      )) +
    ggplot2::theme_classic(base_size = 12)
  attr(p, "figure_statistics") <- counts
  p
}

# Text-based stem-and-leaf is intentionally not disguised as a bar graph.
# R's graphics::stem retains the original values in a compact text display.
biostat_graph_stem <- function(x, unit, scale = 1) {
  biostat_graph_validate_numeric(x)
  if (!is.character(unit) || length(unit) != 1L ||
      is.na(unit) || !nzchar(trimws(unit)))
    stop("unit must be a nonempty character string.", call. = FALSE)
  y <- x[!is.na(x)]
  if (length(y) < 2L)
    stop("Stem-and-leaf needs at least two observed values.", call. = FALSE)
  if (!is.numeric(scale) || length(scale) != 1L ||
      is.na(scale) || !is.finite(scale) || scale <= 0)
    stop("scale must be a positive finite scalar.", call. = FALSE)
  c(sprintf("Observed n=%d; missing=%d; unit=%s",
            length(y), sum(is.na(x)), unit),
    capture.output(graphics::stem(y, scale = scale)))
}

# Repeated-estimator histogram: the displayed spread is the *bootstrap
# estimator distribution*, not the distribution of individual patients.
biostat_graph_bootstrap <- function(estimates, estimate, unit,
                                    interval = c(.025, .975),
                                    title = "Bootstrap estimator distribution",
                                    bins = 25L) {
  biostat_graph_require_ggplot2()
  biostat_graph_validate_numeric(estimates, "estimates")
  observed <- estimates[!is.na(estimates)]
  if (length(observed) < 20L)
    stop("Supply at least 20 observed bootstrap estimates.", call. = FALSE)
  if (!is.numeric(estimate) || length(estimate) != 1L ||
      is.na(estimate) || !is.finite(estimate))
    stop("estimate must be a finite scalar.", call. = FALSE)
  if (!is.character(unit) || length(unit) != 1L ||
      is.na(unit) || !nzchar(trimws(unit)))
    stop("unit must be documented.", call. = FALSE)
  if (!is.numeric(interval) || length(interval) != 2L ||
      anyNA(interval) || any(!is.finite(interval)) ||
      interval[1] < 0 || interval[2] > 1 || interval[1] >= interval[2])
    stop("interval must be two ordered probabilities in [0,1].", call. = FALSE)
  if (!is.numeric(bins) || length(bins) != 1L ||
      is.na(bins) || !is.finite(bins) || bins < 1 || bins != floor(bins))
    stop("bins must be a positive integer.", call. = FALSE)
  limits <- unname(stats::quantile(observed, interval, type = 7))
  figure_data <- data.frame(estimate = observed)
  markers <- data.frame(value = c(limits[1], estimate, limits[2]),
                        marker = c("Lower percentile", "Point estimate",
                                   "Upper percentile"))
  p <- ggplot2::ggplot(figure_data,
       ggplot2::aes(x = .data$estimate)) +
    ggplot2::geom_histogram(bins = bins, fill = "#0072B2",
                            colour = "white") +
    ggplot2::geom_vline(data = markers,
      ggplot2::aes(xintercept = .data$value,
                   linetype = .data$marker), linewidth = .75,
      colour = "#D55E00", inherit.aes = FALSE) +
    ggplot2::scale_linetype_manual(values = c(
      "Lower percentile" = "dashed", "Point estimate" = "solid",
      "Upper percentile" = "dotted"
    ), breaks = c("Lower percentile", "Point estimate", "Upper percentile")) +
    ggplot2::labs(title = title,
      x = paste0("Bootstrap estimate (", unit, ")"),
      y = "Number of bootstrap replicates", linetype = "Reference",
      caption = sprintf(
        "Resamples=%d; percentile interval %g%%–%g%% (type-7 quantiles); independent sampling units required.",
        length(observed), 100*interval[1], 100*interval[2]
      )) +
    ggplot2::theme_classic(base_size = 12)
  attr(p, "figure_statistics") <- list(
    resamples = length(observed), estimate = estimate,
    interval = limits, quantile_type = 7L
  )
  p
}

# ROC: threshold-dependent sensitivity versus (1 - specificity).
# Only evaluate held-out/external predictions from fitted models; "synthetic"
# denotes an entirely invented teaching classification experiment.
biostat_graph_roc <- function(data, score, outcome, positive = 1L,
                              evaluation_partition = c("held-out","external","synthetic"),
                              title = "Receiver operating characteristic") {
  biostat_graph_require_ggplot2()
  evaluation_partition <- match.arg(evaluation_partition)
  if (!is.data.frame(data) || !is.character(score) || !is.character(outcome) ||
      length(score)!=1L || length(outcome)!=1L ||
      !all(c(score,outcome) %in% names(data)) || identical(score,outcome))
    stop("Provide distinct score and outcome column names.",call.=FALSE)
  s <- data[[score]]
  y <- data[[outcome]]
  biostat_graph_validate_numeric(s,score)
  if (anyNA(s) || anyNA(y) || !length(s) || length(s)!=length(y))
    stop("Scores and outcomes must be nonmissing and aligned.",call.=FALSE)
  if (!is.character(positive) && !is.numeric(positive))
    stop("positive must identify one outcome category.",call.=FALSE)
  if (length(positive)!=1L || is.na(positive))
    stop("positive must identify one outcome category.",call.=FALSE)
  classes <- unique(as.character(y))
  if (length(classes)!=2L || !as.character(positive) %in% classes)
    stop("ROC requires two observed outcome classes and a declared positive class.",
         call.=FALSE)
  positive_case <- as.character(y)==as.character(positive)
  n_pos <- sum(positive_case)
  n_neg <- length(y)-n_pos
  cutoffs <- c(Inf,sort(unique(s),decreasing=TRUE))
  roc <- data.frame(
    false_positive_rate=vapply(cutoffs,function(t) {
      mean(s[!positive_case]>=t)
    },numeric(1)),
    sensitivity=vapply(cutoffs,function(t) {
      mean(s[positive_case]>=t)
    },numeric(1))
  )
  auc_trap <- sum(diff(roc$false_positive_rate) *
    (head(roc$sensitivity,-1L)+tail(roc$sensitivity,-1L))/2)
  ranks <- rank(s,ties.method="average")
  auc_rank <- (sum(ranks[positive_case])-n_pos*(n_pos+1)/2) /
    (n_pos*n_neg)
  if (!isTRUE(all.equal(auc_trap,auc_rank,tolerance=1e-12)))
    stop("Internal ROC area identities disagree.",call.=FALSE)
  p <- ggplot2::ggplot(roc,
    ggplot2::aes(x=.data$false_positive_rate,y=.data$sensitivity)) +
    ggplot2::geom_abline(intercept=0,slope=1,linetype="dashed",
                         colour="#777777",linewidth=.5) +
    ggplot2::geom_line(colour="#0072B2",linewidth=.9) +
    ggplot2::geom_point(colour="#0072B2",size=.9) +
    ggplot2::coord_equal() +
    ggplot2::scale_x_continuous(limits=c(0,1),breaks=seq(0,1,.2)) +
    ggplot2::scale_y_continuous(limits=c(0,1),breaks=seq(0,1,.2)) +
    ggplot2::labs(title=title,
      subtitle=sprintf("%s evaluation, n=%d (positive=%d; negative=%d)",
        evaluation_partition,length(s),n_pos,n_neg),
      x="1 - specificity (false-positive rate)",y="Sensitivity (true-positive rate)",
      caption=sprintf(
        "Empirical threshold ROC; AUC=%.3f. Dashed diagonal is chance reference, not an uncertainty interval.",
        auc_rank)) +
    ggplot2::theme_classic(base_size=12)
  attr(p,"figure_statistics") <- list(roc=roc,auc=auc_rank,
    positive_n=n_pos,negative_n=n_neg,partition=evaluation_partition)
  p
}
