"""Rebuild the public Parquet table from the sibling World Cup SQLite snapshot."""
import sqlite3
from datetime import date
from pathlib import Path

import duckdb

LAB = Path(__file__).resolve().parent
OUTPUT = LAB.parents[1] / "docs/downloads/world-cup-matches.parquet"
SORTED_ROWS = "SELECT * FROM matches ORDER BY tournament, source_row"

def build():
    with sqlite3.connect(f"file:{LAB / 'worldcup.db'}?mode=ro", uri=True) as source:
        rows = [(year, row, date.fromisoformat(day), *rest)
                for year, row, day, *rest in source.execute(SORTED_ROWS)]

    with duckdb.connect() as db:
        db.execute("""
            CREATE TABLE matches (
                tournament SMALLINT, source_row SMALLINT, match_date DATE,
                stage VARCHAR, group_name VARCHAR, team1 VARCHAR, team2 VARCHAR,
                regulation1 SMALLINT, regulation2 SMALLINT, extra_time1 SMALLINT,
                extra_time2 SMALLINT, shootout1 SMALLINT, shootout2 SMALLINT,
                decision VARCHAR, winner VARCHAR
            )
        """)
        db.executemany("INSERT INTO matches VALUES (?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?, ?)", rows)
        db.table("matches").order("tournament, source_row").write_parquet(str(OUTPUT))
        restored = db.read_parquet(str(OUTPUT)).order("tournament, source_row").fetchall()
        if restored != rows:
            raise ValueError("The Parquet round trip changed a match record")

if __name__ == "__main__":
    build()
