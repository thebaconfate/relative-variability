import statistics

from relativevariability.iqr import iqr
from relativevariability.maximumiqr import maximum_iqr
from relativevariability.scale import prepare, relative


def relative_iqr(
    data: list[int | float], scale_min: int | float, scale_max: int | float
) -> float:
    """Calculate the Interquartile Range (IQR) of the data relative to the maximum possible IQR given its mean, on a scale from scale_min to scale_max. Missing values are ignored."""
    values = prepare(data, scale_min, scale_max)
    max_iqr: float = maximum_iqr(
        statistics.mean(values), scale_min, scale_max, len(values)
    )
    return relative(iqr(values), max_iqr, values, scale_min, scale_max)
