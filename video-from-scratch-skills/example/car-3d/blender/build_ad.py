"""
Build + render the detailing ad in Blender (Cycles, path traced).

Run headless:
  blender -b -P build_ad.py -- --out ./render --samples 256
or open in the UI: Scripting tab > open this file > Run (it builds the scene, saves ad.blend next to --out, and stops
unless you pass --render).

What it makes (all timed to the track: 30 fps, 15.1 s = 453 frames, paint "drop" at 2.961 s = frame 89):
  * the car (default: assets/ferrari/car.glb; pass --car your.glb/.blend to use your own, plus --no-clean)
  * photographed workshop HDRI for light + a ground-projected visible backdrop (real floor catches shadows/reflections)
  * hand-built car paint: swirl-scratched + dusty BEFORE the drop, mirror clearcoat AFTER (driven by frame number)
  * 12 camera shots cut on the beat, depth of field, handheld noise, motion blur (shutter starts at the frame so cuts do not smear)
Outputs: <out>/beauty/0000.png ...  and (with --matte) <out>/matte/0000.png : white = car, black = everything else,
so the big type can be put BEHIND the car in post.

Coordinates: shots are authored in the web preview's space (Y up, car front = +Z) and converted with  (x,y,z) -> (-x, z, y).
Tested with Blender 4.2+ / 5.x.
"""
import bpy, bmesh, math, os, sys, argparse
from mathutils import Vector

HERE = os.path.dirname(os.path.abspath(__file__))
argv = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else sys.argv[1:]   # blender -b -P x.py -- args   OR   python x.py args
ap = argparse.ArgumentParser()
ap.add_argument('--car', default=os.path.join(HERE, '..', 'assets', 'ferrari', 'car_plain.glb'))
ap.add_argument('--hdri', default=os.path.join(HERE, '..', 'assets', 'autoshop_01.hdr'))
ap.add_argument('--out', default=os.path.join(HERE, 'render'))
ap.add_argument('--samples', type=int, default=256)
ap.add_argument('--scale', type=int, default=100, help='resolution percent (100 = 1080x1920, 200 = 2160x3840)')
ap.add_argument('--frames', default='0-452', help='e.g. 0-452 or 80-100')
ap.add_argument('--render', action='store_true', help='render the animation after building')
ap.add_argument('--matte', action='store_true', help='render the car matte (white car on black) instead of the beauty pass')
ap.add_argument('--no-clean', action='store_true', help='do not try to strip badges (use for your own model)')
ap.add_argument('--gpu', default='auto', help='auto | none | OPTIX | CUDA | HIP | METAL | ONEAPI')
ap.add_argument('--car-color', default='050f2c', help='gloss paint colour hex (after the drop)')
ap.add_argument('--light', type=float, default=0.25, help='multiplier on the softbox/strip lights (lower = deeper, darker paint reflections)')
ap.add_argument('--world', type=float, default=0.10, help='workshop HDRI lighting strength')
ap.add_argument('--still', default='', help='single photo: "x,y,z,tx,ty,tz,fov" camera in web space (front=+z); renders the glossy AFTER state, no type, no motion blur')
ap.add_argument('--bmw', action='store_true', help='--car is Blender\'s BMW27 demo .blend: strip its studio, hide badges, fit it into the scene')
ap.add_argument('--hide-objs', default='', help='comma list of object-name prefixes to hide from render (debug / removing parts)')
ap.add_argument('--res', default='1080x1920', help='WxH')
ap.add_argument('--fstop', type=float, default=4.0, help='still: aperture (lower = blurrier background)')
args = ap.parse_args(argv)

FPS = 30; DUR = 15.1; DROP = 2.961
F = lambda t: int(round(t * FPS))
DROP_F = F(DROP)                      # 89
END_F = F(DUR) - 1                    # 452

# ---------------------------------------------------------------- shots (web-preview space, post-flip: front=+Z)
# t0, t1, posA, posB, tgtA, tgtB, fovA, fovB, ease, envA, envB
S = [
 (0,      1.481, (3.8,0.8,5.4),  (3.1,0.75,4.6),  (0,0.95,0.5),   (0,0.92,0.5),   34, 30, 'io',  0.2, 0.5),
 (1.481,  2.221, (1.9,0.80,3.0), (1.55,0.74,2.6), (0.7,0.62,1.7), (0.6,0.62,1.6), 28, 22, 'lin', 0.5, 0.9),
 (2.221,  DROP,  (2.6,0.85,4.4), (3.8,0.75,5.2),  (0,0.95,0.5),   (0,0.95,0.5),   34, 34, 'in',  0.9, 1.4),
 (DROP,   4.442, (3.4,0.45,4.8), (2.7,0.5,4.3),   (0,0.85,0.6),   (0,0.82,0.6),   38, 33, 'out', 0.0, 0.9),
 (4.442,  5.182, (2.6,0.34,2.2), (2.25,0.34,1.9), (0.86,0.36,1.16),(0.86,0.36,1.16),26, 22, 'out', 0.8, 1.4),
 (5.182,  5.922, (1.7,0.8,4.0),  (1.25,0.74,3.6), (0.62,0.64,2.0),(0.58,0.64,2.0),24, 20, 'out', 1.0, 1.8),
 (5.922,  7.403, (0.5,3.3,2.8),  (0.3,3.0,0.6),   (0,1.1,0.2),    (0,1.1,0.0),    36, 36, 'io',  0.0, 1.4),
 (7.403,  8.884, (4.9,0.9,3.6),  (4.9,0.95,-2.6), (0,0.85,1.4),   (0,0.85,-1.2),  32, 32, 'io',  0.5, 2.6),
 (8.884,  9.624, (-3.0,0.9,-4.2),(-2.4,0.8,-3.6), (0,0.7,-1.0),   (0,0.7,-1.0),   34, 28, 'out', 1.0, 2.0),
 (9.624, 10.364, (1.9,0.95,-3.5),(1.45,0.9,-3.1), (0.62,0.78,-2.1),(0.58,0.78,-2.1),26, 21, 'out', 0.3, 1.0),
 (10.364,11.845, (0.95,1.05,3.8),(0.55,1.0,3.3),  (0.2,0.85,1.9), (0.15,0.85,1.7), 26, 22, 'io',  0.2, 2.6),
 (11.845, DUR,   (4.4,1.0,5.4),  (5.1,1.1,4.8),   (0,0.95,0.5),   (0,0.95,0.5),   34, 34, 'io',  1.6, 2.3),
]
def W(p):  # web-preview (x,y,z) -> Blender
    return Vector((-p[0], p[2], p[1]))

# ---------------------------------------------------------------- helpers
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)

def fcurves_of(idblock):
    ad = idblock.animation_data
    if not ad or not ad.action: return []
    act = ad.action
    try:
        return list(act.fcurves)
    except Exception:
        out = []
        for layer in act.layers:
            for strip in layer.strips:
                for cb in strip.channelbags:
                    out.extend(cb.fcurves)
        return out

def sock(node, *names):
    for n in names:
        if n in node.inputs: return node.inputs[n]
    raise KeyError(names)

def setv(node, names, value):
    if isinstance(names, str): names = (names,)
    for n in names:
        if n in node.inputs:
            node.inputs[n].default_value = value
            return True
    return False

def hexcol(h, lin=True):
    h = h.lstrip('#'); r, g, b = [int(h[i:i+2], 16) / 255 for i in (0, 2, 4)]
    f = (lambda c: c ** 2.2) if lin else (lambda c: c)
    return (f(r), f(g), f(b), 1.0)

def new_mat(name):
    m = bpy.data.materials.new(name); m.use_nodes = True
    nt = m.node_tree; nt.nodes.clear()
    out = nt.nodes.new('ShaderNodeOutputMaterial'); out.location = (800, 0)
    bsdf = nt.nodes.new('ShaderNodeBsdfPrincipled'); bsdf.location = (400, 0)
    nt.links.new(bsdf.outputs['BSDF'], out.inputs['Surface'])
    return m, nt, bsdf

def pbr(name, color=(0.5, 0.5, 0.5, 1), metal=0.0, rough=0.5, coat=0.0, coat_rough=0.03, emit=None, emit_str=0.0,
        trans=0.0, ior=1.45, alpha=1.0):
    m, nt, b = new_mat(name)
    setv(b, 'Base Color', color); setv(b, 'Metallic', metal); setv(b, 'Roughness', rough)
    setv(b, ('Coat Weight', 'Clearcoat'), coat); setv(b, ('Coat Roughness', 'Clearcoat Roughness'), coat_rough)
    setv(b, 'IOR', ior); setv(b, ('Transmission Weight', 'Transmission'), trans); setv(b, 'Alpha', alpha)
    if emit is not None:
        setv(b, ('Emission Color', 'Emission'), emit); setv(b, 'Emission Strength', emit_str)
    return m

def drv(idblock_or_sock, prop, index, expr):
    """driver on a node socket default_value (index = -1 for scalars)"""
    s = idblock_or_sock
    fc = s.driver_add(prop, index) if index >= 0 else s.driver_add(prop)
    d = fc.driver; d.type = 'SCRIPTED'; d.expression = expr
    return fc

def switch(before, after):  # value that flips at the drop frame
    return f"({before})+(({after})-({before}))*(frame>={DROP_F})"

# ---------------------------------------------------------------- textures for paint
def build_paint(gloss_hex):
    m, nt, b = new_mat('Body_Color')
    N = nt.nodes; L = nt.links
    texco = N.new('ShaderNodeTexCoord'); texco.location = (-1400, 0)
    # --- swirl scratches: rings (wave) distorted by noise, several scales, as a bump on the clearcoat
    mp = N.new('ShaderNodeMapping'); mp.location = (-1200, 200); mp.inputs['Scale'].default_value = (6, 6, 6)
    L.new(texco.outputs['Object'], mp.inputs['Vector'])
    noise = N.new('ShaderNodeTexNoise'); noise.location = (-1000, 300); noise.inputs['Scale'].default_value = 5.0
    noise.inputs['Detail'].default_value = 2.0
    L.new(mp.outputs['Vector'], noise.inputs['Vector'])
    wave = N.new('ShaderNodeTexWave'); wave.location = (-800, 300); wave.wave_type = 'RINGS'
    wave.inputs['Scale'].default_value = 9.0; wave.inputs['Distortion'].default_value = 6.0
    wave.inputs['Detail'].default_value = 3.0; wave.inputs['Detail Scale'].default_value = 3.0
    L.new(mp.outputs['Vector'], wave.inputs['Vector'])
    ramp = N.new('ShaderNodeValToRGB'); ramp.location = (-600, 300)
    ramp.color_ramp.elements[0].position = 0.72; ramp.color_ramp.elements[1].position = 0.78   # thin lines only
    L.new(wave.outputs['Fac'], ramp.inputs['Fac'])
    mul = N.new('ShaderNodeMath'); mul.operation = 'MULTIPLY'; mul.location = (-400, 300)
    L.new(ramp.outputs['Color'], mul.inputs[0]); L.new(noise.outputs['Fac'], mul.inputs[1])
    bump = N.new('ShaderNodeBump'); bump.location = (-200, 250); bump.inputs['Distance'].default_value = 0.002
    L.new(mul.outputs['Value'], bump.inputs['Height'])
    drv(bump.inputs['Strength'], 'default_value', -1, switch(1.0, 0.0))        # swirls vanish on the drop
    # --- orange peel (tiny, always on, very low)
    mp2 = N.new('ShaderNodeMapping'); mp2.location = (-1200, -200); mp2.inputs['Scale'].default_value = (260, 260, 260)
    L.new(texco.outputs['Object'], mp2.inputs['Vector'])
    peel = N.new('ShaderNodeTexNoise'); peel.location = (-1000, -200); peel.inputs['Detail'].default_value = 1.0
    L.new(mp2.outputs['Vector'], peel.inputs['Vector'])
    bump2 = N.new('ShaderNodeBump'); bump2.location = (-200, -150); bump2.inputs['Strength'].default_value = 0.06
    bump2.inputs['Distance'].default_value = 0.0004
    L.new(peel.outputs['Fac'], bump2.inputs['Height'])
    # --- metallic flake (fine bump on the base layer)
    mp3 = N.new('ShaderNodeMapping'); mp3.location = (-1200, -500); mp3.inputs['Scale'].default_value = (1800, 1800, 1800)
    L.new(texco.outputs['Object'], mp3.inputs['Vector'])
    flk = N.new('ShaderNodeTexVoronoi'); flk.location = (-1000, -500); flk.feature = 'F1'
    L.new(mp3.outputs['Vector'], flk.inputs['Vector'])
    bump3 = N.new('ShaderNodeBump'); bump3.location = (-200, -450); bump3.inputs['Strength'].default_value = 0.25
    bump3.inputs['Distance'].default_value = 0.0003
    L.new(flk.outputs['Distance'], bump3.inputs['Height'])
    L.new(bump3.outputs['Normal'], b.inputs['Normal'])
    # --- dust film (dull colour + streak mask) before the drop
    dust = N.new('ShaderNodeTexNoise'); dust.location = (-1000, 700); dust.inputs['Scale'].default_value = 2.5
    L.new(texco.outputs['Object'], dust.inputs['Vector'])
    dmix = N.new('ShaderNodeMix'); dmix.data_type = 'RGBA'; dmix.location = (0, 500)
    dull = hexcol('222c44'); dustc = hexcol('5c5a54'); gloss = hexcol(gloss_hex)
    dmix.inputs['A'].default_value = dull; dmix.inputs['B'].default_value = dustc
    L.new(dust.outputs['Fac'], dmix.inputs['Factor'])
    colmix = dmix  # dull+dust before
    # base colour driven per channel: before = dull/dust blend (static mix), after = gloss
    gl = N.new('ShaderNodeRGB'); gl.location = (0, 700); gl.outputs[0].default_value = gloss
    sw = N.new('ShaderNodeMix'); sw.data_type = 'RGBA'; sw.location = (200, 500)
    L.new(colmix.outputs['Result'], sw.inputs['A']); L.new(gl.outputs[0], sw.inputs['B'])
    drv(sw.inputs['Factor'], 'default_value', -1, f"1.0*(frame>={DROP_F})")
    L.new(sw.outputs['Result'], b.inputs['Base Color'])
    setv(b, 'Metallic', 0.35)
    drv(sock(b, 'Roughness'), 'default_value', -1, switch(0.55, 0.12))
    drv(sock(b, 'Coat Weight', 'Clearcoat'), 'default_value', -1, switch(0.6, 1.0))
    drv(sock(b, 'Coat Roughness', 'Clearcoat Roughness'), 'default_value', -1, switch(0.35, 0.02))
    # clearcoat normal: swirls + peel (Coat Normal exists in 4.x+)
    add = N.new('ShaderNodeVectorMath'); add.operation = 'ADD'; add.location = (200, 150)
    L.new(bump.outputs['Normal'], add.inputs[0]); L.new(bump2.outputs['Normal'], add.inputs[1])
    nrm = N.new('ShaderNodeVectorMath'); nrm.operation = 'NORMALIZE'; nrm.location = (350, 150)
    L.new(add.outputs['Vector'], nrm.inputs[0])
    if 'Coat Normal' in b.inputs: L.new(nrm.outputs['Vector'], b.inputs['Coat Normal'])
    return m

# ---------------------------------------------------------------- car materials
def make_materials(gloss_hex):
    M = {}
    M['Body_Color'] = build_paint(gloss_hex)
    M['metal_gray'] = pbr('metal_gray', (0.35, 0.36, 0.39, 1), metal=1, rough=0.4)
    M['metal_chrome'] = pbr('metal_chrome', (0.85, 0.85, 0.85, 1), metal=1, rough=0.06)
    M['Tires'] = pbr('Tires', (0.006, 0.006, 0.007, 1), rough=0.7)
    tn = M['Tires'].node_tree; tb = [n for n in tn.nodes if n.type == 'BSDF_PRINCIPLED'][0]
    tco = tn.nodes.new('ShaderNodeTexCoord'); tmp = tn.nodes.new('ShaderNodeMapping'); tmp.inputs['Scale'].default_value = (400, 400, 400)
    tno = tn.nodes.new('ShaderNodeTexNoise'); tbu = tn.nodes.new('ShaderNodeBump'); tbu.inputs['Strength'].default_value = 0.4; tbu.inputs['Distance'].default_value = 0.0005
    tn.links.new(tco.outputs['Object'], tmp.inputs['Vector']); tn.links.new(tmp.outputs['Vector'], tno.inputs['Vector']); tn.links.new(tno.outputs['Fac'], tbu.inputs['Height']); tn.links.new(tbu.outputs['Normal'], tb.inputs['Normal'])
    tao = tn.nodes.new('ShaderNodeAmbientOcclusion'); tao.inputs['Distance'].default_value = 0.12; tmx = tn.nodes.new('ShaderNodeMath'); tmx.operation = 'MULTIPLY'
    tn.links.new(tao.outputs['AO'], tmx.inputs[0]); tmx.inputs[1].default_value = 1.0; tn.links.new(tmx.outputs['Value'], tb.inputs['Roughness'])
    M['Ferrari_Yellow'] = pbr('trim_dark', (0.02, 0.02, 0.025, 1), metal=0.8, rough=0.4)
    # carbon: checker twill under clearcoat
    cm, nt, b = new_mat('Carbon_Fiber')
    tc = nt.nodes.new('ShaderNodeTexCoord'); ck = nt.nodes.new('ShaderNodeTexChecker')
    ck.inputs['Scale'].default_value = 220; ck.inputs['Color1'].default_value = (0.004, 0.004, 0.005, 1); ck.inputs['Color2'].default_value = (0.03, 0.03, 0.035, 1)
    nt.links.new(tc.outputs['UV'], ck.inputs['Vector']); nt.links.new(ck.outputs['Color'], b.inputs['Base Color'])
    setv(b, 'Roughness', 0.3); setv(b, ('Coat Weight', 'Clearcoat'), 1.0); setv(b, ('Coat Roughness', 'Clearcoat Roughness'), 0.03)
    M['Carbon_Fiber'] = cm
    M['Glass_Gray'] = pbr('Glass_Gray', (0.02, 0.025, 0.03, 1), rough=0.0, trans=1.0, ior=1.52)
    M['Projector_Glass'] = pbr('Projector_Glass', (0.9, 0.93, 0.96, 1), rough=0.0, trans=1.0)
    M['Taillight_Glass'] = pbr('Taillight_Glass', (0.5, 0.0, 0.0, 1), rough=0.05, trans=0.5, emit=(1, 0.05, 0.02, 1), emit_str=0.15)
    M['Turn_Signal_LED'] = pbr('Turn_Signal_LED', (0.5, 0.2, 0.0, 1), rough=0.3, emit=(1, 0.45, 0.05, 1), emit_str=6.0)
    M['plastic_gray'] = pbr('plastic_gray', (0.012, 0.012, 0.015, 1), rough=0.5)
    M['Leather'] = pbr('Leather', (0.012, 0.01, 0.009, 1), rough=0.5)
    M['Leather_red'] = pbr('Leather_red', (0.1, 0.005, 0.008, 1), rough=0.5)
    M['Interior_dark'] = pbr('Interior_dark', (0.015, 0.015, 0.017, 1), metal=0.3, rough=0.5)
    M['Interior_light'] = pbr('Interior_light', (0.03, 0.03, 0.035, 1), rough=0.6)
    M['Carpet'] = pbr('Carpet', (0.005, 0.005, 0.006, 1), rough=0.95)
    return M

# ---------------------------------------------------------------- badge removal (boxes in web-preview PRE-flip space, y up, front = -z)
BX = [(-.12,.12,.22,.36,-2.26,-2.14), (-.1,.1,.54,.65,-2.15,-2.03), (-.12,.12,.34,.5,2.14,2.33), (-.45,.45,.76,1.0,1.85,2.26),
      (-1.02,-.84,.28,.46,.74,1.3), (.84,1.02,.28,.46,.74,1.3), (-1.06,-.84,.66,.92,-.7,-.42), (.84,1.06,.66,.92,-.7,-.42)]
def strip_badges(objs):
    n = 0
    for o in objs:
        base = o.name.split('.')[0]
        if o.type != 'MESH' or base not in ('chrome', 'interior_dark'): continue
        boxes = BX if base == 'chrome' else BX[4:]
        bm = bmesh.new(); bm.from_mesh(o.data); mw = o.matrix_world
        def inb(v):
            w = mw @ v.co; p = (w.x, w.z, -w.y)        # Blender world -> web pre-flip space
            return any(b[0] < p[0] < b[1] and b[2] < p[1] < b[3] and b[4] < p[2] < b[5] for b in boxes)
        dead = [f for f in bm.faces if all(inb(v) for v in f.verts)]
        n += len(dead); bmesh.ops.delete(bm, geom=dead, context='FACES')
        bm.to_mesh(o.data); bm.free()
    for o in objs:
        base = o.name.split('.')[0]
        if base in ('blue', 'steering_centre') or base.startswith('centre'): o.hide_render = True; o.hide_viewport = True
    print('badge faces removed:', n)

# ---------------------------------------------------------------- environment: world light + ground-projected backdrop
def build_env(hdri_path, H=2.2, R=60.0):
    scn = bpy.context.scene
    img = bpy.data.images.load(hdri_path)
    for cs in ('Linear Rec.709', 'Linear', 'Linear CIE-XYZ E'):
        try: img.colorspace_settings.name = cs; break
        except Exception: pass
    w = bpy.data.worlds.new('World'); scn.world = w; w.use_nodes = True; nt = w.node_tree; nt.nodes.clear()
    tc = nt.nodes.new('ShaderNodeTexCoord'); mp = nt.nodes.new('ShaderNodeMapping'); et = nt.nodes.new('ShaderNodeTexEnvironment')
    bg = nt.nodes.new('ShaderNodeBackground'); out = nt.nodes.new('ShaderNodeOutputWorld')
    et.image = img; nt.links.new(tc.outputs['Generated'], mp.inputs['Vector']); nt.links.new(mp.outputs['Vector'], et.inputs['Vector'])
    nt.links.new(et.outputs['Color'], bg.inputs['Color']); nt.links.new(bg.outputs['Background'], out.inputs['Surface'])
    bg.inputs['Strength'].default_value = args.world
    # reflections sweep: world rotation animated per shot (like the web preview)
    for s in S:
        for fr, v in ((F(s[0]), s[9]), (max(F(s[1]) - 1, F(s[0])), s[10])):
            mp.inputs['Rotation'].default_value[2] = v
            mp.inputs['Rotation'].keyframe_insert('default_value', index=2, frame=fr)
    # --- ground-projected sky mesh (floor on z=0, walls = photo)
    segs, rings = 128, 64
    bm = bmesh.new(); uvl = bm.loops.layers.uv.new('UV')
    verts = {}
    def pos_dir(ix, iy):
        lon = 2 * math.pi * ix / segs; lat = math.pi * (0.5 - iy / rings)          # +90 .. -90 deg
        d = Vector((math.cos(lat) * math.cos(lon), math.cos(lat) * math.sin(lon), math.sin(lat)))
        if d.z < -1e-4:
            hxy = math.hypot(d.x, d.y); t = H / (-d.z)
            if t * hxy <= R: p = d * t
            else: p = Vector((d.x / hxy * R, d.y / hxy * R, d.z / hxy * R))        # clamp to the wall radius
        else: p = d * R
        return d, p
    grid = []
    for iy in range(rings + 1):
        row = []
        for ix in range(segs + 1):
            d, p = pos_dir(ix % segs, iy); v = bm.verts.new(p + Vector((0, 0, H))); row.append((v, d))
        grid.append(row)
    def uv_of(d):
        return (-math.atan2(d.y, d.x) / (2 * math.pi) + 0.5, math.atan2(d.z, math.hypot(d.x, d.y)) / math.pi + 0.5)
    for iy in range(rings):
        for ix in range(segs):
            a, b, c, d_ = grid[iy][ix], grid[iy][ix + 1], grid[iy + 1][ix + 1], grid[iy + 1][ix]
            try: f = bm.faces.new((a[0], b[0], c[0], d_[0]))
            except ValueError: continue
            us = [uv_of(q[1]) for q in (a, b, c, d_)]
            umin = min(u[0] for u in us)
            for loop, uvp in zip(f.loops, us):
                u = uvp[0]
                if max(x[0] for x in us) - umin > 0.5 and u < 0.5: u += 1.0
                loop[uvl].uv = (u, uvp[1])
    # split into floor (z ~ 0) and dome
    floor_faces = [f for f in bm.faces if all(abs(v.co.z) < 1e-3 for v in f.verts)]
    me_f = bpy.data.meshes.new('floor'); me_d = bpy.data.meshes.new('dome')
    bm2 = bm.copy()
    bmesh.ops.delete(bm, geom=[f for f in bm.faces if f not in floor_faces], context='FACES_ONLY'); bm.to_mesh(me_f)
    fd = [f for f in bm2.faces if all(abs(v.co.z) < 1e-3 for v in f.verts)]
    bmesh.ops.delete(bm2, geom=fd, context='FACES_ONLY'); bm2.to_mesh(me_d); bm.free(); bm2.free()
    floor = bpy.data.objects.new('floor', me_f); dome = bpy.data.objects.new('dome', me_d)
    scn.collection.objects.link(floor); scn.collection.objects.link(dome)
    # materials
    def tex_node(nt):
        tc2 = nt.nodes.new('ShaderNodeTexCoord'); t = nt.nodes.new('ShaderNodeTexImage'); t.image = img; t.extension = 'REPEAT'
        nt.links.new(tc2.outputs['UV'], t.inputs['Vector']); return t
    dm, nt, _b = new_mat('dome'); nt.nodes.clear()
    o = nt.nodes.new('ShaderNodeOutputMaterial'); e = nt.nodes.new('ShaderNodeEmission'); t = tex_node(nt)
    nt.links.new(t.outputs['Color'], e.inputs['Color']); nt.links.new(e.outputs['Emission'], o.inputs['Surface'])
    e.inputs['Strength'].default_value = 0.38; dome.data.materials.append(dm)
    dome.visible_shadow = False; dome.visible_diffuse = False; dome.visible_glossy = False; dome.visible_transmission = False
    fm, nt, b = new_mat('floor'); t = tex_node(nt)
    gain = nt.nodes.new('ShaderNodeMath'); gain.operation = 'MULTIPLY'
    mix = nt.nodes.new('ShaderNodeVectorMath'); mix.operation = 'SCALE'; mix.inputs['Scale'].default_value = 0.20
    nt.links.new(t.outputs['Color'], mix.inputs[0]); nt.links.new(mix.outputs['Vector'], b.inputs['Base Color'])
    setv(b, ('Specular IOR Level', 'Specular'), 0.8)
    fco = nt.nodes.new('ShaderNodeTexCoord'); fmp = nt.nodes.new('ShaderNodeMapping'); fmp.inputs['Scale'].default_value = (1.6, 1.6, 1.6)
    fno = nt.nodes.new('ShaderNodeTexNoise'); fno.inputs['Scale'].default_value = 1.1; fno.inputs['Detail'].default_value = 4.0
    frp = nt.nodes.new('ShaderNodeValToRGB'); frp.color_ramp.elements[0].color = (0.16, 0.16, 0.16, 1); frp.color_ramp.elements[1].color = (0.34, 0.34, 0.34, 1)
    nt.links.new(fco.outputs['Object'], fmp.inputs['Vector']); nt.links.new(fmp.outputs['Vector'], fno.inputs['Vector']); nt.links.new(fno.outputs['Fac'], frp.inputs['Fac']); nt.links.new(frp.outputs['Color'], b.inputs['Roughness'])
    floor.data.materials.append(fm)
    return floor, dome

# ---------------------------------------------------------------- camera
def build_camera(target_empty_loc=Vector((0, 0.5, 0.8))):
    scn = bpy.context.scene
    cd = bpy.data.cameras.new('cam'); cd.sensor_fit = 'VERTICAL'; cd.sensor_height = 24.0; cd.clip_start = 0.05; cd.clip_end = 200
    cam = bpy.data.objects.new('cam', cd); scn.collection.objects.link(cam); scn.camera = cam
    tgt = bpy.data.objects.new('target', None); tgt.empty_display_type = 'PLAIN_AXES'; scn.collection.objects.link(tgt)
    c = cam.constraints.new('TRACK_TO'); c.target = tgt; c.track_axis = 'TRACK_NEGATIVE_Z'; c.up_axis = 'UP_Y'
    cd.dof.use_dof = True; cd.dof.focus_object = tgt
    ease_map = {'lin': ('LINEAR', 'AUTO'), 'io': ('SINE', 'EASE_IN_OUT'), 'in': ('SINE', 'EASE_IN'), 'out': ('SINE', 'EASE_OUT')}
    for s in S:
        f0, f1 = F(s[0]), max(F(s[1]) - 1, F(s[0]) + 1)
        for fr, pk, tk, fk in ((f0, s[2], s[4], s[6]), (f1, s[3], s[5], s[7])):
            cam.location = W(pk); cam.keyframe_insert('location', frame=fr)
            tgt.location = W(tk); tgt.keyframe_insert('location', frame=fr)
            cd.lens = 12.0 / math.tan(math.radians(fk) / 2); cd.keyframe_insert('lens', frame=fr)
            dist = (W(pk) - W(tk)).length
            cd.dof.aperture_fstop = 2.8 if dist < 3.0 else 5.6
            cd.dof.keyframe_insert('aperture_fstop', frame=fr)
    # interpolation: ease inside a shot, hold (CONSTANT) across the cut
    for idb in (cam, tgt, cd):
        for fc in fcurves_of(idb):
            kps = fc.keyframe_points
            for i, k in enumerate(kps):
                shot = next((s for s in S if F(s[0]) <= k.co[0] <= max(F(s[1]) - 1, F(s[0]) + 1)), None)
                if i % 2 == 1 or shot is None: k.interpolation = 'CONSTANT'                      # shot end key -> hold into next cut
                else:
                    it, ez = ease_map[shot[8]]; k.interpolation = it; k.easing = ez
    # handheld
    for idb, st in ((cam, 0.012), (tgt, 0.006)):
        for fc in fcurves_of(idb):
            if fc.data_path != 'location': continue
            m = fc.modifiers.new('NOISE'); m.scale = 9.0; m.strength = st; m.phase = fc.array_index * 7.3 + (3 if idb is tgt else 0)
    return cam, tgt

# ---------------------------------------------------------------- giant type IN the scene, behind the car
BEHIND = {0: ('hook', .19, 4), 2: ('watch', .20, 4), 3: ('corr', .22, 4), 7: ('zero', .23, 4.5), 11: ('book', .22, 4)}
def build_type(cam):
    scn = bpy.context.scene; ease_map = {'lin': ('LINEAR', 'AUTO'), 'io': ('SINE', 'EASE_IN_OUT'), 'in': ('SINE', 'EASE_IN'), 'out': ('SINE', 'EASE_OUT')}
    for si, (name, yoff, dist) in BEHIND.items():
        path = os.path.join(HERE, 'type', name + '.png')
        if not os.path.exists(path): print('missing type png', path); continue
        img = bpy.data.images.load(path); img.alpha_mode = 'STRAIGHT'; aspect = img.size[0] / img.size[1]
        bpy.ops.mesh.primitive_plane_add(size=1); o = bpy.context.active_object; o.name = 'type_' + name
        m = bpy.data.materials.new('type_' + name); m.use_nodes = True; nt = m.node_tree; nt.nodes.clear()
        tx = nt.nodes.new('ShaderNodeTexImage'); tx.image = img; tx.interpolation = 'Cubic'
        em = nt.nodes.new('ShaderNodeEmission'); em.inputs['Strength'].default_value = 0.85
        tr = nt.nodes.new('ShaderNodeBsdfTransparent'); mx = nt.nodes.new('ShaderNodeMixShader'); out = nt.nodes.new('ShaderNodeOutputMaterial')
        nt.links.new(tx.outputs['Color'], em.inputs['Color']); nt.links.new(tx.outputs['Alpha'], mx.inputs['Fac'])
        nt.links.new(tr.outputs['BSDF'], mx.inputs[1]); nt.links.new(em.outputs['Emission'], mx.inputs[2]); nt.links.new(mx.outputs['Shader'], out.inputs['Surface'])
        o.data.materials.append(m)
        for a in ('visible_diffuse', 'visible_glossy', 'visible_shadow', 'visible_transmission', 'visible_volume_scatter'):
            try: setattr(o, a, False)
            except Exception: pass
        c = o.constraints.new('COPY_ROTATION'); c.target = cam
        s_ = S[si]; f0, f1 = F(s_[0]), max(F(s_[1]) - 1, F(s_[0]) + 1)
        for fr, pk, tk, fk in ((f0, s_[2], s_[4], s_[6]), (f1, s_[3], s_[5], s_[7])):
            cp, tp = W(pk), W(tk); d = tp - cp; L = d.length; dn = d.normalized()
            vis_h = 2 * (L + dist) * math.tan(math.radians(fk) / 2); vis_w = vis_h * 1080 / 1920
            up = (Vector((0, 0, 1)) - dn * dn.z).normalized()
            o.location = tp + dn * dist + up * (yoff * vis_h)
            o.scale = (vis_w, vis_w / aspect, 1)
            o.keyframe_insert('location', frame=fr); o.keyframe_insert('scale', frame=fr)
        for fc in fcurves_of(o):
            for k in fc.keyframe_points: k.interpolation, k.easing = ease_map[s_[8]]
        for fr, hid in ((f0 - 1, True), (f0, False), (f1, False), (f1 + 1, True)):
            o.hide_render = hid; o.keyframe_insert('hide_render', frame=fr)
        for fc in fcurves_of(o):
            if fc.data_path == 'hide_render':
                for k in fc.keyframe_points: k.interpolation = 'CONSTANT'

# ---------------------------------------------------------------- render setup
def setup_render(scn, f0, f1):
    r = scn.render
    r.engine = 'CYCLES'; r.resolution_x, r.resolution_y = [int(v) for v in args.res.lower().split('x')]; r.resolution_percentage = args.scale
    r.use_overwrite = False; r.use_placeholder = True   # resumable: re-running skips frames already on disk
    r.use_compositing = False; r.use_sequencer = False   # imported scenes can carry glare/ghost compositor nodes
    r.fps = FPS; scn.frame_start = f0; scn.frame_end = f1
    c = scn.cycles; c.samples = args.samples; c.use_denoising = True
    try: c.denoiser = 'OPENIMAGEDENOISE'
    except Exception: pass
    c.max_bounces = 10; c.glossy_bounces = 8; c.transmission_bounces = 8; c.transparent_max_bounces = 12
    c.sample_clamp_indirect = 8.0
    r.use_motion_blur = not args.still; r.motion_blur_shutter = 0.3
    try: c.motion_blur_position = 'START'
    except Exception: pass
    scn.view_settings.view_transform = 'AgX' if 'AgX' in [i.identifier for i in scn.view_settings.bl_rna.properties['view_transform'].enum_items] else 'Filmic'
    try: scn.view_settings.look = 'AgX - High Contrast'
    except Exception: pass
    scn.view_settings.exposure = 0.0
    r.image_settings.file_format = 'PNG'; r.image_settings.color_mode = 'RGB'; r.image_settings.color_depth = '8'
    # GPU
    if args.gpu.lower() != 'none':
        try:
            pref = bpy.context.preferences.addons['cycles'].preferences
            kinds = ['OPTIX', 'CUDA', 'HIP', 'METAL', 'ONEAPI'] if args.gpu.lower() == 'auto' else [args.gpu.upper()]
            for kd in kinds:
                try:
                    pref.compute_device_type = kd; pref.get_devices()
                    devs = [d for d in pref.devices if d.type != 'CPU']
                    if devs:
                        for d in pref.devices: d.use = True
                        scn.cycles.device = 'GPU'; print('GPU:', kd, [d.name for d in devs]); break
                except Exception: continue
        except Exception as e:
            print('GPU setup skipped:', e)

def add_lights():
    scn = bpy.context.scene
    def area(name, loc, rot, size, energy, color=(1, 1, 1), shape='RECTANGLE', sy=None):
        ld = bpy.data.lights.new(name, 'AREA'); ld.energy = energy * args.light; ld.color = color; ld.shape = shape; ld.size = size
        if sy: ld.size_y = sy
        o = bpy.data.objects.new(name, ld); o.location = loc; o.rotation_euler = rot; scn.collection.objects.link(o)
        o.visible_camera = False    # lights light the scene but are never seen as glowing shapes
        return o
    area('softbox_top', (0, 0.3, 4.2), (0, 0, 0), 1.6, 2600, sy=4.0)
    area('strip_L', (-4.2, 0.0, 1.6), (math.radians(90), 0, math.radians(-90)), 0.5, 2200, sy=6.0)
    area('strip_R', (4.2, 0.0, 1.6), (math.radians(90), 0, math.radians(90)), 0.5, 2200, sy=6.0)
    area('rim_warm', (-3.0, -5.5, 1.5), (math.radians(80), 0, math.radians(-30)), 1.5, 120, (1.0, 0.4, 0.15))
    area('rim_cool', (3.5, -5.0, 1.5), (math.radians(80), 0, math.radians(30)), 1.5, 220, (0.4, 0.75, 1.0))

# ================================================================= main
def load_bmw_blend(path):
    """Blender's CC0-style 'BMW27' benchmark car: open the file, strip its studio, hide badges/plate, fit it to my scene (front = +Y, 4.5 m long)."""
    bpy.ops.wm.open_mainfile(filepath=os.path.abspath(path)); scn = bpy.context.scene
    for o in list(bpy.data.objects):
        if o.type in ('CAMERA', 'LIGHT') or o.name == '1M': bpy.data.objects.remove(o)        # its studio + a second copy of the car
    for o in bpy.data.objects:
        base = o.name.split('.')[0]
        if base in ('RoundelFront', 'RoundelBack', 'TireRoundel', 'plate', 'carRigArrow', 'carRigOutline', 'Floor'): o.hide_render = True; o.hide_viewport = False   # Floor stays: the wheel FLOOR constraints use it
    hide = [h for h in args.hide_objs.split(',') if h]
    for o in bpy.data.objects:
        if any(o.name.startswith(h) for h in hide): o.hide_render = True
    def excl(lc, names):
        for c in lc.children:
            if c.name in names: c.exclude = True
            else: excl(c, names)
    excl(bpy.context.view_layer.layer_collection, {'Collection 11', 'Collection 1'})        # wheel/brake templates (still instanced by the wheel empties)
    # The car is left exactly as authored (its wheel constraints/drivers break if it is scaled or rotated).
    # Instead my studio is put into the car's own space:  p_native = c + R(-rot) * (p_scene / sc)
    from mathutils import Matrix
    sc = 4.5 / 5.96; rot = -math.pi / 2; c = Vector((0.56, 0, 0))
    return Matrix.Translation(c) @ Matrix.Rotation(-rot, 4, 'Z') @ Matrix.Scale(1 / sc, 4), sc

def main():
    ext = os.path.splitext(args.car)[1].lower()
    if ext == '.blend' and args.bmw:
        args.no_clean = True
        ENV_XF, ENV_SC = load_bmw_blend(args.car); scn = bpy.context.scene
        bpy.context.view_layer.update()
        car_objs = list(bpy.data.objects)
        before = set()
    else:
        reset(); scn = bpy.context.scene
        before = set(bpy.data.objects)
    if args.bmw and ext == '.blend': pass
    elif ext in ('.glb', '.gltf'): bpy.ops.import_scene.gltf(filepath=os.path.abspath(args.car))
    elif ext == '.blend':
        with bpy.data.libraries.load(os.path.abspath(args.car), link=False) as (src, dst): dst.objects = src.objects
        for o in dst.objects:
            if o is not None: scn.collection.objects.link(o)
    else: raise SystemExit('unsupported car format: ' + ext)
    if not (args.bmw and ext == '.blend'): car_objs = [o for o in bpy.data.objects if o not in before]
    bpy.context.view_layer.update()
    if not args.no_clean: strip_badges(car_objs)
    M = make_materials(args.car_color)
    for o in car_objs:
        if o.type != 'MESH': continue
        o.pass_index = 1
        for i, slot in enumerate(o.material_slots):
            nm = slot.material.name.split('.')[0] if slot.material else ''
            if not args.no_clean and nm in M: slot.material = M[nm]
    floor, dome = build_env(args.hdri)
    n_before = set(bpy.data.objects)
    add_lights(); cam, tgt = build_camera(); build_type(cam)
    if args.bmw and ext == '.blend':
        env = bpy.data.objects.new('studio_env', None); scn.collection.objects.link(env); env.matrix_world = ENV_XF
        mine = [o for o in bpy.data.objects if (o not in n_before or o in (floor, dome)) and o is not env]
        for o in mine: o.parent = env
        bpy.context.view_layer.update()
    if args.still:
        v = [float(x) for x in args.still.split(',')]
        for idb in (cam, tgt, cam.data): idb.animation_data_clear()
        for o in list(bpy.data.objects):
            if o.name.startswith('type_'): bpy.data.objects.remove(o)
        cam.location = W(v[0:3]); tgt.location = W(v[3:6]); cam.data.lens = 12.0 / math.tan(math.radians(v[6]) / 2)
        cam.data.dof.aperture_fstop = args.fstop
        cam.data.dof.focus_object = None; cam.data.dof.focus_distance = (W(v[0:3]) - Vector((-v[3] + 0.0, v[5] + 0.0, v[4]))).length * (1 / ENV_SC if args.bmw and ext == '.blend' else 1)   # focus on the target
        scn.frame_set(DROP_F + 20); args.frames = f'{DROP_F+20}-{DROP_F+20}'
    f0, f1 = [int(x) for x in args.frames.split('-')]
    setup_render(scn, f0, f1)
    os.makedirs(args.out, exist_ok=True)
    bpy.ops.wm.save_as_mainfile(filepath=os.path.join(args.out, 'ad.blend'))
    if not args.render: print('built ->', os.path.join(args.out, 'ad.blend')); return
    if args.matte:
        scn.cycles.samples = 24; scn.cycles.use_denoising = False
        white, nt, b = new_mat('matte_white'); nt.nodes.clear()
        o = nt.nodes.new('ShaderNodeOutputMaterial'); e = nt.nodes.new('ShaderNodeEmission'); e.inputs['Color'].default_value = (1, 1, 1, 1)
        nt.links.new(e.outputs['Emission'], o.inputs['Surface']); scn.view_layers[0].material_override = white
        floor.is_holdout = True; dome.is_holdout = True
        scn.world.node_tree.nodes['Background'].inputs['Strength'].default_value = 0.0
        scn.view_settings.view_transform = 'Standard'; scn.view_settings.look = 'None'; scn.view_settings.exposure = 0
        scn.render.image_settings.color_mode = 'BW'
        sub = 'matte'
    else: sub = 'beauty'
    scn.render.filepath = os.path.join(args.out, sub, '')
    bpy.ops.render.render(animation=True)

main()
