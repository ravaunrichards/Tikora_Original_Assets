#!/usr/bin/env python3
"""Validate the original procedural TIKORA sound cue package."""
import hashlib,json,sys,wave
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
MANIFEST=ROOT/"assets/sound-effects/procedural-original/manifest.json"
errors=[]
try:
 data=json.loads(MANIFEST.read_text(encoding="utf-8"))
except Exception as exc:
 print(f"FAIL manifest: {exc}");sys.exit(1)
assets=data.get("assets",[])
if len(assets)!=5:errors.append(f"expected 5 sound cues, found {len(assets)}")
for item in assets:
 path=ROOT/item["file"]
 if not path.is_file():errors.append(f"{item['assetId']}: missing WAV");continue
 digest=hashlib.sha256(path.read_bytes()).hexdigest()
 if digest!=item["sha256"]:errors.append(f"{item['assetId']}: SHA-256 mismatch")
 try:
  with wave.open(str(path),"rb") as w:
   if w.getnchannels()!=2 or w.getsampwidth()!=2 or w.getframerate()!=48000:errors.append(f"{item['assetId']}: expected stereo PCM16 at 48kHz")
   if w.getnframes()<48000 or w.getnframes()>48000*4:errors.append(f"{item['assetId']}: unexpected duration")
 except Exception as exc:errors.append(f"{item['assetId']}: invalid WAV: {exc}")
 if item.get("status")!="draft" or item.get("variant")=="reference":errors.append(f"{item['assetId']}: unsafe lifecycle/variant")
if errors:
 print("\n".join("FAIL "+x for x in errors));sys.exit(1)
print(f"PASS: {len(assets)} original TIKORA WAV cues; stereo PCM16, 48kHz, duration and SHA-256 verified.")
