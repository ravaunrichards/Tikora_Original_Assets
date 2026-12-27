#!/usr/bin/env python3
"""Validate the TIKORA Original Assets catalogue and provenance map.

Uses only the Python standard library. This gate does not approve artwork or
replace visual, legal, performance, accessibility, or integration review.
"""
from __future__ import annotations

import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
CATALOG_PATH = ROOT / "catalog" / "ASSET_CATALOG.json"
TWIN_MAP_PATH = ROOT / "catalog" / "REFERENCE_TWIN_MAP.json"
REFERENCE_INDEX_PATH = ROOT / "catalog" / "REFERENCE_GIFT_INDEX.json"

STATUSES = {"planned", "concept", "draft", "review", "approved", "optimized", "integrated"}
RELEASE_STATUSES = {"approved", "optimized", "integrated"}
ASSET_ID = re.compile(r"^[a-z0-9]+(?:-[a-z0-9]+)*$")


def load_json(path: Path):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        raise ValueError(f"required file missing: {path.relative_to(ROOT)}")
    except json.JSONDecodeError as exc:
        raise ValueError(f"invalid JSON in {path.relative_to(ROOT)}: {exc}")


def validate() -> list[str]:
    errors: list[str] = []
    catalog = load_json(CATALOG_PATH)
    twin_map = load_json(TWIN_MAP_PATH)
    reference_index = load_json(REFERENCE_INDEX_PATH)

    if not isinstance(catalog, dict):
        return ["asset catalogue root must be an object"]
    if catalog.get("schemaVersion") != "1.0.0":
        errors.append("catalog schemaVersion must be 1.0.0")
    if catalog.get("defaultVariant") != "tikora-original":
        errors.append("defaultVariant must remain tikora-original")

    collections = catalog.get("collections")
    assets = catalog.get("assets")
    if not isinstance(collections, list) or not all(isinstance(x, str) for x in collections):
        errors.append("collections must be an array of strings")
        collections = []
    if len(collections) != len(set(collections)):
        errors.append("collections contains duplicate names")
    if not isinstance(assets, list):
        errors.append("assets must be an array")
        assets = []

    known_ids: set[str] = set()
    for index, asset in enumerate(assets):
        where = f"assets[{index}]"
        if not isinstance(asset, dict):
            errors.append(f"{where} must be an object")
            continue
        aid = asset.get("id")
        if not isinstance(aid, str) or not ASSET_ID.fullmatch(aid):
            errors.append(f"{where}.id must be lowercase kebab-case")
        elif aid in known_ids:
            errors.append(f"duplicate asset id: {aid}")
        else:
            known_ids.add(aid)

        if not isinstance(asset.get("name"), str) or not asset["name"].strip():
            errors.append(f"{where}.name is required")
        if asset.get("collection") not in collections:
            errors.append(f"{where}.collection is not declared in collections")
        if asset.get("variant") != catalog.get("defaultVariant"):
            errors.append(f"{where}.variant must be tikora-original")
        status = asset.get("status")
        if status not in STATUSES:
            errors.append(f"{where}.status is not a recognized lifecycle status")
        for field in ("sourceFiles", "deliveryFiles", "qaEvidence"):
            if not isinstance(asset.get(field), list):
                errors.append(f"{where}.{field} must be an array")
        if not isinstance(asset.get("rightsStatus"), str) or not asset["rightsStatus"].strip():
            errors.append(f"{where}.rightsStatus is required")

        if status in RELEASE_STATUSES:
            if not asset.get("sourceFiles") or not asset.get("deliveryFiles"):
                errors.append(f"{where} cannot be {status}: sourceFiles and deliveryFiles are required")
            if not asset.get("qaEvidence"):
                errors.append(f"{where} cannot be {status}: qaEvidence is required")
            if asset.get("rightsStatus") in {"unknown", "reference-only", "original-work-to-be-authored"}:
                errors.append(f"{where} cannot be {status}: rights are not cleared")

    if not isinstance(twin_map, dict) or not isinstance(twin_map.get("entries"), list):
        errors.append("reference twin map must contain an entries array")
        twins = []
    else:
        twins = twin_map["entries"]

    twin_ids: set[str] = set()
    for index, entry in enumerate(twins):
        where = f"referenceTwinMap.entries[{index}]"
        if not isinstance(entry, dict):
            errors.append(f"{where} must be an object")
            continue
        rid = entry.get("referenceId")
        if not isinstance(rid, str) or not rid:
            errors.append(f"{where}.referenceId is required")
        elif rid in twin_ids:
            errors.append(f"duplicate referenceId: {rid}")
        else:
            twin_ids.add(rid)
        if entry.get("tikoraAssetId") not in known_ids:
            errors.append(f"{where}.tikoraAssetId does not resolve to an asset")
        if not entry.get("referenceRepository") or not entry.get("referencePath"):
            errors.append(f"{where} must retain source repository and path provenance")
        if entry.get("variantPolicy", "").startswith("reference-approved"):
            errors.append(f"{where} cannot promote reference media without explicit rights review")

    if not isinstance(reference_index, dict):
        errors.append("reference gift index root must be an object")
    else:
        index_entries = reference_index.get("entries")
        declared_count = reference_index.get("entryCount")
        if not isinstance(index_entries, list):
            errors.append("reference gift index must contain an entries array")
            index_entries = []
        if declared_count != len(index_entries):
            errors.append("reference gift index entryCount does not match entries length")
        reference_ids: set[str] = set()
        mapped_asset_ids: set[str] = set()
        for index, entry in enumerate(index_entries):
            where = f"referenceGiftIndex.entries[{index}]"
            if not isinstance(entry, dict):
                errors.append(f"{where} must be an object")
                continue
            rid = entry.get("referenceId")
            aid = entry.get("tikoraAssetId")
            if not isinstance(rid, str) or not rid:
                errors.append(f"{where}.referenceId is required")
            elif rid in reference_ids:
                errors.append(f"duplicate reference gift ID: {rid}")
            else:
                reference_ids.add(rid)
            if not isinstance(aid, str) or not aid:
                errors.append(f"{where}.tikoraAssetId is required")
            elif aid in mapped_asset_ids:
                errors.append(f"duplicate mapped TIKORA asset ID: {aid}")
            else:
                mapped_asset_ids.add(aid)
            if not entry.get("referenceName"):
                errors.append(f"{where}.referenceName is required")
            if entry.get("variant") != "tikora-original":
                errors.append(f"{where}.variant must remain tikora-original")
            if entry.get("status") in RELEASE_STATUSES:
                errors.append(f"{where} cannot be production-ready from reference metadata alone")

    return errors


if __name__ == "__main__":
    try:
        problems = validate()
    except ValueError as exc:
        print(f"FAIL: {exc}")
        sys.exit(1)
    if problems:
        for problem in problems:
            print(f"FAIL: {problem}")
        sys.exit(1)
    print("PASS: catalogue JSON, unique IDs, collection references, lifecycle gates,")
    print("      reference mappings, provenance links and reference index are valid.")
