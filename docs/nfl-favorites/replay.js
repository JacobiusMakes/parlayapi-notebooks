'use strict';
const el = id => document.getElementById(id);
const root = document.querySelector('[rel=canonical]').href;
const integer = (n, min, max) => Number.isInteger(n) && n >= min && n <= max;

function calculate({odds,wins,losses}) {
  if (!integer(Math.abs(odds),100,100000) || typeof odds !== 'number')
    throw Error('Enter whole American odds from −100000 to −100 or +100 to +100000.');
  if (![wins,losses].every(x=>integer(x,0,99999)) || !wins && !losses)
    throw Error('Use 0 to 99,999 whole wins and losses, with at least one result.');
  // Integer arithmetic. Add the wins before rounding to the nearest cent.
  const numerator = odds < 0 ? 1000 : odds;
  const denominator = odds < 0 ? -odds : 10;
  const rounded = (a,b) => Math.sign(a)*Math.floor((200*Math.abs(a)+b)/(2*b))/100;
  return {odds,wins,losses,stake_usd:10,profit_per_win_usd:rounded(numerator,denominator),
    break_even_pct:rounded(1000*denominator,10*denominator+numerator),win_pct:rounded(100*wins,wins+losses),
    net_usd:rounded(wins*numerator-10*losses*denominator,denominator),scope:'One fixed American price, $10 risked per decision. Rounded after summing. No pushes or fees.',guide:root+'#math'};
}

function update(){
  const read = id => {
    const value = el(id).value.trim().replace('−','-');
    return (/^[+-]?\d+$/.test(value)) ? Number(value) : NaN;
  };
  const out=el('answer');
  try {
    const r=calculate({odds:read('odds'),wins:read('wins'),losses:read('losses')});
    const headline=document.createElement('b');
    headline.textContent=(r.net_usd<0?'−':r.net_usd>0?'+':'')+'$'+Math.abs(r.net_usd).toFixed(2)+' net';
    out.replaceChildren(headline,'Win rate '+r.win_pct.toFixed(2)+'% · Break-even '+r.break_even_pct.toFixed(2)+'%');
  } catch(err) { out.textContent=err.message; }
}
el('inputs').addEventListener('input',update);
for(const b of document.querySelectorAll('[data-price]')) b.onclick=()=>{el('odds').value=b.dataset.price;update();};
el('inputs').disabled=false;
update();

const promptText=document.querySelector('.prompt').textContent.slice(1,-1)+' '+root;
if(navigator.clipboard?.writeText){
  el('copy').hidden=false;
  el('copy').onclick=async()=>{
    el('copy').disabled=true;
    el('feedback').textContent='';
    try{await navigator.clipboard.writeText(promptText);el('feedback').textContent='Prompt and study link copied.';}
    catch{el('feedback').textContent=promptText;}
    finally{el('copy').disabled=false;}
  };
}

async function enableTools(){
  const mc=document.modelContext||navigator.modelContext;
  if(!mc?.registerTool)return;
  const register=(name,description,properties,fn)=>mc.registerTool({
    name,description,annotations:{readOnlyHint:true},
    inputSchema:{type:'object',properties,required:Object.keys(properties),additionalProperties:false},
    execute:async input=>{
      if (!input || Object.keys(input).length!==Object.keys(properties).length ||
          !Object.keys(properties).every(key=>Object.hasOwn(input,key))) throw Error('Check the required arguments.');
      return await fn(input);
    }
  });
  const count={type:'integer',minimum:0,maximum:99999};
  await register('sports_bet_math','Calculate the win rate, break-even rate and net dollars for one fixed American price and a historical or hypothetical record. $10 per decision. No wagers or predictions.',
    {odds:{type:'integer',description:'Whole American price, absolute value 100 through 100000.'},wins:count,losses:count},calculate);
  const seasons=['all','2021','2022','2023','2024','2025'];
  await register('nfl_favorite_record','Return the historical record and simulated flat-stake return for NFL regular-season moneyline favorites. Includes the source, CSV and ParlayAPI study.',
    {season:{type:'string',enum:seasons}},async ({season})=>{
      if(!seasons.includes(season))throw Error('Choose all or a season from 2021 through 2025.');
      const response=await fetch('results.json',{credentials:'omit',redirect:'error'});
      if(!response.ok)throw Error('Results unavailable.');
      const {all,seasons:years,...meta}=await response.json();
      const result=season==='all'?all:years.find(row=>row.season===season);
      if(!result||result.games!==result.bets+result.skipped||result.bets!==result.wins+result.losses+result.pushes)
        throw Error('Incomplete result.');
      return {...meta,result};
    });
}
enableTools().catch(()=>{ /* The calculator and download links work independently. */ });
