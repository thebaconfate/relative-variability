import pytest

from relative_variability import maximum_var


def test_maxvar():
    assert maximum_var([1, 2, 3, 4, 5, 6, 7, 8, 9, 10], 1, 10) == pytest.approx(22.5)


def test_maxvar_1():
    assert maximum_var([0, 1], 0, 1) == pytest.approx(0.5)


def test_maxvar_negs():
    assert maximum_var(
        [-10, -9, -8, -7, -6, -5, -4, -3, -2, -1], -10, -1
    ) == pytest.approx(22.5)


def test_maxvar_negs_unordered():
    assert maximum_var([-1, 6, 8, -6, -10, 9, 2, 6, 2], -10, 9) == pytest.approx(
        84.69444
    )


def test_mean_equals_min():
    assert maximum_var([1, 1, 1, 1, 1, 1, 1, 1, 1, 1], 1, 7) == 0


def test_n_max_equals_zero():
    """The mean is so close to scale_min that no value could be at scale_max."""
    assert maximum_var([1, 1, 2, 1, 1, 1, 2, 1], 1, 100) == pytest.approx(0.5)
