#!/usr/bin/env python3
"""Validate open-home-datasets tables, hashes, city overlays, OpenAPI spec, and strict invariants."""
import csv
import hashlib
import json
import re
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
OVERLAY_ALLOWED_STATES = {"FL", "VA", "CA", "AZ", "TX"}


def assert_https_gov(url: str) -> None:
    parsed = urlparse(url)
    host = (parsed.hostname or "").lower()
    assert parsed.scheme == "https" and host.endswith(".gov"), f"Expected HTTPS .gov URL, got {url}"


def assert_https_official_overlay(url: str) -> None:
    parsed = urlparse(url)
    host = (parsed.hostname or "").lower()
    assert parsed.scheme == "https" and (
        host.endswith(".gov") or host.endswith(".fl.us") or host == "flrules.org"
    ), f"Expected official .gov/.fl.us/flrules.org URL, got {url}"


def main() -> int:
    dp = json.loads((ROOT / "datapackage.json").read_text(encoding="utf-8"))
    assert dp["version"] == "1.1.0"
    assert len(dp["resources"]) == 10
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

    # Validate 12 flagship municipal permit overlays (JSON + CSV + JSONL parity)
    co_raw = (ROOT / "data/ohqs_v1_city_overlays.json").read_text(encoding="utf-8")
    assert not re.findall(r"\$\d[\d,\.]*", co_raw), "Dollar figure found in city overlays"
    co = json.loads(co_raw)
    assert co["total_overlays"] == 12 and len(co["overlays"]) == 12
    for o in co["overlays"]:
        assert o["state"] in OVERLAY_ALLOWED_STATES
        assert o["license"] == "CC-BY-4.0"
        assert "not legal advice" in o["public_disclaimer"]
        assert "InstaBids does not check, verify, or require contractor licenses or insurance." in o["public_disclaimer"]
        for u in o["source_urls"]:
            assert_https_official_overlay(u)

    with (ROOT / "data/ohqs_v1_city_overlays.csv").open(encoding="utf-8") as f:
        co_csv = list(csv.DictReader(f))
    assert len(co_csv) == 12
    co_jsonl = [
        json.loads(line)
        for line in (ROOT / "data/ohqs_v1_city_overlays.jsonl").read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]
    assert len(co_jsonl) == 12
    assert {r["overlay_id"] for r in co_csv} == {o["overlay_id"] for o in co["overlays"]}
    assert {r["overlay_id"] for r in co_jsonl} == {o["overlay_id"] for o in co["overlays"]}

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

    print("OPEN_DATASETS_VALIDATED forms=47 gov_packs=44 gov_sources=372 city_overlays=12 jurisdictions=46 openapi_paths=4")
    return 0


if __name__ == "__main__":
    sys.exit(main())
