"use strict";

(async function () {
  const el=id=>document.getElementById(id);
  const core=IntegrationCheckpoints;
  const selects=["scenario","variant","format","role"];
  try {
    const url=new URL("../checkpoint-assets/cases.json",window.location.href);
    const response=await fetch(url);
    if (!response.ok) throw new Error("Cases unavailable");
    const cases=await response.json();
    function options(element,items) {
      element.replaceChildren(...items.map(([id,name])=>new Option(name,id)));
    }
    options(el("scenario"),cases.map(c=>[c.id,c.title]));
    options(el("format"),core.formats);
    options(el("role"),core.roles.map(r=>[r.id,r.name]));
    function restore() {
      const params=new URLSearchParams(location.hash.slice(1));
      for (const key of selects) {
        const field=el(key);
        const value=params.get(key);
        field.value=[...field.options].some(o=>o.value===value) ? value : field.options[0].value;
      }
    }
    let current;
    function render() {
      const c=cases.find(item=>item.id===el("scenario").value);
      const role=core.roles.find(item=>item.id===el("role").value);
      const record=core.fixture(c,el("variant").value);
      const result=core.diagnose(c,record);
      current=core.sheet(c,role,el("format").value);
      el("task").textContent=c.task;
      el("record").textContent=JSON.stringify(record,null,2);
      el("outcome").textContent={passed:"Checkpoint passed",blocked:"Checkpoint blocked",unverified:"Evidence incomplete"}[result.state];
      el("detail").textContent=result.detail;
      el("limit").textContent=c.limit;
      el("assignment").textContent=current.assignment;
      el("sections").replaceChildren(...current.sections.flatMap(([label,body])=>{
        const dt=document.createElement("dt");dt.textContent=label;
        const dd=document.createElement("dd");dd.textContent=body;
        return [dt,dd];
      }));
    }
    const filename=()=>[el("scenario").value,el("role").value,el("format").value].join("-")+".md";
    for (const key of selects) el(key).addEventListener("change",()=>{
      const params=new URLSearchParams(selects.map(k=>[k,el(k).value]));
      history.replaceState(null,"","#"+params.toString());
      render();
    });
    window.addEventListener("hashchange",()=>{restore();render();});
    el("download").addEventListener("click",()=>{
      const url=URL.createObjectURL(new Blob([core.markdown(current)],{type:"text/markdown;charset=utf-8"}));
      const a=document.createElement("a");a.href=url;a.download=filename();a.click();
      setTimeout(()=>URL.revokeObjectURL(url),1000);
    });
    restore();render();el("workbench").disabled=false;el("status").hidden=true;
  } catch {
    el("status").textContent="The examples could not load. Download the offline kit to run the same checks.";
  }
})();
