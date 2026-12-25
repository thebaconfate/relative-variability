import math

from relative_variability.mssd import mssd
from relative_variability.scale import Data


def rmssd(data: Data) -> float:
    """Calculate the Root Mean Squared Successive Differences (RMSSD) of a list of data. Returns the square root of the average of the squared differences between successive data points."""
    return math.sqrt(mssd(data))
