"""Rebuild the newsroom downloads, or verify them with --check (Python 3.9+)."""
import argparse
import csv
import io
import json
from pathlib import Path
import struct
import zipfile
import zlib
from xml.sax.saxutils import escape

ROOT = Path(__file__).resolve().parents[1]
CATALOG = ROOT / "docs/_data/press_graphics.json"
OUTPUT = ROOT / "docs/media-kit/graphics"
SITE = "https://jacobiusmakes.github.io/parlayapi-notebooks"


def add_caption(source, item):
    if source[:16] != b"\x89PNG\r\n\x1a\n\x00\x00\x00\rIHDR" or b"XML:com.adobe.xmp\x00" in source:
        raise ValueError(f"Expected an original PNG without an XMP packet: {item['source']}")
    def alt(field):
        return f'<rdf:Alt><rdf:li xml:lang="x-default">{escape(item[field])}</rdf:li></rdf:Alt>'

    license_fields = ""
    if item.get("license_url"):
        license_fields = (f'<dc:rights>{alt("license")}</dc:rights>'
                          f'<xmpRights:WebStatement>{escape(item["license_url"])}</xmpRights:WebStatement>')
    xml = f'''<x:xmpmeta xmlns:x="adobe:ns:meta/"><rdf:RDF xmlns:rdf="http://www.w3.org/1999/02/22-rdf-syntax-ns#">
<rdf:Description rdf:about="" xmlns:dc="http://purl.org/dc/elements/1.1/" xmlns:photoshop="http://ns.adobe.com/photoshop/1.0/" xmlns:xmpRights="http://ns.adobe.com/xap/1.0/rights/">
<dc:title>{alt("title")}</dc:title><dc:description>{alt("caption")}</dc:description>
<dc:creator><rdf:Seq><rdf:li>ParlayAPI</rdf:li></rdf:Seq></dc:creator>
<dc:language><rdf:Bag><rdf:li>{escape(item["lang"])}</rdf:li></rdf:Bag></dc:language>
<dc:source>{escape(SITE + item["story"])}</dc:source><photoshop:Credit>{escape(item["credit"])}</photoshop:Credit>
{license_fields}</rdf:Description></rdf:RDF></x:xmpmeta>'''
    # Uncompressed UTF-8 XMP, inserted after IHDR. All original PNG chunks remain intact.
    data = b"XML:com.adobe.xmp\x00\x00\x00\x00\x00" + xml.encode("utf-8")
    chunk = b"iTXt" + data
    return source[:33] + struct.pack(">I", len(data)) + chunk + struct.pack(">I", zlib.crc32(chunk)) + source[33:]


def build(check):
    items = json.loads(CATALOG.read_text(encoding="utf-8"))
    files = {}
    captions = io.StringIO(newline="")
    writer = csv.writer(captions, lineterminator="\n")
    writer.writerow(["file", "language", "title", "caption", "credit", "source_page", "graphic_license", "license_url"])
    for item in items:
        source = (ROOT / item["source"]).read_bytes()
        image = add_caption(source, item)
        item["width"], item["height"] = struct.unpack_from(">II", source, 16)
        item["bytes"] = len(image)
        files[item["name"]] = image
        writer.writerow([item["name"], item["lang"], item["title"], item["caption"], item["credit"],
                         SITE + item["story"], item.get("license", ""), item.get("license_url", "")])
    files["captions.csv"] = captions.getvalue().encode("utf-8-sig")
    archive = io.BytesIO()
    with zipfile.ZipFile(archive, "w") as bundle:
        for name, data in files.items():
            bundle.writestr(zipfile.ZipInfo(name), data)
    files["sports-graphics.zip"] = archive.getvalue()
    outputs = {OUTPUT / name: data for name, data in files.items()}
    outputs[CATALOG] = (json.dumps(items, indent=2, ensure_ascii=False) + "\n").encode()
    for path, data in outputs.items():
        if check:
            if path.read_bytes() != data:
                raise SystemExit(f"Out of date: {path.relative_to(ROOT)}")
        else:
            path.parent.mkdir(parents=True, exist_ok=True)
            path.write_bytes(data)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true")
    build(parser.parse_args().check)
