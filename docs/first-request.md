---
layout: default
field_note_updated: "2026-12-04T00:14:00Z"
permalink: /first-request/
title: Your first sports odds request in Python
description: Run the free NBA preview, turn nested odds into a pandas DataFrame and rehearse a private account request in a five-minute captioned walkthrough.
---

# Your first sports odds request in Python

<a href="{{ '/es/cuotas-nba-python/' | relative_url }}" lang="es" hreflang="es">Leer la guía y ejecutar el cuaderno en español</a>.

Open the [basketball quickstart in Colab](https://colab.research.google.com/github/JacobiusMakes/parlayapi-notebooks/blob/main/01-quickstart.ipynb) and choose **Run all**. The Comets and Owls each have two fictional moneyline prices. South Book offers the better price on the Comets (−110), and North Book on the Owls (+105). Change North Book’s Comets price to −110 and rerun the two comparison cells to see both books tie.

The recording below uses the earlier two-row exercise and shows the public NBA sample returned on December 1, 2026. The private-account chapter uses a fixture.

<video id="lesson" tabindex="-1" controls playsinline preload="metadata" width="1280" height="720" aria-label="Your first sports odds request in Python, five-minute captioned walkthrough" poster="{{ '/first-request-assets/first-request-preview.jpg' | relative_url }}" style="max-width:100%;height:auto;display:block">
  <source src="{{ '/first-request-assets/first-request.mp4' | relative_url }}" type="video/mp4">
  <track kind="captions" srclang="en" label="English" src="{{ '/first-request-assets/first-request.vtt' | relative_url }}">
  <track kind="subtitles" srclang="es" label="Español" src="{{ '/first-request-assets/first-request.es.vtt' | relative_url }}">
  <a href="{{ '/first-request-assets/first-request.mp4' | relative_url }}">Download the walkthrough</a>.
</video>

[Watch on the ParlayAPI YouTube channel](https://www.youtube.com/watch?v=y-OUqORA8wo).

### Chapters

- <a href="?t=0#offline" data-seek="0">0:00 · Run the notebook offline</a>
- <a href="?t=60#demo" data-seek="60">1:00 · Make one public request</a>
- <a href="?t=120#response" data-seek="120">2:00 · Read the response</a>
- <a href="?t=180#private" data-seek="180">3:00 · Set up a private request</a>
- <a href="?t=240#save" data-seek="240">4:00 · Interpret and save</a>

[Open the public NBA response](https://parlay-api.com/v1/try/basketball_nba/odds) or [read the free-plan guide](https://parlay-api.com/free-sports-odds-api). When you are ready to test your own scope, [create a private API key](https://parlay-api.com/signup?utm_source=github_pages&utm_medium=developer_video&utm_campaign=notebook_setup&utm_content=first_request_video).

## Read a first CSV by bookmaker

[Open the fictional NBA report]({{ '/downloads/fictional-nba-moneylines.html' | relative_url }}). North supplied both team prices. South supplied the Owls price but has no Foxes price or market time in this file. Each bookmaker has its own row so you can see exactly which comparison is supported.

To make the same report from your local NBA export, [download the Python reader](https://github.com/JacobiusMakes/parlay-api-python/releases/download/nba-csv-report-v1/nba-csv-report.zip). Extract it beside your CSV and run:

```sh
python3 report.py odds.csv > nba-report.html
```

Open the HTML in your browser. A header-only file gives an empty report. Check the original export’s diagnostics for skipped observations.

## Transcript

<h3 id="offline">Run the notebook offline</h3>

**Open the quickstart**

Open the notebook linked below the player. In Colab, use your own private copy before you enter account credentials or keep any results. Leave the first configuration cell in offline mode and run the cells in order. This lets you check the table layout before making a request.

**Read the practice rows**

These teams, this book and both American prices are fictional. Each outcome gets its own row, and both rows refer to the same practice event. The notebook keeps the practice table separate from the DataFrame used for API observations. In offline mode that second table has zero rows.

**Keep the full quote identity**

When you flatten nested odds, carry the event and bookmaker into every market and outcome row. Otherwise, prices from different fixtures can appear comparable. A spread or total also needs its point. The two-way moneyline practice example has no threshold. Preserve the fields that were actually supplied.

<h3 id="demo">Make one public request</h3>

**Select the NBA demo**

Set the configuration to demo and select the NBA. Rerun the configuration cell, then the fetch cell. Polling and extra checks stay off. This uses the limited public preview. A more complete account integration can vary by sport, fixture, bookmaker, market, plan and observation time.

**Read the HTTP result**

The fetch cell made one public request on December 1, 2026. It checked the response status and the selected sport before using the events. The public route caps each response at five events. If you run the notebook later, your event count and listed quotes can change.

**Count what the sample returned**

Run the flattening cell on the response. Count rows separately from distinct book keys because the same bookmaker can contribute several outcomes across multiple events. These are totals for the recorded sample. An outcome row may have a missing price. Inspect a row before treating it as a usable quote.

<h3 id="response">Read the response</h3>

**Keep the clocks separate**

Read a market’s timestamp together with its bookmaker and event. Some responses provide a market clock, a book clock, both or neither. The notebook generates processed_at locally while flattening. A recent processing time gives you no evidence that an old price has changed.

**Inspect a usable moneyline**

For a price comparison, select moneyline rows with an identified event, bookmaker and outcome. This example uses the Comets row from the fictional input. A missing or invalid American price stays out of the comparison. Keep the original response for your private investigation if the result differs from what you expected.

**Compare within the same group**

The notebook compares matching outcome names within each event. Its illustrative outlier screen drops prices far above the group median in decimal units. That screen does not establish availability, execution or freshness. Inspect the source and available timestamps before using a comparison in a product.

<h3 id="private">Set up a private request</h3>

**Choose one account scope**

Use a private notebook copy. First check the current plan and route cost, then choose the sport and market you intend to evaluate. The first request in the revised notebook asks for one market. The account examples in this film use a test transport and a dummy credential.

**Enter the key at runtime**

The notebook prompts only when the selected account request needs the key. Supply your own key privately at runtime. Keep it out of cells, URLs and shared outputs. The fixture captured one fixed-host request. In your own run, starting this cell can use account credits. Response handling uses a timeout and disables redirects.

**Read the private rehearsal**

The test transport supplies the same fictional event so you can inspect the private request path without exposing customer data or using a real account. A real evaluation can return different data or no rows. Keep an explicit record of your sport, market, requested scope and observation time.

<h3 id="save">Interpret and save</h3>

**Distinguish empty from refused**

Both fixture runs leave the observation table empty. Only the successful HTTP 200 response establishes that the requested sample returned zero events. A 403 means access was refused. Check the account’s entitlement or remaining allowance before you decide whether another request is appropriate.

**Keep the export private**

CSV export is off by default. Enable it separately in a private copy after you have inspected the rows and confirmed which fields the report needs. The export cell writes a temporary file when there are observations to save. Keep private account output out of published notebooks and source control.

**Run the same exercise**

Start with the fictional example, run one public request and explain one row in your own words. Check which source clock you can actually see. If the sample fits your project, the linked documentation and account setup let you evaluate one deliberate private request. Save its scope and result for your team.

<script>
const lesson = document.getElementById("lesson");
const starts = new URLSearchParams(window.location.search).getAll("t");
function openRequestedTime() {
  if (starts.length !== 1 || !/^\d+$/.test(starts[0])) return;
  const seconds = Number(starts[0]);
  if (seconds < lesson.duration) lesson.currentTime = seconds;
}
if (lesson.readyState) openRequestedTime();
else lesson.addEventListener("loadedmetadata", openRequestedTime, { once: true });

document.querySelectorAll("[data-seek]").forEach(link => {
  link.addEventListener("click", event => {
    if (!lesson.readyState) return;
    event.preventDefault();
    window.history.replaceState(null, "", link.href);
    lesson.currentTime = Number(link.dataset.seek);
    lesson.scrollIntoView({ block: "center" });
    lesson.focus();
  });
});
</script>

<script type="application/ld+json">
{
  "@context": "https://schema.org",
  "@type": "VideoObject",
  "name": "Your first sports odds request in Python",
  "description": "A five-minute captioned lesson showing an offline fixture, a real public NBA request and a private-account rehearsal in the ParlayAPI quickstart notebook.",
  "thumbnailUrl": "https://jacobiusmakes.github.io/parlayapi-notebooks/first-request-assets/first-request-preview.jpg",
  "contentUrl": "https://jacobiusmakes.github.io/parlayapi-notebooks/first-request-assets/first-request.mp4",
  "uploadDate": "2026-12-01T18:13:10Z",
  "duration": "PT5M",
  "isFamilyFriendly": true,
  "inLanguage": "en",
  "creator": {
    "@type": "Organization",
    "name": "ParlayAPI",
    "url": "https://www.youtube.com/@ParlayAPIDev"
  },
  "hasPart": [
    {
      "@type": "Clip",
      "name": "Run the notebook offline",
      "startOffset": 0,
      "endOffset": 60,
      "url": "https://jacobiusmakes.github.io/parlayapi-notebooks/first-request/?t=0"
    },
    {
      "@type": "Clip",
      "name": "Make one public request",
      "startOffset": 60,
      "endOffset": 120,
      "url": "https://jacobiusmakes.github.io/parlayapi-notebooks/first-request/?t=60"
    },
    {
      "@type": "Clip",
      "name": "Read the response",
      "startOffset": 120,
      "endOffset": 180,
      "url": "https://jacobiusmakes.github.io/parlayapi-notebooks/first-request/?t=120"
    },
    {
      "@type": "Clip",
      "name": "Set up a private request",
      "startOffset": 180,
      "endOffset": 240,
      "url": "https://jacobiusmakes.github.io/parlayapi-notebooks/first-request/?t=180"
    },
    {
      "@type": "Clip",
      "name": "Interpret and save",
      "startOffset": 240,
      "endOffset": 300,
      "url": "https://jacobiusmakes.github.io/parlayapi-notebooks/first-request/?t=240"
    }
  ]
}
</script>

If the first call leaves a blank result, [identify the failed request or missing selection]({{ "/first-response-recovery/" | relative_url }}) with eight offline cases.

When your team returns to the project, [compare the original brief with this week's requirements]({{ '/downloads/first-week-review.html' | relative_url }}) and record whether the intended reader accepted the report.
