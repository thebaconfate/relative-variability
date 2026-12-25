import math
import statistics
import warnings
from collections.abc import Iterable
from pathlib import Path
from typing import Any

import numpy as np
import numpy.typing as npt

PACKAGE = str(Path(__file__).parent)

type Integer = int | np.integer[Any]
type Number = float | np.number[Any]
type Data = Iterable[Number | None] | npt.NDArray[np.number[Any]]


def to_python(number: Number) -> int | float:
    """Return a NumPy number as a Python number, which can't overflow like np.int8."""
    return number.item() if isinstance(number, np.generic) else number


def snap(number: Number, limits: tuple[Number, ...]) -> int | float:
    """Return the number as a Python number, or the limit it stands for.

    A NumPy number with a low precision can't store every limit: np.float32(0.1) is slightly higher than 0.1, but on a scale up to 0.1 it means 0.1."""
    if isinstance(number, np.floating) and math.isfinite(number):
        # A limit that is too high for the type becomes infinite, which is never equal.
        with np.errstate(over="ignore"):
            for limit in limits:
                if number == type(number)(limit):
                    return to_python(limit)
    return to_python(number)


def mark_missing(data: Data, limits: tuple[Number, ...] = ()) -> list[int | float]:
    """Return the data as a list of Python numbers in which every missing value (None or NaN) is NaN. Pass the limits of the scale to recognize them in data with a low precision, see snap."""
    if getattr(data, "ndim", 1) != 1:
        raise ValueError(
            "Data must be one-dimensional. Use numpy.apply_along_axis for the rows or columns of an array."
        )
    values = data
    if isinstance(data, np.ndarray):
        values = data.tolist()
        if limits and data.dtype.kind == "f" and data.dtype != np.float64:
            # tolist returns Python numbers, but snap needs to know the precision.
            values = [x if x is None else data.dtype.type(x) for x in values]
    # math.isnan raises a TypeError for anything that isn't a number, such as text.
    return [math.nan if x is None or math.isnan(x) else snap(x, limits) for x in values]


def drop_missing(data: Data, limits: tuple[Number, ...] = ()) -> list[int | float]:
    """Return the data as a list without its missing values (None and NaN). See mark_missing."""
    return [x for x in mark_missing(data, limits) if not math.isnan(x)]


def check_input(data: Data, scale_min: Number, scale_max: Number) -> None:
    """Raise a ValueError if the scale is invalid or if the data doesn't fit on it. Missing values are ignored.

    scale_min and scale_max are the lowest and highest values the measurement could take, not the lowest and highest values that were observed. One of them may be infinite, but the data may not."""
    if math.isnan(scale_min) or math.isnan(scale_max):
        raise ValueError("scale_min and scale_max must be numbers.")
    if scale_min >= scale_max:
        raise ValueError("scale_min must be smaller than scale_max.")
    if math.isinf(scale_min) and math.isinf(scale_max):
        raise ValueError("At least one of scale_min and scale_max must be finite.")
    values = drop_missing(data, (scale_min, scale_max))
    if any(math.isinf(x) for x in values):
        raise ValueError("Data must be finite, even if the scale is not.")
    if any(x < scale_min or x > scale_max for x in values):
        raise ValueError(
            f"Data must lie between scale_min ({scale_min}) and scale_max ({scale_max})."
        )


def check_output(data_mean: Number, scale_min: Number, scale_max: Number) -> None:
    """Warn that a relative variability is NaN, and explain why. Only call this when it is."""
    if math.isnan(data_mean):
        reason = " There are no non-missing values."
    elif data_mean == scale_max:
        reason = " The mean equals scale_max, so no variability is possible."
    elif data_mean == scale_min:
        reason = " The mean equals scale_min, so no variability is possible."
    else:
        reason = ""
    # Point the warning at the code that called this package.
    warnings.warn(
        f"NaN returned.{reason}", RuntimeWarning, skip_file_prefixes=(PACKAGE,)
    )


def prepare(data: Data, scale_min: Number, scale_max: Number) -> list[int | float]:
    """Drop missing values and check that the rest fits the scale. See check_input."""
    values = drop_missing(data, (scale_min, scale_max))
    check_input(values, scale_min, scale_max)
    if len(values) < 2:
        raise ValueError("Data must have at least 2 non-missing values.")
    return values


def most_extreme(
    values: list[int | float], scale_min: float, scale_max: float
) -> tuple[int, int | float, float]:
    """Move the values as far apart as possible without changing their mean, so that at most one is not on an end of the scale.

    Return the number of high values, the high value and the one in between. The other values are 0, because these are distances from an end of the scale that is finite."""
    if math.isinf(scale_min):
        total = math.fsum(scale_max - x for x in values)
    else:
        total = math.fsum(x - scale_min for x in values)
    width = scale_max - scale_min
    n_high = min(math.floor(total / width), len(values) - 1)
    if n_high == 0:
        width = 0  # No value is high, and the width may be infinite.
    return n_high, width, total - n_high * width


def relative(
    value: float,
    maximum: float,
    values: list[int | float],
    scale_min: Number,
    scale_max: Number,
) -> float:
    """Divide a variability by its maximum. Returns NaN with a warning if the maximum is 0, which happens when every value sits on the same end of the scale."""
    if maximum == 0:
        check_output(statistics.mean(values), scale_min, scale_max)
        return math.nan
    return value / maximum
