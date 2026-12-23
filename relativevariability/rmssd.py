import math

from relativevariability.mssd import mssd


def rmssd(data: list[int | float]) -> float:
    """Calculate the Root Mean Squared Successive Differences (RMSSD) of a list of data. Returns the square root of the average of the squared differences between successive data points."""
    return math.sqrt(mssd(data))
