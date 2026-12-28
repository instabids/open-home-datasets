#!/usr/bin/env python3
"""Validate open-home-datasets tables, hashes, OpenAPI spec, and strict .gov/jurisdiction invariants."""
import csv
import hashlib
import json
import sys
from pathlib import Path
from urllib.parse import urlparse

ROOT = Path(__file__).resolve().parent.parent
INCLUDED_JURISDICTIONS = {
    "AK", "AL", "AR", "AZ", "CA", "CO", "DC", "DE", "FL", "GA",
    "HI", "IA", "IL", "IN", "KS", "KY", "LA", "MA", "MD", "ME",
    "MI", "MN", "MO", "MS", "MT", "NC", "ND", "NE", "NH", "NM",
    "NV", "NY", "OH", "OK", "OR", "PA", "SC", "SD", "TN", "TX",
    "VA", "VT", "WA", "WI", "WV", "WY",
}


def assert_https_gov(url: str) -> None:
    parsed = urlparse(url)
    host = (parsed.hostname or "").lower()
    assert parsed.scheme == "https" and host.endswith(".gov"), f"Expected HTTPS .gov URL, got {url}"


def main() -> int:
    dp = json.loads((ROOT / "datapackage.json").read_text(encoding="utf-8"))
    assert len(dp["resources"]) == 7
    names = [r["name"] for r in dp["resources"]]
    assert len(names) == len(set(names)), "Duplicate resource names in datapackage.json"
    for res in dp["resources"]:
        p = ROOT / res["path"]
        assert p.is_file(), f"Missing {p}"
        b = p.read_bytes()
        assert len(b) == res["bytes"], f"Byte length mismatch on {p}"
        assert "sha256:" + hashlib.sha256(b).hexdigest() == res["hash"], f"Hash mismatch on {p}"

    with (ROOT / "data/ohqs_v1_forms_catalog.csv").open(encoding="utf-8") as f:
        forms = list(csv.DictReader(f))
    assert len(forms) == 47

    with (ROOT / "data/ohqs_v1_gov_packs.csv").open(encoding="utf-8") as f:
        gov_packs = list(csv.DictReader(f))
    assert len(gov_packs) == 44

    with (ROOT / "data/ohqs_v1_gov_sources.csv").open(encoding="utf-8") as f:
        gov_sources = list(csv.DictReader(f))
    assert len(gov_sources) == 372
    for row in gov_sources:
        assert_https_gov(row["source_url"])

    with (ROOT / "data/us_building_permits_2025_46_jurisdictions.csv").open(encoding="utf-8") as f:
        permits = list(csv.DictReader(f))
    assert len(permits) == 46
    assert {row["jurisdiction"] for row in permits} == INCLUDED_JURISDICTIONS
    for row in permits:
        assert_https_gov(row["source_url"])

    oa = json.loads((ROOT / "openapi/instabids-open-data.openapi.json").read_text(encoding="utf-8"))
    assert oa["openapi"] == "3.0.3" and len(oa["paths"]) == 4

    km = json.loads((ROOT / "dataset-metadata.json").read_text(encoding="utf-8"))
    assert km["licenses"][0]["name"] == "CC-BY-4.0"

    print("OPEN_DATASETS_VALIDATED forms=47 gov_packs=44 gov_sources=372 jurisdictions=46 openapi_paths=4")
    return 0


if __name__ == "__main__":
    sys.exit(main())
