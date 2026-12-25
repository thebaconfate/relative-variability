from relative_variability.maximumrmssd import maximum_rmssd
from relative_variability.rmssd import rmssd
from relative_variability.scale import Data, Number, mark_missing, prepare, relative


def relative_rmssd(data: Data, scale_min: Number, scale_max: Number) -> float:
    """Calculate the Root Mean Squared Successive Differences (RMSSD) of the data relative to the maximum possible RMSSD given its mean, on a scale from scale_min to scale_max. A missing value is a gap: there is no successive difference across it."""
    series = mark_missing(data, (scale_min, scale_max))
    values = prepare(series, scale_min, scale_max)
    max_rmssd: float = maximum_rmssd(series, scale_min, scale_max)
    return relative(rmssd(series), max_rmssd, values, scale_min, scale_max)
