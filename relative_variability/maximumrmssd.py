import math

from relative_variability.maximummssd import maximum_mssd
from relative_variability.scale import Data, Number


def maximum_rmssd(data: Data, scale_min: Number, scale_max: Number) -> float:
    """Calculate the maximum possible Root Mean Squared Successive Differences (RMSSD) of data with the same mean, length and gaps, on a scale from scale_min to scale_max. See maximum_mssd."""
    return math.sqrt(maximum_mssd(data, scale_min, scale_max))
