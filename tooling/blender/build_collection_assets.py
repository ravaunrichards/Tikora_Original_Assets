"""Build TIKORA-original collection asset prototypes with Blender.
Outputs editable .blend sources, GLB models, PNG previews and manifests under build/collections/.
These are procedural concept prototypes, not production-approved hero assets.
"""
import bpy, math, json, os, hashlib, platform
from mathutils import Vector

ROOT=os.path.abspath(os.path.join(os.path.dirname(__file__),"..",".."))
OUT=os.path.join(ROOT,"build","collections")
os.makedirs(OUT,exist_ok=True)

def material(name,color,metallic=.65,rough=.25,emission=None,strength=1.0):
    m=bpy.data.materials.new(name);m.diffuse_color=(*color,1);m.use_nodes=True
    p=m.node_tree.nodes.get("Principled BSDF")
    p.inputs["Base Color"].default_value=(*color,1)
    p.inputs["Metallic"].default_value=metallic;p.inputs["Roughness"].default_value=rough
    if emission:
        socket="Emission Color" if "Emission Color" in p.inputs else "Emission"
        p.inputs[socket].default_value=(*emission,1)
        if "Emission Strength" in p.inputs:p.inputs["Emission Strength"].default_value=strength
    noise=m.node_tree.nodes.new("ShaderNodeTexNoise");noise.inputs["Scale"].default_value=42;noise.inputs["Detail"].default_value=2.5
    tex=m.node_tree.nodes.new("ShaderNodeTexCoord")
    bump=m.node_tree.nodes.new("ShaderNodeBump");bump.inputs["Strength"].default_value=.1;bump.inputs["Distance"].default_value=.012
    m.node_tree.links.new(tex.outputs["Generated"],noise.inputs["Vector"])
    m.node_tree.links.new(noise.outputs["Fac"],bump.inputs["Height"])
    m.node_tree.links.new(bump.outputs["Normal"],p.inputs["Normal"])
    if "Coat Weight" in p.inputs:p.inputs["Coat Weight"].default_value=.2
    return m

GRAPHITE=material("TIKORA | Obsidian Graphite",(.018,.025,.04),.82,.24)
GOLD=material("TIKORA | Champagne Titanium",(.72,.48,.19),.86,.2)
CYAN=material("TIKORA | Ion Cyan",(.015,.35,.48),.4,.2,(.01,.55,.85),2.5)
BLUE=material("TIKORA | Royal Prism",(.12,.22,.58),.55,.18,(.08,.16,.8),1.3)
LIME=material("TIKORA | Aether Lime",(.42,.72,.045),.6,.2)
WHITE=material("TIKORA | Ceramic Silver",(.65,.73,.82),.72,.2)
EMBER=material("TIKORA | Ember Copper",(.8,.16,.035),.55,.26,(1,.12,.01),1.8)
BLACK=material("TIKORA | Deep Rubber",(.008,.01,.014),.05,.72)
MINT=material("TIKORA | Academy Jade",(.06,.38,.29),.45,.28)

def apply(obj,mat):
    if mat:obj.data.materials.append(mat)
    return obj
def smooth(obj):
    if obj.type=="MESH":
        for p in obj.data.polygons:p.use_smooth=True
    return obj
def sphere(name,loc,scale,mat):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=48,ring_count=24,location=loc)
    o=bpy.context.object;o.name=name;o.scale=scale;apply(o,mat);smooth(o);return o
def cube(name,loc,scale,mat,bevel=.08):
    bpy.ops.mesh.primitive_cube_add(size=1,location=loc)
    o=bpy.context.object;o.name=name;o.dimensions=scale
    bpy.ops.object.transform_apply(location=False,rotation=False,scale=True);apply(o,mat)
    if bevel:
        m=o.modifiers.new("Precision rounded edges","BEVEL");m.width=bevel;m.segments=5
        o.modifiers.new("Weighted normals","WEIGHTED_NORMAL")
    return o
def cylinder(name,loc,radius,depth,mat,rotation=(0,0,0),vertices=96):
    bpy.ops.mesh.primitive_cylinder_add(vertices=vertices,radius=radius,depth=depth,location=loc,rotation=rotation)
    o=bpy.context.object;o.name=name;apply(o,mat);smooth(o)
    b=o.modifiers.new("Machined rim","BEVEL");b.width=min(.06,depth*.18);b.segments=4
    o.modifiers.new("Weighted normals","WEIGHTED_NORMAL");return o
def torus(name,loc,major,minor,mat,rotation=(0,0,0)):
    bpy.ops.mesh.primitive_torus_add(major_segments=96,minor_segments=16,location=loc,major_radius=major,minor_radius=minor,rotation=rotation)
    o=bpy.context.object;o.name=name;apply(o,mat);smooth(o);return o
def line(name,points,thickness,mat,cyclic=False):
    c=bpy.data.curves.new(name,"CURVE");c.dimensions="3D";c.bevel_depth=thickness;c.bevel_resolution=5
    s=c.splines.new("POLY");s.points.add(len(points)-1)
    for p,v in zip(s.points,points):p.co=(*v,1)
    s.use_cyclic_u=cyclic
    o=bpy.data.objects.new(name,c);bpy.context.collection.objects.link(o);apply(o,mat);return o
def gemstone(name,loc,scale,mat):
    bpy.ops.mesh.primitive_ico_sphere_add(subdivisions=2,radius=1,location=loc)
    o=bpy.context.object;o.name=name;o.scale=scale;apply(o,mat)
    bevel=o.modifiers.new("Gem facet polish","BEVEL");bevel.width=.025;bevel.segments=2
    return o

def stage():
    base=cylinder("TIKORA | dark graphite asset plinth",(0,0,-1.32),2.35,.28,GRAPHITE)
    torus("TIKORA | champagne inlay",(0,0,-1.17),2.18,.035,GOLD)
    torus("TIKORA | ion light guide",(0,0,-1.16),2.02,.018,CYAN)

def setup(name):
    bpy.ops.object.select_all(action="SELECT");bpy.ops.object.delete(use_global=False)
    s=bpy.context.scene;s.render.engine="CYCLES";s.cycles.device="CPU";s.cycles.samples=32;s.cycles.use_denoising=False
    s.render.resolution_x=896;s.render.resolution_y=896;s.render.resolution_percentage=100
    s.render.image_settings.file_format="PNG";s.render.image_settings.color_mode="RGBA";s.render.film_transparent=True
    s.view_settings.view_transform="AgX";s.view_settings.look="AgX - Medium High Contrast"
    w=bpy.data.worlds.new(name+" Studio") if not bpy.data.worlds else bpy.data.worlds[0]
    s.world=w;w.use_nodes=True;w.node_tree.nodes["Background"].inputs[0].default_value=(.018,.026,.045,1);w.node_tree.nodes["Background"].inputs[1].default_value=.22
    bpy.ops.object.camera_add(location=(5.2,-7.2,4.0));cam=bpy.context.object
    cam.rotation_euler=(Vector((0,0,.1))-cam.location).to_track_quat("-Z","Y").to_euler();cam.data.type="ORTHO";cam.data.ortho_scale=6.8;s.camera=cam
    for nm,loc,power,size,color in [("Gold key",(4,-4,6),1250,4,(1,.8,.58)),("Cool fill",(-4,-3,2),900,3,(.24,.48,1)),("Champagne rim",(0,4,5),1500,3,(1,.52,.2))]:
        bpy.ops.object.light_add(type="AREA",location=loc);l=bpy.context.object;l.name=nm;l.data.energy=power;l.data.shape="DISK";l.data.size=size;l.data.color=color
        l.rotation_euler=(Vector((0,0,.0))-l.location).to_track_quat("-Z","Y").to_euler()
    return s

def combo():
    torus("Combo | luminous orbit",(0,0,.2),1.15,.09,GOLD,(math.pi/2,0,0))
    sphere("Combo | prism core",(0,0,.2),(.72,.48,.72),BLUE)
    for i in range(12):
        a=i*math.tau/12
        gemstone("Combo | orbit jewel",(1.5*math.cos(a),-.05,1.5*math.sin(a)),(.13,.13,.13),CYAN if i%3 else GOLD)
    for i in range(6):
        a=i*math.tau/6
        torus("Combo | halo ring",(0,0,.2),1.7+i*.035,.018,CYAN,(math.pi/2,a*.1,a*.07))

def victory():
    cylinder("Victory | medallion",(0,0,.2),.9,.28,GOLD,(math.pi/2,0,0))
    torus("Victory | crest rim",(0,-.17,.2),.83,.08,WHITE,(math.pi/2,0,0))
    for side in (-1,1):
        for i in range(7):
            a=(i/6)*math.pi*.8+(.1 if side>0 else math.pi*.2)
            sphere("Victory | laurel leaf",(side*(.65+.18*math.sin(a)),-.02,.1+math.cos(a)*.85),(.13,.09,.24),MINT)
    gemstone("Victory | central star",(0,-.3,.25),(.45,.1,.45),CYAN)
    torus("Victory | outer aura",(0,.05,.2),1.35,.035,GOLD,(math.pi/2,0,0))

def goal():
    torus("Goal | target ring",(0,0,.15),1.32,.12,CYAN,(math.pi/2,0,0))
    torus("Goal | inner gold ring",(0,-.05,.15),1.0,.045,GOLD,(math.pi/2,0,0))
    cylinder("Goal | trophy base",(0,0,-.45),.55,.15,GOLD)
    cylinder("Goal | trophy stem",(0,0,-.08),.17,.62,GOLD)
    sphere("Goal | trophy cup",(0,0,.42),(.65,.48,.5),GOLD)
    for s in (-1,1):
        torus("Goal | trophy handle",(s*.6,0,.48),.24,.07,GOLD,(math.pi/2,0,0))
    gemstone("Goal | prism highlight",(0,-.46,.4),(.22,.1,.22),CYAN)

def profile_frame():
    rot=(math.pi/2,0,0)
    torus("Creator frame | outer graphite",(0,0,0),1.55,.17,GRAPHITE,rot)
    torus("Creator frame | champagne filigree",(0,-.03,0),1.45,.055,GOLD,rot)
    torus("Creator frame | inner cyan light",(0,-.05,0),1.29,.025,CYAN,rot)
    for i in range(12):
        a=i*math.tau/12
        gemstone("Creator frame | set jewel",(1.47*math.cos(a),-.12,1.47*math.sin(a)),(.11,.09,.11),BLUE if i%3 else EMBER)
    gemstone("Creator frame | crown jewel",(0,-.18,1.7),(.25,.12,.28),GOLD)

def creator_badge():
    cylinder("Legend badge | graphite medallion",(0,0,0),1.05,.3,GRAPHITE,(math.pi/2,0,0))
    torus("Legend badge | gold double rim",(0,-.18,0),.92,.09,GOLD,(math.pi/2,0,0))
    torus("Legend badge | cyan inner rim",(0,-.2,0),.76,.025,CYAN,(math.pi/2,0,0))
    gemstone("Legend badge | central star",(0,-.28,0),(.5,.14,.55),GOLD)
    for i in range(5):
        a=i*math.tau/5
        gemstone("Legend badge | star point",(.68*math.cos(a),-.24,.68*math.sin(a)),(.09,.08,.09),CYAN)

def heart():
    pts=[]
    for i in range(120):
        t=i*math.tau/120
        x=16*math.sin(t)**3/16
        z=(13*math.cos(t)-5*math.cos(2*t)-2*math.cos(3*t)-math.cos(4*t))/16
        pts.append((x,-.08,z))
    line("Prism heart | sculpted outline",pts,.17,GOLD,True)
    sphere("Prism heart | luminous core",(0,-.08,.05),(.56,.28,.55),EMBER)
    gemstone("Prism heart | faceted light",(0,-.35,.18),(.28,.13,.28),CYAN)
    torus("Prism heart | halo",(0,.08,0),1.25,.025,BLUE,(math.pi/2,0,0))

def top_gifter():
    torus("Top gifter | central crest",(0,0,.5),.66,.14,GOLD,(math.pi/2,0,0))
    gemstone("Top gifter | hero jewel",(0,-.18,.5),(.3,.12,.3),CYAN)
    for side in (-1,1):
        for i in range(8):
            t=i/7
            x=side*(.45+.95*t);z=.15+1.05*t
            leaf=sphere("Top gifter | laurel leaf",(x,-.02,z),(.18,.11,.32),MINT)
            leaf.rotation_euler[1]=side*(.4+.5*t)
    for x in (-1.35,1.35):
        gemstone("Top gifter | crown star",(x,-.08,1.25),(.18,.12,.18),GOLD)
    torus("Top gifter | outer radiance",(0,.1,.35),1.8,.03,CYAN,(math.pi/2,0,0))

def controller():
    body=sphere("GameWave | ergonomic controller body",(0,0,.15),(1.55,.48,.65),GRAPHITE)
    for side in (-1,1):
        sphere("GameWave | sculpted grip",(side*1.12,.03,-.35),(.52,.42,.76),GRAPHITE)
        cylinder("GameWave | analog stick base",(side*.72,-.47,.25),.26,.12,GOLD,(math.pi/2,0,0))
        sphere("GameWave | analog stick",(side*.72,-.56,.38),(.18,.16,.2),BLACK)
    cube("GameWave | D-pad vertical",(-.86,-.49,.15),(.16,.08,.48),WHITE,.04)
    cube("GameWave | D-pad horizontal",(-.86,-.5,.15),(.46,.08,.16),WHITE,.04)
    for i,(x,z,ma) in enumerate([(0.82,.42,CYAN),(1.08,.18,GOLD),(.82,-.06,EMBER),(.56,.18,BLUE)]):
        sphere("GameWave | action key",(x,-.52,z),(.13,.1,.13),ma)
    for x in (-.38,.38):
        cylinder("GameWave | top shoulder button",(x,.0,.72),.22,.16,GOLD)
    torus("GameWave | holographic signal",(0,0,1.05),1.18,.025,CYAN,(math.pi/2,0,0))

def meetwave():
    torus("MeetWave | orbit ring A",(0,0,.15),1.55,.09,CYAN,(math.pi/2,.45,0))
    torus("MeetWave | orbit ring B",(0,0,.15),1.35,.055,GOLD,(0,.35,.3))
    sphere("MeetWave | room nucleus",(0,0,.15),(.65,.65,.65),BLUE)
    for i in range(4):
        a=i*math.tau/4
        sphere("MeetWave | participant node",(1.55*math.cos(a),.05,1.55*math.sin(a)),(.22,.22,.22),WHITE if i%2 else GOLD)
    torus("MeetWave | ambient field",(0,0,.15),1.92,.022,GOLD,(math.pi/2,0,0))

def academy():
    cube("Academy | graphite book cover",(0,0,-.12),(2.1,.38,1.45),GRAPHITE,.16)
    cube("Academy | jade left page",(-.48,-.23,.02),(.88,.06,1.16),WHITE,.045)
    cube("Academy | ivory right page",(.48,-.23,.02),(.88,.06,1.16),WHITE,.045)
    cube("Academy | gold page spine",(0,-.28,.0),(.08,.12,1.22),GOLD,.025)
    torus("Academy | masterclass seal",(0,-.42,.68),.37,.06,GOLD,(math.pi/2,0,0))
    gemstone("Academy | knowledge jewel",(0,-.48,.68),(.18,.1,.18),CYAN)
    # Graduation cap and tassel.
    cap=cube("Academy | graduation cap",(0,-.02,1.02),(1.25,.72,.12),MINT,.07);cap.rotation_euler[2]=.15
    line("Academy | tassel",[(.48,-.05,1.0),(.62,-.08,.72),(.7,-.1,.56)],.035,GOLD)

def coin():
    cylinder("TIKORA coin | precision core",(0,0,0),1.25,.36,GOLD,(math.pi/2,0,0),128)
    torus("TIKORA coin | outer rim",(0,-.21,0),1.16,.07,WHITE,(math.pi/2,0,0))
    torus("TIKORA coin | inner edge",(0,-.23,0),.96,.025,CYAN,(math.pi/2,0,0))
    gemstone("TIKORA coin | prism core",(0,-.24,0),(.55,.18,.55),BLUE)
    for i in range(8):
        a=i*math.tau/8
        gemstone("TIKORA coin | rim stud",(.88*math.cos(a),-.28,.88*math.sin(a)),(.07,.045,.07),CYAN)

ASSETS=[
("live-effects","live-effect-gift-combo","Gift Combo Celebration",combo),
("live-effects","live-effect-battle-victory","Battle Victory Sequence",victory),
("live-effects","live-effect-gift-goal","Gift Goal Completion",goal),
("profile-creator","profile-frame-creator-elite","Creator Elite Frame",profile_frame),
("badges-achievements","badge-creator-legend","Creator Legend Badge",creator_badge),
("social-reactions","reaction-prism-heart","Prism Heart Reaction",heart),
("live-ui-overlays","overlay-live-top-gifter","LIVE Top Gifter Overlay",top_gifter),
("gamewave","gamewave-holographic-controller","GameWave Holographic Controller",controller),
("meetwave","meetwave-spatial-room-emblem","MeetWave Spatial Room Emblem",meetwave),
("academy","academy-masterclass-emblem","Academy Masterclass Emblem",academy),
("commerce-wallet","commerce-prism-coin","TIKORA Prism Coin",coin),
]
def digest(path):
 h=hashlib.sha256()
 with open(path,"rb") as f:
  for block in iter(lambda:f.read(1024*1024),b""):h.update(block)
 return h.hexdigest()

for collection,asset_id,name,builder in ASSETS:
 folder=os.path.join(OUT,collection,asset_id);os.makedirs(folder,exist_ok=True)
 scene=setup(name);builder();stage()
 scene.render.filepath=os.path.join(folder,"preview.png")
 bpy.ops.wm.save_as_mainfile(filepath=os.path.join(folder,"source.blend"))
 bpy.ops.render.render(write_still=True)
 bpy.ops.object.select_all(action="SELECT")
 bpy.ops.export_scene.gltf(filepath=os.path.join(folder,"model.glb"),export_format="GLB",export_apply=True)
 deliverables={}
 for fn in ("source.blend","model.glb","preview.png"):
  p=os.path.join(folder,fn);deliverables[fn]={"bytes":os.path.getsize(p),"sha256":digest(p)}
 manifest={"schemaVersion":"1.0.0","assetId":asset_id,"collection":collection,"displayName":name,"variant":"tikora-original","status":"prototype","rightsStatus":"original-procedural-source-authored-for-tikora","generator":"tooling/blender/build_collection_assets.py","blenderVersion":bpy.app.version_string,"platform":platform.platform(),"deliverables":deliverables,"qualityNote":"Original procedural concept prototype only. Requires human art direction, detailed refinement, animation/audio where relevant, accessibility, device performance, rights and integration approval before production."}
 with open(os.path.join(folder,"manifest.json"),"w",encoding="utf-8") as f:json.dump(manifest,f,indent=2)
 print("BUILT",asset_id,deliverables)
print("COLLECTION_BUILD_COMPLETE",len(ASSETS))
