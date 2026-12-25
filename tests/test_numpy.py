"""Every function should give the same result for NumPy input as for plain Python input."""

import math

import numpy as np
import pytest

import relative_variability as rv

# The sums and differences of these values don't fit in an np.int8.
DATA = [-90, 80, 100, -20, 5, 60, -100]
DTYPES = [np.int8, np.int16, np.int64, np.float32, np.float64]

WITH_SCALE = [
    rv.relative_var,
    rv.relative_sd,
    rv.relative_iqr,
    rv.relative_range,
    rv.relative_mssd,
    rv.relative_rmssd,
    rv.maximum_var,
    rv.maximum_sd,
    rv.maximum_mssd,
    rv.maximum_rmssd,
]
DATA_ONLY = [rv.iqr, rv.data_range, rv.mssd, rv.rmssd]


def is_python_number(value):
    return isinstance(value, int | float) and not isinstance(value, np.generic)


@pytest.mark.parametrize("dtype", DTYPES)
@pytest.mark.parametrize("function", WITH_SCALE)
def test_with_scale(function, dtype):
    result = function(np.array(DATA, dtype), dtype(-100), dtype(100))
    assert result == pytest.approx(function(DATA, -100, 100))
    assert is_python_number(result)


@pytest.mark.parametrize("dtype", DTYPES)
@pytest.mark.parametrize("function", DATA_ONLY)
def test_data_only(function, dtype):
    result = function(np.array(DATA, dtype))
    assert result == pytest.approx(function(DATA))
    assert is_python_number(result)


def test_unsigned_integers():
    data = np.array([250, 3, 7, 200], np.uint8)
    assert rv.mssd(data) == rv.mssd([250, 3, 7, 200])
    assert rv.relative_sd(data, np.uint8(0), np.uint8(255)) == rv.relative_sd(
        [250, 3, 7, 200], 0, 255
    )


@pytest.mark.parametrize("dtype", DTYPES)
def test_from_mean_and_length(dtype):
    limits = dtype(-100), dtype(100)
    assert rv.maximum_iqr(np.float64(5), *limits, np.int64(7)) == pytest.approx(
        rv.maximum_iqr(5, -100, 100, 7)
    )
    assert rv.maximum_range(np.float64(5), *limits, np.int64(7)) == pytest.approx(
        rv.maximum_range(5, -100, 100, 7)
    )


@pytest.mark.parametrize("function", WITH_SCALE)
def test_missing_values(function):
    expected = function([2, None, 3, 5, 6], 1, 7)
    assert function(np.array([2, np.nan, 3, 5, 6]), 1, 7) == expected
    masked = np.ma.array([2, 4, 3, 5, 6], mask=[0, 1, 0, 0, 0])
    assert function(masked, 1, 7) == expected


@pytest.mark.parametrize("function", DATA_ONLY)
def test_two_dimensional_data_only(function):
    with pytest.raises(ValueError, match="one-dimensional"):
        function(np.ones((3, 3)))


@pytest.mark.parametrize("function", WITH_SCALE)
def test_two_dimensional(function):
    data = np.array([[2, 3, 6, 5], [1, 7, 1, 4]])
    with pytest.raises(ValueError, match="one-dimensional"):
        function(data, 1, 7)
    result = np.apply_along_axis(function, 1, data, 1, 7)
    assert result == pytest.approx([function(list(row), 1, 7) for row in data])


@pytest.mark.parametrize("function", [rv.mssd, rv.rmssd])
def test_tuple(function):
    assert function((1, 2, math.nan, 4, 7)) == function([1, 2, None, 4, 7])


@pytest.mark.parametrize("data", ["123", ["1", "2", "3"], [1, "a", 3]])
@pytest.mark.parametrize("function", DATA_ONLY)
def test_text(function, data):
    with pytest.raises(TypeError):
        function(data)


# np.float32(0.1) is slightly higher than 0.1, and np.float32(0.7) slightly lower than 0.7.
@pytest.mark.parametrize("as_data", [np.array, list], ids=["array", "list"])
@pytest.mark.parametrize("limit", [0.1, 0.3, 0.7])
@pytest.mark.parametrize("function", WITH_SCALE)
def test_float32_data_on_the_limits(function, limit, as_data):
    data = as_data(np.array([0, limit, limit / 2, limit], np.float32))
    expected = function([0, limit, limit / 2, limit], 0, limit)
    result = function(data, 0, limit)
    assert result == pytest.approx(expected, rel=1e-6)
    assert is_python_number(result)
    mirrored = as_data(np.array([0, -limit, -limit / 2, -limit], np.float32))
    expected = function([0, -limit, -limit / 2, -limit], -limit, 0)
    assert function(mirrored, -limit, 0) == pytest.approx(expected, rel=1e-6)


@pytest.mark.parametrize("limit", [0.1, 0.7])
def test_float32_data_that_is_all_on_a_limit(limit):
    with pytest.warns(RuntimeWarning, match="scale_max"):
        assert math.isnan(rv.relative_sd(np.full(4, limit, np.float32), 0, limit))


@pytest.mark.parametrize("function", WITH_SCALE)
def test_float32_data_outside_the_scale(function):
    with pytest.raises(ValueError, match="must lie between"):
        function(np.array([0, 0.05, 0.10001], np.float32), 0, 0.1)
