(() => {
  const rows = [...document.querySelectorAll('#matches tr')];
  const matches = rows.map(row => {
    const [home, away] = row.cells[1].textContent.split(' · ');
    const [homeGoals, awayGoals] = row.cells[2].textContent.split('–').map(Number);
    return {home, away, homeGoals, awayGoals, decisive: row.hasAttribute('data-decisive')};
  });
  const choices = document.getElementById('choices');
  const teams = document.getElementById('teams');
  const ruling = document.getElementById('ruling');
  const caption = document.querySelector('.rank caption');

  const actualRuling = ruling.textContent;
  const actualCaption = caption.textContent;

  function render(scenario) {
    const table = new Map();
    function record(team, goalsFor, goalsAgainst) {
      const totals = table.get(team) || {team, gf: 0, ga: 0, pts: 0};
      totals.gf += goalsFor;
      totals.ga += goalsAgainst;
      totals.pts += goalsFor > goalsAgainst ? 3 : goalsFor === goalsAgainst ? 1 : 0;
      table.set(team, totals);
    }
    const changed = scenario === 'portugal';
    for (const match of matches) {
      const homeGoals = changed && match.decisive ? 1 : match.homeGoals;
      record(match.home, homeGoals, match.awayGoals);
      record(match.away, match.awayGoals, homeGoals);
    }
    // All four points totals are distinct in each of these two fixed scenarios.
    const standings = [...table.values()].sort((a,b) => b.pts - a.pts);
    const ranked = standings.map(({team, gf, ga, pts}, index) => {
      const tr = document.createElement('tr');
      const difference = gf - ga;
      const gd = difference > 0 ? '+' + difference : String(difference).replace('-', '−');
      for (const [column, value] of [index+1, team, gf, ga, gd, pts].entries()) {
        const cell = document.createElement(column === 1 ? 'th' : 'td');
        if (column === 1) cell.scope = 'row';
        cell.textContent = value;
        tr.append(cell);
      }
      return tr;
    });
    teams.replaceChildren(...ranked);
    caption.textContent = changed ? caption.dataset.alternative : actualCaption;
    ruling.textContent = changed ? ruling.dataset.alternative : actualRuling;
  }
  choices.addEventListener('change', event => render(event.target.value));
  render(choices.querySelector(':checked').value);
  choices.hidden = false;
  if (new URLSearchParams(location.search).get('embed') === '1') {
    document.body.classList.add('embed');
  }
})();
