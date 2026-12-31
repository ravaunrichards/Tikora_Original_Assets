#!/usr/bin/env python3
"""Validate all numbered TIKORA recognition GLB concept packages."""
from __future__ import annotations
import hashlib, json, sys
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
BUILD=ROOT/"build"/"recognition"
EXPECTED=[("gifter-badges", "gifter-badge-level-", 50), ("ranking-ribbons", "ranking-ribbon-position-", 10)]
errors=[]

def digest(path:Path)->str:
    h=hashlib.sha256()
    with path.open("rb") as stream:
        for block in iter(lambda:stream.read(1024*1024),b""): h.update(block)
    return h.hexdigest()

for collection,prefix,count in EXPECTED:
    found=0
    for number in range(1,count+1):
        asset_id=f"{prefix}{number:02d}"
        folder=BUILD/collection/asset_id
        manifest_path=folder/"manifest.json"
        if not manifest_path.is_file():
            errors.append(f"{asset_id}: manifest missing"); continue
        try: manifest=json.loads(manifest_path.read_text(encoding="utf-8"))
        except Exception as exc:
            errors.append(f"{asset_id}: manifest invalid: {exc}"); continue
        if manifest.get("assetId")!=asset_id: errors.append(f"{asset_id}: manifest ID mismatch")
        if manifest.get("variant")!="tikora-original": errors.append(f"{asset_id}: variant must be tikora-original")
        if manifest.get("status")!="concept": errors.append(f"{asset_id}: lifecycle must remain concept")
        for filename in ("source.blend","model.glb","preview.png"):
            path=folder/filename
            if not path.is_file() or path.stat().st_size<128:
                errors.append(f"{asset_id}: missing/empty {filename}"); continue
            expected=manifest.get("deliverables",{}).get(filename,{})
            if expected.get("bytes")!=path.stat().st_size: errors.append(f"{asset_id}: byte count mismatch for {filename}")
            if expected.get("sha256")!=digest(path): errors.append(f"{asset_id}: checksum mismatch for {filename}")
        glb=folder/"model.glb"
        if glb.is_file():
            data=glb.read_bytes()
            if data[:4]!=b"glTF": errors.append(f"{asset_id}: invalid GLB magic")
            elif int.from_bytes(data[8:12],"little")!=len(data): errors.append(f"{asset_id}: GLB length mismatch")
        found+=1
    if found!=count: errors.append(f"{collection}: expected {count}, validated {found}")

if errors:
    for error in errors: print("FAIL",error)
    sys.exit(1)
print("PASS: 50 numbered gifter badge and 10 numbered ranking ribbon concept packages.")
print("PASS: editable sources, GLB headers/lengths, preview files, manifest metadata and SHA-256 checksums.")
