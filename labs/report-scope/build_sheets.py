"""Build a portable review desk and all of its worked Markdown worksheets."""
import argparse
import json
import re
import subprocess
import zipfile
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
DOCS = ROOT / "docs"
TARGET = DOCS / "downloads/report-review-sheets.zip"
SITE = "https://jacobiusmakes.github.io/parlayapi-notebooks/"
RENDER = """
const {roles,methods,render} = require('./docs/review-assets/review-core.js');
const cases = require('./docs/_data/report_cases.json');
const sheets = {};
for (const c of cases) {
  for (const role of Object.keys(roles)) {
    for (const method of Object.keys(methods)) {
      sheets['sheets/' + c.slug + '/' + role + '/' + method + '.md'] = render(c,role,method);
    }
  }
}
process.stdout.write(JSON.stringify(sheets));
"""


def offline_page():
    page = (DOCS / "report-review.html").read_text().split("---", 2)[2]
    page = page.replace("{{ page.title }}", "Sports data report review desk")
    page = page.replace("{{ page.description }}", "A portable sports data report review desk.")
    page = page.replace("{{ page.url | absolute_url }}", SITE + "report-review/")
    case_data = (DOCS / "_data/report_cases.json").read_text()
    page = page.replace("{{ site.data.report_cases | jsonify }}", case_data.replace("<", "\\u003c"))
    page = re.sub(r'<a class="bundle"[^>]*>[^<]*</a>', "", page)
    page = re.sub(r"{{ '/([^']*)' \| relative_url }}", lambda m: SITE + m[1], page)
    for name in ("review-core.js", "review-ui.js"):
        src = (DOCS / "review-assets" / name).read_text()
        marker = f'<script src="{SITE}review-assets/{name}"></script>'
        assert page.count(marker) == 1
        page = page.replace(marker, "<script>" + src + "</script>")
    return page


def contents():
    sheets = json.loads(subprocess.check_output(["node", "-e", RENDER], cwd=ROOT))
    assert len(sheets) == 1000
    sheets["index.html"] = offline_page()
    sheets["README.txt"] = (
        "Open index.html in a browser to use the review desk offline.\n"
        "Find worked Markdown files under sheets/<case>/<reviewer>/<worksheet>.md.\n"
        "Each example uses fictional records. Adapt the worksheet to your own evidence.\n"
        "External references open only if you follow a link.\n"
    )
    return {name: value.encode("utf-8") for name, value in sheets.items()}


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    files = contents()
    if args.check:
        with zipfile.ZipFile(TARGET) as archive:
            if set(archive.namelist()) != set(files) or any(archive.read(k) != v for k, v in files.items()):
                raise SystemExit("Rebuild the worksheet archive to match its source.")
        return
    with zipfile.ZipFile(TARGET, "w") as archive:
        for name, body in sorted(files.items()):
            info = zipfile.ZipInfo(name, (2026, 12, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            archive.writestr(info, body)


if __name__ == "__main__":
    main()
