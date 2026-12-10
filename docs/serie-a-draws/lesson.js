(() => {
  "use strict";
  const season = JSON.parse(document.querySelector("#season").textContent);
  const round = document.querySelector("#round");
  const filter = document.querySelector("#filter");
  for (let i = 1; i <= season.length; i++) round.add(new Option(String(i), String(i)));
  const query = new URLSearchParams(location.search);
  const edition = document.querySelector("#edition");
  const finalScores = new Map();
  for (const row of document.querySelectorAll("#last-round tr")) {
    const goals = row.querySelector("[data-home-goals]");
    const clubs = [row.querySelector(".home-club").textContent, row.querySelector(".away-club").textContent];
    finalScores.set(JSON.stringify(clubs), [Number(goals.dataset.homeGoals), Number(goals.dataset.awayGoals)]);
  }
  if (edition && query.get("edition") === "complete") edition.value = "complete";
  if ([...round.options].some(o => o.value === query.get("round"))) round.value = query.get("round");
  if ([...filter.options].some(o => o.value === query.get("result"))) filter.value = query.get("result");

  function result(home, away) {
    if (home === null || away === null) return "unknown";
    if (home === away) return "draw";
    return home > away ? "home" : "away";
  }

  function renderRound() {
    const matches = season[Number(round.value) - 1];
    const rows = document.querySelector("#rows");
    const caption = document.querySelector("#results-source");
    if (caption && edition) caption.textContent = "Full-time results from " + edition.selectedOptions[0].text;
    rows.replaceChildren();
    for (const [, home, away, jsonHome, jsonAway] of matches) {
      const final = edition?.value === "complete" && Number(round.value) === 38
        ? finalScores.get(JSON.stringify([home, away])) : null;
      const [h, a] = final || [jsonHome, jsonAway];
      if (filter.value !== "all" && filter.value !== result(h, a)) continue;
      const row = rows.insertRow();
      const score = result(h, a) === "unknown" ? "Missing" : h + "–" + a;
      for (const value of [home, score, away]) row.insertCell().textContent = value;
    }
    document.querySelector("#count").textContent = "Matchday " + round.value + " · " +
      rows.rows.length + " of " + matches.length + " fixtures shown";
  }
  function changeRound() {
    renderRound();
    if (location.protocol === "https:" || location.protocol === "http:") {
      const url = new URL(location.href);
      url.searchParams.set("round", round.value);
      url.searchParams.set("result", filter.value);
      if (edition?.value === "complete") url.searchParams.set("edition", "complete");
      else url.searchParams.delete("edition");
      history.replaceState(null, "", url);
    }
  }
  edition?.addEventListener("change", changeRound);
  round.addEventListener("change", changeRound);
  filter.addEventListener("change", changeRound);
  renderRound();
  document.querySelector("#selectors").hidden = false;
  const awayWinFilter = document.querySelector("#away-win-filter");
  if (awayWinFilter) awayWinFilter.hidden = false;

  const cases = [
    {prices: [120, null, 120], verdict: "missing", reason: "The draw has no price. The two team quotes alone cannot establish a three-way total."},
    {prices: [120, 300, 120], verdict: "above", reason: "The three prices imply 115.91% in total. The separate two-outcome book does not qualify."},
    {prices: [220, 220, 220], verdict: "below", reason: "The three prices imply 93.75% in total. This is a mathematical candidate using fictional quotes."}
  ];
  const board = document.querySelector("#board");
  const feedback = document.querySelector("#verdict");
  const buttons = [...document.querySelectorAll("[data-verdict]")];
  function renderBoard() {
    const current = cases[Number(board.value)];
    ["home", "draw", "away"].forEach((side, index) => {
      const price = current.prices[index];
      document.getElementById(side + "-price").textContent = price === null ? "Missing" : "+" + price;
    });
    feedback.textContent = "";
    for (const button of buttons) button.setAttribute("aria-pressed", "false");
  }
  board.addEventListener("change", renderBoard);
  for (const button of buttons) {
    button.addEventListener("click", () => {
      const current = cases[Number(board.value)];
      for (const choice of buttons) choice.setAttribute("aria-pressed", String(choice === button));
      const correct = button.dataset.verdict === current.verdict;
      feedback.textContent = (correct ? "Correct. " : "Look again. ") + current.reason;
    });
  }
  renderBoard();
  document.querySelector("#game").hidden = false;
})();

(() => {
  const choices = document.getElementById("book-choices");
  if (!choices) return;
  const entries = new URLSearchParams(location.search).getAll('via');
  const signup = document.getElementById('exercise-signup');
  if (signup && entries.length === 1 && entries[0] === 'arb-scanner') {
    const target = new URL(signup.href);
    target.searchParams.set('utm_content', 'arb_scanner_about');
    signup.href = target.href;
  }
  const inputs = [...choices.querySelectorAll("input")];
  const rows = [...document.querySelectorAll("#book-prices tbody tr")];
  const total = document.getElementById("implied-total");
  const prices = document.getElementById("selected-prices");
  const command = document.getElementById("replay-command");

  function compareBooks() {
    const selected = inputs.filter(input => input.checked).map(input => input.value);
    if (selected.length === 0) {
      total.textContent = "Choose a book to calculate a total.";
      prices.textContent = "";
      command.parentElement.hidden = true;
      return;
    }

    const active = rows.filter(row => selected.includes(row.cells[0].textContent.toLowerCase()));
    const best = [1, 2, 3].map(col => Math.max(...active.map(row => Number(row.cells[col].textContent))));
    const implied = best.reduce((sum, price) => sum + 100 / price, 0);
    total.textContent = implied.toFixed(2) + "% implied total";
    prices.textContent = "Best decimal prices for home, draw and away: " + best.map(price => price.toFixed(2)).join(" / ") + ".";
    command.textContent = "uv run arb_scanner.py seriea --input examples/soccer.json --books " +
      selected.join(",") + " --odds-format decimal";
    command.parentElement.hidden = false;
  }
  choices.addEventListener("change", compareBooks);
  compareBooks();
  choices.hidden = false;
})();
