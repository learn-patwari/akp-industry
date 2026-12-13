"""Stylized woman (beret, coat, cape) on a turntable. Run: python stylized_woman.py  (pip bpy) or blender -b -P stylized_woman.py"""
import bpy, bmesh, math, os, sys
from mathutils import Vector

OUT = os.path.dirname(os.path.abspath(__file__))
bpy.ops.wm.read_factory_settings(use_empty=True)
sc = bpy.context.scene
parts = []

def mat(name, col, rough=0.6):
    m = bpy.data.materials.new(name); m.use_nodes = True
    b = m.node_tree.nodes["Principled BSDF"]
    b.inputs["Base Color"].default_value = (*col, 1); b.inputs["Roughness"].default_value = rough
    return m
SKIN = mat("Skin", (0.62, 0.60, 0.58)); COAT = mat("Coat", (0.42, 0.42, 0.44))
CAPE = mat("Cape", (0.30, 0.30, 0.33)); HAIR = mat("Hair", (0.16, 0.16, 0.18), .4)
BERET = mat("Beret", (0.22, 0.22, 0.25)); BASE = mat("Base", (0.5, 0.5, 0.5), .8)

def fin(o, m, smooth=True, sub=1):
    o.data.materials.append(m)
    if smooth: bpy.ops.object.shade_smooth()
    if sub:
        s = o.modifiers.new("Sub", 'SUBSURF'); s.levels = sub; s.render_levels = sub
    parts.append(o); return o

def sphere(n, loc, scl, m, rot=(0,0,0), sub=0):
    bpy.ops.mesh.primitive_uv_sphere_add(segments=32, ring_count=16, location=loc, rotation=rot)
    o = bpy.context.object; o.name = n; o.scale = scl; return fin(o, m, sub=sub)

def cyl(n, loc, r1, r2, h, m, rot=(0,0,0), sub=1, verts=24):
    bpy.ops.mesh.primitive_cone_add(vertices=verts, radius1=r1, radius2=r2, depth=h, location=loc, rotation=rot)
    o = bpy.context.object; o.name = n; return fin(o, m, sub=sub)

def limb(n, a, b, r1, r2, m):
    a, b = Vector(a), Vector(b); d = b - a
    o = cyl(n, (a+b)/2, r1, r2, d.length, m, verts=16)
    o.rotation_euler = d.to_track_quat('Z', 'Y').to_euler(); return o

# --- Turntable base
cyl("Turntable", (0,0,-0.05), 0.75, 0.75, 0.1, BASE, sub=0, verts=64)
cyl("TurntableRim", (0,0,0.005), 0.78, 0.7, 0.02, BASE, sub=0, verts=64)

# --- Boots & legs
for s in (-1, 1):
    cyl(f"Boot{s}", (s*0.09, 0, 0.17), 0.065, 0.075, 0.34, HAIR)
    sphere(f"Foot{s}", (s*0.09, -0.05, 0.05), (0.07, 0.14, 0.05), HAIR)

# --- Coat: lathe a flared profile
prof = [(0.0,0.30),(0.25,0.30),(0.30,0.55),(0.20,0.90),(0.15,1.05),(0.17,1.30),(0.0,1.30)]
bpy.ops.mesh.primitive_cylinder_add(vertices=48, radius=0.2, depth=1); o = bpy.context.object
bpy.data.objects.remove(o)
me = bpy.data.meshes.new("Coat"); bm = bmesh.new()
# radial profile (outer radius per height)
rows = [(0.30,0.34),(0.50,0.30),(0.75,0.22),(0.98,0.155),(1.12,0.175),(1.30,0.17),(1.40,0.10)]
N = 48; rings = []
for z, r in rows:
    rings.append([bm.verts.new((math.cos(t*2*math.pi/N)*r*1.0, math.sin(t*2*math.pi/N)*r*0.8, z)) for t in range(N)])
for i in range(len(rings)-1):
    for t in range(N):
        bm.faces.new((rings[i][t], rings[i][(t+1)%N], rings[i+1][(t+1)%N], rings[i+1][t]))
bm.faces.new(rings[0][::-1]); bm.faces.new(rings[-1])
bm.to_mesh(me); bm.free()
coat = bpy.data.objects.new("Coat", me); sc.collection.objects.link(coat)
bpy.context.view_layer.objects.active = coat; coat.select_set(True)
fin(coat, COAT, sub=2)
# belt + collar
cyl("Belt", (0,0,0.98), 0.17, 0.17, 0.05, HAIR, sub=0, verts=48).scale = (1, .82, 1)
cyl("Collar", (0,0,1.40), 0.13, 0.12, 0.07, COAT, sub=1, verts=32).scale = (1, .85, 1)

# --- Neck, head, face, hair
cyl("Neck", (0,0,1.46), 0.045, 0.05, 0.12, SKIN, verts=16)
sphere("Head", (0,0,1.6), (0.105, 0.115, 0.13), SKIN, sub=1)
sphere("Nose", (0,-0.115,1.595), (0.014,0.02,0.02), SKIN)
for s in (-1,1):
    sphere(f"Eye{s}", (s*0.04,-0.105,1.62), (0.012,0.008,0.012), HAIR)
sphere("Lips", (0,-0.105,1.555), (0.03,0.01,0.01), mat("Lips",(0.35,0.3,0.3)))
sphere("HairBack", (0,0.03,1.58), (0.125,0.13,0.15), HAIR, sub=1)
for s in (-1,1):
    sphere(f"HairSide{s}", (s*0.105,-0.01,1.54), (0.04,0.07,0.1), HAIR, sub=1)

# --- Beret (flattened, tilted) + stem
sphere("Beret", (0.02,0,1.74), (0.17,0.16,0.045), BERET, rot=(math.radians(-8),math.radians(12),0), sub=1)
cyl("BeretBand", (0.0,0,1.70), 0.108, 0.108, 0.025, BERET, verts=32)
cyl("BeretStem", (0.03,0.0,1.79), 0.012, 0.01, 0.03, BERET, verts=12)

# --- Arms
for s in (-1,1):
    sh = (s*0.19, 0, 1.33); el = (s*0.26, -0.05, 1.08); wr = (s*0.2, -0.17, 0.95)
    sphere(f"Shoulder{s}", sh, (0.065,0.065,0.065), COAT)
    limb(f"UpperArm{s}", sh, el, 0.058, 0.05, COAT)
    limb(f"Forearm{s}", el, wr, 0.05, 0.04, COAT)
    sphere(f"Hand{s}", (wr[0], wr[1]-0.02, wr[2]-0.04), (0.035,0.03,0.05), SKIN)

# --- Cape: partial cylinder wrapped around the back, flaring out, solidified
cm = bpy.data.meshes.new("Cape"); bm = bmesh.new()
A0, A1, NA, NZ = math.radians(-110), math.radians(110), 36, 14   # open at the front
grid = []
for j in range(NZ+1):
    v = j/NZ; z = 1.45 - v*1.05
    r = 0.20 + 0.40*v**1.4
    row = []
    for i in range(NA+1):
        a = A0 + (A1-A0)*i/NA; rr = r*(1+0.06*math.sin(a*6)*v)   # gentle folds
        # a=0 faces +Y (back); front is -Y
        row.append(bm.verts.new((math.sin(a)*rr*1.0, math.cos(a)*rr*0.9, z + 0.02*math.cos(a*4)*v)))
    grid.append(row)
for j in range(NZ):
    for i in range(NA):
        bm.faces.new((grid[j][i], grid[j][i+1], grid[j+1][i+1], grid[j+1][i]))
bm.to_mesh(cm); bm.free()
cape = bpy.data.objects.new("Cape", cm); sc.collection.objects.link(cape)
bpy.context.view_layer.objects.active = cape; cape.select_set(True)
sol = cape.modifiers.new("Solid", 'SOLIDIFY'); sol.thickness = 0.012; sol.offset = 1
fin(cape, CAPE, sub=1)
cyl("CapeClasp", (0,-0.2,1.40), 0.02, 0.02, 0.01, BASE, rot=(math.pi/2,0,0), sub=0, verts=16)

# --- Parent everything to a turntable empty, spin 360 over 120 frames
spin = bpy.data.objects.new("Turntable_Spin", None); sc.collection.objects.link(spin)
for p in parts: p.parent = spin
sc.frame_start, sc.frame_end = 1, 120
spin.rotation_euler = (0,0,0); spin.keyframe_insert("rotation_euler", frame=1)
spin.rotation_euler = (0,0,2*math.pi); spin.keyframe_insert("rotation_euler", frame=121)
for fc in spin.animation_data.action.layers[0].strips[0].channelbags[0].fcurves if hasattr(spin.animation_data.action,"layers") else spin.animation_data.action.fcurves:
    for k in fc.keyframe_points: k.interpolation = 'LINEAR'

# --- Camera, light, world
cam = bpy.data.objects.new("Cam", bpy.data.cameras.new("Cam")); sc.collection.objects.link(cam)
cam.location = (0, -4.2, 1.1); cam.rotation_euler = (math.radians(88), 0, 0); cam.data.lens = 70; sc.camera = cam
for n, loc, e in (("Key", (2.5,-3,3.5), 600), ("Fill", (-3,-2,1.5), 200), ("Rim", (0,3,3), 400)):
    l = bpy.data.objects.new(n, bpy.data.lights.new(n, 'AREA')); l.data.energy = e; l.data.size = 2
    l.location = loc; sc.collection.objects.link(l)
    l.rotation_euler = (Vector((0,0,1.0)) - Vector(loc)).to_track_quat('-Z','Y').to_euler()
w = bpy.data.worlds.new("W"); w.use_nodes = True
w.node_tree.nodes["Background"].inputs[0].default_value = (0.82,0.82,0.84,1); sc.world = w

bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, "stylized_woman.blend"))
if "--render" in sys.argv:
    sc.render.engine = 'CYCLES'; sc.cycles.device='CPU'; sc.cycles.samples=24; sc.cycles.use_denoising=False
    sc.render.resolution_x, sc.render.resolution_y = 600, 800
    for f, name in ((1,"front"),(30,"side"),(60,"back")):
        sc.frame_set(f); sc.render.filepath = os.path.join(OUT, f"preview_{name}.png"); bpy.ops.render.render(write_still=True)
