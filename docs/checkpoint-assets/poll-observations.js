(() => {
  const interval = document.getElementById("poll-interval");
  const observations = Array.from(document.querySelectorAll("#quote-trace tr[data-price]"), row => ({
    second: Number(row.dataset.second),
    price: row.dataset.price.replace("-", "−")
  }));
  const readings = document.getElementById("poll-readings");
  const summary = document.getElementById("poll-summary");
  function render() {
    const seconds = Number(interval.value);
    if (![2, 5, 10].includes(seconds)) return;
    const seen = new Set();
    const list = document.createDocumentFragment();
    let source = 0;
    let calls = 0;
    for (let at = 0; at < 20; at += seconds) {
      while (source + 1 < observations.length && observations[source + 1].second <= at) source++;
      const quote = observations[source];
      const item = document.createElement("li");
      item.textContent = `Poll at ${at} s saw ${quote.price} from ${quote.second} s.`;
      list.append(item);
      seen.add(quote.second);
      calls++;
    }
    readings.replaceChildren(list);
    summary.textContent = `${calls} calls observed ${seen.size} of ${observations.length} source rows.`;
  }
  render();
  interval.addEventListener("change", render);
  interval.disabled = false;
})();
