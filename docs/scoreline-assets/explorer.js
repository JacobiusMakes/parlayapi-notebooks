const form = document.getElementById('scoreline-form');
const status = document.getElementById('scoreline-status');
const submit = form.querySelector('button');
const result = document.getElementById('scoreline-results');
const actions = document.getElementById('scoreline-actions');
const permalink = document.getElementById('scoreline-permalink');
const download = document.getElementById('scoreline-download');
let connection;
let csvUrl;

async function openTable() {
  const duckdb = await import('https://cdn.jsdelivr.net/npm/@duckdb/duckdb-wasm@1.32.0/+esm');
  const bundle = await duckdb.selectBundle(duckdb.getJsDelivrBundles());
  const workerUrl = URL.createObjectURL(new Blob(
    ['importScripts(' + JSON.stringify(bundle.mainWorker) + ');'],
    { type: 'text/javascript' }
  ));
  const worker = new Worker(workerUrl);
  const db = new duckdb.AsyncDuckDB(new duckdb.VoidLogger(), worker);
  try {
    await db.instantiate(bundle.mainModule, bundle.pthreadWorker);
    const response = await fetch(new URL('../downloads/world-cup-matches.parquet', import.meta.url));
    if (!response.ok) throw new Error('The match file could not be downloaded.');
    await db.registerFileBuffer('matches.parquet', new Uint8Array(await response.arrayBuffer()));
    return await db.connect();
  } catch (error) {
    worker.terminate();
    throw error;
  } finally {
    URL.revokeObjectURL(workerUrl);
  }
}

async function query(sql, parameters) {
  const statement = await connection.prepare(sql);
  try {
    return (await statement.query(...parameters)).toArray();
  } finally {
    await statement.close();
  }
}

function matchCsv(rows) {
  const fields = ['tournament', 'source_row', 'match_date', 'stage', 'team1', 'team2',
    'regulation1', 'regulation2'];
  const lines = rows.map(row => fields.map(field =>
    '"' + String(row[field]).replaceAll('"', '""') + '"').join(','));
  return [fields.join(','), ...lines, ''].join('\r\n');
}

form.addEventListener('submit', async event => {
  event.preventDefault();
  if (submit.disabled || !form.reportValidity()) return;
  const [low, high] = [form.elements.goals1.valueAsNumber, form.elements.goals2.valueAsNumber]
    .sort((a, b) => a - b);
  const group = form.elements.stage.value === 'group';
  submit.disabled = true;
  status.textContent = connection ? 'Comparing five tournaments…' : 'Loading DuckDB and the match file…';
  try {
    connection ??= await openTable();
    const filtered = `
      FROM read_parquet('matches.parquet')
      WHERE (stage = 'Group') = ?`;
    const atScore = 'least(regulation1, regulation2) = ? AND greatest(regulation1, regulation2) = ?';
    const summary = await query(`
      SELECT tournament, count(*) FILTER (WHERE ${atScore}) AS at_score,
             count(*) AS played, round(100.0 * at_score / played, 1) AS pct
      ${filtered} GROUP BY tournament ORDER BY tournament`, [low, high, group]);
    const matches = await query(`
      SELECT tournament, source_row, CAST(match_date AS VARCHAR) AS match_date,
             stage, team1, team2, regulation1, regulation2
      ${filtered} AND ${atScore} ORDER BY tournament, source_row`, [group, low, high]);
    const fragment = document.createDocumentFragment();
    for (const row of summary) {
      const tr = document.createElement('tr');
      for (const value of [row.tournament, row.at_score, row.played, Number(row.pct).toFixed(1) + '%']) {
        const cell = document.createElement('td');
        cell.textContent = String(value);
        tr.append(cell);
      }
      fragment.append(tr);
    }
    result.querySelector('tbody').replaceChildren(fragment);
    result.querySelector('caption').textContent = (group ? 'Group' : 'Knockout') +
      ' matches at ' + low + '–' + high + ' after regulation';
    const stage = group ? 'group' : 'knockout';
    const link = new URL(location.pathname, location.origin);
    link.searchParams.set('score', low + '-' + high);
    link.searchParams.set('stage', stage);
    permalink.href = link.href;
    if (csvUrl) URL.revokeObjectURL(csvUrl);
    csvUrl = URL.createObjectURL(new Blob([matchCsv(matches)], {type: 'text/csv;charset=utf-8'}));
    download.href = csvUrl;
    download.download = 'world-cup-' + stage + '-' + low + '-' + high + '.csv';
    download.textContent = matches.length === 0 ? 'Download empty match table (CSV)' :
      'Download ' + matches.length + (matches.length === 1 ? ' match' : ' matches') + ' (CSV)';
    actions.hidden = false;
    status.textContent = 'Compared five tournaments. Either team can have the higher score.';
  } catch {
    status.textContent = 'Could not run this comparison. The table still shows its previous result. You can retry or download the match file and SQL below.';
  } finally {
    submit.disabled = false;
  }
});
submit.disabled = false;


// Shared links carry the two scores and stage. Other visits keep the static default.
const params = new URLSearchParams(location.search);
if (params.has('score') || params.has('stage')) {
  const pair = /^(0|[1-9]|1[0-5])-(0|[1-9]|1[0-5])$/.exec(params.get('score') || '');
  const stage = params.get('stage');
  if (pair && (stage === 'group' || stage === 'knockout') &&
      params.getAll('score').length === 1 && params.getAll('stage').length === 1) {
    form.elements.goals1.value = pair[1];
    form.elements.goals2.value = pair[2];
    form.elements.stage.value = stage;
    form.requestSubmit();
  } else {
    status.textContent = 'This comparison link could not be read. Showing the default group table.';
  }
}
