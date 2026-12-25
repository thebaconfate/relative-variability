# Relative variability package [![tests](https://github.com/thebaconfate/relativevariability/actions/workflows/tests.yml/badge.svg)](https://github.com/thebaconfate/relativevariability/actions/workflows/tests.yml) [![codecov](https://codecov.io/gh/thebaconfate/relativevariability/graph/badge.svg?token=FCXBJ2ABKQ)](https://codecov.io/gh/thebaconfate/relativevariability)

This package is a Python implementation of the [relative variability package](https://github.com/seanchrismurphy/relativeVariability) written in R. The original package was published [here](https://ppw.kuleuven.be/okp/software/relative_variability/) by Mestdagh et al, accompanying [this](https://ppw.kuleuven.be/okp/software/relative_variability/) paper.

Note that some of the functions are not literally translated from R to python but rather implemented in a way that is more pythonic. Some require fewer arguments, because they calculate the mean and the length from the given data. This is done to make the package more user-friendly and to reduce the need for input checking and error handling.

All measures of the R package have been ported. Its internal helpers `tryAdd`, `bestDivision`, `updateUseFill` and `mostLeast` have not, because `maximum_mssd` finds the maximum in a simpler way. Use this package at your own risk.

## Scale limits

Relative variability compares the variability of your data with the highest variability that is possible given its mean. That depends on the scale you measured on, so the `relative_*` functions, `maximum_var` and `maximum_sd` need its limits:

```python
from relativevariability import relative_sd

relative_sd([2, 2, 3, 2, 2, 2, 3, 2], scale_min=1, scale_max=7)  # 0.195
```

Pass the lowest and highest values that were possible, not the lowest and highest values in your data. If the scale is open on one side, use `math.inf` or `-math.inf` for that side.

## Missing values

Missing values (`None` and `nan`) are ignored. For the MSSD and RMSSD they are gaps in the series: no successive difference is calculated across them, and the maximum takes them into account. This differs from `relativeMSSD` in R, which ignores the gaps when it calculates the maximum. `relativeRMSSD` in R doesn't, so in Python `relative_mssd` is always the square of `relative_rmssd`.

## NumPy

The data can be a list, a tuple or a one-dimensional NumPy array, including a masked array. The results are plain Python numbers. For the rows or columns of a two-dimensional array, use `numpy.apply_along_axis`:

```python
import numpy as np
from relativevariability import relative_sd

data = np.array([[2, 3, 6, 5], [1, 7, 1, 4]])
np.apply_along_axis(
    relative_sd, 1, data, scale_min=1, scale_max=7
)  # one result per row
```

## Comparison with R

`relative_iqr`, `maximum_iqr` and `maximum_ipr` can differ from R if `scale_min` is further from 0 than `scale_max`, for example on a scale from -10 to 5. R then puts the percentiles in the wrong position, so its `relativeIQR` can be higher than 1.

`tests/test_against_r.py` compares the functions with answers from the original R package, which are stored in `tests/r_reference/reference.csv`. You don't need R to run the tests. To add cases or functions, see `tests/r_reference/generate.R`.
