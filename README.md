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
configs:
  - config_name: ohqs_v1_forms_catalog
    data_files: data/ohqs_v1_forms_catalog.csv
  - config_name: ohqs_v1_gov_packs
    data_files: data/ohqs_v1_gov_packs.csv
  - config_name: ohqs_v1_gov_sources
    data_files: data/ohqs_v1_gov_sources.csv
  - config_name: us_building_permits_2025
    data_files: data/us_building_permits_2025_46_jurisdictions.csv
---

# U.S. Residential Home Projects & Open Home Quote Standard (OHQS v1) Datasets

Structured, dated, primary-source open datasets for U.S. residential construction, remodeling scope standardization, and building-permit activity. Compiled and maintained openly by **InstaBids Labs, Inc.** ([instabids.ai](https://instabids.ai)) under **CC BY 4.0**.

## Dataset Tables

| File | Rows | Description | Primary Source / Reference |
|---|---:|---|---|
| `data/ohqs_v1_forms_catalog.csv` (`.jsonl`) | 47 | Complete catalog of all 47 published OHQS v1 trade × job-mode bilingual scope forms (152 questions total). | [instabids/open-home-quote-standard](https://github.com/instabids/open-home-quote-standard) |
| `data/ohqs_v1_gov_packs.csv` | 44 | Pack-level structure metrics for the 44 OHQS v1 packs whose references are strictly dated HTTPS `.gov` URLs. | [Contractor Bid-Sheet Builder](https://instabids.ai/us/scope-checklists/contractor-bid-sheet-builder) |
| `data/ohqs_v1_gov_sources.csv` (`.jsonl`) | 372 | Dated HTTPS `.gov` primary-source references bound to the 44 strict `.gov`-only OHQS v1 packs. | Primary federal, state, and municipal `.gov` agencies |
| `data/us_building_permits_2025_46_jurisdictions.csv` (`.jsonl`) | 46 | U.S. Census Bureau 2025 Building Permits Survey totals (`permitted_units`, `single_family_units`) across 46 included U.S. jurisdictions (45 states + DC). | [U.S. Census Bureau](https://www.census.gov/construction/nrc/index.html) (read `2026-12-11`) · [2027 U.S. Home Projects Study](https://instabids.ai/us/research/state-of-us-home-projects-2027) |

## Scope, Methodology & Boundaries

- **Jurisdiction coverage:** The building-permits table includes 46 U.S. jurisdictions (`AK`–`WY`, including `DC`) from the live 2027 U.S. Home Projects study feed (`https://instabids.ai/us/research/state-of-us-home-projects-2027/data.json`). Five states are omitted from this release snapshot; never treat the 46-row sum as a 50-state national total.
- **OHQS `.gov`-only subset:** Three of the 47 OHQS v1 packs (`artificial_turf.installation`, `artificial_turf.repair`, `lawn_mowing.maintenance`) are included in `ohqs_v1_forms_catalog.csv` and intentionally excluded from `ohqs_v1_gov_packs.csv` / `ohqs_v1_gov_sources.csv` because not all of their citations are `.gov` domains.
- **Zero price estimates or PII:** These tables contain zero project pricing estimates, zero contractor credential ratings, and zero customer personal information.
- **OpenAPI specification:** [`openapi/instabids-open-data.openapi.json`](openapi/instabids-open-data.openapi.json) documents the read-only public JSON endpoints (`index.json`, `mcp.json`, `contractor-bid-sheet-builder/data.json`, and `state-of-us-home-projects-2027/data.json`).

## Machine-Readable Manifests

- **Frictionless Data Package:** [`datapackage.json`](datapackage.json) (includes byte lengths and SHA-256 digests)
- **Kaggle Metadata:** [`dataset-metadata.json`](dataset-metadata.json)
- **Context7 Manifest:** [`context7.json`](context7.json)

## Validation

```bash
python3 tests/validate_datasets.py
```

## Attribution & License

Released under [Creative Commons Attribution 4.0 International (CC BY 4.0)](LICENSE). Credit **InstaBids Labs, Inc.** and retain upstream `.gov` agency citations and observation dates when redistributing or deriving work.
