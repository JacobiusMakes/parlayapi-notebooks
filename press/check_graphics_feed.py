"""Check the chart attachments in a built Field Notes Atom feed."""
import json
from pathlib import Path
import sys
import xml.etree.ElementTree as ET

from build_graphics import CATALOG, OUTPUT, SITE

NS = {"a": "http://www.w3.org/2005/Atom", "m": "http://search.yahoo.com/mrss/"}


def check(feed_path):
    entries = ET.parse(feed_path).getroot().findall("a:entry", NS)
    if not entries:
        raise ValueError("The built Atom feed has no entries.")
    catalog = json.loads(CATALOG.read_text(encoding="utf-8"))
    for entry in entries:
        url = entry.findtext("a:id", namespaces=NS)
        graphics = [g for g in catalog if SITE + g["story"] == url]
        if not graphics:
            continue  # This publication may carry other types of attachments in future.
        links = entry.findall("a:link", NS)
        primary = [g for g in graphics if g["primary"]]
        assert len(primary) == 1, url
        actual = entry.findall(".//m:content", NS)
        assert len(actual) == len(graphics), url
        for graphic in graphics:
            target = SITE + "/media-kit/graphics/" + graphic["name"]
            rel = "enclosure" if graphic["primary"] else "related"
            link, = [x for x in links if x.get("href") == target and x.get("rel") == rel]
            assert link.get("type") == "image/png" and link.get("hreflang") == graphic["lang"], target
            content, = [x for x in actual if x.get("url") == target]
            length = str((OUTPUT / graphic["name"]).stat().st_size)
            assert content.get("fileSize") == length and content.get("type") == "image/png", target
            if graphic["primary"]:
                assert link.get("length") == length, target
            assert (content.get("width"), content.get("height")) == (str(graphic["width"]), str(graphic["height"])), target
            assert content.get("lang") == graphic["lang"], target
            assert content.findtext("m:credit", namespaces=NS) == graphic["credit"], target
            assert content.findtext("m:description", namespaces=NS) == graphic["caption"], target
            license_node = content.find("m:license", NS)
            assert (license_node.get("href") if license_node is not None else None) == graphic.get("license_url"), target


if __name__ == "__main__":
    check(Path(sys.argv[1]))
