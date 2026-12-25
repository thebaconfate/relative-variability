# Relative variability package [![tests](https://github.com/thebaconfate/relative-variability/actions/workflows/tests.yml/badge.svg)](https://github.com/thebaconfate/relative-variability/actions/workflows/tests.yml) [![codecov](https://codecov.io/gh/thebaconfate/relative-variability/graph/badge.svg?token=FCXBJ2ABKQ)](https://codecov.io/gh/thebaconfate/relative-variability)

This package calculates the relative variability index of Mestdagh et al. (2018) in Python. See [Credits](#credits) for the paper and the original software.

It has all measures of the [R package](https://github.com/seanchrismurphy/relativeVariability), but it is not a literal translation. Some functions require fewer arguments, because they calculate the mean and the length from the given data. The internal helpers of the R package are left out. Use this package at your own risk.

## Installation

```sh
pip install git+https://github.com/thebaconfate/relative-variability@v2.1.0
```
See the releases for the latest version. Leave out @v2.1.0 to install the newest code from master, which may not be released yet.

## Scale limits

Relative variability compares the variability of your data with the highest variability that is possible given its mean. That depends on the scale you measured on, so the `relative_*` functions, `maximum_var` and `maximum_sd` need its limits:

```python
from relative_variability import relative_sd

relative_sd([2, 2, 3, 2, 2, 2, 3, 2], scale_min=1, scale_max=7)  # 0.195
```

Pass the lowest and highest values that were possible, not the lowest and highest values in your data. If the scale is open on one side, use `math.inf` or `-math.inf` for that side.

## Missing values

Missing values (`None` and `nan`) are ignored. For the MSSD and RMSSD they are gaps in the series: no successive difference is calculated across them, and the maximum takes them into account. This differs from `relativeMSSD` in R, which ignores the gaps when it calculates the maximum. `relativeRMSSD` in R doesn't, so in Python `relative_mssd` is always the square of `relative_rmssd`.

## NumPy

The data can be a list, a tuple or a one-dimensional NumPy array, including a masked array. The results are plain Python numbers. For the rows or columns of a two-dimensional array, use `numpy.apply_along_axis`:

```python
import numpy as np
from relative_variability import relative_sd

data = np.array([[2, 3, 6, 5], [1, 7, 1, 4]])
np.apply_along_axis(
    relative_sd, 1, data, scale_min=1, scale_max=7
)  # one result per row
```

## Comparison with R

`relative_iqr`, `maximum_iqr` and `maximum_ipr` can differ from R if `scale_min` is further from 0 than `scale_max`, for example on a scale from -10 to 5. R then puts the percentiles in the wrong position, so its `relativeIQR` can be higher than 1.

`ipr` can also differ from R for a few percentiles, such as 0.07 with 100 values. R then takes the next value, because 0.07 * 100 is slightly higher than 7 on a computer.

R returns `NaN` or a meaningless number for some invalid input, such as an MSSD without successive values or a mean outside the scale. These functions raise a `ValueError` instead.

`tests/test_against_r.py` compares the functions with answers from the original R package, which are stored in `tests/r_reference/reference.csv`. You don't need R to run the tests. To add cases or functions, see `tests/r_reference/generate.R`.

## Credits

The method is described in:

> Mestdagh, M., Pe, M., Pestman, W., Verdonck, S., Kuppens, P., & Tuerlinckx, F. (2018). Sidelining the mean: The relative variability index as a generic mean-corrected variability measure for bounded variables. *Psychological Methods, 23*(4), 690–707. https://doi.org/10.1037/met0000153

The authors published [software for R and MATLAB](https://ppw.kuleuven.be/okp/software/relative_variability/) with the paper. This package started as a port of the [R package](https://github.com/seanchrismurphy/relativeVariability) that Sean Murphy based on it.

## License

MIT, see [LICENSE](LICENSE), which also has the license of the R package.
