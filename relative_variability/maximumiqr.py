import math

from relative_variability.maximumipr import maximum_ipr
from relative_variability.scale import Integer, Number


def maximum_iqr(
    data_mean: Number, data_min: Number, data_max: Number, data_len: Integer
) -> float:
    """Calculate the maximum Interquartile Range (IQR) of a list of data. Returns the maximum possible value of the Interquartile Range."""
    percentile_1: int = math.ceil(0.25 * data_len)
    percentile_2: int = math.ceil(0.75 * data_len)
    return maximum_ipr(
        data_mean, data_min, data_max, data_len, percentile_1, percentile_2
    )
