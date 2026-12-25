import math

from relative_variability.maximumvar import maximum_var
from relative_variability.scale import Data, Number


def maximum_sd(data: Data, scale_min: Number, scale_max: Number) -> float:
    """Calculate the maximum possible standard deviation of data with the same mean and length, on a scale from scale_min to scale_max. Missing values are ignored."""
    return math.sqrt(maximum_var(data, scale_min, scale_max))
