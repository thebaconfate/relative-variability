import statistics

from relativevariability.maximumsd import maximum_sd
from relativevariability.scale import prepare, relative


def relative_sd(
    data: list[int | float], scale_min: int | float, scale_max: int | float
) -> float:
    """Calculate the standard deviation of the data relative to the maximum possible standard deviation given its mean, on a scale from scale_min to scale_max. Missing values are ignored."""
    values = prepare(data, scale_min, scale_max)
    max_sd: float = maximum_sd(values, scale_min, scale_max)
    return relative(statistics.stdev(values), max_sd, values, scale_min, scale_max)
