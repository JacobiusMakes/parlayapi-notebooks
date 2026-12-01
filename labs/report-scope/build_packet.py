"""Build the public teaching packet from the examples also displayed by Jekyll."""
import argparse
import io
import json
import random
import zipfile
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
TARGET = ROOT / "docs/downloads/report-scope-practice.zip"


def encode(value):
    return (json.dumps(value, indent=2, ensure_ascii=False) + "\n").encode()


def build(cases):
    prompts = []
    key = {}
    blank = {}
    randomizer = random.Random(1872)
    for case in cases:
        evidence = case["record"]
        field = case["field"]
        assert field in evidence and evidence[field] != case["contrary"]
        alternatives = [
            ("use", evidence),
            ("reject", {**evidence, field: case["contrary"]}),
            ("hold", {**evidence, field: None}),
        ]
        randomizer.shuffle(alternatives)
        records = []
        for number, (decision, record) in enumerate(alternatives, start=1):
            record_id = f"{case['slug']}-{number}"
            assert record_id not in key
            key[record_id] = {"decision": decision, "why": case["reason"][decision]}
            blank[record_id] = ""
            records.append({"id": record_id, "fields": record})
        prompts.append({"case": case["slug"], "task": case["task"], "records": records})
    files = {"cases.json": encode(prompts), "answer-key.json": encode(key), "my-answers.json": encode(blank)}
    for name in ("grade.py", "README.md"):
        files[name] = (HERE / name).read_bytes()
    buf = io.BytesIO()
    with zipfile.ZipFile(buf, "w") as z:
        for name, data in sorted(files.items()):
            info = zipfile.ZipInfo(name, date_time=(2026, 12, 1, 0, 0, 0))
            info.compress_type = zipfile.ZIP_DEFLATED
            info.external_attr = 0o644 << 16
            z.writestr(info, data)
    return buf.getvalue()


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    source = ROOT / "docs/_data/report_cases.json"
    data = build(json.loads(source.read_text()))
    if args.check:
        if TARGET.read_bytes() != data:
            raise SystemExit("The download differs from its source. Regenerate the packet.")
    else:
        TARGET.write_bytes(data)
