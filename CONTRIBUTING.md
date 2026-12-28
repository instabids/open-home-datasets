# Contributing to `open-home-datasets`

Thank you for helping improve open, primary-source residential construction and municipal permit datasets maintained by **InstaBids Labs, Inc.**

## Data Quality & Source Standards

Every addition or update must satisfy all of the following:

1. **Primary official sources only:** Cite dated HTTPS `.gov` (or official state legislative/regulatory) pages or PDFs directly. Never cite third-party blogs, scraped directories, or undated summaries.
2. **Preserve public disclaimers:** Every municipal permit overlay row in `data/ohqs_v1_city_overlays.*` must retain its `public_disclaimer` stating that examples are informational context, not legal advice, and that requirements must be confirmed with the local building department.
3. **Zero invented prices or cost ranges:** This repository documents structured project scopes, physical specifications, permit submittal checklists, and public-record building-permit counts only — never add price estimates or contractor fee figures.
4. **Zero personal data (PII):** Never include homeowner names, phone numbers, email addresses, street addresses, or individual project records.
5. **Exact Frictionless hashes:** After updating any file in `data/`, recompute byte sizes and SHA-256 digests in `datapackage.json` and ensure `python3 tests/validate_datasets.py` passes with exit code `0`.

## Local Validation

```bash
python3 tests/validate_datasets.py
python3 examples/run_sqlite_examples.py
```

## License

Contributions to datasets are released under [Creative Commons Attribution 4.0 International (CC BY 4.0)](LICENSE).
