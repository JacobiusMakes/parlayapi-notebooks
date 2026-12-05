import { devig } from "./parlay-api-0.5.0.js";

// The scores are in Chicago, Cleveland order. Only the first is historical.
export const scenarios = Object.freeze([
  { chicago: 8, cleveland: 7, label: "Actual final · 10 innings" },
  { chicago: 9, cleveland: 7, label: "Hypothetical final" },
  { chicago: 7, cleveland: 8, label: "Hypothetical final" }
]);

export function winningSides(chicagoRuns, clevelandRuns) {
  if (![chicagoRuns, clevelandRuns].every(n => Number.isSafeInteger(n) && n >= 0)) {
    throw new Error("Enter nonnegative whole runs.");
  }
  if (chicagoRuns === clevelandRuns) throw new Error("Choose a completed game with a winner.");
  const margin = chicagoRuns - clevelandRuns;
  return {
    moneyline: margin > 0 ? "Chicago" : "Cleveland",
    runline: margin > 1.5 ? "Chicago −1.5" : "Cleveland +1.5"
  };
}

export function chicagoShare(chicagoPrice, clevelandPrice) {
  const prices = [chicagoPrice, clevelandPrice].map(value => String(value).trim().replace(/^−/, "-"));
  if (!prices.every(value => /^[+-]?\d+$/.test(value))) return null;
  const numbers = prices.map(Number);
  if (!numbers.every(n => Number.isSafeInteger(n) && Math.abs(n) >= 100)) return null;
  return devig(numbers[0], numbers[1])[0];
}
