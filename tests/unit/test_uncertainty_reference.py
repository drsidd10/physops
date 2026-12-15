"""
PhysOps Uncertainty Unit Tests
==============================

Verifies uncertainty result definitions, deterministic
sampling, statistical consistency and percentile
calculations.

Scope
-----
- Uncertainty result contracts
- Monte Carlo reference sampling
- Random-seed reproducibility
- Sampling bounds
- Statistical consistency
- P05, P50 and P95 calculations
- Invalid-input handling
- Non-finite numerical values

The current PhysOps uncertainty module defines an
UncertaintyResult data contract but does not yet
implement a Monte Carlo sampling engine.

Sampling tests therefore use an independent NumPy
reference implementation. They must not be reported
as verification of a PhysOps uncertainty algorithm.

Author: Dr Siddharth Kulkarni
Repository: PhysOps
"""

from __future__ import annotations

import math

import numpy as np
import pytest

from physops.decision import UncertaintyResult


def test_uncertainty_result_contract():
    result = UncertaintyResult(
        metric="junction_temperature_degc",
        mean=70.0,
        standard_deviation=2.0,
        p05=66.0,
        p50=70.0,
        p95=74.0,
    )

    assert result.metric == "junction_temperature_degc"
    assert result.mean == pytest.approx(70.0)

    assert result.standard_deviation == pytest.approx(
        2.0
    )


def test_uncertainty_percentile_order():
    result = UncertaintyResult(
        metric="thermal_margin_degc",
        mean=15.0,
        standard_deviation=3.0,
        p05=10.0,
        p50=15.0,
        p95=20.0,
    )

    assert result.p05 <= result.p50 <= result.p95
    assert result.standard_deviation >= 0.0


def generate_reference_samples(
    random_seed: int,
    sample_count: int,
) -> np.ndarray:
    """
    Generate reproducible synthetic rack-load samples.

    Distribution
    ------------
    Triangular distribution:
    Minimum = 108 kW
    Mode    = 120 kW
    Maximum = 132 kW

    This is an independent statistical reference,
    not a PhysOps production sampling engine.
    """

    if (
        not isinstance(random_seed, int)
        or isinstance(random_seed, bool)
        or random_seed < 0
    ):
        raise ValueError(
            "random_seed must be a non-negative integer."
        )

    if (
        not isinstance(sample_count, int)
        or isinstance(sample_count, bool)
        or sample_count <= 0
    ):
        raise ValueError(
            "sample_count must be a positive integer."
        )

    rng = np.random.default_rng(random_seed)

    return rng.triangular(
        left=108.0,
        mode=120.0,
        right=132.0,
        size=sample_count,
    )


def calculate_reference_statistics(
    samples: np.ndarray,
) -> UncertaintyResult:
    """
    Calculate descriptive statistics from samples.

    The standard deviation uses the population
    convention, ddof=0.
    """

    values = np.asarray(samples, dtype=float)

    if values.ndim != 1 or values.size == 0:
        raise ValueError(
            "samples must be a non-empty one-dimensional array."
        )

    if not np.all(np.isfinite(values)):
        raise ValueError(
            "samples must contain only finite values."
        )

    p05, p50, p95 = np.percentile(
        values,
        [5.0, 50.0, 95.0],
    )

    return UncertaintyResult(
        metric="synthetic_rack_load_kw",
        mean=float(np.mean(values)),
        standard_deviation=float(
            np.std(values, ddof=0)
        ),
        p05=float(p05),
        p50=float(p50),
        p95=float(p95),
    )


def test_monte_carlo_reproducibility():
    first = generate_reference_samples(
        random_seed=42,
        sample_count=10000,
    )

    second = generate_reference_samples(
        random_seed=42,
        sample_count=10000,
    )

    assert np.array_equal(first, second)


def test_different_random_seeds():
    first = generate_reference_samples(42, 1000)
    second = generate_reference_samples(43, 1000)

    assert not np.array_equal(first, second)


def test_sampling_bounds():
    samples = generate_reference_samples(
        random_seed=42,
        sample_count=10000,
    )

    assert np.all(samples >= 108.0)
    assert np.all(samples <= 132.0)


def test_statistical_mean_consistency():
    samples = generate_reference_samples(
        random_seed=42,
        sample_count=20000,
    )

    statistics = calculate_reference_statistics(samples)

    assert statistics.mean == pytest.approx(
        120.0,
        abs=0.15,
    )


def test_percentile_calculation():
    samples = generate_reference_samples(
        random_seed=42,
        sample_count=10000,
    )

    statistics = calculate_reference_statistics(samples)

    expected = np.percentile(
        samples,
        [5.0, 50.0, 95.0],
    )

    assert statistics.p05 == pytest.approx(expected[0])
    assert statistics.p50 == pytest.approx(expected[1])
    assert statistics.p95 == pytest.approx(expected[2])


def test_statistical_results_are_finite():
    samples = generate_reference_samples(
        random_seed=42,
        sample_count=10000,
    )

    statistics = calculate_reference_statistics(samples)

    values = (
        statistics.mean,
        statistics.standard_deviation,
        statistics.p05,
        statistics.p50,
        statistics.p95,
    )

    assert all(math.isfinite(value) for value in values)
    assert statistics.standard_deviation > 0.0


@pytest.mark.parametrize(
    "sample_count",
    [0, -1, 1.5, True],
)
def test_invalid_sample_count(sample_count):
    with pytest.raises(ValueError):
        generate_reference_samples(
            random_seed=42,
            sample_count=sample_count,
        )


@pytest.mark.parametrize(
    "random_seed",
    [-1, 1.5, True],
)
def test_invalid_random_seed(random_seed):
    with pytest.raises(ValueError):
        generate_reference_samples(
            random_seed=random_seed,
            sample_count=100,
        )


@pytest.mark.parametrize(
    "samples",
    [
        np.array([]),
        np.array([1.0, np.nan]),
        np.array([np.inf]),
    ],
)
def test_invalid_statistical_samples(samples):
    with pytest.raises(ValueError):
        calculate_reference_statistics(samples)