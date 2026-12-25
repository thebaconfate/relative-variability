"""Compare the Python functions with the answers of the original R package.

The answers are stored in r_reference/reference.csv, so R is not needed to run these tests. See r_reference/generate.R for how they were made."""

import csv
import math
import statistics
import warnings
from pathlib import Path

import pytest

import relativevariability as rv

REFERENCE = Path(__file__).parent / "r_reference" / "reference.csv"

with REFERENCE.open() as file:
    CASES = list(csv.DictReader(file))


def summary(data):
    values = [x for x in data if not math.isnan(x)]
    return statistics.mean(values), len(values)


def from_summary(function):
    """Call a function that takes the mean and length instead of the data."""

    def call(data, scale_min, scale_max):
        data_mean, data_len = summary(data)
        return function(data_mean, scale_min, scale_max, data_len)

    return call


FUNCTIONS = {
    "ipr_10_90": lambda data, *_: rv.ipr(data, 0.1, 0.9),
    "iqr": lambda data, *_: rv.iqr(data),
    "data_range": lambda data, *_: rv.data_range(data),
    "mssd": lambda data, *_: rv.mssd(data),
    "rmssd": lambda data, *_: rv.rmssd(data),
    "maximum_var": rv.maximum_var,
    "maximum_sd": rv.maximum_sd,
    "maximum_iqr": from_summary(rv.maximum_iqr),
    "maximum_range": from_summary(rv.maximum_range),
    "relative_var": rv.relative_var,
    "relative_sd": rv.relative_sd,
    "relative_iqr": rv.relative_iqr,
    "relative_range": rv.relative_range,
    "maximum_mssd": rv.maximum_mssd,
    "maximum_rmssd": rv.maximum_rmssd,
    "relative_mssd": rv.relative_mssd,
    "relative_rmssd": rv.relative_rmssd,
}


def test_every_reference_column_is_tested():
    assert set(CASES[0]) - {"kind", "scale_min", "scale_max", "data"} == set(FUNCTIONS)


@pytest.mark.parametrize("name", FUNCTIONS)
@pytest.mark.parametrize(
    "case", CASES, ids=[f"{i}-{case['kind']}" for i, case in enumerate(CASES)]
)
def test_matches_r(case, name):
    data = [float(x) for x in case["data"].split()]
    with warnings.catch_warnings():
        # Both versions warn when they return NaN.
        warnings.simplefilter("ignore", RuntimeWarning)
        result = FUNCTIONS[name](
            data, float(case["scale_min"]), float(case["scale_max"])
        )
    expected = float(case[name])
    if name == "relative_mssd" and case["kind"] == "missing":
        # R ignores the gaps in the maximum for relativeMSSD, but not for
        # relativeRMSSD. The Python version never ignores them.
        expected = float(case["relative_rmssd"]) ** 2
    assert result == pytest.approx(expected, rel=1e-9, abs=1e-9, nan_ok=True)
