import itertools
import math
import random

import pytest

from relative_variability import (
    maximum_mssd,
    maximum_rmssd,
    mssd,
    relative_mssd,
    relative_rmssd,
)

NAN = math.nan


def brute_force(data, scale_min, scale_max):
    """Try every order of the values that give the highest MSSD."""
    filled = [i for i, x in enumerate(data) if not math.isnan(x)]
    width = scale_max - scale_min
    total = sum(data[i] - scale_min for i in filled)
    n_high = min(int(total // width), len(filled) - 1)
    best = 0
    for middle in filled:
        others = [i for i in filled if i != middle]
        for high in itertools.combinations(others, n_high):
            series = [NAN if math.isnan(x) else scale_min for x in data]
            series[middle] = scale_min + total - n_high * width
            for i in high:
                series[i] = scale_max
            best = max(best, mssd(series))
    return best


def random_series(rng, scale_min, scale_max):
    while True:
        data = [
            rng.choice([scale_min, scale_max, rng.uniform(scale_min, scale_max), NAN])
            for _ in range(rng.randint(2, 9))
        ]
        if any(not math.isnan(a + b) for a, b in itertools.pairwise(data)):
            return data


@pytest.mark.parametrize("seed", range(200))
def test_matches_brute_force(seed):
    rng = random.Random(seed)
    scale = rng.choice([(1, 7), (0, 100), (-10, 5), (-3, 3)])
    data = random_series(rng, *scale)
    result = maximum_mssd(data, *scale)
    assert result == pytest.approx(brute_force(data, *scale))
    assert mssd(data) <= result + 1e-9


def test_known_values():
    # The highest order of 1, 1, 7, 7 is 1, 7, 1, 7.
    assert maximum_mssd([4, 4, 4, 4], 1, 7) == 36
    assert maximum_rmssd([4, 4, 4, 4], 1, 7) == 6
    assert relative_mssd([1, 7, 1, 7], 1, 7) == 1
    assert relative_rmssd([1, 1, 7, 7], 1, 7) == pytest.approx(math.sqrt(1 / 3))


def test_no_difference_across_a_gap():
    data = [2, 6, None, 1, NAN, 3, 4]
    assert mssd(data) == pytest.approx((16 + 1) / 2)
    assert maximum_mssd(data, 1, 7) == pytest.approx(
        brute_force([2, 6, NAN, 1, NAN, 3, 4], 1, 7)
    )
    assert relative_mssd(data, 1, 7) == pytest.approx(relative_rmssd(data, 1, 7) ** 2)


def test_missing_values_at_the_ends_do_not_matter():
    assert relative_mssd([NAN, 2, 6, 3, None], 1, 7) == relative_mssd([2, 6, 3], 1, 7)


@pytest.mark.parametrize(
    "function", [maximum_mssd, maximum_rmssd, relative_mssd, relative_rmssd]
)
def test_no_successive_values(function):
    with pytest.raises(ValueError, match="successive"):
        function([1, NAN, 2, None, 3], 1, 7)


def test_mirrored_scale():
    data = [2, 3, 9, 4]
    mirrored = [-x for x in data]
    assert maximum_mssd(data, 0, math.inf) == maximum_mssd(mirrored, -math.inf, 0)
