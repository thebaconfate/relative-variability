import math


def max_mssd_get_n(
    data_mean: float,
    data_len: float,
    data_min: float,
    data_max: float,
) -> dict[str, int | float]:
    if data_mean == data_min:
        n_min: int | float = data_len
        n_max = 0
        n_middle = 0
        m = 0
    elif data_mean == data_max:
        n_max: int | float = data_len
        n_min = 0
        n_middle = 0
        m = 0
    else:
        n_max: int | float = math.floor(
            (data_len * data_mean - data_len * data_min) / (data_max - data_min)
        )
        n_min = data_len - (1 + n_max)
        if n_max == 0:
            data_max = 0
        n_middle = 1
        m: int | float = (
            data_len * data_mean - n_min * data_min - n_max * data_max
        )
    return {"n_min": n_min, "n_max": n_max, "n_middle": n_middle, "middle": m}
