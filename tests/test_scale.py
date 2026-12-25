import math

import numpy as np
import pytest

from relative_variability import (
    check_input,
    check_output,
    maximum_mssd,
    maximum_rmssd,
    maximum_sd,
    maximum_var,
    relative_iqr,
    relative_mssd,
    relative_range,
    relative_rmssd,
    relative_sd,
    relative_var,
)

# These treat a missing value as a gap in the series, see test_maximum_mssd.py.
SUCCESSIVE = [relative_mssd, relative_rmssd, maximum_mssd, maximum_rmssd]
RELATIVE = [
    relative_var,
    relative_sd,
    relative_iqr,
    relative_range,
    relative_mssd,
    relative_rmssd,
]
ALL = [*RELATIVE, maximum_var, maximum_sd, maximum_mssd, maximum_rmssd]


@pytest.mark.parametrize("function", ALL)
def test_scale_is_required(function):
    with pytest.raises(TypeError):
        function([1, 2, 3])


@pytest.mark.parametrize("function", ALL)
@pytest.mark.parametrize(
    "data, scale_min, scale_max",
    [
        ([1, 2, 8], 1, 7),
        ([0, 2, 3], 1, 7),
        ([1, 2, 3], 7, 1),
        ([1, 1, 1], 1, 1),
        ([1, 2, 3], -math.inf, math.inf),
        ([1, 2, 3], math.nan, 7),
        ([1], 1, 7),
        ([1, math.nan, None], 1, 7),
        ([], 1, 7),
    ],
)
def test_invalid_input(function, data, scale_min, scale_max):
    with pytest.raises(ValueError):
        function(data, scale_min, scale_max)


@pytest.mark.parametrize("function", [f for f in ALL if f not in SUCCESSIVE])
def test_missing_values_are_ignored(function):
    data = [2, None, 3, 5, math.nan, 6]
    assert function(data, 1, 7) == function([2, 3, 5, 6], 1, 7)


@pytest.mark.parametrize("function", ALL)
def test_numpy_array(function):
    data = [2, 3, 5, 6]
    assert function(np.array(data), 1, 7) == function(data, 1, 7)


@pytest.mark.parametrize("function", RELATIVE)
@pytest.mark.parametrize("value", [1, 7])
def test_no_possible_variability(function, value):
    with pytest.warns(RuntimeWarning):
        assert math.isnan(function([value] * 4, 1, 7))


def test_warning_points_at_the_caller():
    with pytest.warns(RuntimeWarning) as record:
        relative_sd([7] * 4, 1, 7)
    assert record[0].filename == __file__


def test_check_input():
    check_input([1, None, math.nan, 7], 1, 7)
    with pytest.raises(ValueError, match="must lie between"):
        check_input([1, 8], 1, 7)
    with pytest.raises(ValueError, match="must be smaller"):
        check_input([1, 7], 7, 1)


@pytest.mark.parametrize(
    "data_mean, reason",
    [(math.nan, "no non-missing"), (7, "scale_max"), (1, "scale_min"), (4, "NaN")],
)
def test_check_output(data_mean, reason):
    with pytest.warns(RuntimeWarning, match=reason):
        check_output(data_mean, 1, 7)


@pytest.mark.parametrize("function", ALL)
@pytest.mark.parametrize(
    "data, scale_min, scale_max",
    [([1, 2, 3, math.inf], 0, math.inf), ([-math.inf, -3, -2, -1], -math.inf, 0)],
)
def test_infinite_data(function, data, scale_min, scale_max):
    """A limit can be infinite, but a measurement can't."""
    with pytest.raises(ValueError, match="Data must be finite"):
        function(data, scale_min, scale_max)
