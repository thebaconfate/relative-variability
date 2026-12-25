import numpy as np

from relative_variability.scale import Data, mark_missing


def mssd(data_list: Data) -> float:
    """Calculate the Mean Squared Successive Differences (MSSD) of a list of data. Returns the average of the squared differences between successive data points. A missing value is a gap: there is no successive difference across it."""
    diffs = np.diff(np.array(mark_missing(data_list), dtype=float))
    diffs = diffs[~np.isnan(diffs)]
    if len(diffs) == 0:
        raise ValueError("Data must have at least 2 successive non-missing values.")
    return float(np.mean(diffs**2))
