def maximum_ipr(
    data_mean: int | float,
    data_min: int | float,
    data_max: int | float,
    data_len: int,
    percentile_1: int | float,
    percentile_2: int | float,
) -> float:
    """Calculate the maximum possible Interpercentile Range (IPR) of data with the given mean and length, on a scale from data_min to data_max.

    data_min and data_max are the lowest and highest values the measurement could take, not the lowest and highest values that were observed.

    percentile_1 and percentile_2 are not percentiles between 0 and 1, but the positions of the lower and upper percentile in the sorted data, counting from 1. For the 25th and 75th percentile, pass math.ceil(0.25 * data_len) and math.ceil(0.75 * data_len)."""
    if data_mean == data_min or data_mean == data_max:
        return 0
    if abs(data_min) > abs(data_max):
        temp: int | float = -data_min
        data_min = -data_max
        data_max = temp
        data_mean = -data_mean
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
