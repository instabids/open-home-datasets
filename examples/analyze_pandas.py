#!/usr/bin/env python3
"""Quick Python / pandas analysis script for data journalists, economists, and AI data agents.

Uses pandas when installed, and falls back to Python's standard library csv module otherwise.
"""
import csv
from collections import Counter
from pathlib import Path

DATA = Path(__file__).resolve().parent.parent / "data"


def run_with_pandas() -> None:
    import pandas as pd

    permits = pd.read_csv(DATA / "us_building_permits_2025_46_jurisdictions.csv")
    overlays = pd.read_csv(DATA / "ohqs_v1_city_overlays.csv")
    five_mod = pd.read_csv(DATA / "ohqs_v1_five_module_packs.csv")

    permits["sf_share_pct"] = (100.0 * permits["single_family_units"] / permits["permitted_units"]).round(1)
    print("=== Top 10 Included Jurisdictions by 2025 Single-Family Permits (46 jurisdictions; not 50-state total) ===")
    print(permits.sort_values("single_family_units", ascending=False)[["jurisdiction", "single_family_units", "permitted_units", "sf_share_pct"]].head(10).to_string(index=False))

    print("\n=== Published Flagship Municipal Permit Overlays by City (77 total across 45 states + DC) ===")
    print(overlays.groupby(["state", "city"])["overlay_id"].count().reset_index(name="overlays").sort_values(["overlays", "state"], ascending=[False, True]).to_string(index=False))

    print(f"\n=== Published 5-Module Trade Packs Summary ({len(five_mod)} live packs) ===")
    print(five_mod[["pack_id", "variants_count", "photos_count", "site_measurements_count", "scope_items_count", "exclusions_count"]].to_string(index=False))


def run_stdlib_fallback() -> None:
    with (DATA / "us_building_permits_2025_46_jurisdictions.csv").open(encoding="utf-8") as f:
        permits = sorted(csv.DictReader(f), key=lambda r: int(r["single_family_units"]), reverse=True)
    with (DATA / "ohqs_v1_city_overlays.csv").open(encoding="utf-8") as f:
        overlays = list(csv.DictReader(f))
    with (DATA / "ohqs_v1_five_module_packs.csv").open(encoding="utf-8") as f:
        five_mod = list(csv.DictReader(f))

    print("=== Top 10 Included Jurisdictions by 2025 Single-Family Permits (46 jurisdictions; not 50-state total) ===")
    for row in permits[:10]:
        sf = int(row["single_family_units"])
        tot = int(row["permitted_units"])
        pct = round(100.0 * sf / tot, 1) if tot else 0.0
        print(f"  {row['jurisdiction']}: {sf:,} single-family / {tot:,} total ({pct}%)")

    city_counts = Counter((r["state"], r["city"]) for r in overlays)
    print(f"\n=== Published Flagship Municipal Permit Overlays ({len(overlays)} total) ===")
    for (st, city), n in sorted(city_counts.items(), key=lambda x: (-x[1], x[0])):
        print(f"  {city}, {st}: {n} trade overlays")

    print(f"\n=== Published 5-Module Trade Packs ({len(five_mod)} live packs) ===")
    for r in five_mod:
        print(f"  {r['pack_id']}: {r['variants_count']} variants, {r['site_measurements_count']} measurements, {r['scope_items_count']} scope items")


if __name__ == "__main__":
    try:
        run_with_pandas()
    except ImportError:
        run_stdlib_fallback()
