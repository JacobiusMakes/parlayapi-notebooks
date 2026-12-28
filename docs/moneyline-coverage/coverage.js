/* Count distinct source keys per event. No league totals or client-side storage. */
(function () {
  'use strict';
  const leagues = new Map([
    ['basketball_nba', 'NBA'], ['americanfootball_nfl', 'NFL'], ['icehockey_nhl', 'NHL'],
    ['baseball_mlb', 'MLB'], ['soccer_epl', 'Premier League']
  ]);
  const clean = text => typeof text === 'string' && text.trim() === text && text.length > 0;
  function requireShape(test) {
    if (!test) throw new Error('Unexpected preview format');
  }
  function complete(source, names) {
    if (!Array.isArray(source.markets)) return false;
    const moneylines = source.markets.filter(m => m && m.key === 'h2h');
    if (moneylines.length !== 1) return false;
    const outcomes = moneylines[0].outcomes;
    if (!Array.isArray(outcomes) || outcomes.length !== names.size) return false;
    const left = new Set(names);
    return outcomes.every(o => o && left.delete(o.name) &&
      Number.isSafeInteger(o.price) && Math.abs(o.price) >= 100);
  }
  function inspect(data, key) {
    requireShape(leagues.has(key) && data && data.demo === true && data.sport_key === key &&
      Array.isArray(data.events) && data.events.length <= 5 && data.events_returned === data.events.length);
    const ids = new Set();
    let common;
    const rows = data.events.map(event => {
      requireShape(event && event.sport_key === key && clean(event.id) && !ids.has(event.id) &&
        clean(event.home_team) && clean(event.away_team) && Array.isArray(event.bookmakers));
      ids.add(event.id);
      const names = new Set([event.home_team, event.away_team]);
      requireShape(names.size === 2 && !names.has('Draw'));
      if (key === 'soccer_epl') names.add('Draw');
      const byKey = new Map();
      for (const source of event.bookmakers) {
        requireShape(source && clean(source.key));
        byKey.set(source.key, !byKey.has(source.key) && complete(source, names));
      }
      const passes = Array.from(byKey.keys()).filter(k => byKey.get(k));
      common = common ? new Set(passes.filter(k => common.has(k))) : new Set(passes);
      return {match: event.away_team + ' at ' + event.home_team, id: event.id,
        listed: byKey.size, full: passes.length};
    });
    return {rows, shared: common ? common.size : null};
  }
  if (typeof module !== 'undefined' && module.exports) {
    module.exports = {inspect, leagues};
    return;
  }
  const el = id => document.getElementById(id);
  const select = el('league');
  const submit = el('load');
  const twoWay = el('explain').textContent;
  let active = null;
  function url(key) {
    return 'https://parlay-api.com/v1/try/' + key + '/odds';
  }
  function showBudget(key) {
    if (!el('budget')) return;
    el('budget-league').textContent = leagues.get(key);
    for (const [id, interval] of [['five-minute', '5'], ['one-minute', '1']]) {
      const params = new URLSearchParams({
        sport:key, markets:'h2h', interval, hours:'4', days:'20', live:'0',
        utm_source:'github_pages', utm_medium:'field_guide',
        utm_campaign:'complete_board_budget', utm_content:key + '_' + interval + 'm'
      });
      el(id).href = 'https://parlay-api.com/playground?' + params + '#plan';
    }
    el('budget').hidden = false;
  }
  function clearResults() {
    if (el('budget')) el('budget').hidden = true;
    el('results').replaceChildren();
    el('shared').hidden = true;
    el('jump').hidden = true;
    el('shared').textContent = '';
  }
  function configure() {
    const key = select.value;
    const name = leagues.get(key);
    requireShape(name);
    if (active) active.abort();
    active = null;
    clearResults();
    el('feedback').textContent = '';
    el('example').hidden = false;
    el('rule').textContent = key === 'soccer_epl' ? 'Home, away and Draw required' : 'Both teams required';
    el('command').textContent = 'curl -fsS ' + url(key);
    el('raw').href = url(key);
    const project = new URL('https://parlay-api.com/signup');
    project.searchParams.set('next', '/playground?sport=' + key + '&markets=h2h#project');
    project.searchParams.set('utm_source', 'github_pages');
    project.searchParams.set('utm_medium', 'field_guide');
    project.searchParams.set('utm_campaign', 'complete_moneylines');
    project.searchParams.set('utm_content', 'coverage_' + key);
    el('project').href = project.href;
    el('preset').textContent = name;
    el('explain').textContent = key === 'soccer_epl' ?
      'Source A prices the Foxes at +170, the Comets at +145 and Draw at +225. Source B skips Draw. Source C lists the game without a moneyline. Only A counts.' : twoWay;
    submit.disabled = false;
  }
  function row(entry) {
    const fragment = el('row').content.cloneNode(true);
    fragment.querySelector('strong').textContent = entry.match;
    fragment.querySelector('small').textContent = 'ID ' + entry.id;
    fragment.querySelector('b').textContent = entry.listed ? entry.full + ' of ' + entry.listed : 'No sources listed';
    fragment.querySelector('i').style.width = (entry.listed ? entry.full / entry.listed * 100 : 0) + '%';
    return fragment;
  }
  async function check() {
    const key = select.value;
    if (!leagues.has(key) || active) return;
    const run = new AbortController();
    active = run;
    submit.disabled = true;
    el('example').hidden = true;
    clearResults();
    el('feedback').textContent = 'Checking the ' + leagues.get(key) + ' sample…';
    const timer = setTimeout(() => run.abort(), 12000);
    try {
      const res = await fetch(url(key), {credentials:'omit', cache:'no-store', redirect:'error',
        referrerPolicy:'no-referrer', signal:run.signal});
      if (run !== active) return;
      if (res.status !== 200) {
        el('feedback').textContent = res.status === 429 ?
          'Request limit reached. Wait before trying again. Counts unknown.' :
          'HTTP ' + res.status + '. Counts unknown.';
        return;
      }
      const data = await res.json();
      if (run !== active) return;
      if (run.signal.aborted) throw new Error('Timed out');
      const {rows, shared} = inspect(data, key);
      el('results').replaceChildren(...rows.map(row));
      if (rows.some(entry => entry.full > 0)) showBudget(key);
      if (rows.length > 1) {
        el('shared').textContent = shared + (shared === 1 ? ' source key has' : ' source keys have') +
          ' a full moneyline in all ' + rows.length + ' games.';
        el('shared').hidden = false;
        el('jump').hidden = false;
      }
      el('feedback').textContent = rows.length ?
        leagues.get(key) + ' · ' + rows.length + (rows.length === 1 ? ' game' : ' games') +
          ' · Received at ' + new Date().toISOString().slice(11,19) + ' UTC. Prices may be older.' :
        'The ' + leagues.get(key) + ' sample returned zero events. Coverage for other games is unknown.';
    } catch (error) {
      if (run === active) el('feedback').textContent = run.signal.aborted ?
        'Request timed out. Counts unknown.' : 'Could not verify the sample. Counts unknown.';
    } finally {
      clearTimeout(timer);
      if (run === active) {
        active = null;
        submit.disabled = false;
      }
    }
  }
  select.addEventListener('change', configure);
  submit.addEventListener('click', check);
  configure();
  select.disabled = false;
  el('controls').hidden = false;
  el('fallback').hidden = true;
}());
