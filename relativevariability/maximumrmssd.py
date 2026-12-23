import math

from relativevariability.maximummssd import maximum_mssd


def maximum_rmssd(
    data: list[int | float], scale_min: int | float, scale_max: int | float
) -> float:
    """Calculate the maximum possible Root Mean Squared Successive Differences (RMSSD) of data with the same mean, length and gaps, on a scale from scale_min to scale_max. See maximum_mssd."""
    return math.sqrt(maximum_mssd(data, scale_min, scale_max))
