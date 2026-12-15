(() => {
  'use strict';
  const byId = id => document.getElementById(id);
  const picker = byId('match');
  const refresh = byId('refresh');
  const feedback = byId('feedback');
  const url = 'https://parlay-api.com/v1/historical/coverage?sport_key=table_tennis';
  const number = n => n.toLocaleString('en-US');
  function isDate(x) {
    if (typeof x !== 'string' || !/^[1-9]\d{3}-\d\d-\d\d$/.test(x)) return false;
    const d = new Date(x + 'T00:00:00Z');
    return Number.isFinite(d.getTime()) && d.toISOString().slice(0, 10) === x;
  }
  function validate(d) {
    const f = d?.filters_applied;
    const rows = d?.by_source;
    const summary = d?.summary;
    const sport = d?.by_sport?.[0];
    if (!f || f.sport_key !== 'table_tennis' || f.source !== null || f.min_rows !== null ||
        d.error || d.coverage_scope?.counts_and_dates !== 'sport_source_intersection' ||
        !Array.isArray(rows) || !rows.length || rows.length > 80 ||
        !Array.isArray(d.by_sport) || d.by_sport.length !== 1 || sport?.sport_key !== 'table_tennis' ||
        summary?.sports_covered !== 1 || !Number.isSafeInteger(summary.total_rows) ||
        summary.distinct_sources !== rows.length || sport.sources !== rows.length ||
        sport.rows !== summary.total_rows) throw Error('scope');
    const seen = new Set();
    for (const row of rows) {
      if (typeof row?.source !== 'string' || !/^[a-z0-9_.-]{1,64}$/i.test(row.source) ||
          seen.has(row.source.toLowerCase()) || row.sports !== 1 ||
          !Number.isSafeInteger(row.rows) || row.rows < 1 ||
          !isDate(row.first_d) || !isDate(row.last_d) || row.last_d < row.first_d) throw Error('row');
      seen.add(row.source.toLowerCase());
    }
    const start = rows.map(r => r.first_d).sort()[0];
    const end = rows.map(r => r.last_d).sort().pop();
    if (summary.earliest_date !== start || summary.latest_date !== end ||
        sport.first_d !== start || sport.last_d !== end ||
        rows.reduce((n, r) => n + r.rows, 0) !== summary.total_rows) throw Error('totals');
    return rows;
  }
  function tag(name, text, className) {
    const t = document.createElement(name);
    t.textContent = text;
    if (className) t.className = className;
    return t;
  }
  let sources = [
    {source:'bovada', rows:50909, first_d:'2026-08-27', last_d:'2026-12-14'},
    {source:'bovada_open', rows:33542, first_d:'2026-10-05', last_d:'2026-12-14'}
  ];
  function show(rows) {
    const date = picker.value;
    const valid = isDate(date);
    let within = 0;
    const list = document.createDocumentFragment();
    for (const row of rows) {
      const section = tag('div', '', 'source');
      section.append(tag('code', row.source), tag('b', number(row.rows) + ' rows'),
        tag('p', row.first_d + ' to ' + row.last_d, 'range'));
      if (valid) {
        const inside = row.first_d <= date && date <= row.last_d;
        if (inside) within++;
        section.append(tag('span', inside ? 'Inside the date range' :
          (date < row.first_d ? 'Earlier than the first date' : 'Later than the last date'), inside ? 'yes' : ''));
      }
      list.append(section);
    }
    byId('sources').replaceChildren(list);
    byId('totals').textContent = number(rows.reduce((sum, r) => sum + r.rows, 0)) +
      ' rows across ' + rows.length + (rows.length === 1 ? ' source label.' : ' source labels.');
    byId('result').textContent = valid ?
      date + ' is inside ' + within + ' of ' + rows.length + (rows.length === 1 ? ' source range.' : ' source ranges.') +
      (within ? ' Check the match separately.' : ' No listed range reaches this date.') :
      'Choose a valid game date to compare the ranges.';
  }
  picker.addEventListener('input', () => show(sources));
  document.querySelectorAll('[data-date]').forEach(button => button.addEventListener('click', () => {
    picker.value = button.dataset.date;
    show(sources);
  }));
  refresh.addEventListener('click', async () => {
    if (refresh.disabled) return;
    refresh.disabled = true;
    feedback.textContent = 'Checking the table tennis archive…';
    const aborter = new AbortController();
    const timer = window.setTimeout(() => aborter.abort(), 10000);
    try {
      const response = await fetch(url, {credentials:'omit', cache:'no-store', redirect:'error',
        referrerPolicy:'no-referrer', signal:aborter.signal});
      if (response.status === 429) {
        feedback.textContent = 'Request limit reached. Keep the displayed dates and try later.';
        return;
      }
      if (response.status !== 200 || !/^application\/json(?:;|$)/i.test(response.headers.get('content-type') || '')) throw Error('response');
      const next = validate(await response.json());
      if (aborter.signal.aborted) throw Error('timeout');
      show(next);
      sources = next;
      byId('stamp').textContent = 'Retrieved ' + new Date().toISOString().slice(0,16).replace('T',' ') + ' UTC';
      feedback.textContent = 'Archive summary updated. The time above shows when you retrieved it.';
    } catch {
      feedback.textContent = 'Could not verify a new summary. The previous figures remain. See the public JSON or try later.';
    } finally {
      window.clearTimeout(timer);
      refresh.disabled = false;
    }
  });
  show(sources);
  byId('controls').hidden = false;
  refresh.hidden = false;
})();
