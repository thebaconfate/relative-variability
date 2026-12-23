import math

from relativevariability.maximumvar import maximum_var


def maximum_sd(
    data: list[int | float], scale_min: int | float, scale_max: int | float
) -> float:
    """Calculate the maximum possible standard deviation of data with the same mean and length, on a scale from scale_min to scale_max. Missing values are ignored."""
    return math.sqrt(maximum_var(data, scale_min, scale_max))
