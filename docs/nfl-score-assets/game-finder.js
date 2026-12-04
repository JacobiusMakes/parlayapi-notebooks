(() => {
  const script = document.currentScript;
  const dataURL = new URL("2025-quarter-and-final.csv", script.src);
  const controls = document.querySelector("#margin-controls");
  const team = document.querySelector("#margin-team");
  const cutoff = document.querySelector("#margin-cut");
  const group = document.querySelector("#margin-group");
  const status = document.querySelector("#margin-status");
  const wrap = document.querySelector("#margin-wrap");
  const body = document.querySelector("#margin-table tbody");

  // The published CSV contains only IDs, dates, team abbreviations and integers.
  function readSnapshot(text) {
    const [header, ...lines] = text.trim().split(/\r?\n/);
    if (header !== "game_id,week,date,away_team,home_team,away_after_q3,home_after_q3,away_final,home_final,overtime") throw Error("Unrecognized columns");
    const seen = new Set();
    const rows = lines.map((line) => {
      const fields = line.split(",");
      const [id, week, date, away, home, aq, hq, af, hf, ot] = fields;
      if (fields.length !== 10 || !/^2025_\d\d_[A-Z]+_[A-Z]+$/.test(id) || seen.has(id) ||
          !/^\d{4}-\d\d-\d\d$/.test(date) || !/^[A-Z]+$/.test(away) || !/^[A-Z]+$/.test(home) ||
          ![week, aq, hq, af, hf].every((v) => /^\d+$/.test(v)) || !/^[01]$/.test(ot)) throw Error("Invalid game row");
      seen.add(id);
      return {week:Number(week), date, away, home, aq:Number(aq), hq:Number(hq), af:Number(af), hf:Number(hf), ot:ot === "1"};
    });
    if (rows.length !== 272) throw Error("Incomplete season");
    return rows.sort((a,b) => a.week-b.week || a.date.localeCompare(b.date) || a.away.localeCompare(b.away));
  }

  async function start() {
    const response = await fetch(dataURL);
    if (!response.ok) throw Error("Score file unavailable");
    const rows = readSnapshot(await response.text());
    const teams = new Set(rows.flatMap((r) => [r.away, r.home]));
    for (const code of [...teams].sort()) team.add(new Option(code, code));
    function render() {
      const limit = Number(cutoff.value);
      const selected = rows.filter((r) => {
        if (team.value && r.away !== team.value && r.home !== team.value) return false;
        const early = Math.abs(r.aq-r.hq) <= limit;
        const late = Math.abs(r.af-r.hf) <= limit;
        const category = early ? (late ? "both" : "widened") : (late ? "tightened" : "neither");
        return group.value === "all" || category === group.value;
      });
      const fragment = document.createDocumentFragment();
      for (const r of selected) {
        const tr = document.createElement("tr");
        const cells = [r.week, r.away + " at " + r.home, r.aq + "–" + r.hq, r.af + "–" + r.hf + (r.ot ? " (OT)" : "")];
        for (const value of cells) tr.insertCell().textContent = value;
        fragment.appendChild(tr);
      }
      body.replaceChildren(fragment);
      status.textContent = selected.length === 1 ? "1 game matches." : selected.length + " games match.";
    }
    controls.addEventListener("change", render);
    controls.addEventListener("submit", (e) => e.preventDefault());
    render();
    controls.hidden = false;
    wrap.hidden = false;
  }
  start().catch(() => { status.textContent = "The game finder could not load the score file. Use the CSV download below."; });
})();
