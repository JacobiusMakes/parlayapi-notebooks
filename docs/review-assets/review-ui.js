"use strict";
(function () {
  const el = id => document.getElementById(id);
  const notice = el("notice");
  const output = el("output");
  const cases = JSON.parse(el("cases").textContent);
  if (!window.ReportScope) {
    notice.textContent = "The review sheet could not load. The practice examples are linked below.";
    return;
  }
  const {roles, methods, render} = window.ReportScope;
  function option(select, value, name) {
    const o = document.createElement("option");
    o.value = value;
    o.textContent = name;
    select.append(o);
  }
  for (const c of cases) option(el("task"), c.slug, c.title);
  for (const [id, title] of Object.entries(roles)) option(el("role"), id, title);
  for (const [id, title] of Object.entries(methods)) option(el("method"), id, title);

  function inline(parent, line) {
    for (const part of line.split(/(`[^`]+`|\*\*[^*]+\*\*)/)) {
      let node;
      if (part.startsWith("`") && part.endsWith("`")) {
        node = document.createElement("code");
        node.textContent = part.slice(1,-1);
      } else if (part.startsWith("**") && part.endsWith("**")) {
        node = document.createElement("strong");
        node.textContent = part.slice(2,-2);
      } else {
        node = document.createTextNode(part);
      }
      parent.append(node);
    }
  }
  function display(markdown) {
    const fragment = document.createDocumentFragment();
    const lines = markdown.split("\n");
    let i = 0;
    while (i < lines.length) {
      const line = lines[i++];
      if (!line) continue;
      if (line === "```json") {
        const pre = document.createElement("pre");
        const rows = [];
        while (i < lines.length && lines[i] !== "```") rows.push(lines[i++]);
        i++;
        pre.textContent = rows.join("\n");
        fragment.append(pre);
      } else if (line.startsWith("| ")) {
        const wrap = document.createElement("div");
        wrap.className = "table-wrap";
        const table = document.createElement("table");
        const rows = [line];
        while (i < lines.length && lines[i].startsWith("| ")) rows.push(lines[i++]);
        rows.forEach((row,index) => {
          if (/^\|[ |:-]+\|$/.test(row)) return;
          const tr = table.insertRow();
          for (const value of row.slice(1,-1).split("|")) {
            const cell = document.createElement(index === 0 ? "th" : "td");
            if (index === 0) cell.scope = "col";
            inline(cell,value.trim());
            tr.append(cell);
          }
        });
        wrap.append(table);
        fragment.append(wrap);
      } else {
        const heading = /^(#{1,3}) (.*)$/.exec(line);
        const node = document.createElement(heading ? (heading[1].length === 1 ? "h2" : "h3") : "p");
        inline(node,heading ? heading[2] : line);
        fragment.append(node);
      }
    }
    output.replaceChildren(fragment);
  }
  function selection() {
    return {task: el("task").value,role: el("role").value,method: el("method").value};
  }
  function currentMarkdown(s) {
    return render(cases.find(c => c.slug === s.task), s.role, s.method);
  }
  function refresh() {
    const s = selection();
    display(currentMarkdown(s));
    el("permalink").href = "#" + new URLSearchParams(s).toString();
    notice.textContent = "Sheet ready.";
  }
  function restore() {
    const params = new URLSearchParams(location.hash.slice(1));
    for (const name of ["task","role","method"]) {
      const select = el(name);
      const value = params.get(name);
      select.value = [...select.options].some(o => o.value === value) ? value : select.options[0].value;
    }
    refresh();
  }
  el("controls").addEventListener("change", () => {
    history.replaceState(null,"","#" + new URLSearchParams(selection()).toString());
    refresh();
  });
  window.addEventListener("hashchange", restore);
  el("download").addEventListener("click", () => {
    const s = selection();
    const blob = new Blob([currentMarkdown(s)], {type:"text/markdown;charset=utf-8"});
    const objectUrl = URL.createObjectURL(blob);
    const anchor = document.createElement("a");
    anchor.href = objectUrl;
    anchor.download = [s.task,s.role,s.method].join("-") + ".md";
    document.body.append(anchor);
    anchor.click();
    anchor.remove();
    setTimeout(() => URL.revokeObjectURL(objectUrl), 1000);
    notice.textContent = "Review sheet downloaded.";
  });
  restore();
  el("controls").disabled = false;
  el("download").disabled = false;
  el("permalink").hidden = false;
})();
