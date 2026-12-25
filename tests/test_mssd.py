import math

import numpy as np
import pytest

from relative_variability import mssd, rmssd


def test_mssd():
    assert mssd([1, 2, 3, 4, 5]) == 1
    assert mssd([110, 10, 20, 50, 200, 100, 900, 500]) == 120500
    assert mssd([2, 4, 6, 8, 10, 12, 14, 16, 18, 20]) == 4


def test_mssd_nans():
    assert mssd([1, 2, 3, 4, 5, math.nan, 8, 10]) == pytest.approx(1.6)
    assert mssd([1, 2, 3, 4, 5, None, 10, 8]) == pytest.approx(1.6)


def test_mssd_np_array():
    assert mssd(np.array([1, 2, 3, 4, 5])) == pytest.approx(1)


def test_mssd_numpy_numbers():
    assert mssd([np.int64(1), np.int64(2), np.float32(4)]) == pytest.approx(2.5)


def test_mssd_error():
    with pytest.raises(TypeError):
        mssd("string")


@pytest.mark.parametrize("function", [mssd, rmssd])
@pytest.mark.parametrize("data", [[], [3], [1, None, 2], [math.nan, math.nan]])
def test_no_successive_values(function, data):
    with pytest.raises(ValueError, match="successive"):
        function(data)
