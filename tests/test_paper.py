"""Check statements and examples of the authors of the relative variability index.

The paper is https://doi.org/10.1037/met0000153. The examples come from the test scripts of their software."""

import math
import statistics

import pytest

from relative_variability import relative_rmssd, relative_sd


def test_examples_of_the_authors():
    assert relative_sd([1, 1, 3], 0, 5) == pytest.approx(0.4)
    assert relative_rmssd([1, 2, math.nan, 3, 4], 0, 5) == pytest.approx(0.2)


@pytest.mark.parametrize("data", [[1, 0, 0, 1, 0, 1], [0, 0, 0, 1], [1, 1, 0, 1, 1]])
def test_binary_data_is_always_1(data):
    """The mean of binary data determines its standard deviation."""
    assert relative_sd(data, 0, 1) == pytest.approx(1)


def test_proportional_to_coefficient_of_variation():
    """This holds for data of the same length on a scale from 0 without an upper limit."""
    ratios = [
        relative_sd(data, 0, math.inf) / (statistics.stdev(data) / statistics.mean(data))
        for data in ([1, 2, 3, 9], [10, 11, 12, 10], [0, 0, 5, 100])
    ]
    assert ratios == pytest.approx([ratios[0]] * 3)
