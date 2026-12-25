import math

from relative_variability.scale import Data, drop_missing


def ipr(data_list: Data, percentile_1: float, percentile_2: float) -> float:
    """Calculate the Interpercentile Range (IPR) of a list of data. Returns value at percentile_2 minus value at percentile_1. Swaps percentiles if percentile_1 > percentile_2. Raises ValueError if percentiles are not between 0 and 1. Missing values are ignored."""
    if percentile_1 < 0 or percentile_1 > 1 or percentile_2 < 0 or percentile_2 > 1:
        raise ValueError("Percentile values must be between 0 and 1.")
    if percentile_1 > percentile_2:
        tmp: float = percentile_1
        percentile_1 = percentile_2
        percentile_2 = tmp
    data_list = drop_missing(data_list)
    data_len: int = len(data_list)
    if data_len == 0:
        raise ValueError("Data must have at least 1 non-missing value.")
    # Without rounding, 0.07 * 100 is 7.000000000000001, which would become 8.
    percentile_1_idx: int = max(0, math.ceil(round(percentile_1 * data_len, 9)) - 1)
    percentile_2_idx: int = max(0, math.ceil(round(percentile_2 * data_len, 9)) - 1)
    sorted_data: list[int | float] = sorted(data_list)
    return sorted_data[percentile_2_idx] - sorted_data[percentile_1_idx]
