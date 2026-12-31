#!/usr/bin/env python3
import hashlib,json,pathlib,sys
root=pathlib.Path(__file__).resolve().parents[1]; errors=[]
expected=[("gifter-level-"+str(i).zfill(2),"gifter-badges",i) for i in range(1,51)]+[("rank-ribbon-"+str(i).zfill(3),"ranking-ribbons",i) for i in range(1,101)]
for aid,collection,num in expected:
 d=root/"build"/"recognition"/aid; mf=d/"manifest.json"
 if not mf.is_file(): errors.append(aid+": manifest missing"); continue
 try: m=json.loads(mf.read_text())
 except Exception as e: errors.append(aid+": invalid manifest "+str(e)); continue
 if m.get("status")!="prototype" or m.get("collection")!=collection: errors.append(aid+": invalid prototype status or collection")
 key="level" if collection=="gifter-badges" else "position"
 if m.get("metadata",{}).get(key)!=num: errors.append(aid+": metadata mismatch")
 for fn in ("source.blend","model.glb","preview.png"):
  p=d/fn
  if not p.is_file() or p.stat().st_size<128: errors.append(aid+": missing/empty "+fn); continue
  if hashlib.sha256(p.read_bytes()).hexdigest()!=m.get("deliverables",{}).get(fn,{}).get("sha256"): errors.append(aid+": checksum mismatch "+fn)
 glb=d/"model.glb"
 if glb.is_file():
  b=glb.read_bytes()
  if b[:4]!=b"glTF" or int.from_bytes(b[8:12],"little")!=len(b): errors.append(aid+": invalid GLB container")
for index in range(1,9):
 aid="gift-family-"+str(index).zfill(2)
 d=root/"build"/"gifts"/aid
 mf=d/"manifest.json"
 if not mf.is_file(): errors.append(aid+": manifest missing"); continue
 try: m=json.loads(mf.read_text())
 except Exception as e: errors.append(aid+": invalid manifest "+str(e)); continue
 if m.get("status")!="prototype" or m.get("collection")!="live-gifts": errors.append(aid+": invalid gift prototype status or collection")
 if m.get("metadata",{}).get("familyIndex")!=index: errors.append(aid+": family metadata mismatch")
 variants=m.get("variants",[])
 if len(variants)!=64: errors.append(aid+": expected 64 distinct 3D variants")
 if len({item.get("variantSeed") for item in variants})!=64: errors.append(aid+": duplicate or missing variant seeds")
 for item in variants:
  p=d/item.get("file","")
  if not p.is_file() or p.stat().st_size<128: errors.append(aid+": missing/empty "+str(item.get("file"))); continue
  if hashlib.sha256(p.read_bytes()).hexdigest()!=item.get("sha256"): errors.append(aid+": variant checksum mismatch "+str(item.get("file")))
 for fn in ("source.blend","model.glb","preview.png"):
  p=d/fn
  if not p.is_file() or p.stat().st_size<128: errors.append(aid+": missing/empty "+fn); continue
  if hashlib.sha256(p.read_bytes()).hexdigest()!=m.get("deliverables",{}).get(fn,{}).get("sha256"): errors.append(aid+": checksum mismatch "+fn)
 glb=d/"model.glb"
 if glb.is_file():
  b=glb.read_bytes()
  if b[:4]!=b"glTF" or int.from_bytes(b[8:12],"little")!=len(b): errors.append(aid+": invalid GLB container")

if errors: print("\n".join("FAIL "+e for e in errors)); sys.exit(1)
print("PASS: 50 original gifter crests, 100 ranking ribbons and 8 original 3D gift families with 64 variants each with 64 variants each; metadata, manifests, checksums and GLB headers verified.")
