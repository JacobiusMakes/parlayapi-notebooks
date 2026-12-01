/* The same renderer powers the online desk and the offline download. */
"use strict";
(function (root) {
  const roles = {
    builder: "Report builder",
    analyst: "Reviewing analyst",
    writer: "Documentation author",
    owner: "Project owner"
  };
  const methods = {
    card: "Requirement card",
    matrix: "Record comparison",
    fields: "Field relationships",
    examples: "Accepted and unmet examples",
    packet: "Reproduction packet",
    questions: "Scope questions",
    timeline: "Decision timeline",
    rubric: "Acceptance rubric",
    lesson: "Independent practice",
    handoff: "Evaluation handoff"
  };
  const raw = value => JSON.stringify(value);
  const code = value => "`" + value + "`";
  const fieldText = (c, value) => code(c.field) + " = " + code(raw(value));
  function records(c) {
    return [
      {decision: "Use", fields: c.record, why: c.reason.use},
      {decision: "Reject", fields: {...c.record, [c.field]: c.contrary}, why: c.reason.reject},
      {decision: "Hold", fields: {...c.record, [c.field]: null}, why: c.reason.hold}
    ];
  }
  function roleInstructions(c, role) {
    const expected = fieldText(c, c.record[c.field]);
    const recipes = {
      builder: [
        "Output contract",
        "Keep the following brief attached to the export: " + c.task,
        "Accept the reference record only inside that scope. At " + expected + ", the example satisfies this requirement.",
        "Keep a conflicting row out of the export. For an unresolved row, carry the missing field and this verification request: " + c.verification
      ],
      analyst: [
        "Review decision",
        "Read the brief before opening the candidate. Identify the evidence in " + code(c.field) + ".",
        "Reason to reject the conflicting record: " + c.reason.reject,
        "Reason to hold the unresolved record: " + c.reason.hold,
        "Record the decision and the observed value. Preserve an unknown as unknown."
      ],
      writer: [
        "Reader-facing explanation",
        "Introduce " + c.field_label.toLowerCase() + " and show readers where to find it: " + expected + ".",
        "Worked caption: " + c.reason.use + " Contrast it with the unresolved example: " + c.reason.hold,
        "Point the reader to the named field and explain what additional evidence would settle the question. " + c.verification
      ],
      owner: [
        "Smallest next evaluation",
        "Decide whether the team has enough evidence before " + c.decision_boundary + ".",
        "Acceptance evidence: " + expected + ". " + c.reason.use,
        "One bounded request for the unresolved case: " + c.verification,
        "Record who confirmed the evidence and when before accepting a real deliverable."
      ]
    };
    return recipes[role];
  }
  function render(c, role, method) {
    if (!Object.hasOwn(roles, role) || !Object.hasOwn(methods, method)) throw new Error("Unknown review selection");
    const r = records(c);
    const field = code(c.field);
    const good = fieldText(c, c.record[c.field]);
    const bad = fieldText(c, c.contrary);
    const missing = fieldText(c, null);
    const scope = Object.entries(c.record).filter(([key]) => key !== c.field).map(([key, value]) => code(key) + " = " + code(raw(value))).join(", ");
    const block = object => ["```json", JSON.stringify(object, null, 2), "```"].join("\n");
    const lines = {
      card: () => ["Required report: " + c.task, "Fields held in scope: " + scope, "Required evidence in this example: " + good, "Missing-field specimen: " + missing + ". " + c.reason.hold, "Evidence request: " + c.verification],
      matrix: () => ["| Candidate | " + c.field_label + " | Decision | Evidence |", "| --- | --- | --- | --- |", ...r.map((x,i) => "| " + (i+1) + " | " + code(raw(x.fields[c.field])) + " | " + x.decision + " | " + x.why + " |"), "Shared fields: " + scope],
      fields: () => ["1. Start with the task: " + c.task, "2. Keep these record identifiers and contextual fields: " + scope, "3. Inspect " + field + " (" + c.field_label.toLowerCase() + "). In the matched example it contains " + code(raw(c.record[c.field])) + ".", "4. Read the evidence in context: " + c.reason.use, "5. If that field is absent, stop at this unresolved link: " + c.reason.hold],
      examples: () => r.flatMap(x => ["### " + x.decision, block(x.fields), x.why]),
      packet: () => ["Replay these three independent specimens against the same brief.", block({task: c.task, records: r.map((x,i) => ({id: i+1, fields: x.fields}))}), "Expected findings:", ...r.map((x,i) => (i+1) + ". " + x.decision + ". " + x.why), "All observations in this packet are fictional. Replay requires no feed or account."],
      questions: () => ["| Question | Matched | Conflicting | Unresolved |", "| --- | --- | --- | --- |", "| What does " + field + " contain? | " + code(raw(c.record[c.field])) + " | " + code(raw(c.contrary)) + " | Unknown |", "| What can the report say? | " + c.reason.use + " | " + c.reason.reject + " | " + c.reason.hold + " |", "Which missing observation would change the decision? " + c.verification],
      timeline: () => ["This is a fictional sequence for reviewing the report. It does not assert when a provider actually emitted a quote.", "1. Before the decision, the reviewer receives a row with " + missing + ". " + c.reason.hold, "2. Decision boundary: " + c.decision_boundary + ". The unresolved row is held at that moment.", "3. In a later verification, the field is supplied as " + good + ". " + c.reason.use + " Date the revised conclusion separately.", "4. If the later value is " + bad + ", reject instead. " + c.reason.reject],
      rubric: () => ["- PASS when the supplied evidence supports the declared scope. Matched example: " + good + ". " + c.reason.use, "- FAIL when the supplied evidence contradicts that scope. Counterexample: " + bad + ". " + c.reason.reject, "- UNKNOWN when a required fact is missing. " + missing + ". " + c.reason.hold, "Resolution for UNKNOWN: " + c.verification],
      lesson: () => ["Classify these fictional observations independently. Choose use, reject or hold and name the field supporting each decision.", block([r[2].fields,r[0].fields,r[1].fields]), "### Answer key and text explanation", "1. Hold. " + c.reason.hold, "2. Use. " + c.reason.use, "3. Reject. " + c.reason.reject, "Text equivalent: all three records share " + scope + ". Only " + field + " changes."],
      handoff: () => ["Requested output: " + c.task, "Required evidence: " + good + ". " + c.reason.use, "Known conflicting evidence: " + bad + ". " + c.reason.reject, "Open verification: " + c.verification, "Decision due before " + c.decision_boundary + ".", "Reviewer: [name or role]", "Evidence or local reference: [fill in during evaluation]", "Decision and date: [use, reject or hold]"]
    };
    const [roleTitle, ...directions] = roleInstructions(c, role);
    const intro = ["# " + c.title, "**" + roles[role] + " · " + methods[method] + "**", "Fictional teaching example. Field names are illustrative.", "## Reporting brief", c.task, "## " + methods[method]];
    const parts = lines[method]();
    const body = method === "matrix" || method === "questions" ? parts.join("\n") : parts.join("\n\n");
    return [...intro, body, "## " + roleTitle, ...directions].join("\n\n") + "\n";
  }
  const api = {roles, methods, render};
  if (typeof module === "object" && module.exports) module.exports = api;
  else root.ReportScope = api;
})(typeof globalThis === "object" ? globalThis : this);
