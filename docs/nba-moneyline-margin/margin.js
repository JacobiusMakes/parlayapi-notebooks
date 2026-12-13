(() => {
  'use strict';
  const at = id => document.getElementById(id);
  const inputs = ['a0','h0','a1','h1'].map(at);
  const presets = [[-120,-120,-105,-105],[-120,-120,120,-140]];
  const pct = p => (100*p).toFixed(2)+'%';
  function read(input) {
    const s = input.value.trim().replace(/^−/,'-');
    const n = Number(s);
    const valid = /^[+-]?[1-9]\d{2,5}$/.test(s);
    input.setAttribute('aria-invalid',String(!valid));
    return valid ? n : null;
  }
  const implied = n => n < 0 ? -n/(100-n) : 100/(100+n);
  function update(){
    const price = inputs.map(read);
    ['level','change'].forEach((id,i) => at(id).setAttribute('aria-pressed',String(presets[i].every((n,k)=>n===price[k]))));
    const good = !price.includes(null);
    at('warning').hidden=good;
    at('warning').textContent=good?'':'Use whole American odds from −999999 to −100 or +100 to +999999.';
    const adjusted = [];
    for (const i of [0,1]) {
      const pair = price.slice(i*2,i*2+2);
      const invalid = pair.includes(null);
      at('r'+i).hidden=at('l'+i).hidden=invalid;
      if(invalid){ at('o'+i).textContent='—'; continue; }
      const [a,b]=pair.map(implied);
      const p=a/(a+b);
      adjusted.push(p);
      at('o'+i).textContent=pct(a+b-1);
      at('r'+i).firstElementChild.style.width=(100*p)+'%';
      at('l'+i).firstElementChild.textContent='Comets '+pct(p);
      at('l'+i).lastElementChild.textContent='Owls '+pct(1-p);
    }
    if(!good){
      at('gap').textContent='—';
      at('answer').textContent='Complete both sides of each book to compare the two markets.';
      return;
    }
    const [n,s]=adjusted;
    const gap=(Math.abs(n-s)*100).toFixed(2);
    at('gap').textContent=gap+' pp';
    const pn=implied(price[0]), ps=implied(price[2]);
    const payout=pn===ps?'Both Comets prices pay the same.':(pn<ps?'North':'South')+' offers a larger profit for the same winning stake on the Comets.';
    at('answer').textContent='After removing margin, North gives the Comets '+pct(n)+' and South gives them '+pct(s)+'. '+payout;
  }
  ['level','change'].forEach((id,i) => at(id).addEventListener('click',()=>{
    inputs.forEach((el,k)=>{el.value=String(presets[i][k]);});
    update();
  }));
  inputs.forEach(el=>el.addEventListener('input',update));
  update();
  at('hint').textContent='Edit the four American odds. The bars show each team’s share after removing the margin. All calculations stay in your browser.';
  inputs.forEach(el=>{el.disabled=false;});
  at('options').hidden=false;
})();
