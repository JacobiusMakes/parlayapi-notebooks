---
layout: default
title: Can this sports-data row go in your report?
permalink: /report-scope-practice/
description: Practice 25 sports-data reporting decisions with 75 fictional records. Check event identity, market definitions, missing prices and timestamps with an offline answer key.
---

# Can this sports-data row go in your report?

A price can look plausible and still belong to the wrong game. Start with the report you promised, then decide whether the evidence supports it. These 25 fictional exercises cover fixture identity, market rules, timing and reporting. All field names are illustrative.

[Download the 75-record practice packet]({{ "/downloads/report-scope-practice.zip" | relative_url }}). It includes a blank answer sheet, a Python grader that runs offline and an answer key. For a blind review, start with the packet. The examples below show the reference decision for each variation.

[Build a review sheet for your role]({{ "/report-review/" | relative_url }}). Choose a case, compare its records and download the matching rubric, diagram or handoff.

{% assign sections = site.data.report_cases | group_by: "section" %}
{% for section in sections %}
## {{ section.name }}

{% for c in section.items %}
### {{ c.title }}

{{ c.task }}

<details id="{{ c.slug }}"><summary>Inspect the evidence and decisions</summary>
<pre><code>{{ c.record | jsonify | escape }}</code></pre>
<p><strong>Use this record.</strong> {{ c.reason.use | escape }}</p>
<p>If <code>{{ c.field | escape }}</code> is <code>{{ c.contrary | jsonify | escape }}</code>, <strong>reject</strong> the record for this task. {{ c.reason.reject | escape }}</p>
<p>If <code>{{ c.field | escape }}</code> is missing, <strong>hold</strong> the decision. {{ c.reason.hold | escape }}</p>
</details>

{% endfor %}
{% endfor %}

When you can name the required fields, [try a synthetic player-points response](https://parlay-api.com/v1/sandbox/sports/basketball_nba/props?markets=player_points). To check a real selection for your project, [set up your own API account](https://parlay-api.com/signup?utm_source=field_guide&utm_medium=practice_packet&utm_campaign=report_scope_practice).
