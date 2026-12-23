# Generates reference.csv: the answers of the original R package, which
# tests/test_against_r.py compares the Python functions with.
#
# Only needed when adding cases or functions. From the root of this repository:
#
#   git clone https://github.com/seanchrismurphy/relativeVariability ../relativeVariability-r
#   git -C ../relativeVariability-r checkout 3a5e84a2b46ebb622d2a3a15008f396a88e7a0e0
#   Rscript tests/r_reference/generate.R ../relativeVariability-r

args <- commandArgs(trailingOnly = TRUE)
if (length(args) != 1) stop("Usage: Rscript generate.R <checkout of the R package>")
sources <- list.files(file.path(args[1], "R"), pattern = "[.]R$", full.names = TRUE)
if (length(sources) == 0) stop("No R sources found in ", args[1])
for (file in sources) source(file)

set.seed(1)
cases <- list()
add <- function(kind, min, max, x) {
  cases[[length(cases) + 1]] <<- list(kind = kind, min = min, max = max, x = x)
}

for (i in 1:15) add("likert", 1, 7, sample(1:7, sample(4:40, 1), replace = TRUE))
for (i in 1:15) {
  x <- rnorm(sample(4:40, 1), mean = runif(1, 5, 95), sd = 8)
  add("percentage", 0, 100, round(pmin(100, pmax(0, x)), 3))
}
for (i in 1:15) add("negative", -10, 5, round(runif(sample(4:40, 1), -9, 4), 3))
for (i in 1:10) {
  x <- sample(1:7, 20, replace = TRUE)
  x[sample(20, 4)] <- NaN
  add("missing", 1, 7, x)
}
for (i in 1:5) add("no_upper_limit", 0, Inf, round(rexp(sample(4:40, 1), 0.1), 3))
for (i in 1:5) add("no_lower_limit", -Inf, 0, -round(rexp(sample(4:40, 1), 0.1), 3))
add("near_minimum", 1, 100, c(1, 1, 2, 1, 1, 1, 2, 1))
add("near_maximum", 1, 100, c(100, 100, 99, 100, 100, 100, 99, 100))
add("constant", 1, 7, c(3, 3, 3, 3))
add("all_minimum", 1, 7, c(1, 1, 1, 1))
add("all_maximum", 1, 7, c(7, 7, 7, 7))

number <- function(x) format(as.numeric(x), digits = 17, trim = TRUE)

rows <- lapply(cases, function(case) {
  x <- case$x
  lo <- case$min
  hi <- case$max
  values <- x[!is.na(x)]
  m <- mean(values)
  n <- length(values)
  # The lengths of the runs of values between the gaps.
  runs <- rle(is.na(x))
  runs <- runs$lengths[!runs$values]
  # The package warns whenever it returns NaN, which is expected here.
  answers <- suppressWarnings(list(
    ipr_10_90 = IPR(x, 0.1, 0.9),
    iqr = IQR(x),
    data_range = RANGE(x),
    mssd = MSSD(x),
    rmssd = RMSSD(x),
    maximum_var = maximumVAR(m, lo, hi, n),
    maximum_sd = maximumSD(m, lo, hi, n),
    maximum_iqr = maximumIQR(m, lo, hi, n),
    maximum_range = maximumRANGE(m, lo, hi, n),
    maximum_mssd = maximumMSSD(m, lo, hi, runs),
    maximum_rmssd = maximumRMSSD(m, lo, hi, runs),
    relative_var = relativeVAR(x, lo, hi),
    relative_sd = relativeSD(x, lo, hi),
    relative_iqr = relativeIQR(x, lo, hi),
    relative_range = relativeRANGE(x, lo, hi),
    relative_mssd = relativeMSSD(x, lo, hi),
    relative_rmssd = relativeRMSSD(x, lo, hi)
  ))
  data.frame(
    kind = case$kind, scale_min = number(lo), scale_max = number(hi),
    data = paste(vapply(x, format, "", digits = 15), collapse = " "),
    lapply(answers, number)
  )
})

script <- sub("^--file=", "", grep("^--file=", commandArgs(), value = TRUE))
write.csv(do.call(rbind, rows), file.path(dirname(script), "reference.csv"),
  row.names = FALSE, quote = FALSE
)
