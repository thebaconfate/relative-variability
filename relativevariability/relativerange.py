import statistics

from relativevariability.datarange import data_range
from relativevariability.maximumrange import maximum_range
from relativevariability.scale import prepare, relative


def relative_range(
    data: list[int | float], scale_min: int | float, scale_max: int | float
) -> float:
    """Calculate the range of the data relative to the maximum possible range given its mean, on a scale from scale_min to scale_max. Missing values are ignored."""
    values = prepare(data, scale_min, scale_max)
    max_range: float = maximum_range(
        statistics.mean(values), scale_min, scale_max, len(values)
    )
    return relative(data_range(values), max_range, values, scale_min, scale_max)
