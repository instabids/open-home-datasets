---
license: cc-by-4.0
pretty_name: U.S. Home Projects & Open Home Quote Standard (OHQS v1) Datasets
language:
  - en
  - es
tags:
  - housing
  - construction
  - government-data
  - open-standard
  - census
  - json-schema
  - home-improvement
  - building-permits
configs:
  - config_name: ohqs_v1_forms_catalog
    data_files: data/ohqs_v1_forms_catalog.csv
  - config_name: ohqs_v1_gov_packs
    data_files: data/ohqs_v1_gov_packs.csv
  - config_name: ohqs_v1_gov_sources
    data_files: data/ohqs_v1_gov_sources.csv
  - config_name: ohqs_v1_city_overlays
    data_files: data/ohqs_v1_city_overlays.csv
  - config_name: ohqs_v1_five_module_packs
    data_files: data/ohqs_v1_five_module_packs.csv
  - config_name: us_building_permits_2025
    data_files: data/us_building_permits_2025_46_jurisdictions.csv
---

# U.S. Residential Home Projects & Open Home Quote Standard (OHQS v1) Datasets

Structured, dated, primary-source open datasets for U.S. residential construction, remodeling scope standardization, municipal permit overlays, and building-permit activity. Compiled and maintained openly by **InstaBids Labs, Inc.** ([instabids.ai](https://instabids.ai)) under **CC BY 4.0**.

## Dataset Tables (`v1.22.0`)

| File | Rows | Description | Primary Source / Reference |
|---|---:|---|---|
| `data/ohqs_v1_forms_catalog.csv` (`.jsonl`) | 250 | Complete catalog of all 250 published OHQS v1.22.0 adaptive trade × job-mode bilingual scope forms (with `complexity_tier` & `permit_relevance`, 1036 questions total). | [instabids/open-home-quote-standard](https://github.com/instabids/open-home-quote-standard) · [Live Coverage Matrix](https://instabids.ai/us/scope-checklists/coverage) |
| `data/ohqs_v1_five_module_packs.json` (`.csv`, `.jsonl`) | 250 | Published 5-module OHQS v1 trade packs with bilingual material-system variants, media/photo prompts, site measurements, scope items, questions, and exclusions. | [OHQS v1.22.0](https://github.com/instabids/open-home-quote-standard) |
| `data/ohqs_v1_gov_packs.csv` | 44 | Pack-level structure metrics for the 44 OHQS v1 packs whose references are strictly dated HTTPS `.gov` URLs. | [Contractor Bid-Sheet Builder](https://instabids.ai/us/scope-checklists/contractor-bid-sheet-builder) |
| `data/ohqs_v1_gov_sources.csv` (`.jsonl`) | 372 | Dated HTTPS `.gov` primary-source references bound to the 44 strict `.gov`-only OHQS v1 packs. | Primary federal, state, and municipal `.gov` agencies |
| `data/ohqs_v1_city_overlays.json` (`.csv`, `.jsonl`) | 77 | Published flagship municipal permit overlays across 63 U.S. cities in 45 states + DC grounded in dated official `.gov` / state statutory records (all 8 Lighthouse Point, FL trades; 4 Seattle, WA; 3 Austin, TX; 2 Las Vegas, NV; 2 Rochester, NY; Phoenix, AZ, Tampa, FL; plus 56 U.S. metros including Greenwood IN, Paducah KY, Burlington VT, Washington DC, Great Falls MT, Independence MO, Manhattan KS, Jackson MS, Honolulu HI, Detroit MI, Philadelphia PA, Baton Rouge LA, Columbia SC, Fargo ND, Norman OK, Conway AR, Hoover AL, Baltimore MD, Chicago IL, Boston MA, Cleveland OH, Boulder CO, Albuquerque NM, Charlotte NC, Corpus Christi TX, Portland OR, San Diego CA, San Antonio TX, Savannah GA, Green Bay WI, Lake Havasu City AZ), with SHA-256 capture hashes and verbatim public disclaimers. | Official municipal, county, and state permit offices (`2026-12-28`) · [OHQS v1.22.0](https://github.com/instabids/open-home-quote-standard) |
| `data/us_building_permits_2025_46_jurisdictions.csv` (`.jsonl`) | 46 | U.S. Census Bureau 2025 Building Permits Survey totals (`permitted_units`, `single_family_units`) across 46 included U.S. jurisdictions (45 states + DC). | [U.S. Census Bureau](https://www.census.gov/construction/nrc/index.html) (read `2026-12-11`) · [2027 U.S. Home Projects Study](https://instabids.ai/us/research/state-of-us-home-projects-2027) · [2027 Permit Complexity & Code-Cliff Index](https://instabids.ai/us/research/2027-us-home-permit-complexity-and-code-cliff-index) |

## Scope, Methodology & Boundaries

- **Jurisdiction coverage:** The building-permits table includes 46 U.S. jurisdictions (`AK`–`WY`, including `DC`) from the live 2027 U.S. Home Projects study feed (`https://instabids.ai/us/research/state-of-us-home-projects-2027/data.json`). Five states are omitted from this release snapshot; never treat the 46-row sum as a 50-state national total.
- **OHQS `.gov`-only subset:** Six of the 250 OHQS v1 packs (`artificial_turf.installation`, `artificial_turf.repair`, `chimney.repair`, `lawn_mowing.maintenance`, `mold_remediation.repair`, `septic_system.repair`) are included in `ohqs_v1_forms_catalog.csv` and intentionally excluded from `ohqs_v1_gov_packs.csv` / `ohqs_v1_gov_sources.csv` because not all of their citations are `.gov` domains or are tracked in the 44-pack strict `.gov` baseline.
- **Flagship Municipal Permit Overlays Notice:** Every row in `data/ohqs_v1_city_overlays.*` includes its required `public_disclaimer` text, which must be displayed alongside any rendered municipal permit overlay:
  > Local permit and code examples are provided for general informational context as of 2026-12-28 and are not legal advice. Laws and municipal enforcement can change — verify current requirements directly with your local building department. InstaBids does not check, verify, or require contractor licenses or insurance.
- **Zero price estimates or PII:** These tables contain zero project pricing estimates, zero contractor credential ratings, and zero customer personal information.
- **OpenAPI specification:** [`openapi/instabids-open-data.openapi.json`](openapi/instabids-open-data.openapi.json) documents the read-only public JSON endpoints (`index.json`, `mcp.json`, `contractor-bid-sheet-builder/data.json`, and `state-of-us-home-projects-2027/data.json`).

## Data-Journalist & Economist Query Pack

Run ready-made **DuckDB SQL**, **SQLite** (Python stdlib), and **Python / `pandas`** queries from [`examples/`](examples/README.md):

```bash
# Zero-download 1-line DuckDB query over HTTPS
duckdb -c "SELECT state, city, COUNT(*) AS overlays FROM read_csv_auto('https://raw.githubusercontent.com/instabids/open-home-datasets/main/data/ohqs_v1_city_overlays.csv') GROUP BY 1, 2 ORDER BY 3 DESC;"

# Zero-dependency SQLite query runner (Python stdlib)
python3 examples/run_sqlite_examples.py

# Python / pandas summary script
python3 examples/analyze_pandas.py
```

## Machine-Readable Manifests

- **Frictionless Data Package (`v1.22.0`):** [`datapackage.json`](datapackage.json) (13 resources with exact byte lengths and SHA-256 digests)
- **Live Open Data Index (`instabids.ai`):** [instabids.ai/us/data-index.json](https://instabids.ai/us/data-index.json) (20 public JSON + 20 CSV + 19 MCP + 7 embed endpoints) · [instabids.ai/llms.txt](https://instabids.ai/llms.txt)
- **Live Atom Feed (`instabids.ai`):** [instabids.ai/us/feed.xml](https://instabids.ai/us/feed.xml) (500 Atom entries + WebSub hub)
- **Citation Metadata (CFF 1.2.0):** [`CITATION.cff`](CITATION.cff)
- **Contribution Guidelines:** [`CONTRIBUTING.md`](CONTRIBUTING.md)
- **Kaggle Metadata:** [`dataset-metadata.json`](dataset-metadata.json)
- **Context7 Manifest:** [`context7.json`](context7.json)

## Validation

```bash
python3 tests/validate_datasets.py
```

## Attribution & License

Released under [Creative Commons Attribution 4.0 International (CC BY 4.0)](LICENSE). Credit **InstaBids Labs, Inc.**, preserve `public_disclaimer` text on municipal permit overlays, and retain upstream `.gov` agency citations and observation dates when redistributing or deriving work.
