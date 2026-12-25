from relativevariability.scale import Integer, Number, to_python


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

    percentile_1 and percentile_2 are not percentiles between 0 and 1, but the positions of the lower and upper percentile in the sorted data, counting from 1. For the 25th and 75th percentile, pass math.ceil(0.25 * data_len) and math.ceil(0.75 * data_len)."""
    data_mean, data_min, data_max = map(to_python, (data_mean, data_min, data_max))
    percentile_1, percentile_2 = to_python(percentile_1), to_python(percentile_2)
    data_len = int(data_len)
    if data_mean == data_min or data_mean == data_max:
        return 0
    if abs(data_min) > abs(data_max):
        # Mirror the scale. The lower percentile then becomes the upper one.
        data_mean, data_min, data_max = -data_mean, -data_max, -data_min
        percentile_1, percentile_2 = (
            data_len + 1 - percentile_2,
            data_len + 1 - percentile_1,
        )
    if (
        data_len * data_mean
        < (percentile_2 - 1) * data_min + (data_len - percentile_2 + 1) * data_max
    ):
        return data_len * (data_mean - data_min) / (data_len - percentile_2 + 1)
    elif (
        data_len * data_mean
        <= percentile_1 * data_min + (data_len - percentile_1) * data_max
    ):
        return data_max - data_min
    else:
        return data_len * (data_max - data_mean) / percentile_1
