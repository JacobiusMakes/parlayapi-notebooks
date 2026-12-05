(() => {
  const form = document.querySelector("#filters");
  const search = document.querySelector("#search");
  const result = document.querySelector("#result");
  const status = document.querySelector("#matches");
  const rows = Array.from(document.querySelectorAll("#games tbody tr")).map(row => {
    const cells = Array.from(row.cells, cell => cell.textContent.trim());
    return {
      row,
      searchText: cells.slice(0, 5).join(" ").toLowerCase(),
      zero: cells[5].startsWith("0/"),
      blocked: Number(cells[7]) > 0
    };
  });
  function filter() {
    const terms = search.value.trim().toLowerCase().split(/\s+/).filter(Boolean);
    let matches = 0;
    for (const item of rows) {
      const eligible = result.value === "all" || item[result.value] === true;
      const show = eligible && terms.every(term => item.searchText.includes(term));
      item.row.hidden = !show;
      if (show) matches++;
    }
    status.textContent = matches + " / " + rows.length;
    document.querySelector("#no-matches").hidden = matches !== 0;
  }
  search.addEventListener("input", filter);
  result.addEventListener("change", filter);
  filter();
  form.hidden = false;
})();
