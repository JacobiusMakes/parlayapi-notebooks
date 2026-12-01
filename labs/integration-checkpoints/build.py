"""Build the downloadable kit from the same cases and functions used in the browser."""
from pathlib import Path
import argparse
import io
import json
import subprocess
import zipfile

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
DEST = ROOT / "docs/downloads/integration-checkpoints.zip"


def assemble():
    entries = json.loads(subprocess.check_output(["node", str(HERE / "entries.cjs")]))
    entries["README.md"] = (HERE / "README.md").read_bytes()
    for name in ["LICENSE", "docs/checkpoint-assets/cases.json", "docs/checkpoint-assets/checkpoints.js",
                 "labs/integration-checkpoints/run.cjs", "labs/integration-checkpoints/test.cjs"]:
        entries[name] = (ROOT / name).read_bytes()
    output = io.BytesIO()
    with zipfile.ZipFile(output, "w") as archive:
        for name, contents in sorted(entries.items()):
            item = zipfile.ZipInfo(name, date_time=(2026, 1, 1, 0, 0, 0))
            item.create_system = 3
            item.external_attr = 0o100644 << 16
            archive.writestr(item, contents, compress_type=zipfile.ZIP_DEFLATED, compresslevel=9)
    return output.getvalue()


if __name__ == "__main__":
    parser = argparse.ArgumentParser()
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    data = assemble()
    if args.check:
        # Different supported zlib builds may encode equivalent data differently.
        with zipfile.ZipFile(io.BytesIO(data)) as expected, zipfile.ZipFile(DEST) as actual:
            assert actual.namelist() == expected.namelist()
            assert all(actual.read(path) == expected.read(path) for path in expected.namelist())
    else:
        DEST.write_bytes(data)
