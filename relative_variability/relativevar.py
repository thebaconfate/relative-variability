import statistics

from relative_variability.maximumvar import maximum_var
from relative_variability.scale import Data, Number, prepare, relative


def relative_var(data: Data, scale_min: Number, scale_max: Number) -> float:
    """Calculate the variance of the data relative to the maximum possible variance given its mean, on a scale from scale_min to scale_max. Missing values are ignored."""
    values = prepare(data, scale_min, scale_max)
    max_var: float = maximum_var(values, scale_min, scale_max)
    return relative(statistics.variance(values), max_var, values, scale_min, scale_max)
