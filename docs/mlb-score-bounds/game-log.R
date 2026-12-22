# A baseball doubleheader in base R 4.1+. Running this file uses no network,
# account or packages. It creates an in-memory example, never a file.
# Optional account instructions: https://jacobiusmakes.github.io/parlayapi-notebooks/mlb-score-bounds/#game-log

# Keep an event row even when this book didn't supply two usable prices.
# Never substitute the other team's price or a quote from another book.
moneyline_pair <- function(books, book, home, away) {
  missing <- c(NA_real_, NA_real_)
  if (!is.data.frame(books)) return(missing)
  b <- which(books[["key"]] == book)
  if (length(b) != 1L) return(missing)
  markets <- books[["markets"]][[b]]
  if (!is.data.frame(markets)) return(missing)
  m <- which(markets[["key"]] == "h2h")
  if (length(m) != 1L) return(missing)
  sides <- markets[["outcomes"]][[m]]
  if (!is.data.frame(sides) || nrow(sides) != 2L) return(missing)
  index <- match(c(home, away), sides[["name"]])
  price <- sides[["price"]]
  if (anyNA(index) || !is.numeric(price) || length(price) != 2L ||
      any(!is.finite(price)) || any(price <= 1)) return(missing)
  price[index]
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
  prices <- t(vapply(seq_len(nrow(board)), function(i) {
    moneyline_pair(board$bookmakers[[i]], book, board$home_team[i], board$away_team[i])
  }, numeric(2)))
  # Normalize the two implied probabilities in proportion to their sum.
  # The result is a market benchmark, not a guaranteed win probability.
  home <- 1 / prices[, 1]
  away <- 1 / prices[, 2]
  data.frame(board[c(fields, "commence_time")], book = book,
             observed_utc = format(observed_at, "%Y-%m-%dT%H:%M:%OS3Z", tz = "UTC"),
             home_decimal = prices[, 1], away_decimal = prices[, 2],
             market_home = home / (home + away), model_home = NA_real_,
             home_won = NA_integer_, stringsAsFactors = FALSE)
}

# Fictional example in the nested format of pa_odds(..., odds_format = "decimal").
# Game two has no usable away price. Try replacing NA_real_ below with 2.40.
example_book <- function(away_price) {
  sides <- data.frame(name = c("Comets", "Owls"), price = c(away_price, 1.80))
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
print(example_log[c("id", "home_decimal", "away_decimal", "market_home")])

# Change the schedule to match your project. One billed US moneyline board
# per check, starting at the opening minute and stopping before the end.
minutes <- c(15, 5)
print(data.frame(interval_minutes = minutes, credits = 20 * ceiling(6 * 60 / minutes)))
