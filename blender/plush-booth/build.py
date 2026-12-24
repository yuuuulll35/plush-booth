import bpy, sys, os, math, json, struct
import numpy as np
from mathutils import Quaternion, Vector
sys.dont_write_bytecode = True
HERE = os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0, os.path.dirname(HERE))
import build_animals as M
from build_animals import A, HEAD_Y, step01, smin, smax, ellipsoid, cone, tri_ear, grad, polygonize, patch, orient, B

FPS, PI = 30, math.pi
SH, HAND = np.array([.19, .425, 0]), np.array([.894, -.447, 0])
EAR_END = {'rabbit': (-.2, .78, -.02), 'bear': (-.335, .45, -.03), 'dog': (-.52, -.06, 0), 'cat': (-.4, .55, -.02), 'hamster': (-.29, .34, -.04)}
UP = np.array([0, HEAD_Y, 0])
COL = {'Snout': '#fdeee2', 'Eyes': '#4b3933', 'Mouth': '#4b3933', 'Nose': '#4b3933', 'Cheek': '#ffb0a9'}

def skeleton(nm='bear'):
    c = A[nm]; e0 = np.array(c['pivot']); e1 = (e0 + np.array(EAR_END[nm])) / 2
    S = {'root': (None, (0, 0, 0)), 'pelvis': ('root', (0, .13, 0)), 'spine': ('pelvis', (0, .22, 0)), 'belly': ('spine', (0, .26, 0)), 'chest': ('spine', (0, .33, 0)),
         'neck': ('chest', (0, .43, 0)), 'head': ('neck', (0, .47, 0)), 'tail_base': ('pelvis', (0, .15, -.2)), 'tail_mid': ('tail_base', (0, .15, -.36)), 'tail_tip': ('tail_mid', (0, .24, -.48))}
    for k, s in (('.L', -1), ('.R', 1)):
        m = np.array([s, 1, 1])
        S.update({'shoulder' + k: ('chest', (s * .13, .425, 0)), 'upper_arm' + k: ('shoulder' + k, SH * m), 'forearm' + k: ('upper_arm' + k, (SH + HAND * .08) * m), 'hand' + k: ('forearm' + k, (SH + HAND * .155) * m),
                  'thigh' + k: ('pelvis', (s * .13, .18, 0)), 'shin' + k: ('thigh' + k, (s * .133, .115, 0)), 'foot' + k: ('shin' + k, (s * .135, .055, 0)),
                  'ear_base' + k: ('head', e0 * [-s, 1, 1] + UP), 'ear_tip' + k: ('ear_base' + k, e1 * [-s, 1, 1] + UP)})
    return {k: (p, np.array(v, float)) for k, (p, v) in S.items()}

def column(p): return M.head_field(a=.274, y0=.185, top=.33, bot=.185, n=2.6)(p * [1, 1, .95])
def lateral(q): return (q[:, 0] - SH[0]) / HAND[0]
def armf(p, g=0):
    q = p.copy(); q[:, 0] = np.abs(q[:, 0]); return cone(q, (.16, .435, 0), (.365, .333, .01), .072 + g, .098 + g)
def body(p): return smin(smax(column(p), -(np.hypot(p[:, 0] / .03, (p[:, 1] + .01) / .1) - 1) * .03, .1), armf(p), .045)
M.body_field = body

def body_w(p, skirt=0., col=column):
    x, y, z = p.T; w = {}; q = p.copy(); q[:, 0] = np.abs(x); s = lateral(q)
    a = step01(-.005, .075, col(p)) * step01(.16, .22, y) * step01(.15, .22, np.abs(x))
    leg = (1 - step01(.07, .2, y)) * (1 - a) * (1 - skirt); L = 1 - step01(-.05, .05, x); al = x < 0
    sh, f, h = 1 - step01(-.05, .02, s), step01(.04, .11, s), step01(.125, .19, s); kn, ft = 1 - step01(.085, .15, y), 1 - step01(.03, .08, y)
    for k, sa, sl in (('.L', al, L), ('.R', ~al, 1 - L)):
        w['shoulder' + k] = a * sh * sa; w['upper_arm' + k] = a * (1 - sh) * (1 - f) * sa; w['forearm' + k] = a * (1 - sh) * f * (1 - h) * sa; w['hand' + k] = a * (1 - sh) * f * h * sa
        w['thigh' + k] = leg * sl * (1 - kn); w['shin' + k] = leg * sl * kn * (1 - ft); w['foot' + k] = leg * sl * kn * ft
    r = 1 - a - leg; w['belly'] = r * .85 * np.exp(-((y - .26) / .11) ** 2) * step01(-.22, .08, z); r = r - w['belly']
    sp, ch, nk = step01(.12, .24, y), step01(.27, .38, y), step01(.42, .48, y)
    w['pelvis'] = r * (1 - sp); w['spine'] = r * sp * (1 - ch); w['chest'] = r * sp * ch * (1 - nk); w['neck'] = r * sp * ch * nk; return w

def tail_w(p):
    t = step01(0, .07, M.body_field(p)); u = -p[:, 2] + np.maximum(0, p[:, 1] - .2); m, e = step01(.3, .42, u), step01(.5, .64, u)
    w = {k: v * (1 - t) for k, v in body_w(p).items()}; w.update({'tail_base': t * (1 - m), 'tail_mid': t * m * (1 - e), 'tail_tip': t * m * e}); return w

def ear_w(p, nm, k, s):
    c = A[nm]; q = p - UP; q = q * [-s, 1, 1]; t = step01(0, .16, c['head'](q)); a = np.array(c['pivot']); d = np.array(EAR_END[nm]) - a; u = ((q - a) @ d) / (d @ d); e = step01(.4, 1., u)
    return {'head': 1 - t, 'ear_base' + k: t * (1 - e), 'ear_tip' + k: t * e}
rigid = lambda p: {'head': np.ones(len(p))}

def new_rig(nm):
    bpy.ops.wm.read_factory_settings(use_empty=True); bpy.context.scene.render.fps = FPS
    ad = bpy.data.armatures.new('PlushBooth_Rig'); ob = bpy.data.objects.new('PlushBooth_Rig', ad); bpy.context.collection.objects.link(ob)
    bpy.context.view_layer.objects.active = ob; bpy.ops.object.mode_set(mode='EDIT')
    for k, (par, p) in skeleton(nm).items():
        e = ad.edit_bones.new(k); e.head = B(p)[0]; e.tail = e.head + Vector((0, 0, .06)); e.roll = 0
        if par: e.parent = ad.edit_bones[par]
    bpy.ops.object.mode_set(mode='OBJECT'); return ob

MATS = {}
def mat(name, img=None):
    if name in bpy.data.materials: return bpy.data.materials[name]
    return M.material(name, '#ffffff', img, alpha=bool(img))

def mesh(name, parts, rig=None, w=None):
    V = np.vstack([a[0] for a in parts]); N = np.vstack([a[2] for a in parts]); F, UV, I, o = [], [], [], 0
    for i, (P, f, n, uv, m) in enumerate(parts):
        F += [[o + int(k) for k in q] for q in f]; I += [i] * len(f); o += len(P)
        for j, q in enumerate(f): UV += uv[j] if uv is not None else [(0, 0)] * len(q)
    me = bpy.data.meshes.new(name); me.from_pydata(B(V).tolist(), [], F); me.update()
    for a in parts: me.materials.append(a[4])
    me.polygons.foreach_set('material_index', I); me.polygons.foreach_set('use_smooth', [True] * len(F))
    if any(a[3] is not None for a in parts): me.uv_layers.new(name='UVMap').data.foreach_set('uv', np.array(UV, np.float32).ravel())
    me.normals_split_custom_set_from_vertices(B(N).tolist())
    ob = bpy.data.objects.new(name, me); bpy.context.collection.objects.link(ob)
    if rig:
        ob.parent = rig; ob.modifiers.new('Rig', 'ARMATURE').object = rig; W = w(V)
        T = sum(W.values()); assert np.allclose(T, 1, atol=1e-6), name
        for k, v in W.items():
            if v.max() < 1e-3: continue
            g = ob.vertex_groups.new(name=k)
            for i in np.nonzero(v > 1e-3)[0]: g.add([int(i)], float(v[i]), 'REPLACE')
    return ob

def solid(f, lo, hi, h, m, keep=None):
    P, F = polygonize(f, lo, hi, h)
    if keep: k = keep(P); F = [q for q in F if k[q].any()]; u = sorted({i for q in F for i in q}); r = {v: i for i, v in enumerate(u)}; P = P[u]; F = [[r[i] for i in q] for q in F]
    N = grad(f, P); return (P, orient(P, F, N), N, None, m)

def decal(f, c, w, h, m, lift=.0045, nx=18, ny=12):
    gx, gy = np.meshgrid(np.linspace(-.5, .5, nx + 1), np.linspace(-.5, .5, ny + 1)); xy = np.c_[c[0] + gx.ravel() * w, c[1] + gy.ravel() * h]
    P = np.c_[xy, M.front_z(f, xy)]; N = grad(f, P); uv = np.c_[gx.ravel() + .5, gy.ravel() + .5]
    F = [[j * (nx + 1) + i, j * (nx + 1) + i + 1, (j + 1) * (nx + 1) + i + 1, (j + 1) * (nx + 1) + i] for j in range(ny) for i in range(nx)]
    return (P + N * lift + UP, F, N, [[tuple(uv[k]) for k in q] for q in F], m)

EW, EH, MW, MH = .8, .32, .3, .24
def art(name, w, h, px, fn):
    W, H, ss = px, round(px * h / w), 3
    X, Y = np.meshgrid(((np.arange(W * ss) + .5) / (W * ss) - .5) * w, ((np.arange(H * ss) + .5) / (H * ss) - .5) * h); d = fn(X, Y)
    a = np.clip(.5 - d / (w / W), 0, 1).reshape(H, ss, W, ss).mean((1, 3)); return M.image(name, np.dstack([np.ones((H, W, 3)), a]))
def ell(X, Y, x, y, rx, ry): return (np.hypot((X - x) / rx, (Y - y) / ry) - 1) * min(rx, ry)
def line(X, Y, a, b, r):
    a, b = np.array(a), np.array(b); e = b - a; t = np.clip(((X - a[0]) * e[0] + (Y - a[1]) * e[1]) / (e @ e), 0, 1); return np.hypot(X - a[0] - t * e[0], Y - a[1] - t * e[1]) - r
def arc(X, Y, x, y, r, a0, a1, w):
    m, h = math.radians((a0 + a1) / 2), math.radians((a1 - a0) / 2); d = (np.arctan2(Y - y, X - x) - m + PI) % (2 * PI) - PI
    e = np.minimum(*[np.hypot(X - x - r * math.cos(t), Y - y - r * math.sin(t)) for t in (m - h, m + h)]); return np.where(np.abs(d) <= h, np.abs(np.hypot(X - x, Y - y) - r), e) - w / 2
def both(f): return lambda X, Y: np.minimum(f(np.abs(X) - .242, Y, X), 9)
flat = lambda x, Y, X=0: np.minimum(np.maximum(ell(x, Y, 0, 0, .086, .115 * .75), Y), line(x, Y, (-.116, 0), (.116, 0), .016))
shut = lambda x, Y, X=0: arc(x, Y, 0, .012, .07, 205, 335, .027)
EYES = {'flat': both(flat), 'button': both(lambda x, Y, X: ell(x, Y, 0, 0, .071, .071)), 'dot': both(lambda x, Y, X: ell(x, Y, 0, 0, .054, .058)), 'sleep': both(shut), 'happy': both(lambda x, Y, X: arc(x, Y, 0, -.05, .072, 22, 158, .028)),
        'wide': both(lambda x, Y, X: np.where(ell(x, Y, 0, 0, .092, .098) < -.03, np.maximum(ell(x, Y, 0, 0, .092, .098), -ell(x, Y, .028, .034, .024, .024)), ell(x, Y, 0, 0, .092, .098))),
        'squeeze': both(lambda x, Y, X: np.minimum(line(x, Y, (.06, .055), (-.055, 0), .014), line(x, Y, (.06, -.055), (-.055, 0), .014))),
        'angry': both(lambda x, Y, X: np.minimum(np.maximum(ell(x, Y, 0, 0, .088, .088), Y - .034 - x * .165), line(x, Y, (-.113, .015), (.113, .053), .02))),
        'cry': both(lambda x, Y, X: arc(x, Y, 0, .062, .072, 200, 340, .028)),
        'wink': both(lambda x, Y, X: np.where(X > 0, arc(x, Y, 0, -.03, .07, 22, 158, .028), ell(x, Y, 0, 0, .071, .071)))}
MOUTH = {'none': lambda X, Y: np.ones(X.shape), 'cat': lambda X, Y: np.minimum(arc(X, Y, -.045, 0, .045, 200, 360, .025), arc(X, Y, .045, 0, .045, 180, 340, .025)), 'smile': lambda X, Y: np.maximum(ell(X, Y, 0, .02, .07, .085), Y - .02),
         'cry': lambda X, Y: np.maximum(ell(X, Y, 0, -.075, .066, .08), -.075 - Y),
         'o': lambda X, Y: ell(X, Y, 0, -.015, .032, .04), 'sad': lambda X, Y: arc(X, Y, 0, -.07, .055, 30, 150, .025), 'line': lambda X, Y: line(X, Y, (-.045, -.02), (.045, -.02), .0125)}
def drop(x, Y, X=0): y = Y + .083; return np.where(y < 0, ell(x, y, 0, 0, .04, .046), np.hypot(x / .04, 0 * y) + y / .078 - 1) * np.where(y < 0, 1, .032)
EYES['slit'] = both(lambda x, Y, X: arc(x, Y, 0, -.195, .2, 64, 116, .028))
EYES['tears'] = both(drop)
EYES['fume'] = lambda X, Y: np.min([line(X, Y, (c - .024, -.034), (c + .024, .04), .0105) for c in (-.084, -.028, .028, .084)], 0)
def cheeks(X, Y): return ell(np.abs(X) - .335, Y, 0, 0, .086, .063)

def curve(x, xs, ys): return np.mean([np.interp(x + o, xs, ys) for o in np.linspace(-.12, .12, 7)], 0)
def ang(p): return np.arctan2(np.abs(p[:, 0]), p[:, 2])
def mask(xs, ys): return lambda p: (p[:, 1] - curve(ang(p), xs, ys)) * .9
def ell2(p, x, y, rx, ry, a=0.):
    u, v = np.abs(p[:, 0]) - x, p[:, 1] - y; c, s = math.cos(a), math.sin(a); return (np.hypot((u * c + v * s) / rx, (v * c - u * s) / ry) - 1) * min(rx, ry)
def seg2(u, v, a, b, ra, rb):
    a, b = np.array(a, float), np.array(b, float); e = b - a; t = np.clip(((u - a[0]) * e[0] + (v - a[1]) * e[1]) / (e @ e), 0, 1); return np.hypot(u - a[0] - t * e[0], v - a[1] - t * e[1]) - ra - (rb - ra) * t
def along(p, pts):
    C = M.bezier_pts(pts); best, s, L = np.full(len(p), 1e9), np.zeros(len(p)), 0.
    for a, b in zip(C[:-1, :3], C[1:, :3]):
        e = b - a; l = np.linalg.norm(e); t = ((p - a) @ e) / (l * l); d = np.linalg.norm(p - a - np.clip(t, 0, 1)[:, None] * e, axis=1); k = d < best; best = np.where(k, d, best); s = np.where(k, L + np.clip(t, 0, 1) * l, s); L += l
    return s / L
def bands(pts, spans): return lambda p: (lambda s: np.min([np.maximum(a - s, s - b) for a, b in spans], 0) * .5)(along(p, pts))

def rounded(pts, n=3):
    P = np.array(pts, float)
    for _ in range(n): Q = np.roll(P, -1, 0); P = np.stack([P * .75 + Q * .25, P * .25 + Q * .75], 1).reshape(-1, 2)
    return P
def blob(p, P):
    q = np.c_[np.abs(p[:, 0]), p[:, 1]]; d = np.full(len(q), 1e9); inside = np.zeros(len(q), bool)
    for a, b in zip(P, np.roll(P, -1, 0)):
        e = b - a; w = q - a; t = np.clip((w @ e) / max(e @ e, 1e-12), 0, 1); d = np.minimum(d, np.hypot(*(w - t[:, None] * e).T))
        c = (a[1] > q[:, 1]) != (b[1] > q[:, 1]); inside ^= c & (q[:, 0] < e[0] * (q[:, 1] - a[1]) / (e[1] if abs(e[1]) > 1e-12 else 1e-12) + a[0])
    return np.where(inside, -d, d)
PANDA_MUZZLE = rounded([(-.2, -.098), (0, -.098), (.055, -.1), (.1, -.125), (.15, -.175), (.24, -.245), (.325, -.3), (.335, -.345), (.31, -.42), (.3, -.7), (-.2, -.7)])
PANDA_CHEEK = rounded([(.205, -.052), (.232, -.03), (.3, -.03), (.39, -.066), (.475, -.135), (.52, -.21), (.515, -.29), (.465, -.355), (.36, -.42), (.3, -.7), (.05, -.7), (.05, -.4), (.24, -.33), (.33, -.25), (.27, -.2), (.215, -.165), (.197, -.125), (.197, -.08)])

def paint(part, field, regions, passes=1):
    P, F, N, _, base = part; P = list(P); T = [t for q in F for t in ([q] if len(q) == 3 else [[q[0], q[1], q[2]], [q[0], q[2], q[3]]])]
    snap = lambda X: X - grad(field, X) * field(X)[:, None]
    def split(T, pick):
        X = np.array(P); T = np.array(T); E = np.unique(np.sort(np.vstack([T[:, [0, 1]], T[:, [1, 2]], T[:, [2, 0]]]), 1), axis=0); k, Q = pick(X, E)
        if not k.any(): return T.tolist()
        Q = snap(Q[k]); new = {tuple(e): len(P) + i for i, e in enumerate(E[k].tolist())}; P.extend(Q); out = []
        for t in T.tolist():
            m = [new.get((min(a, b), max(a, b))) for a, b in ((t[0], t[1]), (t[1], t[2]), (t[2], t[0]))]; n = sum(x is not None for x in m)
            if n == 0: out.append(t); continue
            while (n == 1 and m[0] is None) or (n == 2 and m[1] is not None and (m[0] is None or m[2] is None) and m[2] is None or n == 2 and m[1] is not None and m[0] is None): t = t[1:] + t[:1]; m = m[1:] + m[:1]
            a, b, c = t
            if n == 1: out += [[a, m[0], c], [m[0], b, c]]
            elif n == 2: out += [[a, m[0], m[2]], [m[0], b, c], [m[0], c, m[2]]]
            else: out += [[a, m[0], m[2]], [m[0], b, m[1]], [m[2], m[1], c], [m[0], m[1], m[2]]]
        return out
    for _, d in regions:
        for _ in range(passes):
            def near(X, E): Q = (X[E[:, 0]] + X[E[:, 1]]) / 2; l = np.linalg.norm(X[E[:, 0]] - X[E[:, 1]], axis=1); return (np.abs(d(Q)) < .4 * l) & (l > .014), Q
            T = split(T, near)
        def cross(X, E):
            v = d(X); a, b = v[E[:, 0]], v[E[:, 1]]; k = (a < 0) != (b < 0); lo, hi = X[E[:, 0]].copy(), X[E[:, 1]].copy(); s = a < 0
            for _ in range(14): m = (lo + hi) / 2; g = (d(m) < 0) == s; lo[g] = m[g]; hi[~g] = m[~g]
            return k, (lo + hi) / 2
        T = split(T, cross)
    X = np.array(P); T = np.array(T); area = np.linalg.norm(np.cross(X[T[:, 1]] - X[T[:, 0]], X[T[:, 2]] - X[T[:, 0]]), axis=1); T = T[area > 1e-9]; C = X[T].mean(1); I = np.zeros(len(T), int); n = grad(field, X)
    for i, (_, d) in enumerate(regions): I[d(C) < 0] = i + 1
    out = []
    for i, m in enumerate([base] + [r[0] for r in regions]):
        t = T[I == i]
        if len(t): u, inv = np.unique(t, return_inverse=True); out.append((X[u], inv.reshape(-1, 3).tolist(), n[u], None, m))
    return out

def tufts(base, teeth):
    def g(y):
        o = 0
        for e in np.linspace(-.032, .032, 9): o = o + np.max([a * np.where(y + e > c, np.maximum(0, 1 - (y + e - c) / up) ** 1.7, np.maximum(0, 1 - (c - y - e) / dn) ** 1.2) for c, up, dn, a in teeth], 0)
        return o / 9
    def f(p):
        w = step01(.55, 1., np.abs(p[:, 0]) / np.maximum(np.hypot(p[:, 0], p[:, 2]), 1e-6)); return base(np.c_[p[:, 0] / (1 + g(p[:, 1]) * w), p[:, 1:]]) * .7
    f.y0 = base.y0; return f
def snouted(base, y, z=.4, r=(.17, .115, .105), k=.13):
    f = lambda p: smin(base(p), ellipsoid(p, (0, y, z), r), k); f.y0 = base.y0; return f
def oval(x, y, z, rx, ry, rz): return lambda p: ellipsoid(p, (x, y, z), (rx, ry, rz))

BUSHY = [(0, .16, -.17, .07), (0, .16, -.32, .12), (0, .22, -.48, .15), (0, .31, -.6, .115), (0, .385, -.69, .035)]
TIGER_T = [(0, .15, -.17, .075), (0, .135, -.32, .076), (0, .2, -.45, .08), (0, .33, -.51, .083)]
LION_T = [(0, .15, -.17, .05), (0, .115, -.31, .044), (0, .15, -.42, .042), (0, .25, -.46, .042)]
PANDA_T = [(0, .19, -.17, .075), (0, .2, -.32, .15), (0, .265, -.48, .2), (0, .34, -.59, .165)]
def zig(p, z, a=.035, n=5): return -(-p[:, 2] - z - a * np.abs(((np.arctan2(p[:, 0], p[:, 1] - .27) * n / PI) % 2) - 1) + .35 * (p[:, 1] - .3)) * .7
def tiger_brow(p):
    x, y, z = np.abs(p[:, 0]), p[:, 1], p[:, 2]; v = np.maximum(x - .026 - .1 * np.clip(y - .115, 0, .3), .115 + .09 * step01(.1, -.1, z) - y)
    h = np.minimum(seg2(x, y, (0, .27), (.155, .238), .027, .014), seg2(x, y, (0, .178), (.13, .15), .025, .013)); return np.minimum(v, np.maximum(h, .1 - z))
def tiger_side(p):
    u = ang(p) * .55; bar = lambda y, c, L, h: ((np.abs((u - c) / L) ** 2.6 + np.abs((p[:, 1] - y - .05 * (u - c)) / h) ** 2.6) ** (1 / 2.6) - 1) * h
    return np.minimum(bar(-.165, .8, .27, .047), bar(-.31, .8, .24, .043))
round_ear = lambda x, y, z, r, t=.6: (lambda p: ellipsoid(p, (x, y, z), (r, r, r * t)))
A.update({
 'wolf': dict(fur='#a89ea3', white='#f8f1f0', inner='#f8f1f0', eye='flat', eye_y=-.11, mouth_y=-.262, nose3=-.207,
    head=snouted(tufts(M.head_field(a=.545, y0=-.1, top=.45, bot=.375, n=2.15), [(-.285, .2, .11, .24), (-.085, .3, .1, .115)]), -.23),
    ear=lambda p: tri_ear(swing(p, -.27, -.02, -.42), [(-.355, .52), (-.42, .06), (-.1, .22)], .075, .16, .075, -.02), k=lambda p: .07, pivot=(-.31, .26, -.02), top=.8, inner_shape=M.tri_outline([(-.415, .19), (-.35, .52), (-.16, .325)], .035),
    tail=lambda p: M.tube(p, BUSHY), tail_paint=[('White', lambda p: zig(p, .53))],
    paint=[('White', mask([0, .2, .48, .9, 1.25, 1.6, 1.9], [-.125, -.17, -.255, -.235, -.25, -.36, -.6]))], belly=(0, .3, .165, .16, 2.5)),
 'fox': dict(fur='#f3a465', white='#fcf0e8', inner='#fcf0e8', eye='flat', eye_y=-.135, mouth_y=-.275, nose3=-.222, tip=(.33, .57),
    head=snouted(tufts(M.head_field(a=.53, y0=-.14, top=.46, bot=.335, n=2.05), [(-.265, .42, .13, .25)]), -.245),
    ear=lambda p: tri_ear(swing(p, -.27, -.02, -.42), [(-.365, .52), (-.41, .05), (-.09, .21)], .068, .16, .07, -.02), k=lambda p: .08, pivot=(-.31, .24, -.02), top=.78, inner_shape=M.tri_outline([(-.415, .16), (-.36, .53), (-.155, .3)], .035),
    tail=lambda p: M.tube(p, BUSHY), tail_paint=[('White', lambda p: zig(p, .5))],
    paint=[('White', mask([0, .2, .48, .9, 1.4, 1.9, 2.4, 2.8], [-.15, -.2, -.28, -.225, -.235, -.29, -.42, -.6]))]),
 'tiger': dict(fur='#f8cd86', white='#fcf0e6', inner='#fcf0e6', stripe='#6b4a3b', eye='flat', eye_y=-.115, mouth_y=-.265, nose3=-.21,
    head=snouted(M.head_field(a=.58, y0=-.1, top=.45, bot=.375, n=2.3), -.235), ear=round_ear(-.385, .3, -.03, .195), k=lambda p: .04, pivot=(-.31, .22, -.03), top=.62, dish=((-.385, .3, .115), .125),
    ear_paint=[('Stripe', lambda p: np.maximum(-ell2(p, .385, .3, .132, .132), .035 - A['tiger']['head'](p)))], tail=lambda p: M.tube(p, TIGER_T), tail_paint=[('Stripe', bands(TIGER_T, [(.36, .5), (.62, .75), (.87, 2)]))],
    paint=[('White', mask([0, .2, .5, .9, 1.25, 1.6], [-.15, -.18, -.265, -.31, -.38, -.6])), ('Stripe', lambda p: np.minimum(tiger_brow(p), tiger_side(p)))], back=[(.355, .165), (.255, .165)]),
 'redpanda': dict(fur='#7f5442', headfur='#dd9b71', white='#fcece1', inner='#fcece1', stripe='#8f5c44', patch='#a0664b', eye='flat', eye_y=-.115, mouth_y=-.24, nose3=-.182, inner_back=True,
    head=snouted(M.head_field(a=.585, y0=-.16, top=.5, bot=.315, n=2.12), -.215, r=(.18, .12, .1)), ear=round_ear(-.378, .285, -.03, .208, .58), k=lambda p: .05, pivot=(-.3, .21, -.03), top=.6, dish=((-.382, .295, .11), .158),
    tail=lambda p: M.tube(p, PANDA_T), tail_paint=[('Stripe', bands(PANDA_T + [(0, .46, -.7, .1)], [(-1, .28), (.45, .62), (.86, 2)]))],
    paint=[('White', lambda p: np.maximum(np.minimum(blob(p, PANDA_CHEEK), blob(p, PANDA_MUZZLE)), .03 - p[:, 2])), ('Patch', lambda p: np.maximum(ell2(p, .285, -.207, .132, .073, -.62), .03 - p[:, 2]))]),
})
EAR_END.update({'wolf': (-.39, .56, -.02), 'fox': (-.395, .54, -.02), 'tiger': (-.385, .36, -.03), 'lion': (-.375, .5, .06), 'redpanda': (-.375, .35, -.03)})
NEW = ('wolf', 'fox', 'tiger', 'lion', 'redpanda')

def lobes(p, c, r, n, s, k=.03):
    d = None
    for t in np.arange(n) * 2 * PI / n:
        e = ellipsoid(p, (c[0] + r[0] * math.sin(t), c[1] + r[1] * math.cos(t), c[2]), s); d = e if d is None else smin(d, e, k)
    return d
def dome(c, r, z, n, s, grow=.0, k=.05): return lambda p: smin(ellipsoid(p, c, r), lobes(p, (c[0], c[1], z), (r[0] - grow, r[1] - grow), n, s), k)
def ring_mane(p):
    q = p - np.array([0, .03, -.08]); l = np.hypot(q[:, 0] / .52, q[:, 1] / .38); core = np.hypot((l - 1) * .42, q[:, 2] * .8) - .11
    d = smin(core, lobes(p, (0, .03, -.08), (.5, .36), 14, (.12, .12, .15)), .05)
    for n, off, z, ln, r in ((15, 0, -.13, 1, .125), (15, .5, -.045, .8, .105)):
        for i in range(n):
            t = (i + off) * 2 * PI / n; s, c = math.sin(t), math.cos(t); k = ln * (1 if c > -.35 else .68); sw = .09 * s * (1 if c > -.2 else 0)
            a = np.array([.49 * s, .03 + .355 * c, z]); m = np.array([(.49 + .2 * k) * s, .03 + (.355 + .17 * k) * c, z - .06]); b = np.array([(.49 + .37 * k) * s, .03 + (.355 + .31 * k) * c - .55 * abs(sw), z - .2])
            d = smin(d, np.minimum(cone(p, a, m, r, r * .72, .8), cone(p, m, b, r * .72, .016, .8)), .02)
    return d
def antlers(p):
    q = p.copy(); q[:, 0] = np.abs(q[:, 0]); d = M.tube(q, [(.16, .34, -.03, .062), (.19, .48, -.05, .06), (.255, .57, -.09, .064), (.3, .68, -.125, .074)])
    return smin(smin(d, cone(q, (.195, .5, -.05), (.14, .625, .045), .056, .068), .04), cone(q, (.25, .56, -.08), (.35, .575, -.07), .05, .055), .035)
def tilted(p, c, r, a):
    q = p - np.array(c); u, v = math.cos(a), math.sin(a); return ellipsoid(np.c_[q[:, 0] * u + q[:, 1] * v, q[:, 1] * u - q[:, 0] * v, q[:, 2]], (0, 0, 0), r)
def leaf(p): return smax(tilted(p, (-.53, .3, -.025), (.215, .135, .08), -.5), -tilted(p, (-.545, .308, .1), (.2, .115, .075), -.5), .05)
def swing(p, x, z, a):
    u, w = p[:, 0] - x, p[:, 2] - z; c, s = math.cos(a), math.sin(a); return np.c_[x + u * c - w * s, p[:, 1], z + u * s + w * c]
def turned(x, y, rx, ry, a): t = np.linspace(0, 2 * PI, 56, endpoint=False); u, v = rx * np.cos(t), ry * np.sin(t) * (1 - .3 * np.cos(t)); return np.c_[x + u * math.cos(a) - v * math.sin(a), y + u * math.sin(a) + v * math.cos(a)]
OTTER_T = [(0, .14, -.16, .1), (0, .1, -.32, .1), (0, .155, -.47, .09), (0, .26, -.56, .06)]
A.update({
 'otter': dict(fur='#a47a69', white='#fcefe6', inner='#8d6556', eye='flat', eye_y=-.075, mouth_y=-.19, nose3=-.132, nose_r=(.05, .036, .034), whisker=(-.222, 1., .36, .455),
    head=snouted(M.head_field(a=.575, y0=-.1, top=.47, bot=.375, n=2.3), -.18, r=(.2, .12, .1)), ear=round_ear(-.4, .31, -.03, .135, .62), k=lambda p: .05, pivot=(-.34, .24, -.03), top=.6, dish=((-.4, .315, .065), .08),
    tail=lambda p: M.tube(p, OTTER_T), paint=[('White', mask([0, .2, .48, .9, 1.2, 1.5], [-.1, -.135, -.185, -.185, -.26, -.6]))], belly=(0, .315, .188, .145, 3.4)),
 'hedgehog': dict(fur='#fcefe6', mane='#a67d6d', inner='#f9d9cd', eye='flat', eye_y=-.06, mouth_y=-.15, nose3=-.108, nose_r=(.034, .024, .024),
    head=M.head_field(a=.5, y0=-.08, top=.39, bot=.39, n=2.3), ear=round_ear(-.34, .26, .13, .12, .62), k=lambda p: .04, pivot=(-.29, .19, .08), top=.5, dish=((-.34, .265, .205), .072),
    extra=dome((0, .0, -.22), (.63, .56, .4), -.18, 11, (.175, .175, .17), .04, .09), extra_box=((-.88, -.78, -.7), (.88, .8, .16)), extra_name='Spines',
    spines=dome((0, .4, -.17), (.5, .34, .29), -.15, 11, (.15, .15, .14), .04, .08),
    tail=lambda p: ellipsoid(p, (0, .19, -.2), (.06, .06, .05))),
 'lion': dict(fur='#f8cd97', mane='#b98660', white='#fcefe2', inner='#fdeadb', eye='flat', eye_y=-.062, mouth_y=-.21, nose3=-.15, nose_r=(.042, .028, .026),
    head=snouted(M.head_field(a=.573), -.195, z=.41, r=(.17, .12, .08), k=.08), ear=round_ear(-.37, .41, .06, .15, .6), k=lambda p: .03, pivot=(-.3, .33, .05), top=.66, dish=((-.372, .412, .15), .092),
    extra=ring_mane, extra_box=((-1.02, -.66, -.5), (1.02, .84, .16)), tail=lambda p: smin(M.tube(p, LION_T), smin(ellipsoid(p, (0, .28, -.465), (.095, .1, .095)), cone(p, (0, .3, -.465), (0, .4, -.475), .065, .035), .05), .02),
    tail_paint=[('Mane', lambda p: np.where(p[:, 2] < -.34, .2 - p[:, 1], .1))], paint=[('White', lambda p: np.maximum(ell2(p, 0, -.195, .158, .108), .05 - p[:, 2]))]),
 'deer': dict(fur='#dc9d70', white='#fcefe6', inner='#fbdccd', patch='#f0c8a6', antler='#7b5748', eye='flat', eye_y=-.085, mouth_y=-.212, nose3=-.15, nose_r=(.05, .035, .034),
    head=snouted(M.head_field(a=.54, y0=-.1, top=.47, bot=.375, n=2.25), -.2, r=(.19, .125, .1)), ear=lambda p: leaf(swing(p, -.36, -.03, -.5)), k=lambda p: .05, pivot=(-.36, .19, -.03), top=.62, inner_shape=turned(-.525, .309, .122, .078, -.52), antlers=antlers,
    tail=lambda p: ellipsoid(p, (0, .17, -.225), (.075, .075, .07)), paint=[('Patch', lambda p: np.maximum(ell2(p, .25, -.045, .165, .115, -.1), .02 - p[:, 2])), ('White', mask([0, .16, .42, .75, 1., 1.2, 1.45], [-.11, -.165, -.215, -.17, -.105, -.17, -.6]))], belly=(0, .315, .182, .15, 3.4)),
 'penguin': dict(fur='#6f6775', white='#fcf1e8', beak='#f8bd4a', eye='dot', eye_y=-.085, mouth_y=-.27, mouth='none',
    head=M.head_field(a=.57, y0=-.07, top=.47, bot=.4, n=2.2), pivot=(-.3, .25, -.03), top=.6, tail=lambda p: cone(p, (0, .16, -.13), (0, .24, -.34), .17, .07, 1.1),
    paint=[('White', lambda p: np.maximum(smin(ell2(p, .245, -.115, .25, .255, .1), ell2(p, 0, -.32, .42, .22), .07), .03 - p[:, 2]))], belly=(0, .285, .208, .168, 3.2)),
})
def mouse_ear(p): return ellipsoid(swing(p, -.43, -.06, -.6), (-.43, .455, -.06), (.4, .37, .16))
A['mouse'] = dict(fur='#e2d6d6', inner='#fccdd0', pinktail='#f9c0c6', eye='flat', eye_y=-.045, mouth_y=-.115, head=M.head_field(a=.565, y0=-.13, top=.53, bot=.33, n=2.0), ear=mouse_ear, ear_lo=-.88, k=lambda p: .08, pivot=(-.34, .3, -.05), top=.9,
    dish=((-.515, .455, .1), .235), dish_cut=lambda p: ellipsoid(swing(p, -.43, -.06, -.6), (-.43, .455, .125), (.24, .24, .075)), dish_sx=.84, whiskers3=[((.5, -.045, .2), (.665, -.03, .1)), ((.485, -.15, .2), (.65, -.195, .1))],
    tail=lambda p: M.tube(p, [(0, .13, -.18, .062), (0, .1, -.32, .058), (.02, .15, -.45, .054), (.05, .27, -.5, .052), (.08, .39, -.52, .051), (.12, .47, -.58, .052), (.17, .485, -.67, .054)]), tail_paint=[('PinkTail', lambda p: p[:, 2] + .235)])
EAR_END.update({'mouse': (-.5, .7, -.05), 'otter': (-.4, .38, -.03), 'hedgehog': (-.34, .32, .1), 'deer': (-.66, .37, -.02), 'penguin': (-.38, .36, -.03)})
NEW += ('otter', 'hedgehog', 'deer', 'penguin', 'mouse')
def relax(P, F, N, n=8):
    E = np.unique(np.sort(np.array([(q[i], q[i - 1]) for q in F for i in range(len(q))]), 1), axis=0); c = np.bincount(E.ravel(), minlength=len(P))[:, None]
    def avg(X): Y = np.zeros_like(X); np.add.at(Y, E[:, 0], X[E[:, 1]]); np.add.at(Y, E[:, 1], X[E[:, 0]]); return Y / c
    for _ in range(n): P = P + .5 * (avg(P) - P); P = P - .53 * (avg(P) - P); N = (N + avg(N)) / 2
    return P, N / np.linalg.norm(N, axis=1, keepdims=True)

def pattern_uv(f, mode):
    W, H = 1024, 512; T, P = np.meshgrid((1 - (np.arange(H) + .5) / H) * PI, ((np.arange(W) + .5) / W * 2 - 1) * PI, indexing='ij')
    q = M.head_point(f, np.stack([np.sin(T) * np.sin(P), np.cos(T), np.sin(T) * np.cos(P)], -1).reshape(-1, 3)); x = np.abs(q[:, 0]); fr = step01(-.05, .1, q[:, 2])
    d = q[:, 1] - (-.09 + fr * .105 * np.maximum(0, 1 - x / .19) ** 1.5)
    if mode == 'Stripe':
        h = np.where(q[:, 2] > 0, .1 * np.sqrt(np.clip((q[:, 1] - .012) / .29, 0, 1)), np.minimum(.055 + .045 * step01(-.1, .33, q[:, 1]), np.sqrt(np.maximum(0, (q[:, 1] + .09) * .12)))); d = np.minimum(d, np.where(h > 0, h - x, -.05))
    return M.image('pattern_' + mode, np.dstack([np.ones((H, W, 3)), np.clip(.5 + d / .02, 0, 1).reshape(H, W)]))

def character(nm):
    c = A[nm]; f = c['head']; rig = new_rig(nm); body = mat('MAT_Body'); col = {**COL, 'Body': c['fur'], 'EarInner': c.get('inner', c.get('tan', c['fur'])), 'Curl': c.get('curl'), 'Pattern': c.get('tan'), 'Stripe': c.get('stripe'), 'White': c.get('white'), 'Mane': c.get('mane'), 'Patch': c.get('patch'), 'Head': c.get('headfur'), 'Antler': c.get('antler'), 'Beak': c.get('beak'), 'Feet': c.get('beak'), 'Whisker': COL['Mouth'], 'PinkTail': c.get('pinktail')}; torso = column; bw = body_w
    hf = mat('MAT_Head') if 'headfur' in c else body; reg = lambda k: [(mat('MAT_' + n), d) for n, d in c.get(k, [])]
    P, F, N, _, _ = solid(M.body_field, (-.5, -.04, -.34), (.5, .6, .34), .0245, body)
    q = P.copy(); q[:, 0] = np.abs(q[:, 0]); s = lateral(q); limb = (armf(P) < torso(P)) & (P[:, 1] > .2); low = np.where(limb, False, (P[:, 1] > .1) & (P[:, 1] < .19)); up = np.where(limb, s < .115, P[:, 1] >= .168)
    seg = [1 if up[f].all() else 2 if low[f].all() else 0 for f in F]
    for i, k in enumerate(('Body', 'Body_Upper', 'Body_Lower', 'Head')):
        fs = [f for f, g in zip(F, seg) if g == i]
        if not fs: continue
        u = sorted({v for f in fs for v in f}); r = {v: j for j, v in enumerate(u)}
        mesh(k, [(P[u], [[r[v] for v in f] for f in fs], N[u], None, body)], rig, bw)
    if 'tail' in c:
        tf = lambda p: smin(M.body_field(p), c['tail'](p), .05); h = .021
        P, F = polygonize(tf, (-.24, -.04, -.82), (.24, .6, -.02), .028 if nm == 'redpanda' else .026 if nm in NEW else h); P, F = patch(P, F, M.body_field); N = grad(tf, P); t = (P, orient(P, F, N), N, None, hf); mesh('Tail', paint(t, tf, reg('tail_paint'), 1) if 'tail_paint' in c else [t], rig, tail_w)
    if nm in NEW: a = solid(f, (-.74, -.6, -.6), (.74, .6, .66), .036, hf, (lambda p: c['extra'](p) > -.03) if 'extra' in c and nm != 'lion' else None); mesh('Head', [(x[0] + UP, *x[1:]) for x in paint(a, f, reg('paint'), 1)], rig, rigid)
    else: V, F, UV = M.head_mesh(f, 72, 44); N = grad(f, V); mesh('Head', [(V + UP, F, N, None, body)], rig, rigid)
    if 'extra' in c: a = solid(c['extra'], *c.get('extra_box', ((-.76, -.62, -.66), (.76, .5, .46))), .037, mat('MAT_Mane'), lambda p: f(p) > -.02); mesh(c.get('extra_name', 'Mane'), [(a[0] + UP, *a[1:])], rig, rigid)
    if 'spines' in c: a = solid(c['spines'], (-.76, -.12, -.7), (.76, .92, .2), .034, mat('MAT_Mane'), lambda p: column(p) > -.05); mesh('Spines_Body', [a], rig, lambda p: (lambda y: {'pelvis': 1 - step01(.12, .24, y), 'spine': step01(.12, .24, y) * (1 - step01(.27, .38, y)), 'chest': step01(.12, .24, y) * step01(.27, .38, y)})(p[:, 1]))
    if 'antlers' in c: a = solid(c['antlers'], (-.45, .28, -.24), (.45, .84, .15), .021, mat('MAT_Antler'), lambda p: f(p) > -.02); mesh('Antlers', [(a[0] + UP, *a[1:])], rig, rigid)
    if 'beak' in c:
        z = M.front_z(f, np.array([[0., -.125]]))[0]; a = solid(lambda p: ellipsoid(p, (0, -.125, z + .025), (.105, .064, .09)), (-.14, -.22, z - .12), (.14, -.03, z + .17), .017, mat('MAT_Beak'), lambda p: f(p) > -.02); mesh('Beak', [(a[0] + UP, *a[1:])], rig, rigid)
        ft = lambda p: ellipsoid(np.c_[np.abs(p[:, 0]), p[:, 1:]], (.135, .045, .045), (.155, .062, .225)); mesh('Feet', [solid(ft, (-.33, -.06, -.24), (.33, .15, .32), .021, mat('MAT_Feet'))], rig, body_w)
    if 'belly' in c: x, y, rx, ry, sq = c['belly']; t = np.linspace(0, 2 * PI, 72, endpoint=False); C, D = np.cos(t), np.sin(t); e = np.where(D > 0, 2 / sq, 1); p, q, n, _ = M.disk(M.body_field, np.c_[x + rx * np.sign(C) * np.abs(C) ** e, y + ry * np.sign(D) * np.abs(D) ** e], 8, .003); mesh('Belly', [(p, orient(p, q, n), n, None, mat('MAT_White'))], rig, body_w)
    if 'back' in c:
        bf, m = (lambda p: M.body_field(p * [1, 1, -1])), np.array([1, 1, -1]); L = []
        for y, w in c['back']: p, q, n, _ = M.disk(bf, M.capsule_outline((-w + .034, y), (w - .034, y), .034, 14), 5, .003); p, n = p * m, n * m; L.append((p, orient(p, q, n), n, None, mat('MAT_Stripe')))
        mesh('Back_Marks', L, rig, body_w)
    if 'tan' in c:
        for i, k in enumerate(('Pattern', 'Stripe')):
            K = V[:, 1] > -.17
            if i: K &= np.abs(V[:, 0]) < .15
            fs = [j for j, q in enumerate(F) if K[q].all()]; mesh('Head_' + k, [(V + N * .0016 * (i + 1) + UP, [F[j] for j in fs], N, [UV[j] for j in fs], mat('MAT_' + k, pattern_uv(f, k)))], rig, rigid)
    if 'ear' in c:
        dish = {'bear': ((-.335, .4, .125), .138), 'hamster': ((-.29, .3, .095), .115)}.get(nm, c.get('dish')); ear_f = c['ear']
        if dish: ear_f = lambda p: smax(c['ear'](p), -(c['dish_cut'](p) if 'dish_cut' in c else ellipsoid(p, dish[0], (dish[1], dish[1], .062))), .05)
        ef = lambda p: smin(f(p), ear_f(p), c['k'](p))
        P, F = polygonize(ef, (c.get('ear_lo', -.76), -.4, -.42), (.24, c['top'], .62), .029 if nm in NEW else .025); P, F = patch(P, F, f); N = grad(ef, P)
        ear = [(P, orient(P, F, N), N, None, bpy.data.materials.new('MAT_Pattern_Ear') if 'tan' in c else hf)]
        if 'ear_paint' in c: ear = paint(ear[0], ef, reg('ear_paint'), 1)
        shaded = len(ear)
        if 'inner_shape' in c: p, q, n, _ = M.disk(ef, c['inner_shape'], 7, .003); ear.append((p, orient(p, q, n), n, None, mat('MAT_EarInner')))
        else:
            if dish:
                (cx, cy), r = dish[0][:2], dish[1]; o = np.array([cx, cy + .3 * r]); t = np.linspace(0, 2 * PI, 72, endpoint=False); d = np.c_[np.cos(t), np.sin(t)]
                b = d @ (o - [cx, cy]); lim = -b + np.sqrt(b * b - ((o - [cx, cy]) ** 2).sum() + r * r); d = d * [c.get('dish_sx', 1), 1]; lo, hi = np.zeros(72), lim.copy()
                free = lambda R: f(np.c_[o + d * R[:, None], M.front_z(ef, o + d * R[:, None])]) > .03
                ok = free(hi)
                for _ in range(12): m = (lo + hi) / 2; g = free(m); lo, hi = np.where(g, m, lo), np.where(g, hi, m)
                R = np.where(ok, lim, lo)
                for _ in range(5): R = np.minimum(R, (np.roll(R, 1) + 2 * R + np.roll(R, -1)) / 4)
                p, q, n, _ = M.disk(ef, o + d * R[:, None], 9, .003); ear.append((p, orient(p, q, n), n, None, mat('MAT_EarInner')))
                if c.get('inner_back'): eb, m = (lambda p: ef(p * [1, 1, -1])), np.array([1, 1, -1]); p, q, n, _ = M.disk(eb, o + d * R[:, None], 7, .003); p, n = p * m, n * m; ear.append((p, orient(p, q, n), n, None, mat('MAT_EarInner')))
            else: mat('MAT_EarInner')
        if nm == 'bear': col['EarInner'] = '#dba985'
        if nm == 'hamster': col['EarInner'] = '#f3d3c0'
        col['Pattern_Ear'] = c.get('tan')
        for k, s in (('.L', -1), ('.R', 1)):
            m = np.array([-s, 1, 1]); ob = mesh('Ear' + k, [(p * m + UP, q if s < 0 else [g[::-1] for g in q], n * m, None, x) for p, q, n, _, x in ear], rig, lambda p, k=k, s=s: ear_w(p, nm, k, s))
            if 'tip' in c:
                t = np.concatenate([step01(*c['tip'], p[:, 1]) * (i < shaded) for i, (p, *_) in enumerate(ear)])[:, None]; v = np.c_[1 + t * (np.array([.56, .33, .28]) - 1), np.ones(len(t))]; at = ob.data.color_attributes.new('Color', 'FLOAT_COLOR', 'POINT'); at.data.foreach_set('color', v.astype(np.float32).ravel()); ob.data.color_attributes.active_color = at
    ff = f
    if 'muzzle' in c:
        mz = lambda p: ellipsoid(p, (0, -.19, .44), (.152, .106, .125)); ff = lambda p: smin(f(p), mz(p), .012); a = solid(mz, (-.2, -.34, .26), (.2, -.04, .62), .017, mat('MAT_Snout'), lambda p: f(p) > -.01); mesh('Snout', [(a[0] + UP, *a[1:])], rig, rigid)
        mesh('Nose', [decal(ff, (0, c['nose']), .1, .07, mat('MAT_Nose', art('nose', .1, .07, 128, lambda X, Y: ell(X, Y, 0, 0, .037, .023))), nx=8, ny=6)], rig, rigid)
    if 'nose3' in c: z = M.front_z(ff, np.array([[0., c['nose3']]]))[0]; nf = lambda p: ellipsoid(p, (0, c['nose3'], z + .004), c.get('nose_r', (.04, .028, .026))); a = solid(nf, (-.07, c['nose3'] - .06, z - .06), (.07, c['nose3'] + .06, z + .06), .0095, mat('MAT_Nose')); mesh('Nose', [(a[0] + UP, *a[1:])], rig, rigid)
    mesh('Eyes', [decal(ff, (0, c['eye_y']), EW, EH, mat('MAT_Eyes', art('eyes_' + c['eye'], EW, EH, 768, EYES[c['eye']])), nx=28, ny=12)], rig, rigid)
    k = .8 if 'muzzle' in c else 1; mesh('Mouth', [decal(ff, (0, c['mouth_y']), MW * k, MH * k, mat('MAT_Mouth', art('mouth_' + c.get('mouth', 'cat'), MW, MH, 256, MOUTH[c.get('mouth', 'cat')])), lift=.005)], rig, rigid)
    if 'whisker' in c:
        y, w, a, b = c['whisker']; fn = lambda X, Y: np.minimum(line(np.abs(X), Y, (a, .024), (b, .036), .0095), line(np.abs(X), Y, (a, -.026), (b, -.05), .0095))
        mesh('Whiskers', [decal(ff, (0, y), w, .16, mat('MAT_Whisker', art('whisker', w, .16, 768, fn)), lift=.004, nx=36, ny=6)], rig, rigid)
    if 'whiskers3' in c:
        rods = lambda p: np.min([cone(np.c_[np.abs(p[:, 0]), p[:, 1:]], np.array(a), np.array(b), .021, .021) for a, b in c['whiskers3']], 0); a = solid(rods, (-.72, -.26, .02), (.72, .06, .28), .0085, mat('MAT_Whisker')); mesh('Whiskers', [(a[0] + UP, *a[1:])], rig, rigid)
    if 'cheek' in c: mesh('Cheeks', [decal(ff, (0, c['cheek']), .86, .14, mat('MAT_Cheek', art('cheeks', .86, .14, 512, cheeks)), lift=.004, nx=32, ny=6)], rig, rigid)
    if 'curl' in c: mesh('Curl', [decal(ff, (0, .15), .4, .24, mat('MAT_Curl', art('curl', .4, .24, 384, lambda X, Y: np.minimum(arc(X, Y, -.081, 0, .081, 100, 360, .031), arc(X, Y, .081, 0, .081, 180, 380, .031)))), lift=.004)], rig, rigid)
    top = np.array([[0, y, .16] for y in np.linspace(0, .6, 1201)]); ty = top[np.nonzero(np.minimum(f(top), c['extra'](top) if 'extra' in c else 9) < 0)[0][-1], 1]; fz = M.front_z(f, np.array([[0., c['eye_y']]]))[0]
    at = {'attach_head': ('head', (0, ty + HEAD_Y, .16)), 'attach_face': ('head', (0, c['eye_y'] + HEAD_Y, fz)), 'attach_neck': ('neck', (0, .44, 0)), 'attach_body': ('chest', (0, .33, .25))}
    for k, s in (('.L', -1), ('.R', 1)): at['attach_hand' + k] = ('hand' + k, (s * .385, .315, .07))
    export('characters/' + nm, {'MAT_' + k: v for k, v in col.items() if v}, at, skeleton(nm), None, neck=c.get('neck_scale'))

def export(path, colors=None, attach=None, S=None, extras=None, anim=False, neck=None):
    full = os.path.join(HERE, path + '.glb'); os.makedirs(os.path.dirname(full), exist_ok=True)
    kw = dict(export_animations=True, export_animation_mode='NLA_TRACKS', export_force_sampling=True, export_optimize_animation_size=True) if anim else dict(export_animations=False)
    bpy.ops.export_scene.gltf(filepath=full, export_format='GLB', export_yup=True, export_vertex_color='ACTIVE', export_all_vertex_colors=False, **kw)
    d = open(full, 'rb').read(); n = struct.unpack('<I', d[12:16])[0]; j = json.loads(d[20:20 + n]); bin_ = d[28 + n:]
    for m in j.get('materials', []):
        p = m.setdefault('pbrMetallicRoughness', {}); p['metallicFactor'] = 0; p['roughnessFactor'] = .92; h = (colors or {}).get(m['name'])
        if h: p['baseColorFactor'] = [round(float(v), 5) for v in M.lin(h)] + [.8 if 'Cheek' in m['name'] else 1]
        if m['name'] in ('MAT_Pattern', 'MAT_Stripe'): m['alphaMode'] = 'MASK'; m['alphaCutoff'] = .5
    ids = {x.get('name'): i for i, x in enumerate(j['nodes'])}
    for k, (b, p) in (attach or {}).items():
        j['nodes'].append({'name': k, 'translation': [round(float(v), 5) for v in np.array(p) - S[b][1]], **({'rotation': [0, 1, 0, 0]} if k == 'attach_hand.L' else {})}); j['nodes'][ids[b]].setdefault('children', []).append(len(j['nodes']) - 1)
    if neck: [x.update(scale=[neck] * 3) for x in j['nodes'] if x['name'] == 'attach_neck']
    if extras: [x.update(extras=extras) for x in j['nodes'] if x['name'] == extras['name']]
    for a in j.get('animations', []):
        a['channels'] = [c for c in a['channels'] if c['target']['path'] == 'rotation' or (j['nodes'][c['target']['node']]['name'], c['target']['path']) in (('root', 'translation'), ('head', 'translation'), ('belly', 'scale'))]
        u = sorted({c['sampler'] for c in a['channels']}); a['samplers'] = [a['samplers'][i] for i in u]
        for c in a['channels']: c['sampler'] = u.index(c['sampler'])
    acc = set()
    for m in j.get('meshes', []):
        for p in m['primitives']: acc |= set(p['attributes'].values()) | {p['indices']}
    for s in j.get('skins', []): acc.add(s['inverseBindMatrices'])
    for a in j.get('animations', []):
        for s in a['samplers']: acc |= {s['input'], s['output']}
    acc = sorted(acc); ra = {o: i for i, o in enumerate(acc)}; ac = [j['accessors'][i] for i in acc]
    vs = sorted({a['bufferView'] for a in ac} | {i['bufferView'] for i in j.get('images', [])}); out, nv = b'', []
    for v in vs:
        w = dict(j['bufferViews'][v]); o = w.get('byteOffset', 0); w['byteOffset'] = len(out); out += bin_[o:o + w['byteLength']]; out += b'\0' * (-len(out) % 4); nv.append(w)
    for x in ac + j.get('images', []): x['bufferView'] = vs.index(x['bufferView'])
    for m in j.get('meshes', []):
        for p in m['primitives']: p['attributes'] = {k: ra[v] for k, v in p['attributes'].items()}; p['indices'] = ra[p['indices']]
    for s in j.get('skins', []): s['inverseBindMatrices'] = ra[s['inverseBindMatrices']]
    for a in j.get('animations', []):
        for s in a['samplers']: s['input'], s['output'] = ra[s['input']], ra[s['output']]
    j['accessors'], j['bufferViews'], j['buffers'] = ac, nv, [{'byteLength': len(out)}]
    t = json.dumps(j, separators=(',', ':'), ensure_ascii=False).encode(); t += b' ' * (-len(t) % 4)
    open(full, 'wb').write(struct.pack('<III', 0x46546C67, 2, 28 + len(t) + len(out)) + struct.pack('<II', len(t), 0x4E4F534A) + t + struct.pack('<II', len(out), 0x004E4942) + out)
    tri = sum(j['accessors'][p['indices']]['count'] // 3 for m in j.get('meshes', []) for p in m['primitives']); print('DONE', path, tri, 'tris', os.path.getsize(full) // 1024, 'KB')

def rot(x=0, y=0, z=0): return Quaternion((0, 1, 0), y) @ Quaternion((1, 0, 0), x) @ Quaternion((0, 0, 1), z)
def aim(rest, d): return Vector(rest).normalized().rotation_difference(Vector(d).normalized())
def arm(s, d): return aim(HAND * [s, 1, 1], np.array(d) * [s, 1, 1])
def leg(s, a, out=.0): return aim((0, -1, 0), (s * out, -math.cos(a), math.sin(a)))
def mix(a, b, t): return np.array(a, float) * (1 - t) + np.array(b, float) * t
def ss(a, b, x): return float(step01(a, b, x))
def pulse(t, c, w): return math.exp(-((t - c) / w) ** 2)
sin = lambda t, T, ph=0: math.sin(2 * PI * (t / T + ph))
breathe = lambda k: (None, None, (1 + .03 * k, 1 + .02 * k, 1 + .085 * k))
REST = (.85, -.5, .2)

def sleep(t, T):
    b = .5 - .5 * math.cos(2 * PI * t / T); tw = pulse(t, 2.7, .07) - .6 * pulse(t, 2.87, .07)
    return {'Belly': breathe(b), 'Chest': (rot(-.035 * b),), 'Head': (rot(.05 * b, 0, .03 * sin(t, T)),),
        'Arm_L': (arm(1, mix(REST, (.9, -.3, .25), b)),), 'Arm_R': (arm(-1, mix(REST, (.9, -.3, .25), b)),),
        'Leg_L': (leg(1, .08 + .03 * b, .15),), 'Leg_R': (leg(-1, .08 + .03 * b, .15),),
        'Ear_L': (rot(0, 0, -.03 * b),), 'Ear_R': (rot(0, 0, .03 * b + .2 * tw),), 'Tail_Tip': (rot(.12 * b),)}

def toss(t, T):
    f = lambda u: ss(.7, 1.6, u) - ss(4.1, 5.1, u); r, late = f(t), f(t - .14); h = .5 - .5 * math.cos(2 * PI * t / 3)
    w = pulse(t, .45, .2) + pulse(t, 3.85, .2); mv = pulse(t, 1.15, .3) + pulse(t, 4.6, .3)
    return {'Root': (rot(0, 1.25 * r), (0, 0, .07 * math.sin(PI * r) + .02 * r)), 'Hips': (rot(0, -.12 * w, .1 * w * sin(t, .5)),),
        'Belly': breathe(h), 'Chest': (rot(.1 * r, .22 * (late - r), 0),), 'Head': (rot(.1 * r, .55 * (late - r) - .12 * w, .08 * w * sin(t, .5)),),
        'Arm_L': (arm(1, mix(REST, (.1, -.25, 1), r) + np.array([0, .5, .2]) * mv),), 'Arm_R': (arm(-1, mix(REST, (.0, -.35, 1), late) + np.array([0, .3, .5]) * mv),),
        'Leg_L': (leg(1, .08 + .5 * r + .35 * mv, .1),), 'Leg_R': (leg(-1, .08 + .28 * late + .15 * mv, .1),),
        'Ear_L': (rot(0, 0, .5 * (late - r)),), 'Ear_R': (rot(0, 0, .5 * (late - r)),), 'Tail_Tip': (rot(.1 * h, .3 * (late - r)),)}

def tug(t, T):
    p = lambda u: (lambda q: ss(.18, .42, q) - ss(.72, 1, q))((u % 1 + 1) % 1); a, late = p(t), p(t - .07); q = a * sin(t, .125) * .03
    A0, A1 = (.16, .05, 1), (.5, -.35, .8)
    return {'Root': (rot(0, .16 * a - .08), (.035 * a, 0, 0)), 'Hips': (rot(.06 - .14 * a, 0, -.05 * a),), 'Chest': (rot(.12 - .24 * a, .28 * a - .14, q),),
        'Belly': breathe(.7 * a), 'Head': (rot(.1 - .22 * late, .22 * late - .1, .1 * late - .05 + q),),
        'Arm_L': (arm(1, mix(A0, A1, a)),), 'Arm_R': (arm(-1, mix(A0, (-.05, -.3, .9), a)),),
        'Leg_L': (leg(1, .15 + .45 * a, .15),), 'Leg_R': (leg(-1, .5 - .35 * a, .15),),
        'Ear_L': (rot(-.16 * late + .05, 0, -.05 * late),), 'Ear_R': (rot(-.16 * late + .05, 0, .05 * late),), 'Tail_Tip': (rot(0, .25 * (late - .5)),)}

def kick(t, T):
    k = lambda u: max(0, sin(u, .8)) ** .8; l, r = k(t), k(t + .4); s = sin(t, .8)
    return {'Root': (rot(0, .07 * s),), 'Hips': (rot(-.1 * (l + r), .12 * s, .07 * s),), 'Chest': (rot(.08, -.1 * s, -.06 * s),), 'Belly': breathe(.5 * (l + r)),
        'Head': (rot(.05 * abs(s), -.08 * s, -.09 * sin(t, .8, -.08)),),
        'Arm_L': (arm(1, (.9, -.15 + .4 * r, .3 + .3 * l)),), 'Arm_R': (arm(-1, (.9, -.15 + .4 * l, .3 + .3 * r)),),
        'Leg_L': (leg(1, .05 + 1.4 * l, .12),), 'Leg_R': (leg(-1, .05 + 1.4 * r, .12),),
        'Ear_L': (rot(0, 0, .09 * sin(t, .8, -.15)),), 'Ear_R': (rot(0, 0, .09 * sin(t, .8, -.15)),), 'Tail_Tip': (rot(0, .2 * s),)}

def shiver(t, T):
    a, b, h = sin(t, T / 9, .12), sin(t, T / 9, .37), .5 - .5 * math.cos(2 * PI * t / T)
    return {'Root': (rot(0, .012 * a), (.007 * a, 0, 0)), 'Hips': (rot(.06, 0, .012 * b),), 'Chest': (rot(.1 + .03 * h, .02 * a, 0),), 'Belly': breathe(-.25),
        'Head': (rot(.1 + .04 * h, .025 * b, .02 * a), (0, -.018 - .006 * h, 0)),
        'Arm_L': (arm(1, (-.32, -.3 + .05 * a, .9)),), 'Arm_R': (arm(-1, (-.32, -.42 + .05 * b, .9)),),
        'Leg_L': (leg(1, .5 + .05 * a, -.08),), 'Leg_R': (leg(-1, .5 + .05 * b, -.08),),
        'Ear_L': (rot(-.14 + .03 * b, 0, -.1),), 'Ear_R': (rot(-.14 + .03 * a, 0, .1),), 'Tail_Tip': (rot(0, .06 * a),)}

def wave(t, T):
    s, u = sin(t, .5), sin(t, 1); a = -.12 + .42 * s
    return {'Root': (rot(0, 0, -.03 + .025 * u), (0, .022 * abs(sin(t, 2)) ** 1.5, 0)), 'Hips': (rot(0, 0, .03 * u),), 'Chest': (rot(0, -.06, -.05),),
        'Belly': breathe(.25 + .25 * u), 'Head': (rot(-.03, 0, -.1 + .035 * sin(t, 1, -.1)),),
        'Arm_R': (arm(-1, (math.cos(a), math.sin(a), .6)),), 'Arm_L': (arm(1, (.75, -.65, .12 + .1 * u)),),
        'Ear_L': (rot(0, 0, .05 * sin(t, 1, -.2)),), 'Ear_R': (rot(0, 0, .05 * sin(t, 1, -.2)),), 'Tail': (rot(0, .3 * sin(t, 1)),), 'Tail_Tip': (rot(0, .25 * sin(t, 1, -.12)),)}

CLIPS = {'sleep': (sleep, 4), 'toss': (toss, 6), 'tug': (tug, 2), 'kick': (kick, 1.6), 'shiver': (shiver, 1.2), 'wave': (wave, 2)}

NAMES = {'Root': 'root', 'Hips': 'pelvis', 'Belly': 'belly', 'Chest': 'chest', 'Head': 'head', 'Arm_L': 'upper_arm.R', 'Arm_R': 'upper_arm.L', 'Leg_L': 'thigh.R', 'Leg_R': 'thigh.L', 'Ear_L': 'ear_base.R', 'Ear_R': 'ear_base.L', 'Tail': 'tail_base', 'Tail_Tip': 'tail_tip'}
FOLLOW = {'forearm.L': ('upper_arm.L', .2), 'forearm.R': ('upper_arm.R', .2), 'shin.L': ('thigh.L', .12), 'shin.R': ('thigh.R', .12), 'ear_tip.L': ('ear_base.L', .6), 'ear_tip.R': ('ear_base.R', .6), 'tail_mid': ('tail_tip', .6)}

def animations():
    ob = new_rig('bear'); ob.animation_data_create()
    for name, (fn, T) in CLIPS.items():
        act = bpy.data.actions.new(name); ob.animation_data.action = act; last = {}
        for f in range(round(T * FPS) + 1):
            P = {NAMES[k]: v for k, v in fn(f / FPS, T).items()}
            if name != 'wave': P['tail_base'] = (rot(0, 1.35),)
            for k, (src, a) in FOLLOW.items():
                q = P.get(src, (Quaternion(),))[0]; q = Quaternion().slerp(q, abs(a)); P[k] = (q if a > 0 else q.inverted(),)
            for pb in ob.pose.bones:
                q, l, s = (tuple(P.get(pb.name, ())) + (None,) * 3)[:3]; q = q or Quaternion()
                if pb.name in last and q.dot(last[pb.name]) < 0: q = -q
                last[pb.name] = q; pb.rotation_mode = 'QUATERNION'; pb.rotation_quaternion = q; pb.keyframe_insert('rotation_quaternion', frame=f)
                if pb.name in ('root', 'head'): pb.location = l or (0, 0, 0); pb.keyframe_insert('location', frame=f)
                if pb.name == 'belly': pb.scale = s or (1, 1, 1); pb.keyframe_insert('scale', frame=f)
        tr = ob.animation_data.nla_tracks.new(); tr.name = name; st = tr.strips.new(name, 0, act); st.name = name
        if ob.animation_data.action_slot: st.action_slot = ob.animation_data.action_slot
        ob.animation_data.action = None; tr.mute = True
    for pb in ob.pose.bones: pb.rotation_quaternion = (1, 0, 0, 0); pb.location = (0, 0, 0); pb.scale = (1, 1, 1)
    export('animations', anim=True)

def sleeve(p, g, L):
    q = p.copy(); q[:, 0] = np.abs(q[:, 0]); return smax(armf(p, g), lateral(q) - L, .02)
def lower(p): return smax(column(p), -(np.hypot(p[:, 0] / .03, (p[:, 1] + .01) / .1) - 1) * .03, .1)
def between(p, lo, hi): return np.maximum(lo - p[:, 1], p[:, 1] - hi)
def top(p, g, hem, L): return smin(smax(column(p) - g, between(p, hem, .5), .02), sleeve(p, g, L), .05)
def flare(p):
    q = p * [1, 1, 1.05]; r = np.hypot(q[:, 0], q[:, 2]); y = p[:, 1]; R = .2 + .175 * (1 - step01(.06, .5, y)) + .012 * np.cos(9 * np.arctan2(q[:, 0], q[:, 2])) * (1 - step01(.1, .3, y)); return (r - R) * .85
outside = lambda p: M.body_field(p) > .001
def ring(f, y, r=.011): return lambda p: np.hypot(f(p), p[:, 1] - y) - r
def cuff(g, L, r=.012):
    def f(p): q = p.copy(); q[:, 0] = np.abs(q[:, 0]); return np.hypot(armf(p, g), lateral(q) - L) - r
    return f
LO, HI = (-.56, .02, -.4), (.56, .54, .4)

def skin(p):
    for _ in range(14): p = p - .7 * grad(M.body_field, p) * M.body_field(p)[:, None]
    return p

def clothes(nm):
    rig = new_rig('bear'); c, t = mat('MAT_Cloth'), mat('MAT_ClothTrim'); w = lambda p: body_w(skin(p))
    if nm == 'tee':
        f = lambda p: top(p, .03, .175, .165); parts = [solid(f, LO, HI, .021, c, outside), solid(cuff(.028, .16), LO, HI, .012, t, outside), solid(ring(lambda p: column(p) - .028, .183), LO, HI, .012, t, outside)]; col = ('#a9c8f0', '#ffffff')
    if nm == 'shorts':
        f = lambda p: smax(lower(p) - .012, between(p, .075, .2), .02); parts = [solid(f, LO, HI, .019, c, outside), solid(lambda p: smax(np.abs(lower(p) - .011) - .007, between(p, .175, .205), .012), LO, HI, .012, t, outside)]; col = ('#6f83b8', '#5b6da0')
    if nm == 'hoodie':
        f = lambda p: smin(top(p, .036, .125, .185), ellipsoid(p, (0, .47, -.2), (.19, .075, .115)), .05); g = lambda p: column(p) - .036
        pocket = lambda p: smax(np.abs(g(p) - .004) - .01, np.maximum(np.maximum(np.abs(p[:, 0]) - .12 - .35 * np.minimum(0, .24 - p[:, 1]), between(p, .165, .275)), .05 - p[:, 2]), .015)
        parts = [solid(f, (-.56, .02, -.42), (.56, .58, .42), .022, c, outside), solid(pocket, (-.2, .13, .1), (.2, .31, .4), .011, t, lambda p: g(p) > .002), solid(cuff(.034, .18, .016), LO, HI, .013, t, outside), solid(ring(lambda p: column(p) - .032, .135, .016), LO, HI, .013, t, outside)]; col = ('#c9b6ee', '#b39ce2')
    if nm == 'dress':
        f = lambda p: smin(smax(smin(flare(p), column(p) - .022, .03), between(p, .125, .5), .02), sleeve(p, .03, .16), .04); w = lambda p: body_w(skin(p - np.c_[0 * p[:, 1], .05 * (1 - step01(.15, .27, p[:, 1])), 0 * p[:, 1]]), .75)
        parts = [solid(f, LO, HI, .021, c, outside), solid(ring(flare, .135, .014), LO, HI, .013, t, outside), solid(cuff(.028, .155, .013), LO, HI, .012, t, outside)]; col = ('#f7b9c4', '#fff4f1')
    mesh('Cloth_' + nm, parts, rig, w); export('clothes/' + nm, {'MAT_Cloth': col[0], 'MAT_ClothTrim': col[1]}, extras={'name': 'Cloth_' + nm, 'slot': 'bottom' if nm == 'shorts' else 'top', 'hides': {'shorts': ['Body_Lower'], 'dress': ['Body_Upper', 'Body_Lower', 'Belly', 'Back_Marks']}.get(nm, ['Body_Upper', 'Belly', 'Back_Marks'])})

def lobe(p, s, L=.13, h=.075, t=.045): q = p * [s, 1, 1]; return cone(q, (.035, 0, 0), (L, .012, 0), h * .45, h, t / h)
def bow(k):
    s = lambda f: (lambda p: f(p / k) * k); return s(lambda p: np.minimum(lobe(p, 1), lobe(p, -1))), s(lambda p: ellipsoid(p, (0, 0, .008), (.038, .046, .05)))
def star(p, R, th):
    a = np.arctan2(p[:, 0], p[:, 1]); a = np.abs((a + PI / 5) % (2 * PI / 5) - PI / 5); r = np.hypot(p[:, 0], p[:, 1]); x, y = r * np.cos(a), r * np.sin(a)
    e = np.array([R * .5 * math.cos(PI / 5) - R, R * .5 * math.sin(PI / 5)]); n = np.array([-e[1], e[0]]) / np.hypot(*e) * -1; d = (x - R) * n[0] + y * n[1]; d = d if n[0] > 0 else -d
    return np.sqrt(np.maximum(d + .035, 0) ** 2 + (p[:, 2] * .035 / th) ** 2) - .035

def accessory(nm):
    bpy.ops.wm.read_factory_settings(use_empty=True); a, b = mat('MAT_Acc'), mat('MAT_AccTrim'); T = np.array
    if nm in ('ribbon', 'bowtie'):
        slot, k, o = ('head', 1.15, T([0, .055, .01])) if nm == 'ribbon' else ('neck', .72, T([0, -.012, .262])); f, g = bow(k); e = .27 * k
        parts = [solid(f, (-e, -e / 2, -.09), (e, e / 2, .09), .011, a), solid(g, (-.07,) * 3, (.07,) * 3, .009, b)]; parts = [(p[0] + o, *p[1:]) for p in parts]; col = ('#ff9fae', '#f47f93') if nm == 'ribbon' else ('#7c8fd6', '#5f70b5')
    if nm == 'crown':
        slot = 'head'
        def f(p):
            th = np.arctan2(p[:, 0], p[:, 2]); r = np.hypot(p[:, 0], p[:, 2]); h = .075 + .045 * np.cos(5 * th); return smax(np.abs(r - .115 - .12 * p[:, 1]) - .011, np.maximum(-.02 - p[:, 1], p[:, 1] - h) * .75, .014)
        gem = lambda p: np.min([np.linalg.norm(p - T([.133 * math.sin(i * 2 * PI / 5), .127, .133 * math.cos(i * 2 * PI / 5)]), axis=1) for i in range(5)], 0) - .02
        parts = [solid(f, (-.18, -.05, -.18), (.18, .17, .18), .009, a), solid(gem, (-.18, .09, -.18), (.18, .165, .18), .009, b)]; col = ('#ffd36b', '#ff9fae')
    if nm == 'glasses':
        slot = 'face'; hf = M.BASE; ey = -.05; z0 = M.front_z(hf, T([[0., ey]]))[0]
        def path(xy): xy = T(xy); P = np.c_[xy, M.front_z(hf, xy + [0, ey])]; P[:, 2] += .035 - z0; return P
        t = np.linspace(0, 2 * PI, 49)
        lines = [path(np.c_[s * .242 + .125 * np.cos(t), .125 * np.sin(t)]) for s in (-1, 1)] + [path(np.c_[np.linspace(-.12, .12, 9), .02 + .018 * np.cos(np.linspace(-PI / 2, PI / 2, 9))]), *[path(np.c_[s * np.linspace(.362, .5, 14), np.full(14, .03)]) for s in (-1, 1)]]
        def f(p):
            d = np.full(len(p), 9.)
            for L in lines:
                for u, v in zip(L[:-1], L[1:]): e = v - u; k = np.clip(((p - u) @ e) / (e @ e), 0, 1); d = np.minimum(d, np.linalg.norm(p - u - k[:, None] * e, axis=1))
            return d - .0135
        parts = [solid(f, (-.52, -.16, -.32), (.52, .16, .07), .0095, a)]; col = ('#6a5248', '#6a5248')
    if nm == 'balloon':
        slot = 'hand'; o = T([.44, .8, 0]); f = lambda p: smin(ellipsoid(p, o, (.155, .18, .155)), cone(p, o - [0, .185, 0], o - [0, .207, 0], .012, .026), .03); g = lambda p: M.tube(p, [(-.02, -.05, 0, .007), (.1, .06, .01, .007), (.32, .24, .01, .007), (.43, .44, 0, .007), (.44, .6, 0, .007)])
        parts = [solid(f, (.24, .54, -.2), (.64, 1.02, .2), .018, a), solid(g, (-.05, -.08, -.03), (.47, .63, .04), .0065, b)]; col = ('#ff9c94', '#fffaf4')
    if nm == 'wand':
        slot = 'hand'; o = T([.25, .15, 0]); parts = [solid(lambda p: star(p - o, .115, .042), (.1, .0, -.07), (.4, .3, .07), .0095, a), solid(lambda p: cone(p, (-.07, -.045, 0), (.21, .125, 0), .015, .015), (-.1, -.08, -.03), (.24, .16, .03), .0075, b)]; col = ('#ffd873', '#fffaf4')
    ob = mesh('Acc_' + nm, parts); at = 'attach_' + slot; export(f'accessories/{slot}_{nm}', {'MAT_Acc': col[0], 'MAT_AccTrim': col[1]}, extras={'name': 'Acc_' + nm, 'slot': slot, 'attach': [at + '.L', at + '.R'] if slot == 'hand' else at})

def faces():
    os.makedirs(os.path.join(HERE, 'faces'), exist_ok=True)
    for pre, D, w, h, px in (('eyes', EYES, EW, EH, 768), ('mouth', MOUTH, MW, MH, 256)):
        for k, f in D.items(): im = art(pre + k, w, h, px, f); im.filepath_raw = os.path.join(HERE, 'faces', f'{pre}_{k}.png'); im.file_format = 'PNG'; im.save()
    print('DONE faces')

JOBS = {**{k: (character, k) for k in A}, 'animations': (animations,), 'faces': (faces,), **{k: (clothes, k) for k in ('tee', 'shorts', 'hoodie', 'dress')}, **{k: (accessory, k) for k in ('ribbon', 'crown', 'glasses', 'bowtie', 'balloon', 'wand')}}
if __name__ == '__main__':
    for a in (sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else JOBS): JOBS[a][0](*JOBS[a][1:])
