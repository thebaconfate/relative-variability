from relativevariability.maximumrmssd import maximum_rmssd
from relativevariability.rmssd import rmssd
from relativevariability.scale import mark_missing, prepare, relative


def relative_rmssd(
    data: list[int | float], scale_min: int | float, scale_max: int | float
) -> float:
    """Calculate the Root Mean Squared Successive Differences (RMSSD) of the data relative to the maximum possible RMSSD given its mean, on a scale from scale_min to scale_max. A missing value is a gap: there is no successive difference across it."""
    series = mark_missing(data)
    values = prepare(series, scale_min, scale_max)
    max_rmssd: float = maximum_rmssd(series, scale_min, scale_max)
    return relative(rmssd(series), max_rmssd, values, scale_min, scale_max)
