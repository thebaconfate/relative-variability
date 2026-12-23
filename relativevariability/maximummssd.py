import math
from itertools import pairwise

import numpy as np

from relativevariability.scale import Data, Number, mark_missing, prepare, to_python

LOW, HIGH, MIDDLE, GAP = range(4)


def maximum_mssd(data: Data, scale_min: Number, scale_max: Number) -> float:
    """Calculate the maximum possible Mean Squared Successive Differences (MSSD) of data with the same mean, length and gaps, on a scale from scale_min to scale_max.

    A missing value is a gap: there is no successive difference across it.

    The MSSD is highest when every value sits on one end of the scale, except for at most one value in between. The mean determines how many values sit on each end, so only their order is left to find. This goes through the series once and tracks the best sum so far for every number of high values used. The time it takes grows with the square of the length of the data."""
    scale_min, scale_max = to_python(scale_min), to_python(scale_max)
    series = mark_missing(data)
    values = prepare(series, scale_min, scale_max)
    present = [not math.isnan(x) for x in series]
    pairs = sum(a and b for a, b in pairwise(present))
    if pairs == 0:
        raise ValueError("Data must have at least 2 successive non-missing values.")
    if max(values) == scale_min or min(values) == scale_max:
        return 0

    # Only distances matter, so measure from an end of the scale that is finite.
    if math.isinf(scale_min):
        total = math.fsum(scale_max - x for x in values)
    else:
        total = math.fsum(x - scale_min for x in values)
    width = scale_max - scale_min
    n_high = min(math.floor(total / width), len(values) - 1)
    if n_high == 0:
        width = 0  # No value is high, and the width may be infinite.
    level = {LOW: 0, HIGH: width, MIDDLE: total - n_high * width}

    # best[previous, m, h] is the highest sum of squared differences so far, after
    # placing m middle values (0 or 1) and h high values, where previous is the kind
    # of the last value.
    best = np.full((4, 2, n_high + 1), -np.inf)
    best[GAP, 0, 0] = 0
    for is_present in present:
        new = np.full_like(best, -np.inf)
        if is_present:
            for kind in (LOW, HIGH, MIDDLE):
                total_if_next = best[GAP]
                for previous in (LOW, HIGH, MIDDLE):
                    jump = (level[kind] - level[previous]) ** 2
                    total_if_next = np.maximum(total_if_next, best[previous] + jump)
                if kind == LOW:
                    new[LOW] = total_if_next
                elif kind == HIGH:
                    new[HIGH, :, 1:] = total_if_next[:, :-1]
                else:
                    new[MIDDLE, 1] = total_if_next[0]
        else:
            new[GAP] = best.max(axis=0)
        best = new
    return float(best[:, 1, n_high].max()) / pairs
