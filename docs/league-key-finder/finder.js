(function () {
  'use strict';
  const endpoint = 'https://parlay-api.com/live/api/sports';
  const demos = new Set(['basketball_nba','baseball_mlb','icehockey_nhl',
    'americanfootball_nfl','soccer_epl','mma_mixed_martial_arts']);
  const base = 'https://parlay-api.com';
  const $ = id => document.getElementById(id);
  const terms = s => s.toLowerCase().replace(/[^a-z0-9]/g, '');
  function validate(rows) {
    const seen = new Set();
    if (!Array.isArray(rows)) throw Error('shape');
    for (const row of rows) {
      if (!row || typeof row.key !== 'string' || !/^[a-z][a-z0-9_]{0,99}$/.test(row.key)
          || typeof row.title !== 'string' || !row.title.trim() || row.title.length > 180
          || !Number.isSafeInteger(row.event_count) || row.event_count < 0 || seen.has(row.key)) {
        throw Error('shape');
      }
      seen.add(row.key);
    }
    return rows;
  }
  function setup(key) {
    const project = demos.has(key) ? '/playground?sport='+key+'&markets=h2h#project' : '';
    const url = new URL('/signup',base);
    const preview = project ? new URL('/try',base) : null;
    if (preview) preview.searchParams.set('sport',key);
    if (project) url.searchParams.set('next',project);
    for (const [k,v] of Object.entries({utm_source:'github',utm_medium:'field_guide',
      utm_campaign:'league_key_finder',utm_content:project?'league_project':'league_key'})) {
      url.searchParams.set(k,v);
      if (preview) preview.searchParams.set(k,k==='utm_content'?'preview_'+key:v);
    }
    return {signup:url.href, preview:preview ? preview.href : '', project:project && base+project,
      prompt:'Call only parlayapi_live_sports once with {}. Find the exact key "'+key+
      '". Report the event_count and UTC receipt time if available. Distinguish a listed zero from an absent key. On an error, duplicate key or malformed response, say the count is unknown. Do not infer prices or in-play status.'};
  }
  const eplName = s => s==='premierleague' || s==='englishpremierleague';
  const matches = (rows,q) => {
    const text=q.trim();
    if(!text) return rows;
    const s=terms(text);
    if(!s) return [];
    const hits=rows.filter(r=>terms(r.title).includes(s)||terms(r.key).includes(s));
    const epl=eplName(s) && rows.find(r=>r.key==='soccer_epl');
    return epl ? [epl,...hits.filter(r=>r!==epl)] : hits;
  };
  if (typeof module !== 'undefined' && module.exports) {
    module.exports = {validate,matches,setup};
    return;
  }
  const saved = validate(JSON.parse($('sample').textContent));
  let rows=saved, mode='sample', selected='basketball_nba', request=null, generation=0;
  const buttons = ['copyKey','copyPrompt'];
  function clearFeedback() {
    generation++;
    $('feedback').textContent='';
    $('manual').hidden=true;
    $('manual').value='';
  }
  function choose(key) {
    clearFeedback();
    const row=rows.find(r=>r.key===key);
    selected=row ? key : '';
    $('detail').hidden=!row;
    for(const el of $('items').children) el.setAttribute('aria-pressed',String(el.dataset.key===selected));
    const preview=$('preview');
    // Older cached copies of the guide load this script without the preview link.
    if(preview) {
      $('price-step').hidden=true;
      preview.removeAttribute('href');
      preview.textContent='';
    }
    const check=$('league-check');
    if(check) {
      const uk=key==='soccer_epl', fr=key==='soccer_france_ligue_one';
      check.hidden=!row || !(uk || fr);
      const link=$('checker');
      link.removeAttribute('href');
      link.textContent='';
      if(!check.hidden) {
        link.href='../ligue-1-odds-api/'+(uk?'#uk':'#france');
        link.textContent=uk?'Check one UK bookmaker for all three prices →':'Vérifier les trois cotes chez un opérateur français →';
      }
    }
    if(!row) return;
    $('origin').textContent=$('status').textContent;
    $('name').textContent=row.title;
    $('key').textContent=key;
    $('count').textContent=String(row.event_count);
    $('unit').textContent=row.event_count===1?'event listed':'events listed';
    const info=setup(key);
    if(preview && info.preview) {
      preview.href=info.preview;
      preview.textContent='Check '+row.title+' prices by book ↗';
      $('price-step').hidden=false;
    }
    $('signup').href=info.signup;
    $('project').hidden=!info.project;
    if(info.project) $('project').href=info.project;
    else $('project').removeAttribute('href');
    $('prompt').textContent=info.prompt;
    $('signup').textContent=info.project?'Sign up with this project':'Create a ParlayAPI account';
    $('scope').textContent=info.project?'The builder opens a moneyline configuration. Edit the request before running it.':'This key has no preset in the six-sport builder. Confirm route support and coverage before using a keyed request.';
    if(key==='soccer_epl') $('scope').textContent='Check the home, away and draw selections on a soccer moneyline. A missing outcome leaves the set incomplete.';
  }
  function render(keep=false) {
    const hits=matches(rows,$('query').value);
    $('items').replaceChildren();
    $('items').scrollTop=0;
    for(const row of hits) {
      const b=document.createElement('button');
      b.type='button';
      b.dataset.key=row.key;
      const t=document.createElement('strong'),k=document.createElement('code');
      t.textContent=row.title;
      k.textContent=row.key;
      b.append(t,k);
      b.addEventListener('click',()=>{ $('missing').hidden=true; choose(row.key); });
      $('items').append(b);
    }
    $('summary').textContent=hits.length+' of '+rows.length+' sport keys';
    $('empty').hidden=hits.length>0 || mode==='loading' || mode==='error';
    $('empty').textContent=mode==='sample'?'No match in this short example. Load the public board to search the full response.':
      (rows.length?'No match in this response. Check the spelling or try a shorter name.':'The request succeeded and listed no sport keys.');
    $('missing').hidden=true;
    if(keep && selected && !hits.find(r=>r.key===selected)){
      $('missing').textContent='The new response does not list '+selected+'. Its count is unknown. Choose another key or reset the example.';
      $('missing').hidden=false;
      choose('');
      return;
    }
    const exact=hits.find(r=>r.key===$('query').value.trim().toLowerCase());
    // A partial query may have selected a different country's Premier League.
    // Keep a deliberate selection on refresh. Never substitute for a missing EPL.
    if(!exact && eplName(terms($('query').value)) && !(keep && selected)) {
      const epl=hits.find(r=>r.key==='soccer_epl');
      choose(epl ? epl.key : '');
      if(!epl && hits.length) {
        $('missing').textContent='This board does not list soccer_epl. Choose a different league below if intended.';
        $('missing').hidden=false;
      }
      return;
    }
    choose((exact || hits.find(r=>r.key===selected) || hits[0] || {}).key);
  }
  function useSample() {
    if(request) request.abort();
    request=null;
    $('load').disabled=false;
    rows=saved;
    mode='sample';
    $('query').value='';
    selected='basketball_nba';
    $('status').textContent='Saved example · 12 Dec 2026, 13:18 UTC';
    render();
  }
  async function load() {
    if(request) return;
    const token=new AbortController();
    request=token;
    const timer=setTimeout(()=>token.abort(),12000);
    $('load').disabled=true;
    const prior=selected;
    const priorQuery=$('query').value;
    mode='loading';
    rows=[];
    $('status').textContent='Requesting the public sports board…';
    render();
    try {
      const response=await fetch(endpoint,{credentials:'omit',referrerPolicy:'no-referrer',
        cache:'no-store',redirect:'error',signal:token.signal});
      if(request!==token) return;
      if(response.status!==200) throw Error(response.status===429?'limit':'http');
      const data=validate(await response.json());
      if(request!==token || token.signal.aborted) throw Error('expired');
      rows=data;
      mode='public';
      selected=priorQuery===$('query').value ? prior : '';
      $('status').textContent='Board received · '+new Date().toISOString().slice(0,19).replace('T',' ')+' UTC';
      render(true);
    } catch(e) {
      if(request!==token) return;
      mode='error';
      rows=[];
      $('status').textContent=e.message==='limit'?'Rate limited. Wait before trying again. Counts unknown.':
        'Could not verify this board. Counts unknown. Try the saved example.';
      render();
    } finally {
      clearTimeout(timer);
      if(request===token){request=null;$('load').disabled=false;}
    }
  }
  for(const id of buttons) $(id).addEventListener('click',async()=>{
    clearFeedback();
    const task=generation;
    const text=id==='copyKey'?selected:$('prompt').textContent;
    if(!selected) return;
    try {
      await navigator.clipboard.writeText(text);
      if(task===generation) $('feedback').textContent=id==='copyKey'?'Sport key copied.':'Prompt copied.';
    } catch {
      if(task!==generation) return;
      $('manual').hidden=false;
      $('manual').value=text;
      $('manual').select();
      $('feedback').textContent='Select and copy the text manually.';
    }
  });
  $('query').addEventListener('input',()=>render());
  $('load').addEventListener('click',load);
  $('reset').addEventListener('click',useSample);
  useSample();
  $('app').hidden=false;
  $('backup').hidden=true;
})();
