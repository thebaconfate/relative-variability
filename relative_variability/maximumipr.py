import math

from relative_variability.scale import Integer, Number, check_input, to_python


def maximum_ipr(
    data_mean: Number,
    data_min: Number,
    data_max: Number,
    data_len: Integer,
    percentile_1: Number,
    percentile_2: Number,
) -> float:
    """Calculate the maximum possible Interpercentile Range (IPR) of data with the given mean and length, on a scale from data_min to data_max.

    data_min and data_max are the lowest and highest values the measurement could take, not the lowest and highest values that were observed.

    percentile_1 and percentile_2 are not percentiles between 0 and 1, but the positions of the lower and upper percentile in the sorted data, counting from 1. For the 25th and 75th percentile, pass math.ceil(0.25 * data_len) and math.ceil(0.75 * data_len).

    Raises ValueError if the scale is invalid, if the mean is outside it, or if the positions are not in order between 1 and data_len."""
    data_mean, data_min, data_max = map(to_python, (data_mean, data_min, data_max))
    percentile_1, percentile_2 = to_python(percentile_1), to_python(percentile_2)
    data_len = int(data_len)
    check_input([], data_min, data_max)
    if not 1 <= percentile_1 <= percentile_2 <= data_len:
        raise ValueError(
            "The positions of the percentiles must be in order between 1 and data_len."
        )
    # A mean that was rounded can be just outside the scale.
    mean_on_scale = min(max(data_mean, data_min), data_max)
    if not math.isfinite(data_mean) or not math.isclose(
        data_mean, mean_on_scale, rel_tol=1e-6
    ):
        raise ValueError(
            f"The mean must lie between data_min ({data_min}) and data_max ({data_max})."
        )
    data_mean = mean_on_scale
    if percentile_1 == percentile_2:
        return 0
    # Every value from the upper percentile on is at least the IPR above data_min.
    # Together they can't be further above it than all the data is.
    n_upper = data_len - percentile_2 + 1
    limit_above_min = data_len * (data_mean - data_min) / n_upper
    # In the same way, every value up to the lower percentile is below data_max.
    n_lower = percentile_1
    limit_below_max = data_len * (data_max - data_mean) / n_lower
    return min(data_max - data_min, limit_above_min, limit_below_max)
