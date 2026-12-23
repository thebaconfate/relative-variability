import math
import warnings
from collections.abc import Iterable


def drop_missing(data: Iterable[int | float | None]) -> list[int | float]:
    """Return the data as a list without its missing values (None and NaN)."""
    values = data.tolist() if hasattr(data, "tolist") else data
    return [x for x in values if x is not None and not math.isnan(x)]


def prepare(
    data: Iterable[int | float | None], scale_min: int | float, scale_max: int | float
) -> list[int | float]:
    """Drop missing values and check that the rest fits the scale.

    scale_min and scale_max are the lowest and highest values the measurement could take, not the lowest and highest values that were observed. One of them may be infinite."""
    if math.isnan(scale_min) or math.isnan(scale_max):
        raise ValueError("scale_min and scale_max must be numbers.")
    if scale_min >= scale_max:
        raise ValueError("scale_min must be smaller than scale_max.")
    if math.isinf(scale_min) and math.isinf(scale_max):
        raise ValueError("At least one of scale_min and scale_max must be finite.")
    values = drop_missing(data)
    if len(values) < 2:
        raise ValueError("Data must have at least 2 non-missing values.")
    if min(values) < scale_min or max(values) > scale_max:
        raise ValueError(
            f"Data must lie between scale_min ({scale_min}) and scale_max ({scale_max})."
        )
    return values


def relative(value: float, maximum: float) -> float:
    """Divide a variability by its maximum. Returns NaN with a warning if the maximum is 0, which happens when every value sits on the same end of the scale."""
    if maximum == 0:
        warnings.warn(
            "NaN returned. The mean equals scale_min or scale_max, so no variability is possible.",
            RuntimeWarning,
            stacklevel=3,
        )
        return math.nan
    return value / maximum
