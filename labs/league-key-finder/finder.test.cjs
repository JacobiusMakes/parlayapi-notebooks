'use strict';
const {test} = require('node:test');
const assert = require('node:assert/strict');
const fs = require('node:fs');
const vm = require('node:vm');
const src = require.resolve('../../docs/league-key-finder/finder.js');
const {matches, setup} = require(src);

const epl = {key:'soccer_epl', title:'EPL', event_count:22};
const malta = {key:'soccer_malta_premier_league', title:'Soccer Malta Premier League', event_count:3};
const other = {key:'soccer_england_premier_league_2', title:'England Premier League 2', event_count:4};
const board = [malta, other, epl];

test('long names rank the actual EPL row once, while preserving other matches', () => {
  assert.deepEqual(matches(board,'Premier League'), [epl, malta, other]);
  assert.deepEqual(matches(board,' ENGLISH Premier-League '), [epl]);
  const named = {...epl, title:'English Premier League'};
  assert.deepEqual(matches([malta,named],'Premier League'), [named,malta]);
  assert.deepEqual(matches(board,'Malta Premier League'), [malta]);
  assert.deepEqual(matches(board,'Premier League 2'), [other]);
  for (const q of ['EPL','soccer_epl']) assert.deepEqual(matches(board,q), [epl]);
});

test('absence and zero counts remain distinct', () => {
  assert.deepEqual(matches([malta],'English Premier League'), []);
  assert.deepEqual(matches([malta],'Premier League'), [malta]);
  const zero = {...epl,event_count:0};
  assert.equal(matches([zero],'Premier League')[0], zero);
});

// Execute the real input and button handlers, with no network or browser dependency.
function view(rows) {
  function element() {
    return {
      dataset:{}, children:[], value:'',
      addEventListener(type,fn){ this[type]=fn; },
      append(...nodes){ this.children.push(...nodes); },
      replaceChildren(){ this.children=[]; },
      setAttribute(k,v){ this[k]=v; },
      removeAttribute(k){ delete this[k]; }
    };
  }
  const els = {sample:{textContent:JSON.stringify(rows)}};
  const document = {getElementById:id => els[id] ||= element(), createElement:element};
  vm.runInNewContext(fs.readFileSync(src,'utf8'), {document,URL});
  return {els, type(text){
    els.query.value='';
    for(const letter of text) {
      els.query.value+=letter;
      els.query.input();
    }
  }};
}

test('incremental typing changes the previously selected league and carries the project', () => {
  const {els,type} = view(board);
  for(const q of ['Premier League','English Premier League']) {
    type(q);
    assert.equal(els.key.textContent,'soccer_epl');
    assert.equal(els.count.textContent,'22');
    assert.equal(els.preview.href,setup(epl.key).preview);
    const signup = new URL(els.signup.href);
    assert.equal(signup.searchParams.get('next'),'/playground?sport=soccer_epl&markets=h2h#project');
    assert.equal(signup.searchParams.get('utm_campaign'),'league_key_finder');
  }
  type('Premier League');
  els.items.children.find(b=>b.dataset.key===malta.key).click();
  assert.equal(els.key.textContent,malta.key);
  assert.equal(els.project.hidden,true);
  assert.equal(els.preview.href,undefined);
});

test('do not silently pick another Premier League for a missing EPL', () => {
  const {els,type} = view([malta,other]);
  type('Premier League');
  assert.equal(els.detail.hidden,true);
  assert.equal(els.items.children.length,2);
  els.items.children[1].click();
  assert.equal(els.key.textContent,other.key);
  type('English Premier League');
  assert.equal(els.detail.hidden,true);
});

const liga = {key:'soccer_spain_la_liga',title:'La Liga',event_count:0};
const segunda = {key:'soccer_spain_segunda_division',title:'La Liga 2',event_count:8};
const nhl = {key:'icehockey_nhl',title:'NHL',event_count:19};
const br = {key:'soccer_brazil_campeonato',title:'Brazil',event_count:1};
const it = {key:'soccer_italy_serie_a',title:'Serie A',event_count:5};

test('local terms select the exact league over partial matches', () => {
  const {els,type} = view([segunda,it,liga,br,nhl]);
  for(const [q,row] of [['LNH',nhl],['Ligue nationale de hockey',nhl],
    ['LaLiga EA Sports',liga],['Liga española',liga],['La Liga',liga],
    ['La Liga 2',segunda],['Brasileirão',br],['Campeonato Brasileiro',br]]) {
    type(q);
    assert.equal(els.key.textContent,row.key,q);
    assert.equal(els.count.textContent,String(row.event_count));
  }
});

test('a missing division or country is never replaced by a different result',()=>{
  const {els,type} = view([segunda,it]);
  type('La Liga');
  assert.equal(els.detail.hidden,true);
  assert.equal(els.items.children.length,1);
  els.items.children[0].click();
  assert.equal(els.key.textContent,segunda.key);
  for(const q of ['Brasileirão','Liga española','LNH']){
    type(q);
    assert.equal(els.detail.hidden,true);
  }
});

test('a soccer category query asks for a selection even with a single saved league',()=>{
  for (const q of ['FÚTBOL','futbol','futebol']) {
    const {els,type}=view([nhl,epl]);
    type(q);
    assert.equal(els.items.children.length,1);
    assert.equal(els.detail.hidden,true);
    els.items.children[0].click();
    assert.equal(els.key.textContent,epl.key);
    assert.equal(els.preview.href,setup(epl.key).preview);
  }
});

test('only show lessons for the selected league and clear on empty results',()=>{
  const {els,type}=view([nhl,epl,liga,segunda]);
  for(const [q,nhlOn,eplOn] of [['LNH',true,false],['Premier League',false,true],
    ['Futebol',false,false],['Liga española',false,false],['La Liga 2',false,false],
    ['Brasileirão',false,false],['unknown',false,false]]) {
    type(q);
    assert.equal(els['nhl-lessons'].hidden,!nhlOn);
    assert.equal(els['epl-lessons'].hidden,!eplOn);
    assert.equal(els['brazil-study'].hidden,q!=='Brasileirão');
    if(q==='Liga española') assert.equal(els.checker.href,'../es/laliga-1x2/');
    if(q==='La Liga 2') assert.equal(els.checker.href,undefined);
  }
});

test('Serie A requires a country even when only Italy matches',()=>{
  const {els,type}=view([it,br]);
  type('Serie A');
  assert.equal(els.detail.hidden,true);
  els.items.children[0].click();
  assert.equal(els.key.textContent,it.key);
  type('Brasileirão');
  assert.equal(els.key.textContent,br.key);
});
