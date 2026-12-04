import csv
import hashlib
import io
import json
import sqlite3
import unittest
from contextlib import closing
from pathlib import Path


class CroissantTests(unittest.TestCase):
    def test_descriptor_matches_the_published_edition(self):
        lab = Path(__file__).resolve().parent
        downloads = lab.parents[1] / "docs" / "downloads"
        metadata = json.loads((downloads / "world-cup-matches.croissant.json").read_text())
        table, = metadata["recordSet"]
        schema = json.loads((lab / "datapackage.json").read_text())["resources"][0]["schema"]
        types = {"integer": "sc:Integer", "string": "sc:Text", "date": "sc:Date"}

        self.assertEqual(table["@id"], "matches")
        self.assertEqual([key["@id"] for key in table["key"]],
                         ["matches/tournament", "matches/source_row"])
        self.assertEqual(len(table["field"]), len(schema["fields"]))
        for field, column in zip(table["field"], schema["fields"]):
            self.assertEqual(field["@id"], "matches/" + column["name"])
            self.assertEqual(field["dataType"], types[column["type"]])
            self.assertEqual(field["source"]["fileObject"]["@id"], "matches.csv")
            self.assertEqual(field["source"]["extract"]["column"], column["name"])

        csv_text = io.StringIO(newline="")
        with closing(sqlite3.connect((lab / "worldcup.db").as_uri() + "?mode=ro", uri=True)) as db:
            rows = db.execute("SELECT * FROM matches ORDER BY tournament, source_row")
            writer = csv.writer(csv_text, lineterminator="\n")
            writer.writerow([column[0] for column in rows.description])
            writer.writerows(rows)

        files = {"matches.csv": csv_text.getvalue().encode("utf-8"),
                 "world-cup-matches.parquet": (downloads / "world-cup-matches.parquet").read_bytes()}
        self.assertCountEqual([item["@id"] for item in metadata["distribution"]], files)
        for item in metadata["distribution"]:
            contents = files[item["@id"]]
            self.assertEqual(item["contentSize"], f"{len(contents)} B")
            self.assertEqual(item["sha256"], hashlib.sha256(contents).hexdigest())
