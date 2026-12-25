import math

import pytest

from relative_variability import ipr, iqr


def test_ipr():
    data_list = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    assert ipr(data_list, 0, 1) == 9
    assert ipr(data_list, 0.1, 1) == 9
    assert ipr(data_list, 0.2, 1) == 8
    assert ipr(data_list, 0.3, 1) == 7
    assert ipr(data_list, 0.4, 1) == 6
    assert ipr(data_list, 0.5, 1) == 5
    assert ipr(data_list, 0.6, 1) == 4
    assert ipr(data_list, 0.7, 1) == 3
    assert ipr(data_list, 0.8, 1) == 2
    assert ipr(data_list, 0.9, 1) == 1
    assert ipr(data_list, 1, 1) == 0


def test_ipr_inverted_percentiles():
    data_list = [1, 2, 3, 4, 5, 6, 7, 8, 9, 10]
    assert ipr(data_list, 1, 0) == 9
    assert ipr(data_list, 1, 0.1) == 9
    assert ipr(data_list, 1, 0.2) == 8
    assert ipr(data_list, 1, 0.3) == 7
    assert ipr(data_list, 1, 0.4) == 6
    assert ipr(data_list, 1, 0.5) == 5
    assert ipr(data_list, 1, 0.6) == 4
    assert ipr(data_list, 1, 0.7) == 3
    assert ipr(data_list, 1, 0.8) == 2
    assert ipr(data_list, 1, 0.9) == 1
    assert ipr(data_list, 1, 1) == 0


def test_ipr_fail():
    with pytest.raises(ValueError):
        ipr(data_list=[1, 2, 3, 4, 5, 6, 7, 8, 9, 10], percentile_1=-1, percentile_2=1)


def test_ipr_rounding():
    """0.07 * 100 is 7.000000000000001 and 0.55 * 100 is 55.00000000000001."""
    data_list = range(1, 101)
    assert ipr(data_list, 0.07, 0.5) == 50 - 7
    assert ipr(data_list, 0, 0.55) == 55 - 1


def test_every_whole_percentile():
    for data_len in range(2, 201):
        for percent in range(101):
            # Whole numbers only, so nothing is rounded.
            position = max(1, -(-percent * data_len // 100))
            assert ipr(range(1, data_len + 1), 0, percent / 100) == position - 1


@pytest.mark.parametrize("data_list", [[], [None, math.nan]])
def test_no_data(data_list):
    with pytest.raises(ValueError, match="at least 1"):
        ipr(data_list, 0.25, 0.75)
    with pytest.raises(ValueError, match="at least 1"):
        iqr(data_list)
