import pytest

from relativevariability import mssd, mssd_parts


def test_no_difference_between_parts():
    # 1 -> 3 and 10 -> 13 -> 14, but not 3 -> 10.
    assert mssd_parts([[1, 3], [10, 13, 14]]) == {
        "mssdSum": 4 + 9 + 1,
        "numberOfDifs": 3,
        "mssdMean": pytest.approx(14 / 3),
    }


def test_part_with_one_value_adds_nothing():
    assert mssd_parts([[1, 3], [100], [4, 5]]) == mssd_parts([[1, 3], [4, 5]])


def test_parts_are_the_same_as_gaps():
    parts = mssd_parts([[2, 6, 3], [1, 5]])
    assert parts["mssdMean"] == pytest.approx(mssd([2, 6, 3, None, 1, 5]))
