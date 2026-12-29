"""Generate original TIKORA Studio room geometry, materials, lighting and export assets. Headless CI uses Mesa EGL; the build job uses refreshed runner package indexes with validation for Blender's compressed .blend header and GLB/PNG outputs."""
import bpy
import math
import os
from mathutils import Vector

OUT_DIR = os.environ.get("TIKORA_STUDIO_ASSET_OUT", os.path.join(os.getcwd(), "generated", "studio-room"))
os.makedirs(OUT_DIR, exist_ok=True)

bpy.ops.object.select_all(action='SELECT')
bpy.ops.object.delete(use_global=False)

def material(name, color, metallic=0.0, roughness=0.45, emission=None):
    mat = bpy.data.materials.new(name)
    mat.diffuse_color = (*color, 1.0)
    mat.use_nodes = True
    bsdf = mat.node_tree.nodes.get("Principled BSDF")
    bsdf.inputs["Base Color"].default_value = (*color, 1.0)
    bsdf.inputs["Metallic"].default_value = metallic
    bsdf.inputs["Roughness"].default_value = roughness
    if emission:
        emission_input = bsdf.inputs.get("Emission Color") or bsdf.inputs.get("Emission")
        if emission_input: emission_input.default_value = (*emission, 1.0)
        strength_input = bsdf.inputs.get("Emission Strength")
        if strength_input: strength_input.default_value = 2.0
    return mat

MAT = {
    "wall": material("Studio | graphite acoustic wall", (0.035,0.047,0.065), 0.15, 0.82),
    "panel": material("Studio | acoustic fabric", (0.012,0.018,0.028), 0.0, 0.94),
    "wood": material("Studio | smoked walnut", (0.16,0.075,0.035), 0.12, 0.32),
    "black": material("Studio | anodized black", (0.018,0.022,0.03), 0.68, 0.26),
    "metal": material("Studio | brushed titanium", (0.31,0.36,0.43), 0.82, 0.24),
    "screen": material("Studio | display glass", (0.006,0.026,0.045), 0.28, 0.12, (0.02,0.18,0.28)),
    "led": material("Studio | teal status LEDs", (0.02,0.42,0.34), 0.2, 0.2, (0.03,0.8,0.58)),
    "amber": material("Studio | amber meter lights", (0.8,0.27,0.045), 0.1, 0.2, (1.0,0.16,0.025)),
    "cone": material("Studio | speaker cone", (0.035,0.042,0.052), 0.2, 0.5),
    "white": material("Studio | ivory keycaps", (0.82,0.84,0.8), 0.05, 0.28),
}

def cube(name, location, scale, mat, bevel=0.035):
    bpy.ops.mesh.primitive_cube_add(size=1, location=location)
    obj = bpy.context.object
    obj.name = name
    obj.dimensions = scale
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    if mat: obj.data.materials.append(mat)
    if bevel:
        mod = obj.modifiers.new("Soft manufactured edges", "BEVEL")
        mod.width = bevel
        mod.segments = 3
        obj.modifiers.new("Weighted corner normals", "WEIGHTED_NORMAL")
    return obj

def cylinder(name, location, radius, depth, mat, rotation=(0,0,0), vertices=32):
    bpy.ops.mesh.primitive_cylinder_add(vertices=vertices, radius=radius, depth=depth, location=location, rotation=rotation)
    obj = bpy.context.object
    obj.name = name
    if mat: obj.data.materials.append(mat)
    bevel = obj.modifiers.new("Machined edge", "BEVEL")
    bevel.width = min(0.018, radius * 0.12)
    bevel.segments = 2
    obj.modifiers.new("Weighted normals", "WEIGHTED_NORMAL")
    return obj

def text_obj(body, location, size, mat, rotation=(math.pi/2,0,0)):
    curve = bpy.data.curves.new("Engraved label", "FONT")
    curve.body = body
    curve.size = size
    curve.extrude = 0.0008
    obj = bpy.data.objects.new(body, curve)
    bpy.context.collection.objects.link(obj)
    obj.location = location
    obj.rotation_euler = rotation
    if mat: obj.data.materials.append(mat)
    return obj

# Architectural room shell
cube("Room floor | raised dark timber", (0,0,-0.12), (9.4,8.0,0.24), MAT["wood"], 0.06)
cube("Rear acoustic wall", (0,3.85,2.3), (9.4,0.22,4.8), MAT["wall"], 0.04)
cube("Left acoustic wall", (-4.6,0,2.3), (0.22,7.8,4.8), MAT["wall"], 0.04)
cube("Right acoustic wall", (4.6,0,2.3), (0.22,7.8,4.8), MAT["wall"], 0.04)
cube("Ceiling soffit", (0,0,4.72), (9.4,8.0,0.18), MAT["wall"], 0.04)
for row in range(3):
    for col in range(7):
        cube("Rear acoustic diffuser %02d-%02d"%(row,col), (-3.65+col*1.22,3.70,1.05+row*1.05), (0.72,0.08,0.72), MAT["panel"], 0.018)
for side in (-1,1):
    for row in range(3):
        for col in range(3):
            cube("Side broadband absorber", (side*4.47,-2.2+col*1.55,1.05+row*1.05), (0.08,0.92,0.72), MAT["panel"], 0.018)

# Main mixing desk and legs
cube("Mixing desk walnut worktop", (0,-0.45,1.12), (5.8,2.05,0.18), MAT["wood"], 0.08)
for x in (-2.45,2.45):
    cube("Desk pedestal", (x,-0.45,0.53), (0.42,1.7,1.05), MAT["black"], 0.05)
cube("Console chassis", (0,-0.12,1.27), (4.45,1.15,0.20), MAT["black"], 0.07)
# 24 channel strips with faders, knobs and signal LEDs
for channel in range(24):
    x = -2.05 + channel * 0.178
    cube("Channel %02d | fader slot"%(channel+1), (x,-0.27,1.385), (0.025,0.48,0.012), MAT["metal"], 0.004)
    cube("Channel %02d | fader cap"%(channel+1), (x,-0.30+(channel%6)*0.055,1.414), (0.09,0.07,0.045), MAT["metal"], 0.012)
    for knob in range(3):
        cylinder("Channel %02d | rotary control"%(channel+1), (x,-0.64+knob*0.15,1.41), 0.043, 0.045, MAT["metal"])
    cylinder("Channel %02d | status LED"%(channel+1), (x,0.48,1.42), 0.014, 0.012, MAT["led"], vertices=16)
# Master section and metering
cube("Console master meter bridge", (0,0.86,1.52), (2.4,0.28,0.48), MAT["black"], 0.035)
cube("Console master display", (0,0.70,1.58), (1.55,0.025,0.27), MAT["screen"], 0.01)
for i in range(12):
    cube("Master LED meter", (-0.68+i*0.123,0.68,1.59), (0.035,0.018,0.08+(i%4)*0.018), MAT["led"] if i%3 else MAT["amber"], 0.004)
text_obj("TIKORA  |  STUDIO CONSOLE", (-0.72,0.685,1.49), 0.09, MAT["white"])

# Main nearfield monitor speakers
for side in (-1,1):
    x = side*2.65
    cube("Nearfield monitor cabinet", (x,1.10,2.03), (0.72,0.62,1.18), MAT["black"], 0.055)
    cylinder("Monitor woofer surround", (x,0.775,1.94), 0.235, 0.045, MAT["metal"], (math.pi/2,0,0))
    cylinder("Monitor woofer cone", (x,0.745,1.94), 0.185, 0.05, MAT["cone"], (math.pi/2,0,0))
    cylinder("Monitor tweeter", (x,0.755,2.36), 0.082, 0.04, MAT["metal"], (math.pi/2,0,0))
    cylinder("Monitor tweeter dome", (x,0.724,2.36), 0.047, 0.025, MAT["cone"], (math.pi/2,0,0))
# Display and control screens
cube("Main display housing", (0,1.32,2.35), (2.65,0.16,1.32), MAT["black"], 0.06)
cube("Main DAW display", (0,1.225,2.37), (2.43,0.018,1.10), MAT["screen"], 0.025)
for i in range(8):
    cube("DAW track lane", (0,1.205,1.98+i*0.105), (2.25,0.012,0.025), MAT["led"] if i%2==0 else MAT["amber"], 0.003)
# MIDI keyboard with 37 white keys and black sharps
cube("MIDI keyboard chassis", (0,-1.30,1.30), (3.7,0.72,0.16), MAT["black"], 0.035)
for i in range(37):
    x=-1.76+i*0.097
    cube("MIDI white key %02d"%i,(x,-1.39,1.405),(0.085,0.49,0.045),MAT["white"],0.008)
    if i%7 not in (2,6) and i<36:
        cube("MIDI black key %02d"%i,(x+0.048,-1.20,1.44),(0.05,0.28,0.07),MAT["black"],0.006)
# Vocal microphone, shock mount, pop filter and stand
cylinder("Microphone stand base", (-3.1,-1.25,0.10), 0.28, 0.12, MAT["metal"])
cylinder("Microphone stand upright", (-3.1,-1.25,0.88), 0.028, 1.55, MAT["metal"])
cylinder("Microphone boom arm", (-2.72,-1.25,1.62), 0.022, 0.9, MAT["metal"], (0,math.pi/2-0.35,0))
cylinder("Microphone body", (-2.34,-1.25,1.82), 0.09, 0.34, MAT["black"], (0,0,math.pi/2))
cylinder("Microphone grille", (-2.15,-1.25,1.82), 0.095, 0.12, MAT["metal"], (0,0,math.pi/2))
cylinder("Pop filter frame", (-2.04,-1.10,1.64), 0.19, 0.018, MAT["metal"], (math.pi/2,0,0))
cylinder("Pop filter mesh", (-2.04,-1.10,1.64), 0.17, 0.012, MAT["panel"], (math.pi/2,0,0))
# Outboard rack units
for x in (-3.75,3.75):
    cube("Outboard rack cabinet", (x,1.65,1.12), (0.62,0.82,2.25), MAT["black"], 0.04)
    for unit in range(6):
        z=0.25+unit*0.32
        cube("Rack processor faceplate", (x,1.21,z), (0.53,0.025,0.25), MAT["metal"], 0.012)
        for k in range(4):
            cylinder("Rack rotary encoder", (x-0.19+k*0.12,1.18,z), 0.028, 0.035, MAT["black"], (math.pi/2,0,0), 20)
        cube("Rack meter display", (x+0.16,1.18,z), (0.09,0.018,0.06), MAT["screen"], 0.004)
        cylinder("Rack status lamp", (x+0.22,1.17,z-0.07), 0.012, 0.012, MAT["led"], (math.pi/2,0,0), 12)
# Studio chair
cylinder("Chair base hub", (0,-2.55,0.55), 0.16, 0.18, MAT["black"])
cylinder("Chair gas lift", (0,-2.55,0.35), 0.055, 0.42, MAT["metal"])
cube("Studio chair seat", (0,-2.55,0.78), (0.92,0.88,0.18), MAT["black"], 0.12)
cube("Studio chair back", (0,-2.95,1.35), (0.90,0.18,1.05), MAT["black"], 0.12)
# Ceiling lighting
for x in (-3.0,0,3.0):
    cube("Acoustic ceiling light", (x,0.4,4.60), (1.35,0.08,0.035), MAT["led"], 0.015)

# Camera and lighting
def aim(obj, point):
    obj.rotation_euler = (Vector(point)-obj.location).to_track_quat('-Z','Y').to_euler()

bpy.ops.object.camera_add(location=(8.7,-11.8,6.3))
camera=bpy.context.object
camera.name="TIKORA Studio | hero camera"
aim(camera,(0,0.1,1.55))
camera.data.lens=34
bpy.context.scene.camera=camera

def area(name, location, energy, color, size, target):
    bpy.ops.object.light_add(type='AREA', location=location)
    light=bpy.context.object
    light.name=name
    light.data.energy=energy
    light.data.color=color
    light.data.shape='DISK'
    light.data.size=size
    aim(light,target)

area("Key softbox",(1,-4,6.8),1800,(0.72,0.84,1.0),5.0,(0,0,1.2))
area("Warm console fill",(-4,-1,3.8),950,(1.0,0.58,0.34),3.0,(0,0,1.2))
area("Rear rim light",(0,3.2,4.0),1300,(0.12,0.65,0.62),3.0,(0,0,1.3))

scene=bpy.context.scene
engine_ids = {item.identifier for item in bpy.types.RenderSettings.bl_rna.properties['engine'].enum_items}
scene.render.engine = next((engine for engine in ('BLENDER_EEVEE_NEXT', 'BLENDER_EEVEE') if engine in engine_ids), 'CYCLES')
if hasattr(scene, 'eevee') and hasattr(scene.eevee, 'taa_render_samples'):
    scene.eevee.taa_render_samples=64
scene.render.resolution_x=1600
scene.render.resolution_y=1000
scene.render.resolution_percentage=100
scene.render.image_settings.file_format='PNG'
scene.render.filepath=os.path.join(OUT_DIR,'tikora-studio-room-preview.png')
scene.world.color=(0.035,0.045,0.065)
scene.view_settings.view_transform='AgX'
scene.camera.data.dof.use_dof=False

# Save editable source and export optimized interchange asset.
bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT_DIR,'tikora-studio-room.blend'))
bpy.ops.render.render(write_still=True)
bpy.ops.export_scene.gltf(filepath=os.path.join(OUT_DIR,'tikora-studio-room.glb'), export_format='GLB', export_apply=True)
print("TIKORA Studio room source, GLB and preview exported to", OUT_DIR)
