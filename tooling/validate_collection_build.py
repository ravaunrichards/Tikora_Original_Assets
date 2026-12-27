#!/usr/bin/env python3
"""Verify 11 TIKORA-original collection prototype packages."""
from __future__ import annotations
import hashlib
import json
import struct
import sys
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
EXPECTED=[
("live-effects","live-effect-gift-combo"),
("live-effects","live-effect-battle-victory"),
("live-effects","live-effect-gift-goal"),
("profile-creator","profile-frame-creator-elite"),
("badges-achievements","badge-creator-legend"),
("social-reactions","reaction-prism-heart"),
("live-ui-overlays","overlay-live-top-gifter"),
("gamewave","gamewave-holographic-controller"),
("meetwave","meetwave-spatial-room-emblem"),
("academy","academy-masterclass-emblem"),
("commerce-wallet","commerce-prism-coin"),
]
def sha(path:Path)->str:
 h=hashlib.sha256()
 with path.open("rb") as f:
  for block in iter(lambda:f.read(1024*1024),b""):h.update(block)
 return h.hexdigest()
def validate()->list[str]:
 errors=[]
 for collection,asset_id in EXPECTED:
  folder=ROOT/"build"/"collections"/collection/asset_id
  manifest_path=folder/"manifest.json"
  if not manifest_path.is_file():
   errors.append(f"{asset_id}: missing manifest");continue
  try:manifest=json.loads(manifest_path.read_text(encoding="utf-8"))
  except (OSError,json.JSONDecodeError) as exc:
   errors.append(f"{asset_id}: invalid manifest: {exc}");continue
  if manifest.get("assetId")!=asset_id or manifest.get("collection")!=collection:
   errors.append(f"{asset_id}: manifest identity mismatch")
  if manifest.get("variant")!="tikora-original" or manifest.get("status")!="prototype":
   errors.append(f"{asset_id}: unsafe variant or lifecycle state")
  deliverables=manifest.get("deliverables",{})
  for filename in ("source.blend","model.glb","preview.png"):
   path=folder/filename
   if not path.is_file() or path.stat().st_size<16:
    errors.append(f"{asset_id}: missing/empty {filename}");continue
   record=deliverables.get(filename,{})
   if record.get("bytes")!=path.stat().st_size or record.get("sha256")!=sha(path):
    errors.append(f"{asset_id}: {filename} size/checksum mismatch")
  glb=folder/"model.glb"
  if glb.is_file() and glb.stat().st_size>=12:
   with glb.open("rb") as f:
    header=f.read(12)
   magic,version,length=struct.unpack("<4sII",header)
   if magic!=b"glTF" or version!=2 or length!=glb.stat().st_size:
    errors.append(f"{asset_id}: invalid GLB 2.0 header/length")
 return errors
if __name__=="__main__":
 problems=validate()
 if problems:
  for item in problems:print("FAIL "+item)
  sys.exit(1)
 print(f"PASS: {len(EXPECTED)} original TIKORA collection prototypes, source files, GLB 2.0 exports, previews, manifests and SHA-256 checksums validated.")
