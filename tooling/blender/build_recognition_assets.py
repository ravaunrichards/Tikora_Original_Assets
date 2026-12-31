"""Generate 50 original TIKORA gifter crests, 10 rank ribbons and 8 3D gift families."""
import bpy, math, json, os, hashlib, colorsys
from mathutils import Vector
ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),"..",".."))
OUT=os.path.join(ROOT,"build","recognition"); os.makedirs(OUT,exist_ok=True)
GIFT_OUT=os.path.join(ROOT,"build","gifts"); os.makedirs(GIFT_OUT,exist_ok=True)
TIERS=[("Spark",(.55,.66,.78)),("Ember",(.72,.31,.12)),("Crest",(.82,.57,.24)),("Aegis",(.08,.30,.64)),("Luminary",(.65,.79,.88)),("Sovereign",(.42,.20,.68)),("Mythic",(.08,.62,.72)),("Eternal",(.83,.48,.48)),("Ascendant",(.83,.85,.94)),("Apex",(.16,.19,.25))]
NAMES=["First Spark","Kindled Flame","Bright Ember","Steady Glow","Rising Fire","Warm Welcome","Golden Flicker","Flamekeeper","Radiant Heart","Blazing Crest","Silver Laurel","Gilded Laurel","Crestbearer","Crownward","High Crest","Azure Guard","Sapphire Sentinel","Prism Aegis","Aegis Keeper","Aegis Prime","Starforged","Nova Herald","Luminous Path","Solar Beacon","Luminary Prime","Violet Regent","Amethyst Crown","Royal Constellation","Sovereign Guard","Sovereign Prime","Arcane Signal","Mythic Herald","Celestial Sigil","Mythic Crown","Mythic Prime","Everlight","Eternal Beacon","Eternal Crest","Eternal Crown","Eternal Prime","Skyward Oath","Aurora Ascendant","Ascendant Crest","Ascendant Crown","Ascendant Prime","Diamond Vanguard","Apex Radiance","Apex Sovereign","Apex Crown","Apex Eternal"]
THRESHOLDS=[1,8,18,34,56,90,140,220,340,530,820,1260,1920,2840,4340,6420,9280,13500,19400,27600,39600,54600,75800,105000,144000,196000,265000,357000,478000,637000,845000,1120000,1470000,1920000,2500000,3230000,4180000,5380000,6890000,8780000,11200000,14100000,17800000,22300000,30000000,37500000,47500000,60000000,75000000,97500000]
RANKS=[("Crown One",(.82,.59,.24)),("Crown Two",(.72,.79,.88)),("Crown Three",(.58,.32,.20)),("Vanguard Four",(.16,.38,.68)),("Vanguard Five",(.42,.25,.65)),("Vanguard Six",(.18,.52,.39)),("Vanguard Seven",(.68,.20,.27)),("Vanguard Eight",(.42,.48,.57)),("Vanguard Nine",(.74,.78,.83)),("Vanguard Ten",(.16,.19,.25))]

GIFT_FAMILIES=[
 ("Gilded Gift Box",(.82,.57,.24)),
 ("Prism Star",(.55,.72,.92)),
 ("Heartlight",(.88,.34,.50)),
 ("Crownspire",(.84,.67,.30)),
 ("Celestial Orb",(.22,.55,.83)),
 ("Ember Flame",(.91,.28,.10)),
 ("Regal Trophy",(.76,.55,.28)),
 ("Aether Wings",(.52,.68,.91)),
]
def mat(name,color,metal=.72,rough=.22):
 m=bpy.data.materials.new(name); m.diffuse_color=(*color,1); m.use_nodes=True
 p=m.node_tree.nodes.get("Principled BSDF"); p.inputs["Base Color"].default_value=(*color,1); p.inputs["Metallic"].default_value=metal; p.inputs["Roughness"].default_value=rough
 if "Coat Weight" in p.inputs: p.inputs["Coat Weight"].default_value=.32
 return m
def apply(o,m): o.data.materials.append(m); return o
def finish(o,w=.05):
 b=o.modifiers.new("Precision bevel","BEVEL"); b.width=w; b.segments=4; o.modifiers.new("Weighted normals","WEIGHTED_NORMAL")
def cube(n,loc,scale,m,w=.05,rot=(0,0,0)):
 bpy.ops.mesh.primitive_cube_add(size=1,location=loc,rotation=rot); o=bpy.context.object; o.name=n; o.dimensions=scale
 bpy.ops.object.transform_apply(location=False,rotation=False,scale=True); apply(o,m)
 if w: finish(o,w)
 return o
def uv(n,loc,scale,m):
 bpy.ops.mesh.primitive_uv_sphere_add(segments=32,ring_count=20,location=loc); o=bpy.context.object; o.name=n; o.scale=scale; apply(o,m)
 for p in o.data.polygons: p.use_smooth=True
 return o
def ring(n,loc,r,minor,m):
 bpy.ops.mesh.primitive_torus_add(major_segments=64,minor_segments=12,major_radius=r,minor_radius=minor,location=loc,rotation=(math.pi/2,0,0)); o=bpy.context.object; o.name=n; apply(o,m)
 for p in o.data.polygons: p.use_smooth=True
 return o
def label(txt,loc,size,m):
 c=bpy.data.curves.new("TIKORA embossed text","FONT"); c.body=txt; c.align_x="CENTER"; c.align_y="CENTER"; c.size=size; c.extrude=.012
 o=bpy.data.objects.new("TIKORA | "+txt,c); bpy.context.collection.objects.link(o); o.location=loc; o.rotation_euler=(math.pi/2,0,0); apply(o,m)
def scene_setup(name,scale=4.5):
 bpy.ops.object.select_all(action="SELECT"); bpy.ops.object.delete(use_global=False)
 s=bpy.context.scene; s.render.engine="BLENDER_EEVEE"; s.eevee.taa_render_samples=24
 s.render.resolution_x=512; s.render.resolution_y=512; s.render.image_settings.file_format="PNG"; s.render.image_settings.color_mode="RGBA"; s.render.film_transparent=True
 s.view_settings.view_transform="AgX"
 w=bpy.data.worlds.new(name+" world") if not bpy.data.worlds else bpy.data.worlds[0]; s.world=w; w.use_nodes=True; w.node_tree.nodes["Background"].inputs[0].default_value=(.012,.018,.03,1); w.node_tree.nodes["Background"].inputs[1].default_value=.35
 bpy.ops.object.camera_add(location=(0,-8,0)); cam=bpy.context.object; cam.data.type="ORTHO"; cam.data.ortho_scale=scale; cam.rotation_euler=(math.pi/2,0,0); s.camera=cam
 for nm,loc,power,color in [("Warm key",(3,-4,5),900,(1,.82,.62)),("Cool fill",(-4,-3,1),700,(.35,.62,1)),("Rim",(1,3,4),1100,(1,.58,.28))]:
  bpy.ops.object.light_add(type="AREA",location=loc); l=bpy.context.object; l.name=nm; l.data.energy=power; l.data.shape="DISK"; l.data.size=4; l.data.color=color; l.rotation_euler=(Vector((0,0,0))-l.location).to_track_quat("-Z","Y").to_euler()
 return s
def shield(name,material,variant,scale=1.0,y=-.22):
 w=1.0+.04*(variant%4); h=1.25+.04*(variant%3)
 verts=[(-w,y,h*.72),(0,y,h),(w,y,h*.72),(w*.88,y,-h*.15),(0,y,-h),(-w*.88,y,-h*.15),(-w,y-.16,h*.72),(0,y-.16,h),(w,y-.16,h*.72),(w*.88,y-.16,-h*.15),(0,y-.16,-h),(-w*.88,y-.16,-h*.15)]
 faces=[(0,1,2,3,4,5),(6,11,10,9,8,7),(0,6,7,1),(1,7,8,2),(2,8,9,3),(3,9,10,4),(4,10,11,5),(5,11,6,0)]
 me=bpy.data.meshes.new(name); me.from_pydata(verts,[],faces); me.update(); o=bpy.data.objects.new(name,me); bpy.context.collection.objects.link(o); apply(o,material); finish(o,.04); return o
def build_badge(level):
 tier,color=TIERS[(level-1)//5]; gold=mat("TIKORA champagne alloy",(.76,.52,.23),.88); enamel=mat("TIKORA "+tier+" enamel",color,.64); dark=mat("TIKORA obsidian backing",(.018,.025,.04),.8); gem=mat("TIKORA prism crystal",(.18,.62,.82),.35,.14)
 scene_setup("TIKORA "+tier+" gifter crest "+str(level))
 shield("Original faceted crest backing",dark,level)
 inset=shield("Original enamel shield",enamel,level,.80,-.34); inset.scale=(.88,1,.88)
 ring("Layered machined outer rim",(0,-.48,0),1.08,.075,gold); ring("Inset prism light channel",(0,-.51,0),.91,.025,gem)
 for i in range(3+(level%6)):
  a=math.tau*i/(3+(level%6))+math.pi/2; uv("Cut gemstone",(math.cos(a)*.67,-.56,math.sin(a)*.73),(.085,.055,.085),gem if i%2 else gold)
 for side in (-1,1): cube("Raised crest wing",(side*.77,-.53,.61),(.15,.12,.52),gold,.04,(0,0,side*.28))
 uv("Central faceted prism",(0,-.59,.12),(.32,.13,.39),gem)
 label(str(level),(0,-.76,-.55),.38,gold); label(tier.upper(),(0,-.75,-.88),.105,gem)
 for i in range(1+(level-1)%5):
  x=(i-((level-1)%5+1)/2)*.22; uv("Progression jewel",(x,-.59,1.03),(.05,.04,.05),gold)
 return tier
def build_ribbon(position,name,color):
 scene_setup("TIKORA rank ribbon "+str(position),4.8)
 metal=mat("TIKORA ribbon metal",color,.88); dark=mat("TIKORA ribbon shadow",(.018,.026,.045),.78); gem=mat("TIKORA rank prism",(.35,.7,.86),.34,.14)
 cube("Original folded top ribbon",(0,0,.62),(2.2,.24,.62),metal,.12)
 cube("Central rank medallion",(0,-.20,.08),(1.1,.22,1.05),dark,.17); ring("Rank medallion machined rim",(0,-.36,.08),.56,.07,metal)
 uv("Rank prism",(0,-.48,.30),(.20,.08,.20),gem)
 for side in (-1,1):
  cube("Folded ribbon tail",(side*.82,-.03,-.72),(.45,.22,1.5),metal,.06,(0,0,side*.14))
  cube("Tail enamel inlay",(side*.82,-.17,-.72),(.12,.04,.82),gem,.02,(0,0,side*.14))
 label(str(position),(0,-.52,-.02),.5,metal); label("NO. "+str(position),(0,-.50,-.48),.12,gem)

def cone(name,loc,radius,depth,material,rotation=(0,0,0),vertices=48):
 bpy.ops.mesh.primitive_cone_add(vertices=vertices,radius1=radius,radius2=0,depth=depth,location=loc,rotation=rotation)
 o=bpy.context.object; o.name=name; apply(o,material); finish(o,.025); return o
def cylinder(name,loc,radius,depth,material,rotation=(0,0,0)):
 bpy.ops.mesh.primitive_cylinder_add(vertices=64,radius=radius,depth=depth,location=loc,rotation=rotation)
 o=bpy.context.object; o.name=name; apply(o,material); finish(o,.035); return o
def star_mesh(name,material):
 outer,inner=1.12,.48; verts=[]
 for y in (-.16,.16):
  for i in range(10):
   a=math.pi/2+i*math.pi/5; r=outer if i%2==0 else inner
   verts.append((math.cos(a)*r,y,math.sin(a)*r))
 faces=[tuple(range(9,-1,-1)),tuple(range(10,20))]
 for i in range(10): faces.append((i,(i+1)%10,(i+1)%10+10,i+10))
 me=bpy.data.meshes.new(name); me.from_pydata(verts,[],faces); me.update()
 o=bpy.data.objects.new(name,me); bpy.context.collection.objects.link(o); apply(o,material); finish(o,.045); return o
def build_gift_family(index,name,color,variant_seed=0):
 h,s,v=colorsys.rgb_to_hsv(*color)
 color=colorsys.hsv_to_rgb((h+variant_seed/64)%1,min(1,s+(variant_seed%5)*.025),min(1,v+.025*(variant_seed%4)))
 scene_setup("TIKORA original gift family "+str(index)+" variant "+str(variant_seed),4.2)
 metal=mat("TIKORA gift alloy "+str(index),color,.88,.2)
 enamel=mat("TIKORA gift enamel "+str(index),tuple(min(1,v*1.15) for v in color),.56,.18)
 shadow=mat("TIKORA gift shadow "+str(index),tuple(v*.35 for v in color),.72,.25)
 crystal=mat("TIKORA gift crystal "+str(index),(.35,.78,.9),.34,.12)
 if index==1:
  cube("Sculpted gift body",(0,0,0),(1.55,.95,1.35),enamel,.14)
  cube("Gift lid",(0,0,.78),(1.72,1.02,.28),metal,.08)
  cube("Vertical satin ribbon",(0,-.51,.08),(.22,.07,1.45),metal,.025)
  cube("Horizontal satin ribbon",(0,-.52,.1),(1.62,.07,.2),metal,.025)
  uv("Gift bow left",(-.23,-.58,1.02),(.28,.09,.16),crystal)
  uv("Gift bow right",(.23,-.58,1.02),(.28,.09,.16),crystal)
  uv("Gift bow jewel",(0,-.65,1.02),(.10,.07,.10),metal)
 elif index==2:
  star_mesh("Faceted eight-ray prism star",metal)
  uv("Star center crystal",(0,-.24,0),(.32,.10,.32),crystal)
  ring("Star halo",(0,-.08,0),1.12,.035,enamel)
 elif index==3:
  uv("Heart left lobe",(-.34,-.05,.34),(.52,.30,.55),enamel)
  uv("Heart right lobe",(.34,-.05,.34),(.52,.30,.55),enamel)
  cone("Heart tapered point",(0,-.04,-.30),.72,1.22,metal,(math.pi,0,0),64)
  uv("Heart center jewel",(0,-.38,.16),(.19,.08,.24),crystal)
  ring("Heart halo",(0,-.04,.05),.92,.045,metal)
 elif index==4:
  cylinder("Crown lower band",(0,0,-.42),.92,.28,metal)
  cube("Crown front plate",(0,-.43,-.08),(1.72,.18,.72),enamel,.08)
  for j in range(5):
   x=-.72+j*.36
   cone("Crown raised point "+str(j),(x,-.02,.55 if j%2==0 else .36),.19,.82,metal)
   uv("Crown jewel "+str(j),(x,-.52,.02),(.09,.06,.11),crystal)
 elif index==5:
  uv("Celestial polished orb",(0,0,0),(.93,.76,.93),enamel)
  ring("Orb equatorial ring",(0,0,0),1.12,.06,metal)
  ring("Orb meridian ring",(0,0,0),1.02,.045,crystal)
  uv("Orb heart prism",(0,-.77,.08),(.28,.10,.28),crystal)
  for j in range(6):
   a=math.tau*j/6; uv("Orb orbit jewel "+str(j),(math.cos(a)*1.18,-.05,math.sin(a)*1.18),(.10,.08,.10),metal)
 elif index==6:
  cone("Flame lower body",(0,0,-.02),.66,1.85,metal,(math.pi,0,0),64)
  uv("Flame core",(0,-.32,-.05),(.34,.12,.68),crystal)
  cone("Flame upper tongue",(.08,-.03,.72),.32,1.15,enamel,(0,0,.12),48)
  for side in (-1,1): uv("Flame side flare",(side*.47,-.02,.02),(.24,.13,.52),metal)
 elif index==7:
  cylinder("Trophy pedestal",(0,0,-.92),.66,.22,shadow)
  cylinder("Trophy stem",(0,0,-.52),.16,.62,metal)
  cylinder("Trophy cup base",(0,0,-.12),.48,.16,metal)
  cone("Trophy chalice",(0,0,.38),.72,1.05,enamel,(math.pi,0,0),64)
  ring("Trophy rim",(0,0,.9),.69,.055,metal)
  for side in (-1,1): ring("Trophy handle",(side*.64,0,.38),.32,.06,metal)
  uv("Trophy center gem",(0,-.57,.32),(.18,.08,.18),crystal)
 else:
  for side in (-1,1):
   for j in range(4):
    cube("Aether wing feather",(side*(.35+j*.22),.02,.12+j*.18),(.35,.16,.78-j*.08),enamel,.07,(0,0,side*(.35+j*.06)))
    uv("Wing feather crystal",(side*(.35+j*.22),-.12,.18+j*.18),(.09,.07,.12),crystal)
  uv("Wing central crest",(0,-.16,.02),(.32,.18,.48),metal)
  ring("Wing aura",(0,0,0),1.15,.035,crystal)
 # Per-gift variant jewels make the 64 deterministic catalogue variants visually distinct.
 for j in range(1+(variant_seed%6)):
  angle=math.tau*j/max(1,1+(variant_seed%6))+(variant_seed*.11)
  uv("Variant gemstone "+str(j),(math.cos(angle)*.94,-.58,math.sin(angle)*.94),(.065,.045,.065),crystal)
 label("TIKORA",(0,-.78,-1.18),.13,metal)
def package_gift(index,name,color):
 folder=os.path.join(GIFT_OUT,"gift-family-"+str(index).zfill(2)); os.makedirs(folder,exist_ok=True)
 variants=os.path.join(folder,"variants"); os.makedirs(variants,exist_ok=True)
 variant_records=[]
 for variant_seed in range(64):
  build_gift_family(index,name,color,variant_seed)
  s=bpy.context.scene
  if variant_seed==0:
   s.render.filepath=os.path.join(folder,"preview.png")
   bpy.ops.wm.save_as_mainfile(filepath=os.path.join(folder,"source.blend"))
   bpy.ops.render.render(write_still=True)
   bpy.ops.object.select_all(action="SELECT")
   bpy.ops.export_scene.gltf(filepath=os.path.join(folder,"model.glb"),export_format="GLB",export_apply=True)
  else:
   s.render.resolution_x=256; s.render.resolution_y=256; s.eevee.taa_render_samples=12
   s.render.filepath=os.path.join(variants,"variant-"+str(variant_seed).zfill(2)+".png")
   bpy.ops.render.render(write_still=True)
  if variant_seed==0:
   import shutil
   shutil.copy2(os.path.join(folder,"preview.png"),os.path.join(variants,"variant-00.png"))
  variant_path=os.path.join(variants,"variant-"+str(variant_seed).zfill(2)+".png")
  variant_records.append({"variantSeed":variant_seed,"file":"variants/variant-"+str(variant_seed).zfill(2)+".png","bytes":os.path.getsize(variant_path),"sha256":sha(variant_path)})
 files={}
 for fn in ("source.blend","model.glb","preview.png"):
  p=os.path.join(folder,fn); files[fn]={"bytes":os.path.getsize(p),"sha256":sha(p)}
 with open(os.path.join(folder,"manifest.json"),"w") as f: json.dump({"assetId":"gift-family-"+str(index).zfill(2),"name":name,"collection":"live-gifts","status":"prototype","generator":"tooling/blender/build_recognition_assets.py","metadata":{"familyIndex":index,"variantCount":64,"coinPriceMapping":"Every active gift maps to one of 512 original 3D preview variants by stable gift-ID hash; coin prices remain in catalog/tikora-original-gift-catalog.json"},"blenderVersion":bpy.app.version_string,"deliverables":files,"variants":variant_records,"approvalRequired":True},f,indent=2)
 print("BUILT GIFT FAMILY","gift-family-"+str(index).zfill(2),"with 64 3D variants")

def sha(p):
 h=hashlib.sha256()
 with open(p,"rb") as f:
  for b in iter(lambda:f.read(1024*1024),b""): h.update(b)
 return h.hexdigest()
def package(aid,name,collection,metadata):
 folder=os.path.join(OUT,aid); os.makedirs(folder,exist_ok=True)
 if collection=="gifter-badges": build_badge(metadata["level"])
 else: build_ribbon(metadata["position"],name,metadata["color"])
 s=bpy.context.scene; s.render.filepath=os.path.join(folder,"preview.png")
 bpy.ops.wm.save_as_mainfile(filepath=os.path.join(folder,"source.blend")); bpy.ops.render.render(write_still=True)
 bpy.ops.object.select_all(action="SELECT"); bpy.ops.export_scene.gltf(filepath=os.path.join(folder,"model.glb"),export_format="GLB",export_apply=True)
 files={}
 for fn in ("source.blend","model.glb","preview.png"):
  p=os.path.join(folder,fn); files[fn]={"bytes":os.path.getsize(p),"sha256":sha(p)}
 with open(os.path.join(folder,"manifest.json"),"w") as f: json.dump({"assetId":aid,"name":name,"collection":collection,"status":"prototype","generator":"tooling/blender/build_recognition_assets.py","metadata":metadata,"blenderVersion":bpy.app.version_string,"deliverables":files,"approvalRequired":True},f,indent=2)
 print("BUILT",aid)
for level,name in enumerate(NAMES,1):
 package("gifter-level-"+str(level).zfill(2),name,"gifter-badges",{"level":level,"tier":TIERS[(level-1)//5][0],"thresholdCoins":THRESHOLDS[level-1]})
for position,(name,color) in enumerate(RANKS,1):
 package("rank-ribbon-"+str(position).zfill(2),name,"ranking-ribbons",{"position":position,"color":list(color)})
for index,(name,color) in enumerate(GIFT_FAMILIES,1):
 package_gift(index,name,color)
print("Built 50 original gifter crests, 10 ranking ribbons and 8 original 3D gift families.")

# CI trigger: recognition prototype generation is intentionally reproducible and remains marked prototype until review.
