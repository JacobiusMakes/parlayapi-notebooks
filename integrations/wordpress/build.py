"""Build the installable plugin archive from its tracked source."""
from pathlib import Path
from zipfile import ZIP_DEFLATED, ZipFile, ZipInfo

here = Path(__file__).resolve().parent
plugin = here / "sports-copy-desk"
target = here.parents[1] / "docs/downloads/sports-copy-desk-1.0.0.zip"

with ZipFile(target, "w") as bundle:
    for filename in ("sports-copy-desk.php", "desk.js", "desk.css", "LICENSE", "readme.txt"):
        entry = ZipInfo(f"{plugin.name}/{filename}", (2026, 1, 1, 0, 0, 0))
        entry.external_attr = 0o100644 << 16
        bundle.writestr(entry, (plugin / filename).read_bytes(), compress_type=ZIP_DEFLATED)
