#!/usr/bin/env python3
"""Validate the original TIKORA gift catalogue without loading any reference media."""
import json,pathlib,sys
root=pathlib.Path(__file__).resolve().parents[1]
path=root/"catalog"/"tikora-original-gift-catalog.json"
data=json.loads(path.read_text())
gifts=data.get("gifts",[])
errors=[]
families={
 "Gilded Gift Box":"gift-family-01","Prism Star":"gift-family-02","Heartlight":"gift-family-03",
 "Crownspire":"gift-family-04","Celestial Orb":"gift-family-05","Ember Flame":"gift-family-06",
 "Regal Trophy":"gift-family-07","Aether Wings":"gift-family-08"}
if data.get("brand")!="TIKORA" or data.get("status")!="prototype": errors.append("brand/status mismatch")
if data.get("activeGiftCount")!=1687 or len(gifts)!=1687: errors.append("expected exactly 1,687 active gift records")
if len({g.get("id") for g in gifts})!=len(gifts): errors.append("duplicate stable gift IDs")
if len({g.get("name") for g in gifts})!=len(gifts): errors.append("duplicate TIKORA gift names")
prices=set()
for gift in gifts:
 if not gift.get("id") or not gift.get("name"): errors.append("missing stable ID or display name")
 price=gift.get("coinCost")
 if not isinstance(price,int) or price<=0: errors.append("invalid coin price for "+str(gift.get("id")))
 else: prices.add(price)
 if families.get(gift.get("assetFamily"))!=gift.get("assetId"): errors.append("unknown family mapping for "+str(gift.get("id")))
 if not isinstance(gift.get("variantSeed"),int) or not 0<=gift["variantSeed"]<64: errors.append("invalid visual variant seed")
 if gift.get("animationPreset") not in {"TIKORA_SPARK","TIKORA_BURST","TIKORA_ARRIVAL","TIKORA_CINEMATIC"}: errors.append("invalid animation preset")
 if gift.get("artStatus")!="3D_FAMILY_PROTOTYPE": errors.append("unexpected art status")
 if any(k in gift for k in ("imageUrl","image_url","sourceUrl","source_url","referenceUrl")): errors.append("third-party media URL leaked into catalogue")
if len(prices)!=161: errors.append("coin price distribution changed: expected 161 distinct price points, got "+str(len(prices)))
if errors:
 print("\n".join("FAIL "+e for e in errors)); sys.exit(1)
print("PASS: 1,687 unique original TIKORA gift names, stable IDs, 161 coin price points, eight 3D families, no external media URLs.")
