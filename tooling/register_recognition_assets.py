#!/usr/bin/env python3
"""Register numbered recognition concept packages in the original asset catalogue."""
from __future__ import annotations
import json
from datetime import datetime, timezone
from pathlib import Path

ROOT=Path(__file__).resolve().parents[1]
PATH=ROOT/"catalog"/"ASSET_CATALOG.json"
catalog=json.loads(PATH.read_text(encoding="utf-8"))
assets=catalog.setdefault("assets",[])
existing={item.get("id") for item in assets if isinstance(item,dict)}
new=[]
for collection,prefix,count,label in [
    ("badges-achievements","gifter-badge-level-",50,"Gifter Level"),
    ("ranking-ribbons","ranking-ribbon-position-",10,"Ranking Ribbon Position"),
]:
    for number in range(1,count+1):
        asset_id=f"{prefix}{number:02d}"
        if asset_id in existing: continue
        package=f"assets/{collection}/{asset_id}/prototype"
        new.append({
            "id":asset_id,
            "name":f"{label} {number:02d}",
            "collection":collection,
            "variant":"tikora-original",
            "sourceFiles":[f"{package}/source.blend","tooling/blender/build_recognition_assets.py"],
            "deliveryFiles":[f"{package}/model.glb",f"{package}/preview.png",f"{package}/manifest.json"],
            "status":"concept",
            "rightsStatus":"original-procedural-source-authored-for-tikora",
            "qaEvidence":[],
        })
if "ranking-ribbons" not in catalog.setdefault("collections",[]):
    catalog["collections"].append("ranking-ribbons")
assets.extend(new)
catalog["assets"]=sorted(assets,key=lambda item:(item.get("collection",""),item.get("id","")))
catalog["generatedAt"]=datetime.now(timezone.utc).isoformat().replace("+00:00","Z")
PATH.write_text(json.dumps(catalog,indent=2,ensure_ascii=False)+"\n",encoding="utf-8")
print(f"Registered {len(new)} new recognition concept assets; catalogue total={len(catalog['assets'])}.")
