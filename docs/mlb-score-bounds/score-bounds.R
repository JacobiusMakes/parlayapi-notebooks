# Three results and a baseball forecast, in base R
# Run: Rscript score-bounds.R
# Offline: put the original leo-mlb-2026.csv next to the script and run there.
# Source: Leo by New Dawn Horizon, https://ndhorizon.com
# https://huggingface.co/datasets/flychico/leo-graded-predictions-2026
# Data license: https://creativecommons.org/licenses/by/4.0/
# Analysis: ParlayAPI. No package install, signup or credentials.
file <- "leo-mlb-2026.csv"
if (!file.exists(file)) {
  file <- tempfile(fileext = ".csv")
  source_url <- paste0(
    "https://huggingface.co/datasets/flychico/leo-graded-predictions-2026/",
    "resolve/e8fec749a2ffdceb1643fb199409d70f454c527a/leo-mlb-2026.csv"
  )
  download.file(source_url, file, mode = "wb", quiet = TRUE)
}
stopifnot(unname(tools::md5sum(file)) == "3b2b70fda366c76a62205debd248d8ec")
raw <- read.csv(file, na.strings = c("", "NA"), stringsAsFactors = FALSE)

# A home win is 1. The binary Brier loss is (probability - outcome)^2.
# Leave blank scores unknown for the first pass.
audit <- function(raw) {
  fields <- c("game_id", "leo_win_prob_home", "leo_win_prob_away",
              "final_home", "final_away", "leo_right_winner")
  stopifnot(all(fields %in% names(raw)), !anyNA(raw$game_id))
  id <- raw$game_id
  repeated <- duplicated(id) | duplicated(id, fromLast = TRUE)
  d <- raw[!repeated, ]
  p <- d$leo_win_prob_home
  h <- d$final_home
  a <- d$final_away
  stopifnot(length(p) > 0, all(is.finite(p)), all(p >= 0 & p <= 1),
            all(abs(p + d$leo_win_prob_away - 1) < 1e-9),
            all(is.na(h) == is.na(a)))
  known <- !is.na(h)
  scores <- c(h[known], a[known])
  stopifnot(any(known), all(is.finite(scores)), all(scores >= 0),
            all(scores == floor(scores)), all(h[known] != a[known]))
  loss <- (p[known] - (h[known] > a[known]))^2
  u <- p[!known]
  floor_loss <- pmin(u^2, (1 - u)^2)
  ceiling_loss <- pmax(u^2, (1 - u)^2)
  bounds <- (sum(loss) + c(sum(floor_loss), sum(ceiling_loss))) / length(p)

  # Independent check against scores wherever the favored team is unique.
  right <- as.logical(d$leo_right_winner)
  check <- known & p != 0.5
  stopifnot(!anyNA(right), all(right[check] ==
    ((p[check] > 0.5) == (h[check] > a[check]))))
  # When p is exactly 0.5 both possible outcomes have loss 0.25.
  graded <- ifelse(right[!known], floor_loss, ceiling_loss)
  total <- sum(loss) + sum(graded)
  # Counterfactual only. Flip the largest possible increases first.
  changes <- sort((ceiling_loss - graded)[ceiling_loss > graded],
                  decreasing = TRUE)
  curve <- (total + c(0, cumsum(changes))) / length(p)
  above <- which(curve > 0.25)
  list(excluded = sum(repeated), games = length(p), scored = sum(known),
       checked = sum(check), unknown = length(u), observed = mean(loss),
       bounds = bounds, with_grades = curve[1],
       flips_to_cross = if (length(above)) min(above) - 1L else NA_integer_,
       curve = curve)
}

result <- audit(raw)
print(result[setdiff(names(result), "curve")], digits = 7)
print(data.frame(hypothetical_flips = 0:3, Brier = result$curve[1:4]), digits = 7)
