---
name: blender-clean-modeling
description: Build clean, single-surface stylized characters/props in Blender via Python (bpy). Use when scripting Blender models, when a model looks "blobby/made of primitives", or when asked for cleaner topology.
---

# Clean scripted modeling in Blender (bpy)

Problem with primitive-stacking (spheres/cones glued together): visible seams, intersecting
surfaces, doll-like look, unusable topology. Instead build ONE continuous surface per part.

## Pipeline (blockout -> unify -> clean -> detail)
1. **Body/limbs: Skin modifier on a vertex skeleton.** Create verts+edges (spine, arms,
   legs, neck), set per-vertex `skin_vertices[0].data[i].radius`. Stack: Mirror -> Skin ->
   Subsurf(2) -> Smooth/CorrectiveSmooth. Gives clean quad base mesh in one object.
2. **Revolved shapes (coat skirt, beret, turntable): Screw modifier** on a profile curve/edge
   line instead of hand-built rings.
3. **Merge parts: Voxel Remesh** (`modifiers.new(type='REMESH'); mode='VOXEL'`,
   voxel_size ~0.005-0.01) on joined blockout -> removes intersections. Or Metaballs ->
   convert to mesh -> remesh for blobby unions.
4. **Retopo: Quadriflow** (`bpy.ops.object.quadriflow_remesh(target_faces=...)`) after voxel
   remesh (Quadriflow does not fix intersections). Optional cleanup: BRM Remesh Cleanup.
5. **Project detail back: Shrinkwrap** (vertex groups for head/body/hands) onto the remesh.
6. **Cloth parts (cape): plane + Solidify + Cloth sim** settled for N frames, then apply;
   or Shrinkwrap with offset onto the body.
7. **Hair/belts/straps: Curve objects with bevel depth + taper curve**, convert to mesh.
8. **Face:** don't glue spheres on. Sculpt-like edits on the head mesh: proportional edits
   (`bmesh` verts by distance falloff) for nose/brow/chin, inset+extrude eye sockets,
   separate eyeball spheres inside sockets, eyelids as part of the head.
9. **Shading:** `shade_smooth_by_angle` / Smooth-by-Angle, WeightedNormal, Bevel for hard edges.

## Hygiene
- Apply scale (`transform_apply`), sensible origins, name everything, collections per part.
- Mirror modifier for symmetry; keep modifiers live until export.
- Headless render on CPU: Cycles (EEVEE/Workbench need GPU/EGL). pip `bpy` works.
- Clay+wireframe turntable: Wireframe modifier on a duplicate or Freestyle; empty parent rotated 0->2pi, LINEAR keys.

## Reality check
References like Tripo/AI "stylized woman" turntables come from image-to-3D generators, then
retopo (Quadriflow / Q Remeshify / RetopoFlow) in Blender. Pure scripting gets a clean
stylized base, not sculpt-level detail.
