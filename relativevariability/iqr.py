from relativevariability.ipr import ipr
from relativevariability.scale import Data


def iqr(data: Data) -> float:
    """Calculate the Interquartile Range (IQR) of a list of data. Returns value at third quartile minus value at first quartile."""
    first_quartile = 0.25
    third_quartile = 0.75
    return ipr(data, first_quartile, third_quartile)
