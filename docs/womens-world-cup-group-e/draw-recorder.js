(() => {
  const embedMode = new URLSearchParams(location.search).get('embed');
  if (embedMode === '1') return;
  if (embedMode === 'groups') {
    const frame = document.createElement('main');
    frame.className = 'draw-frame';
    frame.append(document.getElementById('draw-results'));
    document.body.replaceChildren(frame);
    return;
  }
  const embedded = embedMode === 'draw';
  const table = document.querySelector('.draw-slots');
  const positions = Array.from(table.tBodies[0].rows, row =>
    Array.from(row.cells).slice(1).map((cell, index) => ({
      group: row.cells[0].textContent.trim(),
      slot: cell.textContent.trim(),
      pot: index + 1,
    }))
  ).flat();
  const groups = [...new Set(positions.map(position => position.group))];
  const pt = document.documentElement.lang.toLowerCase().startsWith('pt');
  const editor = document.getElementById('draw-editor');
  const group = document.getElementById('draw-group');
  const entries = document.getElementById('draw-entries');
  const progress = document.getElementById('draw-progress');
  const storageNote = document.getElementById('draw-storage');
  const storagePrefix = 'parlay-field-notes.brazil-2027.';
  const values = new Map();
  let canStore = true;

  function showStorageNote() {
    if (embedded) {
      storageNote.textContent = pt
        ? 'As anotações ficam nesta página enquanto ela estiver aberta. Baixe o CSV antes de sair.'
        : 'Entries stay in this frame while it is open. Download the CSV before leaving.';
    } else if (canStore) {
      storageNote.textContent = pt
        ? 'Suas anotações ficam neste navegador. Baixe o CSV para guardar uma cópia.'
        : 'Your entries stay in this browser. Download the CSV to keep a separate copy.';
    } else {
      storageNote.textContent = pt
        ? 'O armazenamento local está indisponível. Baixe o CSV antes de sair.'
        : 'Browser storage is unavailable. Download the CSV before leaving.';
    }
  }

  function countEntries() {
    const count = [...values.values()].filter(value => value.trim()).length;
    progress.textContent = pt ? count + ' de 32 vagas preenchidas.' : count + ' of 32 positions filled.';
  }

  // Read the suggestions from the same localized pot lists readers can inspect without JavaScript.
  for (const pot of document.querySelectorAll('[data-draw-pot]')) {
    const list = document.createElement('datalist');
    list.id = 'draw-suggestions-' + pot.dataset.drawPot;
    for (const team of pot.querySelectorAll('li:not([data-host])')) {
      list.append(new Option(team.textContent));
    }
    editor.append(list);
  }

  function showGroup() {
    const slots = positions.filter(position => position.group === group.value)
      .sort((left, right) => left.slot.localeCompare(right.slot));
    entries.replaceChildren();
    for (const {slot, pot} of slots) {
      const label = document.createElement('label');
      label.textContent = slot + (pt ? ' · Pote ' : ' · Pot ') + pot;
      const input = document.createElement('input');
      input.type = 'text';
      input.maxLength = 100;
      input.autocomplete = 'off';
      input.dataset.slot = slot;
      input.value = values.get(slot) || '';
      input.readOnly = slot === 'A1';
      if (!input.readOnly) input.setAttribute('list', 'draw-suggestions-' + pot);
      label.append(input);
      entries.append(label);
    }
  }

  for (const name of groups) group.add(new Option(name, name));
  for (const {slot} of positions) {
    if (slot === 'A1') {
      values.set(slot, pt ? 'Brasil' : 'Brazil');
      continue;
    }
    if (embedded) continue;
    try {
      values.set(slot, localStorage.getItem(storagePrefix + slot) || '');
    } catch {
      canStore = false;
    }
  }

  entries.addEventListener('input', event => {
    const input = event.target;
    const slot = input.dataset.slot;
    if (!slot || slot === 'A1') return;
    values.set(slot, input.value);
    countEntries();
    if (embedded) return;
    try {
      if (input.value) localStorage.setItem(storagePrefix + slot, input.value);
      else localStorage.removeItem(storagePrefix + slot);
    } catch {
      canStore = false;
      showStorageNote();
    }
  });
  window.addEventListener('storage', event => {
    if (embedded || (event.key && !event.key.startsWith(storagePrefix))) return;
    for (const {slot} of positions) {
      if (slot === 'A1') continue;
      if (event.key === null || event.key === storagePrefix + slot) {
        const value = event.newValue || '';
        values.set(slot, value);
        const field = entries.querySelector('[data-slot="' + slot + '"]');
        if (field) field.value = value;
      }
    }
    countEntries();
  });

  function csvCell(value) {
    let text = String(value);
    if (/^\s*[=+@-]/.test(text) || /^[\t\r\n]/.test(text)) text = "'" + text;
    return '"' + text.replaceAll('"', '""') + '"';
  }
  document.getElementById('draw-export').addEventListener('click', () => {
    const header = pt ? ['Grupo', 'Vaga', 'Pote', 'Seleção ou chave'] : ['Group', 'Slot', 'Pot', 'Team or play-off path'];
    const rows = positions.slice().sort((a, b) => a.slot.localeCompare(b.slot))
      .map(({group, slot, pot}) => [group, slot, pot, values.get(slot) || '']);
    const csv = [header, ...rows].map(row => row.map(csvCell).join(',')).join('\r\n') + '\r\n';
    const href = URL.createObjectURL(new Blob(['\uFEFF', csv], {type:'text/csv;charset=utf-8'}));
    const link = document.createElement('a');
    link.href = href;
    link.download = pt ? 'brasil-2027-grupos.csv' : 'brazil-2027-groups.csv';
    document.body.append(link);
    link.click();
    link.remove();
    setTimeout(() => URL.revokeObjectURL(href), 1000);
  });
  group.addEventListener('change', showGroup);
  showGroup();
  countEntries();
  showStorageNote();
  editor.hidden = false;
  function openLinkedRecorder() {
    if (location.hash === '#draw-recorder' || location.hash === '#draw-pots') {
      document.getElementById('draw-recorder').open = true;
    }
    if (location.hash === '#draw-pots') document.getElementById('draw-pots').open = true;
  }
  if (embedded) {
    const frame = document.createElement('main');
    frame.className = 'draw-frame';
    const title = document.createElement('h1');
    title.textContent = pt ? 'Sorteio do Mundial Feminino 2027' : '2027 Women’s World Cup draw';
    const recorder = document.getElementById('draw-recorder');
    recorder.open = true;
    frame.append(title, recorder);
    document.body.replaceChildren(frame);
    window.scrollTo(0, 0);
  }
  window.addEventListener('hashchange', openLinkedRecorder);
  openLinkedRecorder();
})();
