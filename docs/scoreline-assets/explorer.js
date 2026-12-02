const form = document.getElementById('scoreline-form');
const status = document.getElementById('scoreline-status');
const submit = form.querySelector('button');
const result = document.getElementById('scoreline-results');
let connection;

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
    const statement = await connection.prepare(`
      SELECT tournament,
             count(*) FILTER (WHERE least(regulation1, regulation2) = ?
                                AND greatest(regulation1, regulation2) = ?) AS at_score,
             count(*) AS played, round(100.0 * at_score / played, 1) AS pct
      FROM read_parquet('matches.parquet')
      WHERE (stage = 'Group') = ?
      GROUP BY tournament ORDER BY tournament`);
    let table;
    try {
      table = await statement.query(low, high, group);
    } finally {
      await statement.close();
    }
    const fragment = document.createDocumentFragment();
    for (const row of table.toArray()) {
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
    status.textContent = 'Compared five tournaments. Either team can have the higher score.';
  } catch {
    status.textContent = 'Could not run this comparison. You can retry or download the match file and SQL below.';
  } finally {
    submit.disabled = false;
  }
});
submit.disabled = false;
