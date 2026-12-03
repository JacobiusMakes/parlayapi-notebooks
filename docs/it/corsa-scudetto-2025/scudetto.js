const controls = document.querySelector("#controls");
const napoli = document.querySelector("#napoli");
const inter = document.querySelector("#inter");

function showResult() {
  const napoliPoints = 79 + Number(napoli.value);
  const interPoints = 78 + Number(inter.value);
  let verdict = "Serve uno spareggio per assegnare lo scudetto.";
  if (napoliPoints > interPoints) verdict = "Il Napoli vince lo scudetto.";
  if (interPoints > napoliPoints) verdict = "L’Inter vince lo scudetto.";
  document.querySelector("#mode").textContent =
    napoli.value === "3" && inter.value === "3" ? "Risultato storico" : "Scenario ipotetico";
  document.querySelector("#np").textContent = napoliPoints;
  document.querySelector("#ip").textContent = interPoints;
  document.querySelector("#verdict").textContent = verdict;
}

controls.addEventListener("change", showResult);
window.addEventListener("pageshow", showResult);
showResult();
controls.hidden = false;
