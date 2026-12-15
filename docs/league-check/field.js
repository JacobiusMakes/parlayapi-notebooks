/* Two fictional practice boards. Only the separate archive button uses the network. */
(function () {
  'use strict';
  function dateOK(value) {
    if (typeof value !== 'string' || value.startsWith('0000') || !/^\d{4}-\d{2}-\d{2}$/.test(value)) return false;
    const day = new Date(value + 'T00:00:00Z');
    return Number.isFinite(+day) && day.toISOString().slice(0, 10) === value;
  }
  function summary(body, sport) {
    const m = body?.summary;
    const rows = body?.by_sport;
    if (body?.error || body?.filters_applied?.sport_key !== sport ||
        body.filters_applied.source !== null || !Number.isSafeInteger(m?.total_rows) ||
        m.total_rows < 0 || !Array.isArray(rows)) return null;
    if (m.total_rows === 0) {
      return m.sports_covered === 0 && !rows.length && m.earliest_date == null && m.latest_date == null
        ? {total: 0, span: 'No rows reported for this filter.'} : null;
    }
    if (m.sports_covered !== 1 || rows.length !== 1 || rows[0]?.sport_key !== sport ||
        m.total_rows !== rows[0].rows || !dateOK(m.earliest_date) || !dateOK(m.latest_date) ||
        m.earliest_date > m.latest_date || rows[0].first_d !== m.earliest_date ||
        rows[0].last_d !== m.latest_date) return null;
    return {total: m.total_rows, span: m.earliest_date + ' to ' + m.latest_date};
  }
  if (typeof document === 'undefined') {
    if (typeof module !== 'undefined') module.exports = {summary};
    return;
  }
  const el = id => document.getElementById(id);
  const key = el('sport').textContent;
  const soccer = key === 'soccer_france_ligue_one';
  if (!soccer && key !== 'basketball_ncaab') return;
  const flip = el('flip');
  let complete = false;
  flip.addEventListener('click', () => {
    complete = !complete;
    el('change').className = 'tile ' + (complete ? 'correct' : 'broken');
    el('value').textContent = complete ? (soccer ? '+240' : '+4.5') : (soccer ? '—' : '+5.5');
    el('result').textContent = complete ? el('result').dataset.good : el('result').dataset.bad;
    flip.textContent = complete ? flip.dataset.undo : flip.dataset.fix;
    el('book').textContent = complete ? 'Example A' : 'Example B';
  });
  flip.hidden = false;

  const refresh = el('refresh');
  const url = 'https://parlay-api.com/v1/historical/coverage?sport_key=' + key;
  if (el('json').href !== url) return;
  refresh.addEventListener('click', async () => {
    if (refresh.disabled) return;
    refresh.disabled = true;
    el('status').textContent = 'Checking the archive…';
    const controller = new AbortController();
    const timer = setTimeout(() => controller.abort(), 12000);
    try {
      const r = await fetch(url, {credentials:'omit', cache:'no-store', redirect:'error', signal:controller.signal});
      if (r.status !== 200) {
        el('status').textContent = 'HTTP ' + r.status + '. New count unknown. The displayed report is unchanged.';
        return;
      }
      const data = summary(await r.json(), key);
      if (!data) throw new Error('Mismatched report');
      el('total').textContent = data.total.toLocaleString('en-US') + (data.total === 1 ? ' row' : ' rows');
      el('dates').textContent = data.span;
      el('stamp').textContent = 'Response received ' + new Date().toISOString().slice(0, 19).replace('T', ' ') + ' UTC';
      el('status').textContent = 'The archive summary matched this sport.';
    } catch {
      el('status').textContent = 'Could not verify a new count. The displayed report is unchanged.';
    } finally {
      clearTimeout(timer);
      refresh.disabled = false;
    }
  });
  refresh.hidden = false;
})();
