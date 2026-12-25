"""Check what must hold for any data, rather than the answers for specific data."""

import itertools
import random
import statistics

import pytest

from relative_variability import (
    data_range,
    iqr,
    maximum_iqr,
    maximum_range,
    maximum_var,
    relative_iqr,
    relative_mssd,
    relative_range,
    relative_rmssd,
    relative_sd,
    relative_var,
)

RELATIVE = [
    relative_iqr,
    relative_mssd,
    relative_range,
    relative_rmssd,
    relative_sd,
    relative_var,
]
SCALES = [(1, 7), (0, 1), (0, 100), (-5, 5), (-10, 5)]


def random_data(seed, scale_min, scale_max):
    """Return data with many values on the ends of the scale, where the variability is highest."""
    rng = random.Random(seed)
    data = [scale_min, scale_max]  # The mean is never on an end of the scale.
    for _ in range(rng.randint(0, 8)):
        middle = rng.uniform(scale_min, scale_max)
        data.append(rng.choice([scale_min, scale_max, middle]))
    rng.shuffle(data)
    return data


@pytest.mark.parametrize("scale", [(0, 4), (-4, 0), (-3, 1)])
@pytest.mark.parametrize("data_len", [2, 3, 4, 5, 6])
def test_maximum_is_the_highest_of_all_possible_data(data_len, scale):
    values = range(scale[0], scale[1] + 1)
    by_sum = {}
    for data in itertools.combinations_with_replacement(values, data_len):
        by_sum.setdefault(sum(data), []).append(data)
    for total, possible in by_sum.items():
        mean = total / data_len
        highest_var = max(map(statistics.variance, possible))
        for data in possible:
            assert maximum_var(data, *scale) == pytest.approx(highest_var)
        assert maximum_range(mean, *scale, data_len) == pytest.approx(
            max(map(data_range, possible))
        )
        # The data that reaches the maximum IQR may not consist of whole numbers.
        assert maximum_iqr(mean, *scale, data_len) >= max(map(iqr, possible)) - 1e-9


@pytest.mark.parametrize("function", RELATIVE)
@pytest.mark.parametrize("scale", SCALES)
def test_between_0_and_1(function, scale):
    for seed in range(50):
        result = function(random_data(seed, *scale), *scale)
        assert -1e-9 <= result <= 1 + 1e-9


@pytest.mark.parametrize("function", RELATIVE)
def test_most_variable_data_is_1(function):
    assert function([1, 7, 1, 7], 1, 7) == pytest.approx(1)


@pytest.mark.parametrize("function", RELATIVE)
def test_constant_data_is_0(function):
    assert function([4, 4, 4, 4], 1, 7) == 0


@pytest.mark.parametrize("function", RELATIVE)
@pytest.mark.parametrize("scale", SCALES)
def test_unit_does_not_matter(function, scale):
    """For example, degrees Celsius and Fahrenheit give the same result."""
    for seed in range(50):
        data = random_data(seed, *scale)
        converted = [32 + 1.8 * x for x in data]
        converted_scale = [32 + 1.8 * x for x in scale]
        assert function(converted, *converted_scale) == pytest.approx(
            function(data, *scale), abs=1e-9
        )


@pytest.mark.parametrize("function", [f for f in RELATIVE if f is not relative_iqr])
@pytest.mark.parametrize("scale", SCALES)
def test_reversed_scale_does_not_matter(function, scale):
    """The IQR is left out: its percentiles aren't symmetric for every length."""
    scale_min, scale_max = scale
    for seed in range(50):
        data = random_data(seed, *scale)
        reversed_data = [-x for x in data]
        assert function(reversed_data, -scale_max, -scale_min) == pytest.approx(
            function(data, *scale), abs=1e-9
        )
