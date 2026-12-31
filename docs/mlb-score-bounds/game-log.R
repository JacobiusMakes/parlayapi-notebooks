# A baseball doubleheader in base R 4.1+. Running this file uses no network,
# account or packages. It creates an in-memory example, never a file.
# Optional account instructions: https://jacobiusmakes.github.io/parlayapi-notebooks/mlb-score-bounds/#game-log

# Keep an event row even when this book didn't supply two usable prices.
# Never substitute the other team's price or a quote from another book.
moneyline_market <- function(books, book) {
  if (!is.data.frame(books)) return(NULL)
  b <- which(books[["key"]] == book)
  if (length(b) != 1L || !"markets" %in% names(books)) return(NULL)
  markets <- books[["markets"]][[b]]
  if (!is.data.frame(markets)) return(NULL)
  m <- which(markets[["key"]] == "h2h")
  if (length(m) != 1L) return(NULL)
  markets[m, , drop = FALSE]
}

moneyline_pair <- function(market, home, away) {
  missing <- c(NA_real_, NA_real_)
  if (is.null(market) || !"outcomes" %in% names(market)) return(missing)
  sides <- market[["outcomes"]][[1L]]
  if (!is.data.frame(sides) || nrow(sides) != 2L) return(missing)
  index <- match(c(home, away), sides[["name"]])
  price <- sides[["price"]]
  if (anyNA(index) || !is.numeric(price) || length(price) != 2L ||
      any(!is.finite(price)) || any(price <= 1)) return(missing)
  price[index]
}

# A clock without a zone is ambiguous. Accept UTC text, including fractions.
scheduled_utc <- function(x) {
  if (inherits(x, "POSIXct")) return(as.numeric(x))
  out <- rep(NA_real_, length(x))
  if (!is.character(x)) return(out)
  ok <- which(grepl(paste0("^[0-9]{4}-[0-9]{2}-[0-9]{2}T",
                           "[0-9]{2}:[0-5][0-9]:[0-5][0-9]",
                           "([.][0-9]+)?(Z|[+]00:00)$"), x))
  if (!length(ok)) return(out)
  fmt <- "%Y-%m-%dT%H:%M:%S"
  whole <- substr(x[ok], 1, 19)
  t <- as.POSIXct(whole, format = fmt, tz = "UTC")
  valid <- which(is.finite(t) & format(t, fmt, tz = "UTC") == whole)
  fraction <- sub("(Z|[+]00:00)$", "", substring(x[ok], 20))
  out[ok[valid]] <- as.numeric(t[valid]) + as.numeric(paste0("0", fraction[valid]))
  out
}

game_log <- function(board, book, observed_at) {
  stopifnot(is.character(book), length(book) == 1L, !is.na(book), nzchar(trimws(book)),
            inherits(observed_at, "POSIXct"), length(observed_at) == 1L, is.finite(observed_at))
  if (identical(board, list())) {
    message("The request returned zero events. No prices were recorded.")
    return(data.frame())
  }
  fields <- c("id", "sport_key", "away_team", "home_team")
  if (!is.data.frame(board) || !nrow(board) ||
      !all(c(fields, "commence_time", "bookmakers") %in% names(board))) {
    stop("Unexpected board. Check the response before appending anything.")
  }
  for (field in fields) {
    x <- board[[field]]
    stopifnot(is.character(x), !anyNA(x), all(nzchar(trimws(x))))
  }
  stopifnot(all(board$sport_key == "baseball_mlb"), !anyDuplicated(board$id),
            all(board$home_team != board$away_team))
  selected <- lapply(board$bookmakers, moneyline_market, book = book)
  # Seconds back from the local read. A negative gap signals a clock conflict.
  gaps <- t(vapply(selected, function(market) {
    shown <- scheduled_utc(market[["last_update"]])
    if (length(shown) != 1L || !is.finite(shown)) shown <- NA_real_
    oldest <- market[["oldest_price_ms"]]
    if (!is.numeric(oldest) || length(oldest) != 1L ||
        !is.finite(oldest) || oldest <= 0) oldest <- NA_real_
    as.numeric(observed_at) - c(shown, oldest / 1000)
  }, numeric(2)))
  prices <- t(vapply(seq_len(nrow(board)), function(i) {
    moneyline_pair(selected[[i]], board$home_team[i], board$away_team[i])
  }, numeric(2)))
  # Never use the later game's deadline for the opener.
  start <- scheduled_utc(board$commence_time)
  status <- ifelse(!is.finite(start), "unknown_start",
                   ifelse(as.numeric(observed_at) >= start, "at_or_after_start",
                          ifelse(is.na(prices[, 1]), "missing_pair", "before_start")))
  prices[status != "before_start", ] <- NA_real_
  # Normalize the two implied probabilities in proportion to their sum.
  # The result is a market benchmark, not a guaranteed win probability.
  home <- 1 / prices[, 1]
  away <- 1 / prices[, 2]
  data.frame(board[c(fields, "commence_time")], book = book,
             observed_utc = format(observed_at, "%Y-%m-%dT%H:%M:%OS3Z", tz = "UTC"),
             update_gap_s = gaps[, 1], oldest_gap_s = gaps[, 2],
             benchmark_status = status,
             home_decimal = prices[, 1], away_decimal = prices[, 2],
             market_home = home / (home + away), model_home = NA_real_,
             home_won = NA_integer_, stringsAsFactors = FALSE)
}

# Fictional example in the nested format of pa_odds(..., odds_format = "decimal").
# Game two has no usable away price. Try replacing NA_real_ below with 2.40.
example_book <- function(away_price, home_price = 1.80) {
  sides <- data.frame(name = c("Comets", "Owls"), price = c(away_price, home_price))
  markets <- data.frame(key = "h2h", outcomes = I(list(sides)))
  data.frame(key = "sample", markets = I(list(markets)))
}
games <- data.frame(
  id = c("demo-1", "demo-2"), sport_key = "baseball_mlb",
  away_team = "Comets", home_team = "Owls",
  commence_time = c("2026-07-10T17:00:00Z", "2026-07-10T23:00:00Z"),
  bookmakers = I(list(example_book(2.10), example_book(NA_real_)))
)
example_log <- game_log(games, "sample", as.POSIXct("2026-07-10 15:00:00", tz = "UTC"))

# At 18:00 UTC both games have prices. Only game two is still before its
# scheduled start. Keep the raw response separate from the filtered log.
later <- games
later$bookmakers[[1]] <- example_book(5.00, 1.20)
later$bookmakers[[2]] <- example_book(2.40)
# Two clocks on the second game. The older record is 65 seconds before our read.
night <- later$bookmakers[[2]]$markets[[1]]
night$last_update <- "2026-07-10T17:59:55Z"
night$oldest_price_ms <- 1000 * scheduled_utc("2026-07-10T17:58:55Z")
later$bookmakers[[2]]$markets[[1]] <- night
later_log <- game_log(later, "sample", as.POSIXct("2026-07-10 18:00:00", tz = "UTC"))

# One US moneyline board per check, regardless of the number of games on it.
# Start at the first minute and stop before the end of each window.
days <- 20
hours <- c(6, 4, 6)
minutes <- c(15, 5, 5)
budget <- data.frame(hours, interval_minutes = minutes,
                     credits = days * ceiling(hours * 60 / minutes))
# Keep the two snapshots together in the browser console.
# Keep gaps separate from the benchmark. Neither clock proves availability.
print(later_log[2, c("id", "update_gap_s", "oldest_gap_s")], row.names = FALSE)
audit <- function(x) x[c("id", "benchmark_status", "market_home")]
print(rbind(data.frame(utc = "15:00", audit(example_log)),
            data.frame(utc = "18:00", audit(later_log))), row.names = FALSE)
print(budget, row.names = FALSE)
# One extra four-hour shift. How many calls exceed the monthly Free allowance?
extra_shift <- (days + 1) * ceiling(4 * 60 / 5)
print(c(checks = extra_shift, over_free = max(0, extra_shift - 1000)))
