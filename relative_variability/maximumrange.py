from relative_variability.maximumipr import maximum_ipr
from relative_variability.scale import Integer, Number


def maximum_range(
    data_mean: Number, data_min: Number, data_max: Number, data_len: Integer
) -> float:
    """Calculate the maximum range of a list of data. Returns the maximum possible value of the range."""
    return maximum_ipr(data_mean, data_min, data_max, data_len, 1, data_len)
