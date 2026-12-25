from collections.abc import Iterable

from relativevariability.scale import Data, mark_missing


def mssd_parts(x_parts: Iterable[Data]) -> dict[str, int | float]:
    """Calculate the mean sum of squared differences for each part of the data. Expects a list of vectors."""
    n: int = 0
    output: float = 0.0
    for part in map(mark_missing, x_parts):
        for i in range(len(part) - 1):
            output += (part[i + 1] - part[i]) ** 2
            n += 1
    return {"mssdSum": output, "numberOfDifs": n, "mssdMean": output / n}
