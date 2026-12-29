# Data-Journalist & Economist Query Pack

Ready-to-run **DuckDB SQL**, **SQLite**, and **Python (`pandas` / stdlib)** queries for slicing `instabids/open-home-datasets` (`v1.21.0`) in seconds — zero API keys, zero PII, zero invented prices.

## 1-Line DuckDB Queries (Zero Download)

Slice the 77 published flagship municipal permit overlays across 45 states + DC directly from GitHub:

```bash
duckdb -c "SELECT state, city, COUNT(*) AS overlays FROM read_csv_auto('https://raw.githubusercontent.com/instabids/open-home-datasets/main/data/ohqs_v1_city_overlays.csv') GROUP BY 1, 2 ORDER BY 3 DESC;"
```

Rank the top 10 included U.S. jurisdictions by 2025 single-family building permits *(46-jurisdiction snapshot — not a 50-state sum)*:

```bash
duckdb -c "SELECT jurisdiction, single_family_units, permitted_units FROM read_csv_auto('https://raw.githubusercontent.com/instabids/open-home-datasets/main/data/us_building_permits_2025_46_jurisdictions.csv') ORDER BY single_family_units DESC LIMIT 10;"
```

See [`queries_duckdb.sql`](queries_duckdb.sql) for the full DuckDB query set.

## Zero-Dependency SQLite Runner (Python Stdlib)

```bash
python3 examples/run_sqlite_examples.py
```

SQL definitions live in [`queries_sqlite.sql`](queries_sqlite.sql).

## Python / `pandas` Analysis Script

```bash
python3 examples/analyze_pandas.py
```

Uses `pandas` when installed and falls back automatically to Python's standard library `csv` module.

## Citation & Attribution

Cite this dataset using [`../CITATION.cff`](../CITATION.cff) (CC BY 4.0 by **InstaBids Labs, Inc.**), and preserve each overlay's `public_disclaimer` when rendering municipal permit rules.
