const test = require('node:test');
const assert = require('node:assert/strict');
const {check,utcSeconds,brief,quote,cases} = require('./sports-copy-desk/desk.js');
const result = (b={},q={}) => check({...brief,...b},{...quote,...q});
test('the sample price carries the market age and desk age at cutoff',()=>{
  assert.equal(result().status,'Matched by the deadline');
  assert.match(result().detail,/-110.*30 seconds old.*5 seconds/);
});
for(const [name, detail] of [['rematch',/event ID differs/],['late',/9 seconds after/],['clock',/market update needs/]]) {
  test(name,()=>assert.match(result({},cases[name]).detail,detail));
}
for (const key of ['event','team','book']) {
  test(key+' must be present on both records and match exactly',()=>{
    for (const changes of [[{[key]:''},{}],[{},{[key]:''}],[{},{[key]:'Other'}]]) assert.equal(result(...changes).status,'Hold the quote');
  });
}
test('keeps receipt and deadline distinct',()=>{
  assert.match(result({deadline:'bad'}).detail,/copy deadline/);
  assert.match(result({},{received:'bad'}).detail,/desk receipt/);
  assert.match(result({},{received:'2026-01-12T19:59:29Z'}).detail,/later than the recorded receipt/);
  assert.match(result({},{updated:brief.deadline,received:brief.deadline}).detail,/0 seconds old.*0 seconds/);
  assert.match(result({deadline:'2026-01-12T19:59:54Z'}).detail,/1 second after/);
});
test('handles day rollover and leap dates',()=>{
  assert.equal(utcSeconds('2024-03-01T00:00:00Z')-utcSeconds('2024-02-29T23:59:59Z'),1);
  for(const date of ['2026-02-29T00:00:00Z','2026-01-01T24:00:00Z','2026-01-01T12:00:00','2026-01-01T12:00:00+01:00']) assert.equal(utcSeconds(date),null);
});
test('requires a valid signed American price',()=>{
  for(const price of ['+100','-100','+125','-110']) assert.equal(result({},{price}).status,'Matched by the deadline');
  for(const price of ['100','0','-99','1.91','','+123x','-999999999999999999999']) assert.equal(result({},{price}).status,'Hold the quote');
});
