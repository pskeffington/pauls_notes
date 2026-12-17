#!/usr/bin/env python3
"""CO-08 exact discrete probability examples using synthetic values only."""
from __future__ import annotations

import json
import math
from numbers import Real


def _integer(value: int, label: str, *, maximum: int = 100_000) -> int:
    if isinstance(value, bool) or not isinstance(value, int) or not 0 <= value <= maximum:
        raise ValueError(f"{label} must be an integer between 0 and {maximum}")
    return value


def _probability(value: Real, label: str = "p") -> float:
    if isinstance(value, bool) or not isinstance(value, Real):
        raise ValueError(f"{label} must be finite and in [0, 1]")
    result = float(value)
    if not math.isfinite(result) or not 0 <= result <= 1:
        raise ValueError(f"{label} must be finite and in [0, 1]")
    return result


def _log_choose(n: int, k: int) -> float:
    if k < 0 or k > n:
        return -math.inf
    return math.lgamma(n + 1) - math.lgamma(k + 1) - math.lgamma(n - k + 1)


def binomial_pmf(k: int, n: int, p: Real) -> float:
    """P(X=k) for n independent Bernoulli trials with common probability p."""
    n = _integer(n, "n")
    k = _integer(k, "k")
    p = _probability(p)
    if k > n:
        return 0.0
    if p == 0:
        return float(k == 0)
    if p == 1:
        return float(k == n)
    return math.exp(_log_choose(n, k) + k * math.log(p) + (n - k) * math.log1p(-p))


def binomial_range(lower: int, upper: int, n: int, p: Real) -> float:
    """Probability over the inclusive integer range [lower, upper]."""
    lower = _integer(lower, "lower")
    upper = _integer(upper, "upper")
    n = _integer(n, "n")
    p = _probability(p)
    if lower > upper:
        raise ValueError("lower must not exceed upper")
    return math.fsum(binomial_pmf(k, n, p) for k in range(lower, min(upper, n) + 1))


def binomial_tail(lower: int, n: int, p: Real) -> float:
    """P(X >= lower), with an inclusive lower endpoint."""
    return binomial_range(lower, n, n, p)


def hypergeometric_pmf(k: int, population: int, marked: int, draws: int) -> float:
    """P(X=k) for draws without replacement from a finite population."""
    population = _integer(population, "population")
    marked = _integer(marked, "marked")
    draws = _integer(draws, "draws")
    k = _integer(k, "k")
    if marked > population or draws > population:
        raise ValueError("marked and draws must not exceed population")
    lower = max(0, draws - (population - marked))
    upper = min(draws, marked)
    if not lower <= k <= upper:
        return 0.0
    return math.exp(
        _log_choose(marked, k)
        + _log_choose(population - marked, draws - k)
        - _log_choose(population, draws)
    )


def hypergeometric_tail(lower: int, population: int, marked: int, draws: int) -> float:
    """P(X >= lower), with an inclusive lower endpoint."""
    lower = _integer(lower, "lower")
    population = _integer(population, "population")
    marked = _integer(marked, "marked")
    draws = _integer(draws, "draws")
    if marked > population or draws > population:
        raise ValueError("marked and draws must not exceed population")
    upper = min(draws, marked)
    return math.fsum(
        hypergeometric_pmf(k, population, marked, draws)
        for k in range(lower, upper + 1)
    )


def poisson_pmf(k: int, mean: Real) -> float:
    """P(Y=k) for a Poisson count with expected count mean >= 0."""
    k = _integer(k, "k")
    if isinstance(mean, bool) or not isinstance(mean, Real):
        raise ValueError("mean must be finite and nonnegative")
    mean = float(mean)
    if not math.isfinite(mean) or not 0 <= mean <= 100_000:
        raise ValueError("mean must be finite and between 0 and 100000")
    if mean == 0:
        return float(k == 0)
    return math.exp(k * math.log(mean) - mean - math.lgamma(k + 1))


def poisson_range(lower: int, upper: int, mean: Real) -> float:
    """Probability over the inclusive integer range [lower, upper]."""
    lower = _integer(lower, "lower")
    upper = _integer(upper, "upper")
    if lower > upper:
        raise ValueError("lower must not exceed upper")
    return math.fsum(poisson_pmf(k, mean) for k in range(lower, upper + 1))


def poisson_tail(lower: int, mean: Real) -> float:
    """P(Y >= lower), summing the upper tail without a 1-CDF cancellation."""
    lower = _integer(lower, "lower")
    if isinstance(mean, bool) or not isinstance(mean, Real):
        raise ValueError("mean must be finite and nonnegative")
    mean = float(mean)
    if not math.isfinite(mean) or not 0 <= mean <= 100_000:
        raise ValueError("mean must be finite and between 0 and 100000")
    if lower == 0:
        return 1.0
    if mean == 0:
        return 0.0
    if lower <= mean:
        return max(0.0, 1.0 - math.fsum(poisson_pmf(k, mean) for k in range(lower)))
    term = poisson_pmf(lower, mean)
    total = term
    k = lower
    while k < 200_000:
        k += 1
        term *= mean / k
        total += term
        if k > mean and term <= total * 1e-15:
            return min(1.0, total)
    raise ArithmeticError("Poisson tail did not converge within the supported bound")


def fixture() -> dict[str, dict[str, float]]:
    """Small fictional values for method and endpoint comparison."""
    n, p = 80, 0.35
    population, marked, draws = 50, 8, 6
    lam = 8.0  # 40 events per 100,000 arbitrary person-years * 20,000 PY
    return {
        "binomial": {
            "point_k36": binomial_pmf(36, n, p),
            "range_30_36": binomial_range(30, 36, n, p),
            "tail_ge36": binomial_tail(36, n, p),
            "mean": n * p,
            "variance": n * p * (1 - p),
        },
        "hypergeometric": {
            "point_k2": hypergeometric_pmf(2, population, marked, draws),
            "tail_ge2": hypergeometric_tail(2, population, marked, draws),
            "mean": draws * marked / population,
            "variance": draws * (marked / population) * (1 - marked / population)
            * (population - draws) / (population - 1),
        },
        "poisson": {
            "point_k10": poisson_pmf(10, lam),
            "range_7_10": poisson_range(7, 10, lam),
            "tail_ge10": poisson_tail(10, lam),
            "mean": lam,
            "variance": lam,
        },
    }


if __name__ == "__main__":
    print(json.dumps(fixture(), indent=2, sort_keys=True, allow_nan=False))
