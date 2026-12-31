"""Build original numbered TIKORA gifter badges (50) and ranking ribbons (10).

Outputs separate editable Blender sources, GLB models, PNG previews and SHA-256
manifests under build/recognition/. All outputs remain concept-stage assets:
procedural modeling is not visual approval or production certification.
"""
from __future__ import annotations
import bpy, hashlib, json, math, os, platform
from pathlib import Path
from mathutils import Vector

ROOT = Path(__file__).resolve().parents[2]
OUT = ROOT / "build" / "recognition"
OUT.mkdir(parents=True, exist_ok=True)

PALETTES = [
    ((.19,.25,.34),(.72,.48,.19),(.10,.56,.68)),
    ((.28,.18,.12),(.86,.39,.12),(1.0,.20,.05)),
    ((.12,.25,.43),(.72,.77,.86),(.14,.55,.94)),
    ((.09,.30,.28),(.78,.67,.30),(.10,.82,.64)),
    ((.27,.18,.43),(.76,.52,.95),(.32,.75,1.0)),
    ((.38,.16,.20),(.92,.57,.27),(1.0,.23,.11)),
    ((.10,.23,.39),(.88,.72,.34),(.20,.76,1.0)),
    ((.20,.22,.28),(.80,.82,.90),(.40,.75,1.0)),
    ((.24,.17,.34),(.89,.67,.32),(.82,.45,1.0)),
    ((.12,.20,.26),(.95,.76,.34),(.25,.88,.96)),
]

def material(name, color, metallic=.78, rough=.22, emission=None):
    m=bpy.data.materials.new(name); m.diffuse_color=(*color,1); m.use_nodes=True
    p=m.node_tree.nodes.get("Principled BSDF")
    p.inputs["Base Color"].default_value=(*color,1)
    p.inputs["Metallic"].default_value=metallic
    p.inputs["Roughness"].default_value=rough
    if emission:
        key="Emission Color" if "Emission Color" in p.inputs else "Emission"
        p.inputs[key].default_value=(*emission,1)
        if "Emission Strength" in p.inputs: p.inputs["Emission Strength"].default_value=1.25
    if "Coat Weight" in p.inputs: p.inputs["Coat Weight"].default_value=.28
    return m

GRAPHITE=material("TIKORA | Obsidian",(.018,.025,.042),.86,.22)
SILVER=material("TIKORA | Ceramic Silver",(.65,.72,.82),.82,.20)
GOLD=material("TIKORA | Champagne Titanium",(.78,.51,.20),.9,.18)
DARK=material("TIKORA | Shadow Enamel",(.035,.055,.09),.48,.24)

def clear_scene(name):
    bpy.ops.object.select_all(action="SELECT"); bpy.ops.object.delete(use_global=False)
    scene=bpy.context.scene
    scene.render.engine="CYCLES"; scene.cycles.device="CPU"; scene.cycles.samples=16
    scene.cycles.use_denoising=False
    scene.render.resolution_x=512; scene.render.resolution_y=512; scene.render.resolution_percentage=100
    scene.render.image_settings.file_format="PNG"; scene.render.image_settings.color_mode="RGBA"
    scene.render.film_transparent=True
    scene.view_settings.view_transform="AgX"
    scene.view_settings.look="AgX - Medium High Contrast"
    world=bpy.data.worlds.new(name+" Studio") if not bpy.data.worlds else bpy.data.worlds[0]
    scene.world=world; world.use_nodes=True
    world.node_tree.nodes["Background"].inputs[0].default_value=(.012,.018,.032,1)
    world.node_tree.nodes["Background"].inputs[1].default_value=.25
    target=Vector((0,0,.35))
    bpy.ops.object.camera_add(location=(4.8,-7.8,3.8))
    cam=bpy.context.object; cam.data.type="ORTHO"; cam.data.ortho_scale=4.7
    cam.rotation_euler=(target-cam.location).to_track_quat("-Z","Y").to_euler(); scene.camera=cam
    for name,loc,power,size,color in [
        ("Warm key",(4,-4,6),1000,4,(1,.78,.52)),
        ("Cool fill",(-4,-3,2),800,3,(.25,.52,1)),
        ("Rim",(0,4,5),1250,3,(.95,.55,.22)),
    ]:
        bpy.ops.object.light_add(type="AREA",location=loc)
        lamp=bpy.context.object; lamp.name=name
        lamp.data.energy=power; lamp.data.shape="DISK"; lamp.data.size=size; lamp.data.color=color
        lamp.rotation_euler=(target-lamp.location).to_track_quat("-Z","Y").to_euler()
    return scene

def finish_edges(obj,width=.04):
    bevel=obj.modifiers.new("TIKORA | machined edge highlights","BEVEL")
    bevel.width=width; bevel.segments=4
    obj.modifiers.new("TIKORA | weighted studio normals","WEIGHTED_NORMAL")
    return obj

def cylinder(name,loc,radius,depth,mat,rotation=(math.pi/2,0,0),vertices=96):
    bpy.ops.mesh.primitive_cylinder_add(vertices=vertices,radius=radius,depth=depth,location=loc,rotation=rotation)
    o=bpy.context.object; o.name=name; o.data.materials.append(mat); finish_edges(o,min(.045,depth*.2))
    return o

def torus(name,loc,major,minor,mat):
    bpy.ops.mesh.primitive_torus_add(major_segments=96,minor_segments=16,location=loc,major_radius=major,minor_radius=minor,rotation=(math.pi/2,0,0))
    o=bpy.context.object; o.name=name; o.data.materials.append(mat)
    for p in o.data.polygons:p.use_smooth=True
    return o

def gem(name,loc,scale,mat):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2,radius=1,location=loc)
    o=bpy.context.object; o.name=name; o.scale=scale; o.data.materials.append(mat)
    finish_edges(o,.012)
    return o

def text_object(name,value,loc,size,mat,align="CENTER"):
    c=bpy.data.curves.new(name,"FONT"); c.body=str(value); c.align_x=align
    c.size=size; c.extrude=.025; c.bevel_depth=.006; c.bevel_resolution=2
    o=bpy.data.objects.new(name,c); bpy.context.collection.objects.link(o)
    o.location=loc; o.rotation_euler=(math.pi/2,0,0); o.data.materials.append(mat)
    bpy.ops.object.select_all(action="DESELECT")
    o.select_set(True)
    bpy.context.view_layer.objects.active=o
    bpy.ops.object.convert(target="MESH")
    return bpy.context.view_layer.objects.active

def curve(name,points,thickness,mat):
    c=bpy.data.curves.new(name,"CURVE"); c.dimensions="3D"; c.bevel_depth=thickness; c.bevel_resolution=4
    sp=c.splines.new("POLY"); sp.points.add(len(points)-1)
    for p,co in zip(sp.points,points): p.co=(*co,1)
    o=bpy.data.objects.new(name,c); bpy.context.collection.objects.link(o); o.data.materials.append(mat)
    return o

def add_star(name,center,y,size,mat,points=5):
    verts=[]
    for i in range(points*2):
        a=math.pi/2+i*math.pi/points
        r=size if i%2==0 else size*.43
        verts.append((center[0]+math.cos(a)*r,y,center[1]+math.sin(a)*r))
    me=bpy.data.meshes.new(name); me.from_pydata(verts,[],[tuple(range(len(verts)))]); me.update()
    ob=bpy.data.objects.new(name,me); bpy.context.collection.objects.link(ob); ob.data.materials.append(mat)
    solid=ob.modifiers.new("Raised enamel","SOLIDIFY"); solid.thickness=.06
    bevel=ob.modifiers.new("Soft star edge","BEVEL"); bevel.width=.025; bevel.segments=3
    return ob

def make_badge(level):
    tier=(level-1)//5; variant=(level-1)%5
    dark,metal,glow=PALETTES[tier]
    primary=material(f"Badge {level:02d} | tier alloy",metal,.88,.19)
    accent=material(f"Badge {level:02d} | luminous enamel",glow,.42,.2,glow)
    enamel=material(f"Badge {level:02d} | dark enamel",dark,.55,.23)
    scene=clear_scene(f"Gifter Level {level:02d}")
    cylinder("Gifter crest | graphite medallion",(0,0,.35),1.06,.28,GRAPHITE)
    cylinder("Gifter crest | tier enamel",(0,-.16,.35),.94,.08,enamel)
    torus("Gifter crest | outer machined rim",(0,-.22,.35),1.02,.075,primary)
    torus("Gifter crest | inner light guide",(0,-.245,.35),.82,.025,accent)
    if tier>=2: torus("Gifter crest | prestige ring",(0,-.255,.35),1.16,.024,GOLD)
    if tier>=5:
        for i in range(8):
            a=i*math.tau/8
            gem("Gifter crest | tier jewel",(1.18*math.cos(a),-.20,.35+1.18*math.sin(a)),(.075,.07,.075),accent)
    if variant==0:
        add_star("Gifter crest | five-point star",(0,.35),-.34,.54,primary)
        gem("Gifter crest | star core",(0,-.39,.35),(.18,.08,.18),accent)
    elif variant==1:
        curve("Gifter crest | flame sigil",[(0,-.36,-.12),(-.36,-.36,.3),(-.18,-.36,.78),(0,-.36,.56),(.20,-.36,.84),(.40,-.36,.32),(0,-.36,-.12)],.055,primary)
        gem("Gifter crest | ember core",(0,-.39,.28),(.16,.07,.20),accent)
    elif variant==2:
        gem("Gifter crest | prism",(0,-.39,.39),(.38,.12,.50),accent)
        for side in (-1,1):
            gem("Gifter crest | side facets",(side*.48,-.34,.34),(.12,.08,.22),primary)
    elif variant==3:
        for side in (-1,1):
            for i in range(5):
                a=i*.32
                gem("Gifter crest | laurel leaf",(side*(.42+a*.32),-.36,.02+i*.17),(.12,.07,.19),primary)
    else:
        for i in range(5):
            x=(i-2)*.22
            gem("Gifter crest | crown point",(x,-.38,.53+(.22 if i==2 else 0)),(.11,.08,.22 if i%2==0 else .28),primary)
        torus("Gifter crest | crown arc",(0,-.34,.36),.48,.04,accent)
    text_object("Gifter level | embossed number",f"{level:02d}",(0,-.53,.12),.46,SILVER)
    if level%5==0 or level==1:
        for side in (-1,1):
            gem("Gifter crest | milestone star",(side*.68,-.40,.35),(.09,.07,.09),GOLD)
    folder=OUT/"gifter-badges"/f"gifter-badge-level-{level:02d}"
    export_package(scene,folder,f"gifter-badge-level-{level:02d}",f"Gifter Level {level:02d} Badge")
    print("BUILT",folder)

def ribbon_mesh(name,side,mat):
    x=side*.36
    verts=[
        (x-.22,.02,.56),(x+.22,.02,.56),(x+.20,.02,-.75),(x,.02,-.48),(x-.20,.02,-.75),
    ]
    me=bpy.data.meshes.new(name); me.from_pydata(verts,[],[(0,1,2,3,4)]); me.update()
    ob=bpy.data.objects.new(name,me); bpy.context.collection.objects.link(ob); ob.data.materials.append(mat)
    solid=ob.modifiers.new("Ribbon thickness","SOLIDIFY"); solid.thickness=.11
    bevel=ob.modifiers.new("Satin hem","BEVEL"); bevel.width=.035; bevel.segments=3
    return ob

def make_ribbon(position):
    if position==1: dark,metal,glow=((.24,.15,.05),(.98,.66,.20),(1,.31,.05))
    elif position==2: dark,metal,glow=((.23,.27,.34),(.78,.84,.94),(.25,.72,1))
    elif position==3: dark,metal,glow=((.30,.13,.07),(.78,.39,.18),(1,.30,.08))
    else:
        dark,metal,glow=PALETTES[(position-4)%len(PALETTES)]
    primary=material(f"Rank {position:02d} | titanium",metal,.88,.2)
    accent=material(f"Rank {position:02d} | edge light",glow,.42,.19,glow)
    enamel=material(f"Rank {position:02d} | ribbon enamel",dark,.58,.24)
    scene=clear_scene(f"Ranking Ribbon {position:02d}")
    ribbon_mesh("Ranking ribbon | left tail",-1,primary)
    ribbon_mesh("Ranking ribbon | right tail",1,primary)
    cylinder("Ranking ribbon | center medallion",(0,-.10,.56),.72,.22,GRAPHITE)
    cylinder("Ranking ribbon | enamel face",(0,-.235,.56),.62,.06,enamel)
    torus("Ranking ribbon | machined border",(0,-.27,.56),.67,.055,primary)
    torus("Ranking ribbon | ion inlay",(0,-.285,.56),.53,.02,accent)
    gem("Ranking ribbon | crown jewel",(0,-.35,1.20),(.17,.08,.20),accent)
    text_object("Ranking ribbon | position number",str(position),(0,-.38,.39),.52,SILVER)
    if position<=3:
        add_star("Ranking ribbon | podium star",(0,.56),-.34,.23,GOLD,5)
    else:
        gem("Ranking ribbon | rank accent",(-.37,-.33,.56),(.07,.05,.07),accent)
        gem("Ranking ribbon | rank accent",(.37,-.33,.56),(.07,.05,.07),accent)
    folder=OUT/"ranking-ribbons"/f"ranking-ribbon-position-{position:02d}"
    export_package(scene,folder,f"ranking-ribbon-position-{position:02d}",f"TIKORA Ranking Ribbon #{position}")
    print("BUILT",folder)

def sha(path):
    h=hashlib.sha256()
    with open(path,"rb") as f:
        for block in iter(lambda:f.read(1024*1024),b""): h.update(block)
    return h.hexdigest()

def export_package(scene,folder,asset_id,display):
    folder.mkdir(parents=True,exist_ok=True)
    scene.render.filepath=str(folder/"preview.png")
    bpy.ops.wm.save_as_mainfile(filepath=str(folder/"source.blend"))
    bpy.ops.render.render(write_still=True)
    bpy.ops.object.select_all(action="SELECT")
    bpy.ops.export_scene.gltf(filepath=str(folder/"model.glb"),export_format="GLB",export_apply=True)
    deliverables={}
    for fn in ("source.blend","model.glb","preview.png"):
        path=folder/fn
        deliverables[fn]={"bytes":path.stat().st_size,"sha256":sha(path)}
    manifest={
      "schemaVersion":"1.0.0","assetId":asset_id,"displayName":display,
      "variant":"tikora-original","status":"concept",
      "rightsStatus":"original-procedural-source-authored-for-tikora",
      "generator":"tooling/blender/build_recognition_assets.py",
      "blenderVersion":bpy.app.version_string,"platform":platform.platform(),
      "deliverables":deliverables,
      "qualityNote":"Original numbered 3D recognition concept. Requires art direction, visual, accessibility, rights and target-device performance review, plus TIKORA integration QA before production approval."
    }
    (folder/"manifest.json").write_text(json.dumps(manifest,indent=2),encoding="utf-8")

for level in range(1,51): make_badge(level)
for position in range(1,11): make_ribbon(position)
print("RECOGNITION_BUILD_COMPLETE badges=50 ribbons=10")
