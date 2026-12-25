import statistics

from relative_variability.scale import Data, Number, most_extreme, prepare, to_python


def maximum_var(data: Data, scale_min: Number, scale_max: Number) -> float:
    """Calculate the maximum possible variance of data with the same mean and length, on a scale from scale_min to scale_max. Missing values are ignored.

    The variance is highest when every value sits on one end of the scale, except for at most one value in between."""
    scale_min, scale_max = to_python(scale_min), to_python(scale_max)
    values = prepare(data, scale_min, scale_max)
    if max(values) == scale_min or min(values) == scale_max:
        return 0
    n_high, high, middle = most_extreme(values, scale_min, scale_max)
    n_low = len(values) - n_high - 1
    return statistics.variance([0] * n_low + [middle] + [high] * n_high)
