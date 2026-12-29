#!/usr/bin/env python3
"""Zero-dependency SQLite runner for data-journalist and economist queries on open-home-datasets."""
import csv
import sqlite3
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
DATA = ROOT / "data"


def load_csv(conn: sqlite3.Connection, table: str, path: Path) -> int:
    with path.open(encoding="utf-8", newline="") as f:
        reader = csv.DictReader(f)
        cols = reader.fieldnames or []
        col_defs = ", ".join(f'"{c}" TEXT' for c in cols)
        conn.execute(f'CREATE TABLE "{table}" ({col_defs})')
        placeholders = ", ".join("?" for _ in cols)
        rows = [tuple(row[c] for c in cols) for row in reader]
        conn.executemany(f'INSERT INTO "{table}" VALUES ({placeholders})', rows)
        return len(rows)


def main() -> int:
    conn = sqlite3.connect(":memory:")
    counts = {
        "permits": load_csv(conn, "permits", DATA / "us_building_permits_2025_46_jurisdictions.csv"),
        "city_overlays": load_csv(conn, "city_overlays", DATA / "ohqs_v1_city_overlays.csv"),
        "gov_sources": load_csv(conn, "gov_sources", DATA / "ohqs_v1_gov_sources.csv"),
        "five_module_packs": load_csv(conn, "five_module_packs", DATA / "ohqs_v1_five_module_packs.csv"),
        "forms_catalog": load_csv(conn, "forms_catalog", DATA / "ohqs_v1_forms_catalog.csv"),
    }
    assert counts["permits"] == 46
    assert counts["city_overlays"] == 77
    assert counts["gov_sources"] == 372
    assert counts["five_module_packs"] == 173
    assert counts["forms_catalog"] == 175

    top_permits = conn.execute(
        """
        SELECT jurisdiction,
               CAST(single_family_units AS INTEGER) AS sf_units,
               CAST(permitted_units AS INTEGER) AS total_units
        FROM permits
        ORDER BY sf_units DESC
        LIMIT 5
        """
    ).fetchall()
    assert len(top_permits) == 5

    by_city = conn.execute(
        """
        SELECT state, city, COUNT(*) AS n
        FROM city_overlays
        GROUP BY state, city
        ORDER BY n DESC, state, city
        """
    ).fetchall()
    assert sum(row[2] for row in by_city) == 77

    lhp = conn.execute(
        "SELECT overlay_id, trade_slug FROM city_overlays WHERE city = 'Lighthouse Point' AND state = 'FL' ORDER BY overlay_id"
    ).fetchall()
    assert len(lhp) == 8

    top_gov = conn.execute(
        "SELECT pack_id, COUNT(*) AS n FROM gov_sources GROUP BY pack_id ORDER BY n DESC, pack_id LIMIT 5"
    ).fetchall()
    assert len(top_gov) == 5

    five_mod = conn.execute(
        "SELECT pack_id, CAST(variants_count AS INTEGER), CAST(site_measurements_count AS INTEGER) FROM five_module_packs ORDER BY pack_id"
    ).fetchall()
    assert len(five_mod) == 173

    print("Top 5 included jurisdictions by 2025 single-family permits (46-jurisdiction snapshot):", top_permits)
    print("Flagship city overlays by city (77 total across 45 states + DC):", by_city)
    print("Top 5 OHQS packs by .gov primary sources:", top_gov)
    print("SQLITE_QUERY_PACK_OK tables=5 rows_checked=843")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
