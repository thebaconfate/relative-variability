import pytest

from relative_variability import relative_sd


def test_relative_sd():
    assert relative_sd([1, 2, 3, 4, 5, 10], 1, 10) == pytest.approx(0.7030842)


def test_relative_sd_depends_on_scale():
    data = [2, 2, 3, 2, 2, 2, 3, 2]
    assert relative_sd(data, 2, 3) == pytest.approx(1)
    assert relative_sd(data, 1, 7) == pytest.approx(0.19487094)
    assert relative_sd(data, 0, 100) == pytest.approx(0.072739297)
