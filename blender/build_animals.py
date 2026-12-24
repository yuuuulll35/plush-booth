import bpy, sys, os, math
import numpy as np
import openvdb

OUT = os.path.dirname(os.path.abspath(__file__))
HEAD_Y, HW, HH, HZ = .92, 1.146, .86, .87
INK = '#4b3933'

def smin(a, b, k):
    h = np.maximum(k - np.abs(a - b), 0) / k
    return np.minimum(a, b) - h * h * h * k / 6
def smax(a, b, k): return -smin(-a, -b, k)
def step01(a, b, x):
    t = np.clip((x - a) / (b - a), 0, 1); return t * t * (3 - 2 * t)

def ellipsoid(p, c, r):
    q = (p - np.array(c)) / np.array(r); l = np.linalg.norm(q, axis=1)
    return l * (l - 1) / np.maximum(np.linalg.norm(q / np.array(r), axis=1), 1e-9)

def cone(p, a, b, ra, rb, zs=1.):
    a, b = np.array(a, float), np.array(b, float); s = np.array([1, 1, 1 / zs])
    p, a, b = p * s, a * s, b * s
    t = np.clip(((p - a) @ (b - a)) / ((b - a) @ (b - a)), 0, 1)
    return np.linalg.norm(p - a - t[:, None] * (b - a), axis=1) - (ra + (rb - ra) * t * t * (3 - 2 * t))

def bezier_pts(pts, n=28):
    P = np.array(pts, float); P = np.vstack([2 * P[0] - P[1], P, 2 * P[-1] - P[-2]]); out = []
    for i in range(1, len(P) - 2):
        for t in np.linspace(0, 1, n, endpoint=False):
            a, b, c, d = P[i - 1:i + 3]
            out.append(.5 * (2 * b + (c - a) * t + (2 * a - 5 * b + 4 * c - d) * t * t + (3 * b - a - 3 * c + d) * t ** 3))
    return np.array(out + [P[-2]])

def tube(p, pts, zs=1.):
    C = bezier_pts(pts); s = np.array([1, 1, 1 / zs]); q = p * s; best = np.full(len(p), 1e9)
    for i in range(len(C) - 1):
        a, b = C[i, :3] * s, C[i + 1, :3] * s; ab = b - a
        t = np.clip(((q - a) @ ab) / (ab @ ab), 0, 1)
        best = np.minimum(best, np.linalg.norm(q - a - t[:, None] * ab, axis=1) - (C[i, 3] + (C[i + 1, 3] - C[i, 3]) * t))
    return best

def head_field(a=.573, y0=-.04, top=.47, bot=.415, n=2.25):
    def f(p):
        dy = p[:, 1] - y0; b = np.where(dy > 0, top, bot)
        r = np.hypot(p[:, 0], p[:, 2] / HZ)
        g = ((r / a) ** n + (np.abs(dy) / b) ** n) ** (1 / n)
        l = np.sqrt(p[:, 0] ** 2 + dy ** 2 + p[:, 2] ** 2)
        return l * (1 - 1 / np.maximum(g, 1e-4))
    f.y0 = y0; return f

def tri_ear(p, tri, r, t0, t1, z0):
    V = np.array(tri, float); q = p[:, :2]; best = np.full(len(p), 1e9); inside = np.ones(len(p), bool)
    o = np.sign(np.linalg.det([V[1] - V[0], V[2] - V[0]]))
    for i in range(3):
        a, e = V[i], V[(i + 1) % 3] - V[i]; w = q - a
        best = np.minimum(best, np.linalg.norm(w - np.clip((w @ e) / (e @ e), 0, 1)[:, None] * e, axis=1))
        inside &= o * (e[0] * w[:, 1] - e[1] * w[:, 0]) > 0
    t = t0 + (t1 - t0) * step01(.15, .7, p[:, 1])
    return np.sqrt(np.where(inside, 0, best) ** 2 + ((p[:, 2] - z0) * r / t) ** 2) - r

def body_field(p):
    q = p.copy(); q[:, 0] = np.abs(q[:, 0])
    column = head_field(a=.274, y0=.185, top=.33, bot=.185, n=2.6)(p * [1, 1, .95])
    groove = (np.hypot(p[:, 0] / .03, (p[:, 1] + .01) / .1) - 1) * .03
    d = smax(column, -groove, .1)
    arm = cone(q, (.17, .45, .0), (.283, .335, .01), .08, .112)
    return smin(d, arm, .055)

def grad(f, p, e=2e-3):
    g = np.stack([f(p + d) - f(p - d) for d in np.eye(3) * e], 1)
    return g / np.maximum(np.linalg.norm(g, axis=1, keepdims=True), 1e-12)

def polygonize(f, lo, hi, h):
    lo, hi = np.array(lo, float), np.array(hi, float); n = np.ceil((hi - lo) / h).astype(int) + 1
    ax = [lo[i] + h * np.arange(n[i]) for i in range(3)]
    G = np.stack(np.meshgrid(*ax, indexing='ij'), -1).reshape(-1, 3)
    v = np.concatenate([f(c) for c in np.array_split(G, max(1, len(G) // 200000))]).reshape(n)
    v = np.clip(v, -4 * h, 4 * h).astype(np.float32)
    g = openvdb.FloatGrid(4 * h); g.copyFromArray(v)
    P, T, Q = g.convertToPolygons(isovalue=0., adaptivity=0.)
    P = lo + P.astype(float) * h
    faces = [list(map(int, q)) for q in Q] + [list(map(int, t)) for t in T]
    F = np.array([q for q in Q], int)
    for it in range(12):
        acc = np.zeros_like(P); cnt = np.zeros(len(P))
        for a, b in ((0, 1), (1, 2), (2, 3), (3, 0)):
            np.add.at(acc, F[:, a], P[F[:, b]]); np.add.at(cnt, F[:, a], 1)
            np.add.at(acc, F[:, b], P[F[:, a]]); np.add.at(cnt, F[:, b], 1)
        P = np.where(cnt[:, None] > 0, .5 * P + .5 * acc / np.maximum(cnt, 1)[:, None], P)
        for _ in range(2): P = P - grad(f, P) * f(P)[:, None]
    for _ in range(4): P = P - grad(f, P) * f(P)[:, None]
    return P, faces

def orient(P, faces, N):
    out = []
    for q in faces:
        a, b, c = P[q[0]], P[q[1]], P[q[2]]
        out.append(q if np.cross(b - a, c - a) @ N[q].sum(0) >= 0 else q[::-1])
    return out

def patch(P, faces, base, eps=.0012):
    keep = base(P) > eps; faces = [q for q in faces if keep[q].any()]
    P = P.copy(); low = base(P) < .0025; P[low] -= grad(base, P[low]) * (.004 + np.maximum(base(P[low]), 0))[:, None]
    used = sorted({i for q in faces for i in q}); m = {v: i for i, v in enumerate(used)}
    return P[used], [[m[i] for i in q] for q in faces]

def front_z(f, xy, z0=.75, z1=-.3):
    zs = np.linspace(z0, z1, 220); n = len(xy); hi = np.full(n, z0); lo = np.full(n, z1); hit = np.zeros(n, bool)
    for a, b in zip(zs[:-1], zs[1:]):
        s = (f(np.c_[xy, np.full(n, b)]) < 0) & ~hit; hi[s], lo[s] = a, b; hit |= s
    for _ in range(30):
        m = (hi + lo) / 2; i = f(np.c_[xy, m]) < 0; lo = np.where(i, m, lo); hi = np.where(i, hi, m)
    return (hi + lo) / 2

def disk(f, outline, rings, lift):
    c = outline.mean(0); S = len(outline); xy = [c]
    for r in range(1, rings + 1): xy += list(c + (outline - c) * (r / rings))
    xy = np.array(xy); P = np.c_[xy, front_z(f, xy)]; N = grad(f, P); P = P + N * lift
    F = [[0, 1 + s, 1 + (s + 1) % S] for s in range(S)]
    for r in range(rings - 1):
        o = 1 + r * S; F += [[o + s, o + S + s, o + S + (s + 1) % S, o + (s + 1) % S] for s in range(S)]
    return P, F, N, xy

def head_mesh(f, seg=96, rows=60):
    y0 = f.y0; th = np.linspace(0, math.pi, rows + 1); ph = np.linspace(-math.pi, math.pi, seg + 1) 
    T, H = np.meshgrid(th, ph, indexing='ij')
    U = np.stack([np.sin(T) * np.sin(H), np.cos(T), np.sin(T) * np.cos(H)], -1).reshape(-1, 3)
    P = head_point(f, U)
    F, UV = [], []
    idx = lambda r, s: 0 if r == 0 else (1 + (rows - 1) * seg if r == rows else 1 + (r - 1) * seg + s % seg)
    V = np.zeros((2 + (rows - 1) * seg, 3))
    for r in range(rows + 1):
        for s in range(seg): V[idx(r, s)] = P[r * (seg + 1) + s]
    for r in range(rows):
        for s in range(seg):
            c = [(r, s), (r + 1, s), (r + 1, s + 1), (r, s + 1)]
            if r == 0: c = c[:3]
            elif r == rows - 1: c = [c[0], c[1], c[3]]
            F.append([idx(*k) for k in c]); UV.append([(k[1] / seg, 1 - k[0] / rows) for k in c])
    return V, F, UV

def head_point(f, U):
    c = np.array([0, f.y0, 0]); t = np.full(len(U), .5)
    for _ in range(40): t = t - f(c + U * t[:, None])
    return c + U * t[:, None]

def lin(h):
    c = np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)]) / 255
    return np.where(c <= .04045, c / 12.92, ((c + .055) / 1.055) ** 2.4)
def srgb(h): return np.array([int(h[i:i + 2], 16) for i in (1, 3, 5)]) / 255

def image(name, rgba):
    h, w = rgba.shape[:2]; im = bpy.data.images.new(name, w, h, alpha=True); im.alpha_mode = 'STRAIGHT'
    im.pixels.foreach_set(rgba.astype(np.float32).ravel()); im.pack(); return im

def material(name, color=None, img=None, alpha=False):
    m = bpy.data.materials.new(name); m.use_nodes = True; nt = m.node_tree
    b = next(n for n in nt.nodes if n.type == 'BSDF_PRINCIPLED')
    b.inputs['Roughness'].default_value = .92; b.inputs['Metallic'].default_value = 0
    if color: b.inputs['Base Color'].default_value = (*lin(color), 1); m.diffuse_color = (*lin(color), 1)
    if img:
        t = nt.nodes.new('ShaderNodeTexImage'); t.image = img; t.extension = 'EXTEND'
        nt.links.new(t.outputs['Color'], b.inputs['Base Color'])
        if alpha: nt.links.new(t.outputs['Alpha'], b.inputs['Alpha']); m.surface_render_method = 'BLENDED'
    m.use_backface_culling = True; return m

def B(p): p = np.atleast_2d(p); return np.c_[p[:, 0], -p[:, 2], p[:, 1]]

def add(name, parts, parent, origin=(0, 0, 0)):
    o3 = np.array(origin, float); V, F, N, UV, M, mats = [], [], [], [], [], []
    for P, faces, n, uv, mat in parts:
        faces2 = faces; o = sum(len(v) for v in V)
        V.append(P - o3); N.append(n); mats.append(mat)
        for i, q in enumerate(faces2):
            F.append([o + k for k in q]); M.append(len(mats) - 1)
            UV += uv[i] if uv is not None else [(0, 0)] * len(q)
    V, N = np.vstack(V), np.vstack(N)
    me = bpy.data.meshes.new(name); me.from_pydata(B(V).tolist(), [], F); me.update()
    for m in mats: me.materials.append(m)
    me.polygons.foreach_set('material_index', M); me.polygons.foreach_set('use_smooth', [True] * len(F))
    if any(p[3] is not None for p in parts):
        me.uv_layers.new(name='UVMap').data.foreach_set('uv', np.array(UV, np.float32).ravel())
    me.normals_split_custom_set_from_vertices(B(N).tolist())
    ob = bpy.data.objects.new(name, me); bpy.context.collection.objects.link(ob); ob.parent = parent
    par = np.array(parent.get('org', (0, 0, 0))); ob.location = B(o3)[0]; ob['org'] = [0, 0, 0]
    return ob

S = 1024
def face_image(name, spec):
    ss = 2; n = S * ss
    X, Y = np.meshgrid(((np.arange(n) + .5) / n - .5) * HW, ((np.arange(n) + .5) / n - .5) * HH)
    px = HW / n; pre = np.zeros((n, n, 3)); A = np.zeros((n, n))
    def over(d, col, op=1., feather=None):
        nonlocal pre, A
        a = np.clip(.5 - d / (px * 1.2), 0, 1) * op if feather is None else (1 - step01(-feather, 0, d)) * op
        pre = srgb(col) * a[..., None] + pre * (1 - a[..., None]); A = a + A * (1 - a)
    ell = lambda x, y, rx, ry: (np.hypot((X - x) / rx, (Y - y) / ry) - 1) * min(rx, ry)
    seg = lambda a, b, r: np.hypot(X - np.clip(X, a[0], b[0]), Y - a[1]) - r
    def arc(cx, cy, r, a0, a1, w):
        an = np.arctan2(Y - cy, X - cx); mid = (a0 + a1) / 2; d = (an - mid + math.pi) % (2 * math.pi) - math.pi
        half = (a1 - a0) / 2; D = np.abs(np.hypot(X - cx, Y - cy) - r)
        e = np.minimum(*[np.hypot(X - cx - r * math.cos(t), Y - cy - r * math.sin(t)) for t in (a0, a1)])
        return np.where(np.abs(d) <= half, D, e) - w / 2
    ey, my = spec['eye_y'], spec['mouth_y']
    if spec.get('cheek'):
        for s in (-1, 1): over(ell(s * .335, spec['cheek'], .086, .063), '#ffb4ae', .8, .012)
    for s in (-1, 1):
        x = s * .242
        if spec['eye'] == 'flat':
            over(np.maximum(ell(x, ey, .086, .115), Y - ey), INK); over(seg((x - .116, ey), (x + .116, ey), .016), INK)
        elif spec['eye'] == 'sleep': over(arc(x, ey + .012, .07, math.pi * 1.14, math.pi * 1.86, .027), INK)
        else: over(ell(x, ey, .071, .071), INK)
    if spec.get('nose'): over(ell(0, spec['nose'], .037, .023), INK)
    r, w = spec.get('mouth_r', .045), .025
    for s in (-1, 1): over(arc(s * r, my, r, math.pi * 1.0 if s > 0 else math.pi * 1.12, math.pi * 1.88 if s > 0 else math.pi * 2, w), INK)
    if spec.get('curl'):
        c = spec['curl']
        over(arc(-.081, .15, .081, math.radians(100), math.radians(360), .031), c)
        over(arc(.081, .15, .081, math.radians(180), math.radians(380), .031), c)
    pre = pre.reshape(S, ss, S, ss, 3).mean((1, 3)); A = A.reshape(S, ss, S, ss).mean((1, 3))
    rgb = np.where(A[..., None] > 1e-4, pre / np.maximum(A, 1e-4)[..., None], srgb(spec['fur']))
    return image(name, np.dstack([rgb, A]))

def hamster_image(f, tan, stripe, cream):
    w, h = 2048, 1024; ss = 2
    T, H = np.meshgrid((1 - (np.arange(h * ss) + .5) / (h * ss)) * math.pi, ((np.arange(w * ss) + .5) / (w * ss) * 2 - 1) * math.pi, indexing='ij')
    out = []
    for t, ph in zip(np.array_split(T, 32), np.array_split(H, 32)):
        U = np.stack([np.sin(t) * np.sin(ph), np.cos(t), np.sin(t) * np.cos(ph)], -1).reshape(-1, 3)
        q = head_point(f, U); x = np.abs(q[:, 0]); front = step01(-.05, .1, q[:, 2])
        yb = -.09 + front * .105 * np.maximum(0, 1 - x / .19) ** 1.5
        cap = np.clip((q[:, 1] - yb) / .0008 + .5, 0, 1)[:, None]
        tip = np.where(q[:, 2] > 0, .012, -.12)
        half = np.where(q[:, 2] > 0, .1 * np.sqrt(np.clip((q[:, 1] - tip) / .29, 0, 1)), np.minimum(.055 + .045 * step01(-.1, .33, q[:, 1]), np.sqrt(np.maximum(0, (q[:, 1] + .09) * .12))))
        st = (np.clip((half - x) / .0008 + .5, 0, 1) * (half > 0))[:, None]
        out.append(srgb(cream) * (1 - cap) + (srgb(tan) * (1 - st) + srgb(stripe) * st) * cap)
    c = np.vstack(out).reshape(h, ss, w, ss, 3).mean((1, 3))
    return image('hamster_head', np.dstack([c, np.ones((h, w))]))

def capsule_outline(a, b, r, n=20):
    a, b = np.array(a, float), np.array(b, float); d = math.atan2(*(b - a)[::-1]); o = []
    for c, s in ((b, d - math.pi / 2), (a, d + math.pi / 2)):
        o += [c + r * np.array([math.cos(s + math.pi * t), math.sin(s + math.pi * t)]) for t in np.linspace(0, 1, n)]
        e = c + r * np.array([math.cos(s + math.pi), math.sin(s + math.pi)]); g = (a if c is b else b) - r * np.array([math.cos(s), math.sin(s)])
        o += [e + (g - e) * t for t in np.linspace(0, 1, 14)[1:-1]]
    return np.array(o)

def tri_outline(P, r):
    P = np.array(P, float)
    if np.cross(np.r_[P[1] - P[0], 0], np.r_[P[2] - P[0], 0])[2] < 0: P = P[::-1]
    o = []
    for i in range(3):
        p, a, b = P[i], P[i - 1], P[(i + 1) % 3]
        s, e = p + (a - p) / np.linalg.norm(a - p) * r, p + (b - p) / np.linalg.norm(b - p) * r
        o += [(1 - t) ** 2 * s + 2 * t * (1 - t) * p + t * t * e for t in np.linspace(0, 1, 9)]
        n = b + (p - b) / np.linalg.norm(p - b) * r; o += [e + (n - e) * t for t in np.linspace(0, 1, 12)[1:-1]]
    return np.array(o)

BASE = head_field()
A = {
 'rabbit': dict(fur='#fff1ea', eye='flat', eye_y=-.018, mouth_y=-.158, cheek=-.208, inner='#ffb3a9', head=BASE,
    ear=lambda p: cone(p, (-.135, .30, -.02), (-.215, .845, -.02), .115, .197, .8), k=lambda p: .05,
    pivot=(-.13, .4, -.03), top=1.18,
    inner_shape=capsule_outline((-.163, .52), (-.228, .85), .043),
    tail=lambda p: ellipsoid(p, (0, .15, -.225), (.085, .085, .085))),
 'bear': dict(fur='#c08a65', eye='button', eye_y=-.062, mouth_y=-.2, mouth_r=.036, nose=-.137, muzzle='#fdeee2', head=head_field(a=.582),
    ear=lambda p: ellipsoid(p, (-.335, .4, -.03), (.213, .213, .125)), k=lambda p: .05,
    pivot=(-.27, .3, -.03), top=0.76,
    tail=lambda p: ellipsoid(p, (0, .15, -.222), (.083, .083, .08))),
 'dog': dict(fur='#feecdf', eye='flat', eye_y=-.04, mouth_y=-.168, cheek=-.217, curl='#d99a70', head=head_field(a=.535, top=.51, n=2.08),
    ear=lambda p: tube(p, [(-.21, .29, .0, .1), (-.355, .2, .0, .13), (-.475, .035, .0, .145), (-.525, -.14, .0, .122)], 1.45),
    k=lambda p: .015 + .1 * step01(.12, .36, p[:, 1]),
    pivot=(-.27, .33, 0), top=0.68,
    tail=lambda p: tube(p, [(0, .15, -.19, .08), (0, .152, -.228, .083)])),
 'cat': dict(fur='#ebe4e9', eye='button', eye_y=-.071, mouth_y=-.152, inner='#cdc6d0', head=head_field(a=.58),
    ear=lambda p: tri_ear(p, [(-.4, .59), (-.45, .1), (-.11, .29)], .098, .17, .1, -.02), k=lambda p: .07,
    pivot=(-.32, .3, -.02), top=0.91,
    inner_shape=tri_outline([(-.447, .24), (-.385, .6), (-.175, .4)], .035),
    tail=lambda p: tube(p, [(0, .15, -.17, .075), (0, .15, -.32, .078), (0, .2, -.45, .084), (0, .3, -.505, .09), (0, .385, -.5, .093)])),
 'hamster': dict(fur='#fdeee6', eye='flat', eye_y=-.067, mouth_y=-.2, cheek=-.255, tan='#e0bb9f', stripe='#c99c7a',
    head=head_field(a=.56, y0=-.19, top=.53, bot=.275, n=2.18),
    ear=lambda p: ellipsoid(p, (-.29, .3, -.04), (.178, .178, .105)), k=lambda p: .04,
    pivot=(-.23, .2, -.04), top=0.62,
    tail=lambda p: ellipsoid(p, (0, .15, -.222), (.07, .07, .065))),
}

def build(name, c):
    pre = name.capitalize(); f = c['head']
    root = bpy.data.objects.new(pre, None); bpy.context.collection.objects.link(root)
    fur = material(pre + '_Fur', c['fur']); tan = material(pre + '_Tan', c['tan']) if 'tan' in c else fur

    P, F = polygonize(body_field, (-.52, -.06, -.36), (.52, .7, .36), .021); N = grad(body_field, P)
    add(pre + '_Body', [(P, orient(P, F, N), N, None, fur)], root)

    tf = lambda p: smin(body_field(p), c['tail'](p), .05)
    P, F = polygonize(tf, (-.2, -.02, -.66), (.2, .54, -.02), .018); P, F = patch(P, F, body_field); N = grad(tf, P)
    add(pre + '_Tail', [(P, orient(P, F, N), N, None, fur)], root, (0, .2, -.2))

    V, F, UV = head_mesh(f); N = grad(f, V)
    hm = material(pre + '_HeadFur', img=hamster_image(f, c['tan'], c['stripe'], c['fur'])) if 'tan' in c else fur
    head = add(pre + '_Head', [(V, F, N, UV, hm)], root, (0, 0, 0)); head.location = B((0, HEAD_Y, 0))[0]

    a = np.linspace(0, 2 * math.pi, 72, endpoint=False)
    ring = head_point(f, np.stack([np.cos(a), np.sin(a), 0 * a], 1))[:, :2]
    ff = f
    if 'muzzle' in c:
        mz = lambda p: ellipsoid(p, (0, -.19, .44), (.152, .106, .125)); ff = lambda p: smin(f(p), mz(p), .012)
        P, F = polygonize(mz, (-.2, -.34, .26), (.2, -.04, .62), .013); N = grad(mz, P)
        add(pre + '_Muzzle', [(P, orient(P, F, N), N, None, material(pre + '_Muzzle', c['muzzle']))], head)
    c0 = np.array([0, f.y0]); P, F, N, xy = disk(ff, c0 + (ring - c0) * .93, 40 if 'muzzle' in c else 26, .003)
    uv = xy / [HW, HH] + .5; fm = material(pre + '_Face', img=face_image(name + '_face', c), alpha=True)
    add(pre + '_Face', [(P, F, N, [[tuple(uv[i]) for i in q] for q in F], fm)], head)

    ef = lambda p: smin(f(p), c['ear'](p), c['k'](p))
    P, F = polygonize(ef, (-.76, -.4, -.42), (.24, c['top'], .62), .0215)
    P, F = patch(P, F, f); N = grad(ef, P); F = orient(P, F, N)
    parts = [(P, F, N, None, tan)]
    if 'inner_shape' in c:
        p, q, n, _ = disk(ef, c['inner_shape'], 12, .003)
        parts.append((p, orient(p, q, n), n, None, material(pre + '_InnerEar', c['inner'])))
    add(pre + '_Ear_R', parts, head, c['pivot'])
    X = np.array([-1, 1, 1])
    add(pre + '_Ear_L', [(p * X, [k[::-1] for k in q], n * X, u, m) for p, q, n, u, m in parts], head, np.array(c['pivot']) * X)
    return root

def export(nm):
    bpy.ops.wm.read_factory_settings(use_empty=True)
    r = build(nm, A[nm]); bpy.ops.object.select_all(action='DESELECT'); r.select_set(True)
    for o in r.children_recursive:
        o.select_set(True)
        if 'org' in o: del o['org']
    path = os.path.join(OUT, nm + '.glb')
    bpy.ops.export_scene.gltf(filepath=path, export_format='GLB', use_selection=True, export_yup=True, export_animations=False)
    print(nm, 'tris', sum(len(p.vertices) - 2 for o in r.children_recursive for p in o.data.polygons), os.path.getsize(path) // 1024, 'KB')

def assemble():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    for i, nm in enumerate(A):
        old = set(bpy.data.objects); bpy.ops.import_scene.gltf(filepath=os.path.join(OUT, nm + '.glb'))
        next(o for o in bpy.data.objects if o not in old and not o.parent).location.x = (i - 2) * 1.3
    bpy.ops.file.pack_all(); bpy.ops.wm.save_as_mainfile(filepath=os.path.join(OUT, 'animals.blend'))

if __name__ == '__main__':
    args = sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else [*A, 'assemble']
    for a in args: assemble() if a == 'assemble' else export(a)
