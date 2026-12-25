import statistics

from relative_variability.datarange import data_range
from relative_variability.maximumrange import maximum_range
from relative_variability.scale import Data, Number, prepare, relative


def relative_range(data: Data, scale_min: Number, scale_max: Number) -> float:
    """Calculate the range of the data relative to the maximum possible range given its mean, on a scale from scale_min to scale_max. Missing values are ignored."""
    values = prepare(data, scale_min, scale_max)
    max_range: float = maximum_range(
        statistics.mean(values), scale_min, scale_max, len(values)
    )
    return relative(data_range(values), max_range, values, scale_min, scale_max)
