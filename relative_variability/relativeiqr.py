import statistics

from relative_variability.iqr import iqr
from relative_variability.maximumiqr import maximum_iqr
from relative_variability.scale import Data, Number, prepare, relative


def relative_iqr(data: Data, scale_min: Number, scale_max: Number) -> float:
    """Calculate the Interquartile Range (IQR) of the data relative to the maximum possible IQR given its mean, on a scale from scale_min to scale_max. Missing values are ignored."""
    values = prepare(data, scale_min, scale_max)
    max_iqr: float = maximum_iqr(
        statistics.mean(values), scale_min, scale_max, len(values)
    )
    return relative(iqr(values), max_iqr, values, scale_min, scale_max)
