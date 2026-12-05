import { chicagoShare, scenarios, winningSides } from "./markets.js";

const $ = id => document.getElementById(id);
const scenarioButtons = [...document.querySelectorAll("[data-scenario]")];
const priceInputs = [...document.querySelectorAll("[data-price]")];

function showScenario(index) {
  const { chicago, cleveland, label } = scenarios[index];
  const winners = winningSides(chicago, cleveland);
  $("chicago-runs").textContent = chicago;
  $("cleveland-runs").textContent = cleveland;
  $("score-status").textContent = label;
  $("moneyline-winner").textContent = winners.moneyline;
  $("runline-winner").textContent = winners.runline;
  for (const button of scenarioButtons) {
    button.setAttribute("aria-pressed", String(Number(button.dataset.scenario) === index));
  }
}

function showShare(market) {
  const value = chicagoShare($(market + "-chicago").value, $(market + "-cleveland").value);
  $(market + "-share").textContent = value === null
    ? "Enter two whole American prices of +100 or higher, or −100 or lower."
    : (100 * value).toFixed(1) + "%";
}

for (const button of scenarioButtons) {
  button.addEventListener("click", () => showScenario(Number(button.dataset.scenario)));
}
for (const input of priceInputs) {
  input.addEventListener("input", () => showShare(input.dataset.price));
}
showScenario(0);
showShare("moneyline");
showShare("runline");
for (const control of [...scenarioButtons, ...priceInputs]) control.disabled = false;
