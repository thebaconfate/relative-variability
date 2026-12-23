from relativevariability.maximummssd import maximum_mssd
from relativevariability.mssd import mssd
from relativevariability.scale import mark_missing, prepare, relative


def relative_mssd(
    data: list[int | float], scale_min: int | float, scale_max: int | float
) -> float:
    """Calculate the Mean Squared Successive Differences (MSSD) of the data relative to the maximum possible MSSD given its mean, on a scale from scale_min to scale_max. A missing value is a gap: there is no successive difference across it.

    The R package ignores the gaps when it calculates the maximum for relativeMSSD, but not for relativeRMSSD. Here both take them into account, so relative_mssd is always the square of relative_rmssd."""
    series = mark_missing(data)
    values = prepare(series, scale_min, scale_max)
    max_mssd: float = maximum_mssd(series, scale_min, scale_max)
    return relative(mssd(series), max_mssd, values, scale_min, scale_max)
