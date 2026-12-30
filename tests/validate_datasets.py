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
OVERLAY_ALLOWED_STATES = INCLUDED_JURISDICTIONS


def assert_https_gov(url: str) -> None:
    parsed = urlparse(url)
    host = (parsed.hostname or "").lower()
    assert parsed.scheme == "https" and host.endswith(".gov"), f"Expected HTTPS .gov URL, got {url}"


def assert_https_official_overlay(url: str) -> None:
    parsed = urlparse(url)
    host = (parsed.hostname or "").lower()
    assert parsed.scheme == "https" and (
        host.endswith(".gov") or host.endswith(".fl.us") or host in {"flrules.org", "www.davenportiowa.com", "www.houstonpermittingcenter.org", "dallascityhall.com", "www.denvergov.org"}
    ), f"Expected official .gov/.fl.us/flrules.org URL, got {url}"


def main() -> int:
    dp = json.loads((ROOT / "datapackage.json").read_text(encoding="utf-8"))
    assert dp["version"] == "1.22.0"
    assert len(dp["resources"]) == 13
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
    assert len(forms) == 250
    for row in forms:
        assert row["complexity_tier"] in {"light", "standard", "heavy"}
        assert row["permit_relevance"] in {"none", "conditional", "typical"}
    forms_jsonl = [
        json.loads(line)
        for line in (ROOT / "data/ohqs_v1_forms_catalog.jsonl").read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]
    assert len(forms_jsonl) == 250
    for rec in forms_jsonl:
        assert rec.get("complexity_tier") in {"light", "standard", "heavy"}
        assert rec.get("permit_relevance") in {"none", "conditional", "typical"}

    with (ROOT / "data/ohqs_v1_gov_packs.csv").open(encoding="utf-8") as f:
        gov_packs = list(csv.DictReader(f))
    assert len(gov_packs) == 44

    with (ROOT / "data/ohqs_v1_gov_sources.csv").open(encoding="utf-8") as f:
        gov_sources = list(csv.DictReader(f))
    assert len(gov_sources) == 372
    for row in gov_sources:
        assert_https_gov(row["source_url"])

    # Validate 77 flagship municipal permit overlays across 46 jurisdictions (45 states + DC)
    co_raw = (ROOT / "data/ohqs_v1_city_overlays.json").read_text(encoding="utf-8")
    assert not re.findall(r"\$\d[\d,\.]*", co_raw), "Dollar figure found in city overlays"
    co = json.loads(co_raw)
    assert co["total_overlays"] == 77 and len(co["overlays"]) == 77
    assert len({o["state"] for o in co["overlays"]}) == 46
    assert len({(o["city"], o["state"]) for o in co["overlays"]}) == 63
    ov_ids = {o["overlay_id"] for o in co["overlays"]}
    assert "fl-tampa__work-exempt-and-express-permits" in ov_ids
    assert "az-phoenix__work-exempt-from-permit-building-and-electrical" in ov_ids
    assert sum(1 for o in co["overlays"] if o["city"] == "Lighthouse Point" and o["state"] == "FL") == 8
    assert sum(1 for o in co["overlays"] if o["city"] == "Austin" and o["state"] == "TX") == 3
    assert sum(1 for o in co["overlays"] if o["city"] == "Seattle" and o["state"] == "WA") == 4
    assert sum(1 for o in co["overlays"] if o["city"] == "Las Vegas" and o["state"] == "NV") == 2
    assert sum(1 for o in co["overlays"] if o["city"] == "Rochester" and o["state"] == "NY") == 2
    for o in co["overlays"]:
        assert o["state"] in OVERLAY_ALLOWED_STATES
        assert o["license"] == "CC-BY-4.0"
        assert "not legal advice" in o["public_disclaimer"]
        assert "InstaBids does not check, verify, or require contractor licenses or insurance." in o["public_disclaimer"]
        for u in o["source_urls"]:
            assert_https_official_overlay(u)

    with (ROOT / "data/ohqs_v1_city_overlays.csv").open(encoding="utf-8") as f:
        co_csv = list(csv.DictReader(f))
    assert len(co_csv) == 77
    co_jsonl = [
        json.loads(line)
        for line in (ROOT / "data/ohqs_v1_city_overlays.jsonl").read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]
    assert len(co_jsonl) == 77
    assert {r["overlay_id"] for r in co_csv} == {o["overlay_id"] for o in co["overlays"]}
    assert {r["overlay_id"] for r in co_jsonl} == {o["overlay_id"] for o in co["overlays"]}

    # Validate 250 published 5-module trade packs (JSON + CSV + JSONL parity + P0 physical safety)
    fm_raw = (ROOT / "data/ohqs_v1_five_module_packs.json").read_text(encoding="utf-8")
    assert not re.findall(r"\$\d[\d,\.]*", fm_raw), "Dollar figure found in 5-module packs"
    unsafe_media = re.compile(
        r"(?<!never\s)(?<!not\s)(?<!don't\s)(?:open\s+(?:only\s+)?the\s+(?:hinged\s+)?(?:outer\s+)?(?:hinged\s+)?(?:panel|breaker|door)|open\s+the\s+panel|open\s+the\s+breaker|remove\s+the\s+panel\s+cover)"
        r"|inside\s+the\s+breaker"
        r"|(?<!nunca\s)(?<!no\s)(?<!sin\s)(?:abra\s+(?:solo\s+)?la\s+puerta|abrir\s+(?:la\s+puerta\s+del\s+|el\s+)?panel)"
        r"|dentro\s+del\s+panel"
        r"|walk\s+slowly\s+from\s+the\s+leak\s+origin\s+through\s+every\s+wet\s+room"
        r"|recorra\s+lentamente\s+desde\s+el\s+origen\s+de\s+la\s+fuga\s+por\s+cada\s+habitaci"
        r"|with\s+outer\s+door\s+open|con\s+la\s+puerta\s+abatible\s+abierta"
        r"|read\s+the\s+(?:rating|number)\s+(?:stamped|printed)\s+on\s+the\s+main\s+(?:breaker|shutoff)"
        r"|lea\s+el\s+(?:valor|número)\s+(?:grabado|impreso)\s+en\s+(?:la\s+palanca\s+del|el)\s+interruptor\s+principal"
        r"|count\s+breaker\s+handles\s+visible\s+inside\s+the\s+outer\s+door"
        r"|cuente\s+los\s+interruptores\s+visibles\s+dentro\s+de\s+la\s+puerta\s+exterior"
        r"|printed\s+on\s+top\s+switch|if\s+visible\s+on\s+handle|if\s+printed\s+on\s+main\s+breaker"
        r"|brand\s+on\s+the\s+panel\s+door\s+label",
        re.I,
    )
    assert not unsafe_media.search(fm_raw), "Unsafe §3.5 electrical/water prompt in 5-module packs"
    assert "never step into standing water near outlets or appliances" in fm_raw
    assert "never open the panel door" in fm_raw
    fm = json.loads(fm_raw)
    assert fm["total_packs"] == 250 and len(fm["packs"]) == 250
    with (ROOT / "data/ohqs_v1_five_module_packs.csv").open(encoding="utf-8") as f:
        fm_csv = list(csv.DictReader(f))
    assert len(fm_csv) == 250
    fm_jsonl = [
        json.loads(line)
        for line in (ROOT / "data/ohqs_v1_five_module_packs.jsonl").read_text(encoding="utf-8").splitlines()
        if line.strip()
    ]
    assert len(fm_jsonl) == 250
    assert {r["pack_id"] for r in fm_csv} == {p["pack_id"] for p in fm["packs"]}
    assert {r["pack_id"] for r in fm_jsonl} == {p["pack_id"] for p in fm["packs"]}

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

    cff = (ROOT / "CITATION.cff").read_text(encoding="utf-8")
    assert "cff-version: 1.2.0" in cff and 'version: "1.22.0"' in cff and "CC-BY-4.0" in cff
    assert (ROOT / "CONTRIBUTING.md").is_file()
    assert (ROOT / "examples/queries_duckdb.sql").is_file()
    assert (ROOT / "examples/queries_sqlite.sql").is_file()
    assert (ROOT / "examples/run_sqlite_examples.py").is_file()
    assert (ROOT / "examples/analyze_pandas.py").is_file()

    print("OPEN_DATASETS_VALIDATED forms=250 five_module_packs=250 gov_packs=44 gov_sources=372 city_overlays=77 cities=63 jurisdictions_overlays=46 jurisdictions_census=46 openapi_paths=4 cff=1.22.0")
    return 0


if __name__ == "__main__":
    sys.exit(main())
