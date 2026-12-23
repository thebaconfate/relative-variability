import math
import statistics
import warnings
from collections.abc import Iterable
from pathlib import Path

PACKAGE = str(Path(__file__).parent)


def mark_missing(data: Iterable[int | float | None]) -> list[int | float]:
    """Return the data as a list in which every missing value (None or NaN) is NaN."""
    values = data.tolist() if hasattr(data, "tolist") else data
    return [math.nan if x is None else x for x in values]


def drop_missing(data: Iterable[int | float | None]) -> list[int | float]:
    """Return the data as a list without its missing values (None and NaN)."""
    return [x for x in mark_missing(data) if not math.isnan(x)]


def check_input(
    data: Iterable[int | float | None], scale_min: int | float, scale_max: int | float
) -> None:
    """Raise a ValueError if the scale is invalid or if the data doesn't fit on it. Missing values are ignored.

    scale_min and scale_max are the lowest and highest values the measurement could take, not the lowest and highest values that were observed. One of them may be infinite."""
    if math.isnan(scale_min) or math.isnan(scale_max):
        raise ValueError("scale_min and scale_max must be numbers.")
    if scale_min >= scale_max:
        raise ValueError("scale_min must be smaller than scale_max.")
    if math.isinf(scale_min) and math.isinf(scale_max):
        raise ValueError("At least one of scale_min and scale_max must be finite.")
    if any(x < scale_min or x > scale_max for x in drop_missing(data)):
        raise ValueError(
            f"Data must lie between scale_min ({scale_min}) and scale_max ({scale_max})."
        )


def check_output(
    data_mean: int | float, scale_min: int | float, scale_max: int | float
) -> None:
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


def prepare(
    data: Iterable[int | float | None], scale_min: int | float, scale_max: int | float
) -> list[int | float]:
    """Drop missing values and check that the rest fits the scale. See check_input."""
    values = drop_missing(data)
    check_input(values, scale_min, scale_max)
    if len(values) < 2:
        raise ValueError("Data must have at least 2 non-missing values.")
    return values


def relative(
    value: float,
    maximum: float,
    values: list[int | float],
    scale_min: int | float,
    scale_max: int | float,
) -> float:
    """Divide a variability by its maximum. Returns NaN with a warning if the maximum is 0, which happens when every value sits on the same end of the scale."""
    if maximum == 0:
        check_output(statistics.mean(values), scale_min, scale_max)
        return math.nan
    return value / maximum
