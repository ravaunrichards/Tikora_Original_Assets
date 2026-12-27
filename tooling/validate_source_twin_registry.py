#!/usr/bin/env python3
"""Validate complete source-twin provenance and the TikTok feature asset matrix."""
from __future__ import annotations
import csv
import json
import re
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
REGISTRY = ROOT / "catalog" / "source-twin-registry"
PARTITIONS = {
    "reference.csv": 520,
    "temporary-reference.csv": 1037,
    "creator-hub-live-chl.csv": 1882,
    "streambay-video-platform.csv": 11,
}
EXPECTED_TOTAL = 3450
REQUIRED = {
    "planned_tikora_twin_id", "source_repository", "source_commit", "source_path",
    "source_git_blob_sha", "source_size_bytes", "source_kind",
    "canonical_reference_repository", "canonical_reference_path",
    "migration_status", "manual_review_required", "rights_status",
    "asset_status", "default_variant", "runtime_selectable",
}
SHA1 = re.compile(r"^[0-9a-f]{40}$")
ALLOWED_KINDS = {
    "image-raster", "image-animation", "image-vector", "video", "audio",
    "3d-model", "3d-source", "font", "structured-data", "documentation",
    "source-code", "database-source", "configuration", "document", "archive", "other",
}

def fail(message: str, errors: list[str]) -> None:
    errors.append(message)

def validate() -> list[str]:
    errors: list[str] = []
    all_ids: set[str] = set()
    total = 0
    for filename, expected_count in PARTITIONS.items():
        path = REGISTRY / filename
        if not path.is_file():
            fail(f"missing partition: {path.relative_to(ROOT)}", errors)
            continue
        with path.open("r", encoding="utf-8-sig", newline="") as handle:
            reader = csv.DictReader(handle)
            if set(reader.fieldnames or []) != REQUIRED:
                fail(f"{filename}: registry columns do not match required schema", errors)
                continue
            count = 0
            for line, row in enumerate(reader, start=2):
                count += 1
                total += 1
                prefix = f"{filename}:{line}"
                asset_id = row["planned_tikora_twin_id"]
                if not asset_id or asset_id in all_ids:
                    fail(f"{prefix}: missing or duplicate twin ID {asset_id!r}", errors)
                all_ids.add(asset_id)
                if not SHA1.fullmatch(row["source_commit"]):
                    fail(f"{prefix}: invalid source commit SHA", errors)
                if not SHA1.fullmatch(row["source_git_blob_sha"]):
                    fail(f"{prefix}: invalid source Git blob SHA", errors)
                if not row["source_path"] or not row["canonical_reference_path"]:
                    fail(f"{prefix}: source or destination path missing", errors)
                if row["source_kind"] not in ALLOWED_KINDS:
                    fail(f"{prefix}: unknown source_kind {row['source_kind']!r}", errors)
                if row["manual_review_required"] not in {"YES", "NO"}:
                    fail(f"{prefix}: manual_review_required must be YES or NO", errors)
                if not row["source_size_bytes"].isdigit():
                    fail(f"{prefix}: invalid source_size_bytes", errors)
                if row["rights_status"] != "reference-only-or-unverified":
                    fail(f"{prefix}: source rights cannot be promoted by this mapping", errors)
                if row["asset_status"] != "planned":
                    fail(f"{prefix}: source mapping must remain planned", errors)
                if row["default_variant"] != "tikora-original":
                    fail(f"{prefix}: default variant must remain tikora-original", errors)
                if row["runtime_selectable"].lower() != "false":
                    fail(f"{prefix}: unapproved reference twin cannot be runtime-selectable", errors)
            if count != expected_count:
                fail(f"{filename}: expected {expected_count} rows, found {count}", errors)
    if total != EXPECTED_TOTAL:
        fail(f"registry total expected {EXPECTED_TOTAL}, found {total}", errors)

    matrix_path = ROOT / "catalog" / "FEATURE_ASSET_MATRIX.json"
    try:
        matrix = json.loads(matrix_path.read_text(encoding="utf-8"))
        surfaces = matrix.get("surfaces")
        if not isinstance(surfaces, list) or not surfaces:
            fail("FEATURE_ASSET_MATRIX must contain non-empty surfaces", errors)
        else:
            seen: set[str] = set()
            for i, surface in enumerate(surfaces):
                sid = surface.get("id")
                if not sid or sid in seen:
                    fail(f"feature matrix surface[{i}] has missing/duplicate id", errors)
                seen.add(sid)
                if surface.get("status") != "planned" or surface.get("runtimeSelectable") is not False:
                    fail(f"feature matrix surface {sid} must remain planned/non-runtime-selectable", errors)
                if not surface.get("families") or not surface.get("formats"):
                    fail(f"feature matrix surface {sid} needs families and formats", errors)
    except (OSError, json.JSONDecodeError, AttributeError) as exc:
        fail(f"unable to validate feature matrix: {exc}", errors)

    owners_path = ROOT / "catalog" / "EXTERNAL_ASSET_SOURCE_OWNERS.json"
    try:
        owners = json.loads(owners_path.read_text(encoding="utf-8"))
        if owners.get("defaultVariant") != "tikora-original":
            fail("external source owner registry default variant must remain tikora-original", errors)
        if owners.get("runtimeVariantSwitchingEnabled") is not False:
            fail("reference switching must remain disabled until integration and rights approval", errors)
        sources = owners.get("sources")
        if not isinstance(sources, list) or not sources:
            fail("external asset source owner registry must contain sources", errors)
        else:
            domain_ids = [entry.get("domain") for entry in sources]
            if len(domain_ids) != len(set(domain_ids)) or any(not value for value in domain_ids):
                fail("external source owner domains must be present and unique", errors)
            for entry in sources:
                if not entry.get("owner") or not entry.get("sourceUrl") or not entry.get("relationship"):
                    fail("external source owner entries require owner, sourceUrl and relationship", errors)
    except (OSError, json.JSONDecodeError, AttributeError) as exc:
        fail(f"unable to validate external source owner registry: {exc}", errors)

    return errors

if __name__ == "__main__":
    problems = validate()
    if problems:
        for problem in problems:
            print("FAIL " + problem)
        sys.exit(1)
    print(f"PASS: {EXPECTED_TOTAL} source twins across {len(PARTITIONS)} partitions; IDs, Git provenance, rights gates, lifecycle states and feature matrix validated.")
