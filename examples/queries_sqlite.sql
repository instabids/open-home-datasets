-- SQLite analytical queries for instabids/open-home-datasets (v1.7.0)
-- Executed automatically by examples/run_sqlite_examples.py using Python's built-in sqlite3 module.

-- Q1: Top 10 included jurisdictions by 2025 single-family permitted units (46 jurisdictions; not a 50-state sum)
SELECT jurisdiction,
       CAST(single_family_units AS INTEGER) AS sf_units,
       CAST(permitted_units AS INTEGER) AS total_units,
       ROUND(100.0 * CAST(single_family_units AS REAL) / NULLIF(CAST(permitted_units AS REAL), 0), 1) AS sf_share_pct
FROM permits
ORDER BY sf_units DESC
LIMIT 10;

-- Q2: Published flagship municipal permit overlays grouped by city and state
SELECT state,
       city,
       COUNT(*) AS overlay_count,
       GROUP_CONCAT(trade_slug, ', ') AS trades
FROM city_overlays
GROUP BY state, city
ORDER BY overlay_count DESC, state, city;

-- Q3: Lighthouse Point, FL 8-trade permit overlay coverage
SELECT overlay_id, trade_slug, local_building_department, submittal_checklist_count
FROM city_overlays
WHERE city = 'Lighthouse Point' AND state = 'FL'
ORDER BY overlay_id;

-- Q4: Top 10 OHQS v1 packs by dated HTTPS .gov primary-source count
SELECT pack_id, COUNT(*) AS gov_sources
FROM gov_sources
GROUP BY pack_id
ORDER BY gov_sources DESC, pack_id
LIMIT 10;

-- Q5: 45/45 live 5-module trade packs ranked by combined scope + measurement + variant depth
SELECT pack_id,
       CAST(variants_count AS INTEGER) AS variants,
       CAST(site_measurements_count AS INTEGER) AS measurements,
       CAST(scope_items_count AS INTEGER) AS scope_items,
       CAST(exclusions_count AS INTEGER) AS exclusions
FROM five_module_packs
ORDER BY (variants + measurements + scope_items) DESC, pack_id;
