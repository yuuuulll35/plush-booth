
import bpy, math, os
from mathutils import Vector

OUT = os.path.join(os.path.dirname(os.path.abspath(__file__)), "build")
os.makedirs(OUT, exist_ok=True)

bpy.ops.object.select_all(action="SELECT")
bpy.ops.object.delete(use_global=False)

def mat(name, color, rough=0.82):
    m = bpy.data.materials.new(name)
    m.diffuse_color = (*color, 1)
    m.use_nodes = True
    bs = m.node_tree.nodes.get("Principled BSDF")
    bs.inputs["Base Color"].default_value = (*color, 1)
    bs.inputs["Roughness"].default_value = rough
    return m

body_mat = mat("MAT_Body", (0.72, 0.58, 0.46))
ear_mat = mat("MAT_EarInner", (0.48, 0.25, 0.23))
dark_mat = mat("MAT_Face", (0.075, 0.045, 0.04), 0.5)
nose_mat = mat("MAT_Nose", (0.12, 0.07, 0.06), 0.45)

def uv(name, loc, scale, material, seg=24, rings=16):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=seg, ring_count=rings, location=loc)
    o = bpy.context.object
    o.name = name
    o.scale = scale
    bpy.ops.object.transform_apply(location=False, rotation=False, scale=True)
    for p in o.data.polygons: p.use_smooth = True
    o.data.materials.append(material)
    return o

torso = uv("Body_Torso", (0, 0, 1.15), (0.58, 0.40, 0.72), body_mat)
head = uv("Body_Head", (0, -0.015, 2.12), (0.68, 0.57, 0.62), body_mat)
pelvis = uv("Body_Pelvis", (0, 0.015, 0.68), (0.48, 0.39, 0.42), body_mat)

parts = [torso, head, pelvis]
for side, s in (("L", -1), ("R", 1)):
    parts.append(uv("Arm_" + side, (s*0.78, 0, 1.43), (0.23, 0.25, 0.63), body_mat))
    parts.append(uv("Hand_" + side, (s*0.88, -0.015, 0.91), (0.22, 0.23, 0.22), body_mat))
    parts.append(uv("Leg_" + side, (s*0.30, 0.015, 0.22), (0.27, 0.31, 0.40), body_mat))
    parts.append(uv("Foot_" + side, (s*0.32, -0.16, 0.10), (0.30, 0.36, 0.18), body_mat))

for side, s in (("L", -1), ("R", 1)):
    ear = uv("Ear_" + side, (s*0.43, 0.0, 2.62), (0.20, 0.19, 0.32), body_mat)
    ear.rotation_euler[1] = s * math.radians(18)
    inner = uv("EarInner_" + side, (s*0.43, -0.165, 2.64), (0.105, 0.045, 0.21), ear_mat)
    inner.rotation_euler[1] = s * math.radians(18)
    parts.extend([ear, inner])

for side, s in (("L", -1), ("R", 1)):
    eye = uv("Eye_" + side, (s*0.235, -0.535, 2.20), (0.065, 0.045, 0.085), dark_mat, 16, 12)
    parts.append(eye)
nose = uv("Nose", (0, -0.586, 1.99), (0.095, 0.055, 0.065), nose_mat, 16, 12)
mouth = uv("Mouth", (0, -0.58, 1.90), (0.035, 0.025, 0.07), dark_mat, 12, 8)
parts.extend([nose, mouth])

arm_data = bpy.data.armatures.new("PlushBooth_Rig")
rig = bpy.data.objects.new("PlushBooth_Rig", arm_data)
bpy.context.collection.objects.link(rig)
bpy.context.view_layer.objects.active = rig
rig.select_set(True)
bpy.ops.object.mode_set(mode="EDIT")
bones = {}
def bone(name, head_pos, tail_pos, parent=None):
    b = arm_data.edit_bones.new(name)
    b.head = head_pos; b.tail = tail_pos
    if parent: b.parent = bones[parent]
    bones[name] = b

bone("root", (0,0,0), (0,0,0.18))
bone("pelvis", (0,0,0.55), (0,0,0.9), "root")
bone("spine", (0,0,0.9), (0,0,1.45), "pelvis")
bone("chest", (0,0,1.45), (0,0,1.78), "spine")
bone("neck", (0,0,1.78), (0,0,1.95), "chest")
bone("head", (0,0,1.95), (0,0,2.4), "neck")
for side, s in (("L",-1),("R",1)):
    bone("shoulder."+side, (s*0.42,0,1.55), (s*0.63,0,1.55), "chest")
    bone("upper_arm."+side, (s*0.63,0,1.55), (s*0.82,0,1.10), "shoulder."+side)
    bone("forearm."+side, (s*0.82,0,1.10), (s*0.88,0,0.98), "upper_arm."+side)
    bone("hand."+side, (s*0.88,0,0.98), (s*0.90,0,0.82), "forearm."+side)
    bone("thigh."+side, (s*0.25,0,0.65), (s*0.30,0,0.32), "pelvis")
    bone("shin."+side, (s*0.30,0,0.32), (s*0.32,0,0.12), "thigh."+side)
    bone("foot."+side, (s*0.32,0,0.12), (s*0.32,-0.22,0.08), "shin."+side)
    bone("ear_base."+side, (s*0.43,0,2.45), (s*0.43,0,2.62), "head")
    bone("ear_tip."+side, (s*0.43,0,2.62), (s*0.46,0,2.86), "ear_base."+side)
bone("tail_base", (0,0.35,0.8), (0,0.55,0.8), "pelvis")
bone("tail_mid", (0,0.55,0.8), (0,0.68,0.8), "tail_base")
bone("tail_tip", (0,0.68,0.8), (0,0.78,0.8), "tail_mid")
bpy.ops.object.mode_set(mode="OBJECT")

for obj in parts:
    obj.parent = rig
    if obj.name.startswith(("Body_Torso","Body_Pelvis")): bname = "spine"
    elif obj.name.startswith("Body_Head") or obj.name.startswith(("Eye_","Nose","Mouth","Ear")): bname = "head"
    elif obj.name.startswith(("Arm_L","Hand_L")): bname = "upper_arm.L"
    elif obj.name.startswith(("Arm_R","Hand_R")): bname = "upper_arm.R"
    elif obj.name.startswith(("Leg_L","Foot_L")): bname = "thigh.L"
    elif obj.name.startswith(("Leg_R","Foot_R")): bname = "thigh.R"
    else: bname = "spine"
    obj.parent_type = "BONE"
    obj.parent_bone = bname

for name, loc, parent in [
    ("attach_head",(0,0,2.55),"head"), ("attach_face",(0,-0.62,2.1),"head"),
    ("attach_neck",(0,-0.02,1.82),"neck"), ("attach_hand.L",(-0.9,0,0.9),"hand.L"),
    ("attach_hand.R",(0.9,0,0.9),"hand.R"), ("attach_body",(0,-0.4,1.2),"chest")]:
    e = bpy.data.objects.new(name, None); bpy.context.collection.objects.link(e)
    e.empty_display_type = "SPHERE"; e.empty_display_size = 0.06
    e.location = loc; e.parent = rig; e.parent_type = "BONE"; e.parent_bone = parent

bpy.ops.object.select_all(action="DESELECT")
for obj in bpy.context.scene.objects:
    if obj.type in {"MESH","ARMATURE","EMPTY"}: obj.select_set(True)
bpy.context.view_layer.objects.active = rig
bpy.ops.export_scene.gltf(filepath=os.path.join(OUT, "plush_base.glb"),
                          export_format="GLB", use_selection=True,
                          export_apply=True, export_animations=False)
print("Exported:", os.path.join(OUT, "plush_base.glb"))
