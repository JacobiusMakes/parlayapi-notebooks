'use strict';
const assert = require('node:assert/strict');
const {summary} = require('../../docs/league-check/field.js');
for (const sport of ['soccer_france_ligue_one', 'basketball_ncaab']) {
  const day = '2026-12-01';
  const base = {
    filters_applied: {sport_key: sport, source:null},
    summary: {total_rows: 1, sports_covered: 1, earliest_date: day, latest_date: day},
    by_sport: [{sport_key:sport, rows:1, first_d:day, last_d:day}]
  };
  assert.deepEqual(summary(base, sport), {total:1, span:day+' to '+day});
  const change = diff => ({...base, summary:{...base.summary,...diff}});
  const empty = {...change({total_rows:0,sports_covered:0,earliest_date:null,latest_date:null}),by_sport:[]};
  assert.equal(summary(empty,sport).total, 0);
  for (const bad of [null, {}, {error:'failure',...base}, {...base,by_sport:[null]},
    {...base,filters_applied:{sport_key:sport,source:'unexpected'}},
    {...base,filters_applied:{sport_key:'other',source:null}}, change({total_rows:2}),
    change({total_rows:true}), change({latest_date:'2026-12-02'}),
    {...empty,summary:{...empty.summary,earliest_date:day}},
    ...['2026-02-29','20261201','2027-01-01',20261201].map(d => ({
      ...change({earliest_date:d}), by_sport:[{...base.by_sport[0],first_d:d}]
    }))]) assert.equal(summary(bad, sport), null);
}
console.log('Both archive readers passed');
