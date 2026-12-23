import math
import statistics

from relativevariability.scale import Data, Number, prepare, to_python


def maximum_var(data: Data, scale_min: Number, scale_max: Number) -> float:
    """Calculate the maximum possible variance of data with the same mean and length, on a scale from scale_min to scale_max. Missing values are ignored."""
    scale_min, scale_max = to_python(scale_min), to_python(scale_max)
    values = prepare(data, scale_min, scale_max)
    data_mean: float = statistics.mean(values)
    data_len: int = len(values)
    if data_mean == scale_min or data_mean == scale_max:
        return 0
    # Work from the end of the scale closest to 0, so that the other may be infinite.
    if abs(scale_min) > abs(scale_max):
        scale_min, scale_max = scale_max, scale_min
    n_max: int = math.floor(
        (data_len * data_mean - data_len * scale_min) / (scale_max - scale_min)
    )
    n_min: int = data_len - (1 + n_max)
    if n_max == 0:
        scale_max = 0
    middle: float = data_len * data_mean - n_min * scale_min - n_max * scale_max
    return (
        n_min * (scale_min - data_mean) ** 2
        + n_max * (scale_max - data_mean) ** 2
        + (data_mean - middle) ** 2
    ) / (data_len - 1)
