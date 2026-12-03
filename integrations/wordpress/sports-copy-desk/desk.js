(() => {
  'use strict';

  function utcSeconds(text) {
    if (!/^\d{4}-\d{2}-\d{2}T\d{2}:\d{2}:\d{2}Z$/.test(text)) return null;
    const ms = Date.parse(text);
    if (!Number.isFinite(ms) || new Date(ms).toISOString().replace('.000Z', 'Z') !== text) return null;
    return ms / 1000;
  }

  function secondsText(value) {
    return value + (value === 1 ? ' second' : ' seconds');
  }

  function check(brief, quote) {
    const hold = detail => ({status: 'Hold the quote', detail});
    for (const [key, label] of [['event', 'source event ID'], ['team', 'team to win'], ['book', 'bookmaker']]) {
      if (!brief[key] || !quote[key]) return hold('Fill in the ' + label + ' on both records.');
      if (brief[key] !== quote[key]) return hold('The ' + label + ' differs between the assignment and the quote.');
    }
    if (!/^[+-][1-9]\d{2,}$/.test(quote.price) || !Number.isSafeInteger(Number(quote.price))) {
      return hold('Enter a signed American price such as −110 (type -110) or +125.');
    }
    const updated = utcSeconds(quote.updated), received = utcSeconds(quote.received), deadline = utcSeconds(brief.deadline);
    if (updated === null) return hold('The market update needs a valid UTC timestamp. Receipt time alone cannot establish quote age.');
    if (received === null) return hold('The desk receipt needs a valid UTC timestamp.');
    if (deadline === null) return hold('The copy deadline needs a valid UTC timestamp.');
    if (updated > received) return hold('The market update is later than the recorded receipt. Check the two clocks.');
    if (received > deadline) return hold('This record reached the desk ' + secondsText(received - deadline) + ' after the deadline.');
    return {status: 'Matched by the deadline', detail: quote.team + ' at ' + quote.book + ': ' + quote.price +
      '. At deadline, the market timestamp was ' + secondsText(deadline - updated) + ' old. The desk had the record for ' +
      secondsText(deadline - received) + '. This check covers the supplied record only.'};
  }

  const brief = {event:'harbor-0041', team:'Metro Owls', book:'Example Book A', deadline:'2026-01-12T20:00:00Z'};
  const quote = {event:brief.event, team:brief.team, book:brief.book, price:'-110', updated:'2026-01-12T19:59:30Z', received:'2026-01-12T19:59:55Z'};
  const cases = {match:{}, rematch:{event:'harbor-0042'}, late:{received:'2026-01-12T20:00:09Z'}, clock:{updated:''}};

  if (typeof module === 'object' && module.exports) module.exports = {check, utcSeconds, brief, quote, cases};
  if (typeof document === 'undefined') return;
  const editor = document.getElementById('scd-edit');
  if (!editor) return;
  const selector = document.getElementById('scd-case');
  const fields = (prefix, sample) => Object.fromEntries(Object.keys(sample).map(key => [key, document.getElementById('scd-' + prefix + '-' + key)]));
  const briefFields = fields('brief', brief), quoteFields = fields('quote', quote);
  const read = group => Object.fromEntries(Object.entries(group).map(([key, input]) => [key, input.value.trim()]));

  function render() {
    const result = check(read(briefFields), read(quoteFields));
    document.getElementById('scd-status').textContent = result.status;
    document.getElementById('scd-detail').textContent = result.detail;
  }
  function loadCase() {
    const example = {...quote, ...cases[selector.value]};
    for (const [key, input] of Object.entries(briefFields)) input.value = brief[key];
    for (const [key, input] of Object.entries(quoteFields)) input.value = example[key];
    render();
  }
  selector.addEventListener('change',loadCase);
  document.getElementById('scd-reset').addEventListener('click',loadCase);
  editor.addEventListener('input',render);
  loadCase();
  editor.hidden = false;
})();
