// Run with node labs/moneyline-coverage/test.cjs. All inputs are fictional.
const assert = require('node:assert/strict');
const {inspect, leagues} = require('../../docs/moneyline-coverage/coverage.js');
const home = {name:'Comets', price:-140};
const away = {name:'Foxes', price:120};
const draw = {name:'Draw', price:235};
const nba = 'basketball_nba';
const pl = 'soccer_epl';
function book(key, outcomes = [home, away]) {
  return {key, markets:[{key:'h2h', outcomes}]};
}
function sample(bookmakers, sport_key = nba) {
  return {demo:true, sport_key, events_returned:1, events:[
    {id:'1', sport_key, home_team:'Comets', away_team:'Foxes', bookmakers}
  ]};
}
function check(books, full, listed = books.length, sport = nba) {
  assert.deepEqual(inspect(sample(books, sport), sport).rows, [{match:'Foxes at Comets',id:'1',full,listed}]);
}
check([book('a'), book('b',[away]), {key:'c',markets:[]}],1);
check([],0);
check([book('a'),book('a'),book('b')],1,2);
check([book('a',[home]), book('a',[away])],0,1);
check([book('a',[home,home])],0);
check([book('a',[away,{...home,name:'Falcons'}])],0);
check([book('a',[away,home,draw])],0);
check([book('a',[away,home,draw]),book('b')],1,2,pl);
check([book('a',[draw,home,home])],0,1,pl);
check([{key:'a',markets:[...book('a').markets, ...book('a').markets]}],0);
check([{key:'a',markets:[{key:'spreads',outcomes:[home,away]}]}],0);
for (const price of [null, '100', 0, 99, -99, Infinity, 134.5, undefined]) {
  check([book('a',[{...home,price},away])],0);
}
for (const sport of leagues.keys()) {
  const empty = {demo:true, sport_key:sport, events_returned:0, events:[]};
  assert.deepEqual(inspect(empty,sport),{rows:[],shared:null});
  assert.throws(()=>inspect({...empty, events_returned:1},sport));
  const game = sample([book('a')],sport).events[0];
  const six = Array.from({length:6}, (_, n)=>({...game,id:String(n)}));
  assert.throws(()=>inspect({...empty,events_returned:6,events:six},sport));
  assert.throws(()=>inspect({...empty,events_returned:2,events:[game,game]},sport));
}
for (const corrupt of [null,{demo:false}, {sport_key:pl}, {events:[null]}, {events:{}}, {events_returned:'1'}]) {
  assert.throws(()=>inspect(corrupt && {...sample([]), ...corrupt},nba));
}
for (const corrupt of [{sport_key:pl},{id:''},{home_team:'Foxes'},{away_team:' '},
    {bookmakers:null},{bookmakers:[null]},{bookmakers:[book('')]}]) {
  const broken = sample([]);
  Object.assign(broken.events[0],corrupt);
  assert.throws(()=>inspect(broken,nba));
}
const slate = sample([book('a'),book('b')]);
slate.events.push({...slate.events[0],id:'2',bookmakers:[book('b'),book('c')]});
slate.events_returned = 2;
assert.equal(inspect(slate,nba).shared,1);
slate.events[1].bookmakers.push(book('b'));
assert.equal(inspect(slate,nba).shared,0);
slate.events.push({...slate.events[0],id:'3'});
slate.events_returned = 3;
assert.equal(inspect(slate,nba).shared,0);
console.log('Moneyline coverage checks passed.');
