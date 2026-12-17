# CO-08 discrete outcome distributions; synthetic values only.
# No patient data or clinical risk estimates are represented here.

whole_count <- function(x, label, maximum = 100000) {
  if (!is.numeric(x) || is.complex(x) || is.logical(x) || length(x) != 1L ||
      is.na(x) || !is.finite(x) || x != floor(x) || x < 0 || x > maximum) {
    stop(sprintf("%s must be a whole number from 0 to %s", label, maximum),
         call. = FALSE)
  }
  as.integer(x)
}

probability <- function(x) {
  if (!is.numeric(x) || is.complex(x) || is.logical(x) || length(x) != 1L ||
      is.na(x) || !is.finite(x) || x < 0 || x > 1) {
    stop("p must be finite and in [0,1]", call. = FALSE)
  }
  as.numeric(x)
}

rate_mean <- function(x) {
  if (!is.numeric(x) || is.complex(x) || is.logical(x) || length(x) != 1L ||
      is.na(x) || !is.finite(x) || x < 0 || x > 100000) {
    stop("mean must be finite and in [0,100000]", call. = FALSE)
  }
  as.numeric(x)
}

binomial_point <- function(k, n, p) {
  k <- whole_count(k, "k"); n <- whole_count(n, "n"); p <- probability(p)
  stats::dbinom(k, size = n, prob = p)
}

binomial_interval <- function(lower, upper, n, p) {
  lower <- whole_count(lower, "lower"); upper <- whole_count(upper, "upper")
  n <- whole_count(n, "n"); p <- probability(p)
  if (lower > upper) stop("lower must not exceed upper", call. = FALSE)
  stats::pbinom(upper, n, p) - stats::pbinom(lower - 1L, n, p)
}

binomial_upper_tail <- function(lower, n, p) {
  lower <- whole_count(lower, "lower"); n <- whole_count(n, "n")
  p <- probability(p)
  stats::pbinom(lower - 1L, n, p, lower.tail = FALSE)
}

hypergeometric_point <- function(k, population, marked, draws) {
  k <- whole_count(k, "k"); population <- whole_count(population, "population")
  marked <- whole_count(marked, "marked"); draws <- whole_count(draws, "draws")
  if (marked > population || draws > population) {
    stop("marked and draws must not exceed population", call. = FALSE)
  }
  stats::dhyper(k, m = marked, n = population - marked, k = draws)
}

hypergeometric_upper_tail <- function(lower, population, marked, draws) {
  lower <- whole_count(lower, "lower"); population <- whole_count(population, "population")
  marked <- whole_count(marked, "marked"); draws <- whole_count(draws, "draws")
  if (marked > population || draws > population) {
    stop("marked and draws must not exceed population", call. = FALSE)
  }
  stats::phyper(lower - 1L, m = marked, n = population - marked,
                k = draws, lower.tail = FALSE)
}

poisson_point <- function(k, mean) {
  k <- whole_count(k, "k"); mean <- rate_mean(mean)
  stats::dpois(k, lambda = mean)
}

poisson_interval <- function(lower, upper, mean) {
  lower <- whole_count(lower, "lower"); upper <- whole_count(upper, "upper")
  mean <- rate_mean(mean)
  if (lower > upper) stop("lower must not exceed upper", call. = FALSE)
  stats::ppois(upper, lambda = mean) - stats::ppois(lower - 1L, lambda = mean)
}

poisson_upper_tail <- function(lower, mean) {
  lower <- whole_count(lower, "lower"); mean <- rate_mean(mean)
  stats::ppois(lower - 1L, lambda = mean, lower.tail = FALSE)
}

co08_fixture <- function() {
  n <- 80; p <- 0.35
  population <- 50; marked <- 8; draws <- 6
  lambda <- 40 / 100000 * 20000 # events per 20,000 synthetic person-years
  list(
    binomial = c(point_k36 = binomial_point(36, n, p),
                 range_30_36 = binomial_interval(30, 36, n, p),
                 tail_ge36 = binomial_upper_tail(36, n, p),
                 mean = n * p, variance = n * p * (1 - p)),
    hypergeometric = c(point_k2 = hypergeometric_point(2, population, marked, draws),
                       tail_ge2 = hypergeometric_upper_tail(2, population, marked, draws),
                       mean = draws * marked / population,
                       variance = draws * (marked / population) *
                         (1 - marked / population) * (population - draws) /
                         (population - 1)),
    poisson = c(point_k10 = poisson_point(10, lambda),
                range_7_10 = poisson_interval(7, 10, lambda),
                tail_ge10 = poisson_upper_tail(10, lambda),
                mean = lambda, variance = lambda)
  )
}

check_error <- function(expr) {
  did_error <- tryCatch({ force(expr); FALSE }, error = function(e) TRUE)
  if (!did_error) stop("expected invalid-input rejection", call. = FALSE)
}

if (sys.nframe() == 0L) {
  result <- co08_fixture()
  stopifnot(
    isTRUE(all.equal(unname(result$binomial[1:3]),
                     c(0.016376855419366523, 0.3341375125736392,
                       0.04106885425072182), tolerance = 1e-13)),
    isTRUE(all.equal(unname(result$hypergeometric[1:2]),
                     c(0.19722479185938946, 0.24162371701687152), tolerance = 1e-13)),
    isTRUE(all.equal(unname(result$poisson[1:3]),
                     c(0.09926153383153544, 0.5025115150221489,
                       0.28337574127298903), tolerance = 1e-13)),
    isTRUE(all.equal(unname(result$binomial["mean"]), 28)),
    isTRUE(all.equal(unname(result$hypergeometric["mean"]), 0.96)),
    isTRUE(all.equal(unname(result$poisson["mean"]),
                     unname(result$poisson["variance"])))
  )
  check_error(binomial_point(TRUE, 5, 0.5))
  check_error(hypergeometric_point(0, 5, 6, 1))
  check_error(poisson_upper_tail(1.5, 8))
  print(result)
}
