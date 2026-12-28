-- DuckDB 1-line analytical queries for instabids/open-home-datasets (v1.7.0)
-- Run locally from repo root: duckdb -c "<query>"
-- Or query directly over HTTPS from GitHub raw URLs!

-- 1. Top 10 jurisdictions by 2025 single-family building permits (46 included jurisdictions; NOT a 50-state total)
SELECT jurisdiction, single_family_units, permitted_units,
       ROUND(100.0 * single_family_units / NULLIF(permitted_units, 0), 1) AS sf_share_pct
FROM read_csv_auto('data/us_building_permits_2025_46_jurisdictions.csv')
ORDER BY single_family_units DESC
LIMIT 10;

-- 2. Published Flagship Municipal Permit Overlays by City & State (57 published overlays across 35 states + DC)
SELECT state, city, COUNT(*) AS trade_overlays,
       STRING_AGG(trade_slug, ', ' ORDER BY trade_slug) AS trades
FROM read_csv_auto('data/ohqs_v1_city_overlays.csv')
GROUP BY state, city
ORDER BY trade_overlays DESC, state, city;

-- 3. Top 10 OHQS v1 trades by dated .gov primary-source references (372 .gov sources across 44 .gov-only packs)
SELECT pack_id, COUNT(*) AS gov_source_count
FROM read_csv_auto('data/ohqs_v1_gov_sources.csv')
GROUP BY pack_id
ORDER BY gov_source_count DESC, pack_id
LIMIT 10;

-- 4. Published 5-Module Trade Packs complexity profile (45/45 live 5-module packs)
SELECT pack_id, trade_public_slug, variants_count, photos_count,
       site_measurements_count, scope_items_count, exclusions_count
FROM read_csv_auto('data/ohqs_v1_five_module_packs.csv')
ORDER BY (variants_count + site_measurements_count + scope_items_count) DESC, pack_id;

-- 5. Zero-download remote DuckDB query example (copy/paste anywhere with DuckDB installed)
-- duckdb -c "SELECT state, city, COUNT(*) AS overlays FROM read_csv_auto('https://raw.githubusercontent.com/instabids/open-home-datasets/main/data/ohqs_v1_city_overlays.csv') GROUP BY 1, 2 ORDER BY 3 DESC;"
