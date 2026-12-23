import math

import numpy as np
import pytest

from relativevariability import (
    maximum_sd,
    maximum_var,
    relative_iqr,
    relative_range,
    relative_sd,
    relative_var,
)

RELATIVE = [relative_var, relative_sd, relative_iqr, relative_range]
ALL = [*RELATIVE, maximum_var, maximum_sd]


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


@pytest.mark.parametrize("function", ALL)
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
