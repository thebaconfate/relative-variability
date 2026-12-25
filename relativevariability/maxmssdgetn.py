import math

from relativevariability.scale import Integer, Number, to_python


def max_mssd_get_n(
    data_mean: Number,
    data_len: Integer,
    data_min: Number,
    data_max: Number,
) -> dict[str, int | float]:
    """Calculate how many values sit on each end of the scale when the MSSD is at its maximum, and the value of the one in between, if there is one."""
    data_mean, data_min, data_max = map(to_python, (data_mean, data_min, data_max))
    data_len = int(data_len)
    if data_mean == data_min:
        return {"n_min": data_len, "n_max": 0, "n_middle": 0, "middle": 0}
    if data_mean == data_max:
        return {"n_min": 0, "n_max": data_len, "n_middle": 0, "middle": 0}
    n_max = math.floor(
        (data_len * data_mean - data_len * data_min) / (data_max - data_min)
    )
    n_min = data_len - (1 + n_max)
    if n_max == 0:
        data_max = 0  # No value is high, and data_max may be infinite.
    middle = data_len * data_mean - n_min * data_min - n_max * data_max
    return {"n_min": n_min, "n_max": n_max, "n_middle": 1, "middle": middle}
