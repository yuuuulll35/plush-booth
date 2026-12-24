import os
import props as Q
from props import *
from wardrobe import bell, bumps, furry

A = K.A
C0 = T([0, -.03, 0]); OFF = .045
def reach(f, d, off=0.):
    r = np.linspace(.2, .95, 151); v = np.stack([f(C0 + d * x) for x in r]) - off; i = np.array([np.nonzero(c < 0)[0][-1] if (c < 0).any() else 0 for c in v.T]); a, b = r[i], r[np.minimum(i + 1, 150)]
    for _ in range(14): m = (a + b) / 2; s = f(C0 + d * m[:, None]) < off; a, b = np.where(s, m, a), np.where(s, b, m)
    return (a + b) / 2
def dirs(t, ph): return np.c_[np.sin(t) * np.cos(ph), np.sin(t) * np.sin(ph), np.cos(t)]
class Opening:
    def __init__(s, nm):
        c = A[nm]; f = s.f = c['head']; e = c['eye_y']; xs = np.linspace(0, .9, 400); hw = xs[np.nonzero(f(np.c_[xs, np.full(400, e), np.zeros(400)]) < 0)[0][-1]]; ys = np.linspace(-.7, 0, 400); lo = ys[np.nonzero(f(np.c_[np.zeros(400), ys, np.zeros(400)]) < 0)[0][0]]
        ys = np.linspace(0, .7, 700); peak = ys[np.nonzero(f(np.c_[0 * ys, ys, 0 * ys]) < 0)[0][-1]]; a, top, bot = min(.51, .885 * hw), min(.325, .7 * (peak - e)), min(.36, e - lo - .06); s.n = 72; t = np.arange(s.n) * 2 * PI / s.n; k = 2 / 2.3; sg = lambda v: np.sign(v) * np.abs(v) ** k
        E = np.c_[a * sg(np.cos(t)), e + np.where(np.sin(t) > 0, top, bot) * sg(np.sin(t))]
        for _ in range(40): bad = f(np.c_[E, np.full(s.n, .12)]) > -.015; E[bad] = (E[bad] - [0, e]) * .98 + [0, e]
        z = M.front_z(f, E); P = np.c_[E, z]; d = P - C0; d /= np.linalg.norm(d, axis=1)[:, None]; s.ph = np.arctan2(d[:, 1], d[:, 0]); s.th = np.arccos(d[:, 2]); s.edge = P; s.f_top = peak
    def at(s, i, dt, off): t = s.th[i] + dt; d = dirs(np.atleast_1d(t), np.atleast_1d(s.ph[i])); return C0 + d * reach(s.f, d, off)[:, None]
    def top(s, dt, off, x=0): j = np.argmin(np.abs(s.ph - PI / 2 - x)); return s.at(j, dt, off)[0]
def tube(pts, r, m, h=None, closed=True):
    q = T(pts); a, b = q, np.roll(q, -1, 0)
    if not closed: a, b = q[:-1], q[1:]
    h = h or r * .62
    def f(p):
        o = np.full(len(p), 9.)
        for u, v in zip(a, b):
            k = np.nonzero(np.all((p > np.minimum(u, v) - r - .05) & (p < np.maximum(u, v) + r + .05), axis=1))[0]
            if len(k): o[k] = np.minimum(o[k], cone(p[k], u, v, r, r))
        return np.minimum(o, .05)
    return solid(f, q.min(0) - r - .03, q.max(0) + r + .03, h, mat(m))
def lift(a): return (a[0] + UP, *a[1:])
def ginger_face(o):
    hi = o.top(0, OFF)[1]; k = min(1., (o.f_top + OFF - hi) / .235); g = lambda x, y: T([x, hi + y * k, M.front_z(lambda p: o.f(p) - OFF, T([[x, hi + y * k]]))[0]]); a = np.linspace(-1.1, 1.1, 17)
    ball = lambda c, r, m: shape(lambda p: ellipsoid(p, c, r), *about(c, max(r) + .03), .0085, m)
    return [tube(T([g(.1 * np.sin(t), .165 - .1 * np.cos(t)) for t in a]), .015, 'MAT_White', .0085, False), *[ball(g(s * .15, .145), (.034, .036, .028), 'MAT_White') for s in (-1, 1)], *[ball(g(s * .235, .075), (.043, .034, .022), 'MAT_Pink') for s in (-1, 1)]]
def hood(nm):
    bpy.ops.wm.read_factory_settings(use_empty=True); mat(A_); mat(B_); o = Opening(nm); n, R = o.n, 26; W = []
    for j in range(R): u = j / R; W.append(dirs(o.th - .012 + (PI - o.th + .012) * u, o.ph))
    d = np.vstack(W + [T([[0, 0, -1.]])]); P = C0 + d * reach(o.f, d, OFF)[:, None]; N = grad(o.f, P); F = []
    for j in range(R):
        for i in range(n):
            k = (i + 1) % n
            if j < R - 1: F.append([j * n + i, j * n + k, (j + 1) * n + k, (j + 1) * n + i])
            else: F.append([j * n + i, j * n + k, R * n])
    mesh('Hood', [lift((P, orient(P, F, N), N, None, mat(A_))), lift(tube(sum(np.roll(o.at(np.arange(n), 0, .021), k, 0) for k in range(-3, 4)) / 7, .034, B_, .0125))])
    up = [i for i in range(n) if .1 * PI < o.ph[i] < .9 * PI]; teeth = []
    for i in sorted(up, key=lambda i: o.ph[i])[1:-1:3]: q = o.at(i, -.075, .02)[0]; teeth.append(shape(lambda p, q=q: ellipsoid(p, q, (.034, .036, .024)), *about(q, .06), .009, 'MAT_White'))
    gz = lambda x, y: T([x, y, M.front_z(lambda p: o.f(p) - OFF, T([[x, y]]))[0]]); dot = lambda x, y, r: [shape(lambda p, q=gz(k * x, y): ellipsoid(p, q, (r, r * 1.25, r * .75)), *about(gz(k * x, y), r + .03), .0068, 'MAT_Dark') for k in (-1, 1)]; hi = o.top(0, OFF)[1]; crown = lambda k: hi + k * (o.f_top + OFF - hi)
    teeth += dot(.27, crown(.42), .015)
    mesh('Teeth', [lift(x) for x in teeth])
    idx = sorted([i for i in range(n) if -.12 * PI < o.ph[i] < 1.12 * PI or o.ph[i] < -.88 * PI], key=lambda i: (o.ph[i] + PI * .5) % (2 * PI)); ph = np.linspace(-.12 * PI, 1.12 * PI, 110); src = (o.ph[idx] + PI * .5) % (2 * PI) - PI * .5; th = np.interp(ph, src, o.th[idx]) + .19 + .042 * np.sin(ph * 15); dd = dirs(th, ph); line = C0 + dd * reach(o.f, dd, OFF + .004)[:, None]; mesh('Icing', [lift(x) for x in [*[tube(line[m], .0145, 'MAT_White', .0085, False) for m in (ph < PI / 2 - .8, ph > PI / 2 + .8)], *ginger_face(o)]])
    c = gz(0, crown(.36)); mesh('Koala', [lift(x) for x in [shape(lambda p: ellipsoid(p, c, (.072, .09, .055)), *about(c, .13), .011, 'MAT_Dark'), *dot(.17, c[1], .021)]])
    c = gz(0, hi + min(.085, .4 * (o.f_top + OFF - hi))); eye_ = gz(.125, c[1] + .012); low = [gz(x, hi - .02 - .1 * x * x) for x in (0, .07, .14)]; two_ = lambda p: np.c_[np.abs(p[:, 0]), p[:, 1:]]; spot = lambda p: smin(np.linalg.norm(two_(p) - eye_, axis=1) - .138, np.minimum(cone(two_(p), low[0], low[1], .1, .1), cone(two_(p), low[1], low[2], .1, .1)), .06); order = np.argsort(o.ph); inside = lambda p: np.interp(np.arctan2(p[:, 1] - C0[1], p[:, 0]), o.ph[order], o.th[order]) - np.arccos(np.clip((p - C0)[:, 2] / np.linalg.norm(p - C0, axis=1), -1, 1)); patch = lambda p: np.maximum(spot(p), inside(p) * .5 - .024); b = gz(0, hi + .012)
    mesh('Penguin', [lift(x) for x in [raised(lambda p: o.f(p) - OFF, patch, (-.4, hi - .12, .0), (.4, c[1] + .18, .7), 'MAT_White', .009, .0085), shape(lambda p: ellipsoid(p, b + [0, 0, .03], (.108, .056, .085)), *about(b, .14), .0105, 'MAT_Gold'), *dot(.15, c[1] + .012, .025)]])
    c = gz(0, crown(.4)); mesh('Bear', [lift(shape(lambda p: ellipsoid(p, c, (.036, .024, .022)), *about(c, .06), .0075, 'MAT_Dark'))])
    export('hoods/' + nm, {'MAT_Acc': '#f3dcc0', 'MAT_AccTrim': '#e6cba9', 'MAT_White': '#fffaf5', 'MAT_Dark': '#4b4450', 'MAT_Gold': '#f8bd4a', 'MAT_Pink': '#ff9d95'}, extras={'name': 'Hood', 'slot': 'shell'})
A_, B_, C_ = 'MAT_Acc', 'MAT_AccTrim', 'MAT_AccMetal'
Hb = lambda p: A['bear']['head'](p) - OFF
def on(th, ph, off=OFF): d = dirs(T([th]), T([ph])); return (C0 + d * reach(A['bear']['head'], d, off)[:, None])[0]
def flip(a): P, F, N, uv, m = a; return P * [-1, 1, 1], [f[::-1] for f in F], N * [-1, 1, 1], uv, m
def both_(l): return [x for a in l for x in (a, flip(a))]
def trimmed(a): P, F, N, uv, m = a; F = [f for f in F if max(np.linalg.norm(P[f[i]] - P[f[i - 1]]) for i in range(len(f))) < .055]; u = sorted({i for f in F for i in f}); r = {v: i for i, v in enumerate(u)}; return P[u], [[r[i] for i in f] for f in F], N[u], uv, m
def ears_of(k, m=A_, s=1.07, inner=C_):
    c = A[k]; ear = lambda p: c['ear']((p - C0) / s + C0) * s; ef = lambda p: smin(Hb(p), ear(p), .04); a = solid(ef, (-.95, -.35, -.36), (-.02, c['top'] + .22, .5), .0175, mat(m), lambda p: Hb(p) > .002); l = [trimmed(soft(a, 1))]
    if inner:
        if 'inner_shape' in c: E = (c['inner_shape'] - C0[:2]) * s + C0[:2]
        else:
            dish = {'bear': ((-.335, .4, .125), .138), 'hamster': ((-.29, .3, .095), .115)}.get(k, c.get('dish')); t = np.linspace(0, 2 * PI, 48, endpoint=False)
            if not dish: return both_(l)
            E = (T(dish[0][:2]) - C0[:2]) * s + C0[:2] + np.c_[np.cos(t), np.sin(t)] * dish[1] * .78
        p, q, nn, _ = M.disk(ef, E, 7, .005); ok = Hb(p) > .02; l.append((p, orient(p, [f for f in q if all(ok[i] for i in f)], nn), nn, None, mat(inner)))
    return both_(l)
def lop(base, tip, r, m, inner, dz=-.03, e=.52, flat=1.75):
    b, t = T([*base, dz]), T([*tip, dz]); sq = lambda p: (p - [0, 0, dz]) * [1, 1, flat] + [0, 0, dz]; f = lambda p: cone(sq(p), b, t, *r) * .7
    out = shape(f, np.minimum(b - r[0], t - r[1]) - .03, np.maximum(b + r[0], t + r[1]) + .03, .013, m, 1)
    d = t - b; k = b + d * .16; g = lambda p: cone(sq(p), k, b + d * .86, r[0] * e, r[1] * .55) * .7; q = lambda p: np.maximum(cone(np.c_[p[:, :2], np.full(len(p), dz)], k, b + d * .86, r[0] * e, r[1] * .55), np.abs(f(p)) - .007)
    return [out, shape(lambda p: np.maximum(q(p), dz + .01 - p[:, 2]), np.minimum(b - r[0], t - r[1]) - .03, np.maximum(b + r[0], t + r[1]) + .03, .0078, inner, 2)]
def tri2(q, v):
    d, sg = np.full(len(q), 9.), np.full(len(q), -9.)
    if np.cross(v[1] - v[0], v[2] - v[0]) < 0: v = v[::-1]
    for a, b in zip(v, np.roll(v, -1, 0)): e = b - a; w = q - a; t = np.clip(w @ e / (e @ e), 0, 1); d = np.minimum(d, np.linalg.norm(w - t[:, None] * e, axis=1)); sg = np.maximum(sg, (w[:, 0] * e[1] - w[:, 1] * e[0]) / np.linalg.norm(e))
    return np.where(sg < 0, -d, d)
def tri(v, r, m, inner, dz=-.02, t=.085):
    v = T(v); f = lambda p: smax(tri2(p[:, :2], v) - r, np.abs(p[:, 2] - dz) - t * np.interp(p[:, 1], (v[:, 1].min(), v[:, 1].max()), (1.15, .35)), .12); lo, hi = np.r_[v.min(0) - r - .03, dz - t - .03], np.r_[v.max(0) + r + .03, dz + t + .03]; c = v.mean(0); w = c + (v - c) * .62 - [0, .01]
    return [shape(f, lo, hi, .0125, m), shape(lambda p: np.maximum(np.maximum(tri2(p[:, :2], w) - r * .55, np.abs(f(p)) - .008), dz + .01 - p[:, 2]), lo, hi, .0085, inner, 1)]
EAR = {'cat': ((-.5, .2), (-.2, .4), (-.45, .6)), 'fox': ((-.49, .2), (-.19, .4), (-.44, .65)), 'wolf': ((-.48, .2), (-.2, .4), (-.42, .71)), 'unicorn': ((-.49, .2), (-.24, .38), (-.44, .57))}
def blob(c, r, m, h=.011): return shape(lambda p: ellipsoid(p, T(c), r), T(c) - np.max(r) - .03, T(c) + np.max(r) + .03, h, m)
def tilt(c, r, m, a=-.35): c = T(c); u, v = np.cos(a), np.sin(a); f = lambda p: ellipsoid(np.c_[(p - c)[:, 0] * u - (p - c)[:, 1] * v * -1, -(p - c)[:, 0] * v + (p - c)[:, 1] * u, (p - c)[:, 2]], T([0, 0, 0]), r); return shape(f, c - max(r) - .03, c + max(r) + .03, .011, m)
PINK = '#ffb9b4'
def ornament(nm):
    col = {}; k = nm[:-4]; parts = []
    if k in ('bear', 'cat', 'fox', 'wolf', 'rabbit'): parts = ears_of(k) if k == 'bear' else both_(lop((-.2, .42), (-.33, .9), (.085, .125), A_, C_, -.03, .6, 1.9) if k == 'rabbit' else tri(EAR[k], .045, A_, C_)); col = {'bear': {'Acc': '#f3dcc0', 'AccTrim': '#e6cba9', 'AccMetal': '#fff1df'}, 'cat': {'Acc': '#857d8c', 'AccTrim': '#736b7a', 'AccMetal': PINK}, 'fox': {'Acc': '#ee8f45', 'AccTrim': '#d97c35', 'AccMetal': '#fff4e8'}, 'wolf': {'Acc': '#9b93a2', 'AccTrim': '#857d8c', 'AccMetal': '#f8d9d3'}, 'rabbit': {'Acc': '#f9c6cc', 'AccTrim': '#efaab3', 'AccMetal': '#ff9fa8'}}[k]
    if k == 'panda': parts = ears_of('bear', C_, 1.07, None); col = {'Acc': '#fdf8f4', 'AccTrim': '#efe6e2', 'AccMetal': '#4b4450'}
    if k == 'dog': parts = both_([shape(lambda p: smin(cone((p - [0, 0, -.02]) * [1, 1, .62], T([-.4, .36, 0]), T([-.6, .2, 0]), .075, .1), cone((p - [0, 0, -.02]) * [1, 1, .62], T([-.6, .2, 0]), T([-.66, -.02, 0]), .1, .115), .04) * .62, (-.85, -.2, -.28), (-.25, .52, .24), .0155, C_, 1)]); col = {'Acc': '#f6e0c4', 'AccTrim': '#e8cda9', 'AccMetal': '#c79a69'}
    if k == 'koala': parts = both_([blob((-.53, .3, -.03), (.2, .185, .09), A_, .014), blob((-.535, .29, .045), (.135, .12, .05), C_, .012)]); col = {'Acc': '#a39bab', 'AccTrim': '#8d8596', 'AccMetal': '#fbf1f1'}
    if k == 'reindeer':
        an = lambda p: antlers((p - C0) / 1.08 + C0); parts = [shape(lambda p: np.maximum(an(p), -Hb(p) - .03), (-.55, .2, -.28), (.55, .85, .2), .0155, C_, 1), *both_([tilt((-.57, .33, -.04), (.19, .105, .07), A_), tilt((-.585, .325, .005), (.125, .062, .045), B_)])]; col = {'Acc': '#b57a4a', 'AccTrim': '#f3d3b4', 'AccMetal': '#6f4a35'}
    if k == 'dino':
        for t in np.linspace(1.24, 3.0, 7): c = on(t, PI / 2, .115); r = .15 if t < 2.6 else .125; parts.append(shape(lambda p, c=c, r=r: np.sqrt(((p[:, 0]) / .075) ** 2 + ((p[:, 1] - c[1]) / r) ** 2 + ((p[:, 2] - c[2]) / r) ** 2) * .075 - .075, c - [.11, r + .04, r + .04], c + [.11, r + .04, r + .04], .0125, C_, 1))
        col = {'Acc': '#6f9a68', 'AccTrim': '#5c8656', 'AccMetal': '#f6cf5a'}
    if k == 'shark':
        a = on(1.25, PI / 2, .02); parts = [shape(lambda p: np.maximum(smax(tri2(p[:, [2, 1]], T([[a[2] + .06, a[1] - .06], [a[2] - .34, a[1] - .08], [a[2] - .27, a[1] + .26]])) - .045, np.abs(p[:, 0]) - np.interp(p[:, 1], (a[1], a[1] + .28), (.14, .025)), .12), -Hb(p) - .04), (-.24, .2, -.62), (.24, .85, .35), .0145, A_)]; col = {'Acc': '#8fa8e0', 'AccTrim': '#7a92cc', 'AccMetal': '#fff'}
    if k == 'unicorn':
        a, b = on(1.12, PI / 2, .02), on(1.12, PI / 2, .02) + T([0, .3, .03]); ax = (b - a) / np.linalg.norm(b - a); horn = lambda p: cone(p, a, b, .07, .014) - .006 * np.sin(((p - a) @ ax) * 95 + np.arctan2(p[:, 0], p[:, 2] - a[2] - ((p - a) @ ax) * ax[2])) * (1 - np.clip((p - a) @ ax / .3, 0, 1) * .6)
        parts = [shape(horn, a - .12, b + .1, .0095, 'MAT_Gold', 1), *both_(tri(EAR['unicorn'], .055, A_, C_))]
        for i, t in enumerate(np.linspace(1.45, 2.62, 7)): c = on(t, PI / 2 + (.05 if i % 2 else -.05), .065); parts.append(blob(c, (.12, .125, .11), 'MAT_Mane' if i % 2 else 'MAT_Mane2', .0135))
        c = on(1.2, PI / 2 - .26, .055); parts.append(blob(c, (.115, .07, .07), 'MAT_Mane', .0115)); c = on(1.2, PI / 2 + .26, .055); parts.append(blob(c, (.115, .07, .07), 'MAT_Mane2', .0115))
        col = {'Acc': '#f3e6f6', 'AccTrim': '#dfcbe8', 'AccMetal': PINK, 'Gold': '#f3c85c', 'Mane': '#f5aecb', 'Mane2': '#fac6da'}
    return 'hood', 'world:head', [lift(x) for x in parts], col
def extra(nm):
    slot, bone, parts, col = 'tail', 'world:pelvis', [], {}; back = lambda y: M.front_z(lambda p: column(p * [1, 1, -1]) - .034, T([[0, y]]))[0]
    if nm == 'pomtail': parts = [furry(lambda p: ellipsoid(p, (0, .19, -.32), (.082, .08, .075)), (-.13, .07, -.46), (.13, .31, -.2), A_)]; col = {'Acc': '#fff8f0'}
    if nm == 'cattail': parts = [shape(lambda p: M.tube(p, [(.02, .13, -.25, .058), (.1, .11, -.38, .055), (.21, .15, -.45, .052), (.26, .25, -.45, .05)]), (-.08, .02, -.54), (.36, .34, -.18), .0145, A_)]; col = {'Acc': '#857d8c'}
    if nm in ('foxtail', 'wolftail'):
        f = lambda p: smin(cone(p, T([0, .13, -.24]), T([.06, .13, -.42]), .055, .095), cone(p, T([.06, .13, -.42]), T([.13, .32, -.54]), .1, .035), .05); parts = paint(shape(f, (-.12, .0, -.68), (.26, .42, -.17), .0145, A_), f, [(mat(C_), lambda p: .235 + .012 * np.cos(9 * np.arctan2(p[:, 0] - .09, p[:, 2] + .48)) - p[:, 1])]); col = {'Acc': '#ee8f45', 'AccMetal': '#fff8f0'} if nm == 'foxtail' else {'Acc': '#9b93a2', 'AccMetal': '#e6e0e8'}
    if nm == 'dinotail':
        pts = [(0, .16, -.2, .15), (0, .12, -.36, .1), (0, .085, -.52, .055), (0, .11, -.63, .02)]; parts = [shape(lambda p: smax(M.tube(p, pts), .012 - p[:, 1], .02), (-.2, -.02, -.7), (.2, .36, -.04), .0165, A_)]
        for y, z, r in ((.41, None, .075), (.3, None, .085), (.225, -.37, .08), (.175, -.49, .066), (.14, -.59, .05)): z = -back(y) - .015 if z is None else z; c = T([0, y, z]); parts.append(shape(lambda p, c=c, r=r: np.sqrt((p[:, 0] / .054) ** 2 + ((p[:, 1] - c[1]) / r) ** 2 + ((p[:, 2] - c[2]) / r) ** 2) * .054 - .054, c - [.09, r + .03, r + .03], c + [.09, r + .03, r + .03], .0095, C_, 1))
        col = {'Acc': '#6f9a68', 'AccMetal': '#f6cf5a'}
    if nm == 'sharktail':
        f = lambda p: smin(cone(p, T([0, .15, -.22]), T([0, .15, -.46]), .1, .045), np.minimum(cone(np.c_[p[:, 0] * 1.6, p[:, 1:]], T([0, .15, -.46]), T([0, .33, -.58]), .055, .018), cone(np.c_[p[:, 0] * 1.6, p[:, 1:]], T([0, .15, -.46]), T([0, .05, -.55]), .05, .018)), .03); parts = [shape(f, (-.15, 0, -.66), (.15, .4, -.1), .0135, A_)]; col = {'Acc': '#8fa8e0'}
    if nm == 'unitail': parts = [blob((s * .045 + .02, y, z), (.07, .075, .07), m, .0125) for s, y, z, m in ((0, .16, -.32, A_), (1, .13, -.42, C_), (-1, .17, -.44, A_), (0, .24, -.5, C_))]; col = {'Acc': '#f5aecb', 'AccMetal': '#fac6da'}
    if nm == 'angelwings':
        slot, bone = 'back', 'world:chest'; F_ = ((.115, .4, .15, .055, .55), (.15, .335, .14, .048, .2), (.13, .275, .11, .042, -.12)); z = -.335
        def wing(p):
            q = np.c_[np.abs(p[:, 0]) - .06, p[:, 1] - .3, p[:, 2] - z + .35 * np.maximum(np.abs(p[:, 0]) - .1, 0)]; d = ellipsoid(q, (.02, .02, 0), (.055, .075, .032))
            for L, (w, h, a) in ((.27, (.17, .056, .62)), (.24, (.155, .05, .25)), (.19, (.125, .045, -.1))): c, s = math.cos(a), math.sin(a); u, v = q[:, 0] * c + q[:, 1] * s, q[:, 1] * c - q[:, 0] * s; d = smin(d, ellipsoid(np.c_[u, v, q[:, 2]], (L * .62, 0, 0), (w, h, .03)), .012)
            return d
        parts = [shape(wing, (-.48, .1, -.52), (.48, .62, -.22), .0125, A_, 1)]; col = {'Acc': '#fffdfb'}
    if nm in ('bellcollar', 'bellbow'):
        slot, bone = 'neck', 'world:chest'; g = lambda p: column(p) - .052; h = lambda p: smin(column(p), armf(p), .05) - .05; Y = lambda p: .424 + .072 * np.sin(np.arctan2(p[:, 0], p[:, 2])) ** 2; parts = [solid(lambda p: np.hypot(np.maximum(np.abs(h(p)) - .004, 0), np.maximum(np.abs(p[:, 1] - Y(p)) - .015, 0)) - .011, (-.48, .36, -.48), (.48, .6, .48), .0115, mat(A_))] if nm == 'bellcollar' else [*tie(lambda p: g(p) - .012, .412, .68, A_, .1, .035, .018)]; parts += bell((0, .372 if nm == 'bellcollar' else .362, at(g, 0, .372 if nm == 'bellcollar' else .372) + (.03 if nm == 'bellcollar' else .062)), .042, C_, 'MAT_Dark'); col = {'Acc': '#b03442', 'AccMetal': '#f3c85c', 'Dark': '#8a5a2c'}
    if nm in ('sleepmask', 'eyepatch', 'bandaid'):
        slot, bone = 'face', 'attach_face'; xs = np.linspace(0, .52, 27); zs = np.array([M.front_z(M.BASE, T([[x, -.05]]))[0] for x in xs]); zs = zs - zs[0] + .035; Z = lambda p: np.interp(np.abs(p[:, 0]), xs, zs); strap = lambda y: solid(lambda p: np.hypot(np.maximum(np.abs(p[:, 1] - y(p)) - .008, 0), p[:, 2] - Z(p) + .012) - .0085, (-.5, -.1, -.3), (.5, .3, .1), .0095, mat(B_))
        if nm == 'sleepmask':
            d = lambda p: smin(ell2(np.c_[np.abs(p[:, 0]), p[:, 1:]], .16, 0, .19, .125), ell2(p, 0, .015, .2, .085), .05); lash = lambda p: np.minimum(np.abs(np.hypot(np.abs(p[:, 0]) - .175, (p[:, 1] - .035)) - .075) - .0085 + 9 * np.maximum(0, p[:, 1] + .005), 9)
            pad = lambda D, t, o=0: (lambda p: smax(D(p), np.abs(p[:, 2] - Z(p) - o) - t, .012)); parts = [strap(lambda p: 0 * p[:, 0] + .02), shape(pad(d, .026), (-.42, -.2, -.25), (.42, .2, .12), .0125, A_, 1), shape(pad(lambda p: np.abs(d(p)) - .011, .032), (-.42, -.2, -.25), (.42, .2, .12), .0105, B_, 1), shape(pad(lash, .008, .026), (-.42, -.2, -.25), (.42, .2, .12), .008, 'MAT_Dark', 1)]; col = {'Acc': '#fdf4f6', 'AccTrim': '#cdb5e4', 'Dark': '#4b4450'}
        if nm == 'eyepatch': o = .205; parts = [strap(lambda p: .07 + .42 * (p[:, 0] - o) * np.where(p[:, 0] < o, -.55, .2) * 1.), shape(lambda p: smax(smax(ell2(p, o, -.005, .125, .12), p[:, 1] - .075, .03), np.abs(p[:, 2] - Z(p)) - .024, .012), (.02, -.18, -.2), (.4, .16, .1), .0105, A_, 1)]; col = {'Acc': '#4b4450', 'AccTrim': '#4b4450'}
        if nm == 'bandaid':
            slot = 'cheek'; o, a = T([.315, -.165, 0]), .35; q_ = lambda p: np.c_[(p[:, 0] - o[0]) * math.cos(a) + (p[:, 1] - o[1]) * math.sin(a), (p[:, 1] - o[1]) * math.cos(a) - (p[:, 0] - o[0]) * math.sin(a)]; b_ = lambda p, w, h, r: (lambda q: np.hypot(np.maximum(np.abs(q[:, 0]) - w + r, 0), np.maximum(np.abs(q[:, 1]) - h + r, 0)) - r)(q_(p)); ZB = lambda p: Z(p) - .045
            parts = [shape(lambda p: smax(b_(p, .1, .042, .04), np.abs(p[:, 2] - ZB(p)) - .02, .008), (.15, -.3, -.3), (.46, -.03, .1), .0088, A_, 1), shape(lambda p: smax(b_(p, .036, .032, .01), np.abs(p[:, 2] - ZB(p) - .012) - .013, .006), (.2, -.26, -.3), (.42, -.07, .1), .0072, B_, 1)]; col = {'Acc': '#f6cfae', 'AccTrim': '#fff1e2'}
    if nm in ('starpin', 'heartpin', 'snowpin', 'hollypin'):
        slot, bone = 'pin', 'world:head'; o = on(.93, .92, -.002); nn = grad(A['bear']['head'], o[None])[0]; u = np.cross([0, 1, 0], nn); u /= np.linalg.norm(u); v = np.cross(nn, u); loc = lambda p: np.c_[(p - o) @ u, (p - o) @ v, (p - o) @ nn]; dn = T([0, -HEAD_Y, 0]); put = lambda f, h, m: shape(lambda p: f(p - dn), *about(dn, .2), h, m)
        if nm == 'starpin': parts = [put(pillow(lambda p: star(p, .1, .05) - .014, .012, .04, .05), .0105, A_)]; col = {'Acc': '#ffd35c'}
        if nm == 'heartpin': parts = [put(pillow(heart(.85), .012, .04, .05), .0105, A_)]; col = {'Acc': '#ef5a72'}
        if nm == 'snowpin':
            def flake(p): r = np.hypot(p[:, 0], p[:, 1]); t = (np.arctan2(p[:, 1], p[:, 0]) + PI / 6) % (PI / 3) - PI / 6; x, y = r * np.cos(t), np.abs(r * np.sin(t)); return np.min([np.maximum(y, x - .1) - .0105, np.hypot(np.maximum(np.abs((x - .075) * .5 - y * .866 + .0) , 0), np.maximum(np.abs((x - .075) * .866 + y * .5) - .032, 0)) - .009, r - .022], 0)
            parts = [put(lambda p: smax(flake(p), np.abs(p[:, 2] - .012) - .016, .008), .0072, A_)]; col = {'Acc': '#bcd7f5'}
        if nm == 'hollypin':
            def lf(s): return lambda p: (lambda q: smax(np.hypot(q[:, 0] / 1.9, q[:, 1]) - .052 - .009 * np.cos(10 * np.arctan2(q[:, 1] * 1.9, q[:, 0])), np.abs(q[:, 2] - .008) - .016, .01))(np.c_[(p[:, 0] * s - .085) * .9 + p[:, 1] * .43, p[:, 1] * .9 - (p[:, 0] * s - .085) * .43, p[:, 2]])
            parts = [put(lf(1), .0088, B_), put(lf(-1), .0088, B_), *[put(lambda p, c=c: np.linalg.norm(p - T(c), axis=1) - .031, .0078, A_) for c in ((0, .022, .035), (-.03, -.02, .035), (.03, -.02, .035))]]; col = {'Acc': '#c43f4c', 'AccTrim': '#4c7a52'}
        parts = [lift(x) for x in parts]
    if nm == 'antlerband': slot, bone = 'head', 'world:head'; parts = [headband(B_), shape(lambda p: smax(antlers((p - UP) * [1, 1, 1] + [0, -.0, -.05]), .38 - (p[:, 1] - HEAD_Y), .01), (-.5, HEAD_Y + .3, -.25), (.5, HEAD_Y + .84, .25), .0155, A_, 1)]; col = {'Acc': '#6f4a35', 'AccTrim': '#b03442'}
    if nm == 'tophat':
        slot, bone = 'head', 'attach_head'; o = T([.05, .0, -.12]); a = -.13; rr = lambda p: np.hypot(p[:, 0], p[:, 2]); f = moved(lambda p: np.minimum(smax(rr(p) - .215 - .09 * np.maximum(p[:, 1], 0), np.maximum(-.03 - p[:, 1], p[:, 1] - .27), .03), np.hypot(np.maximum(rr(p) - .31, 0), p[:, 1] - .5 * np.maximum(rr(p) - .2, 0) ** 2 * 4) - .018), o, a); bd = moved(lambda p: smax(rr(p) - .226 - .09 * p[:, 1], np.abs(p[:, 1] - .055) - .034, .01), o, a)
        parts = [shape(f, o - [.42, .12, .4], o + [.42, .38, .4], .0155, A_), shape(bd, o - [.32, .1, .3], o + [.32, .2, .3], .012, B_, 1)]; col = {'Acc': '#4b4450', 'AccTrim': '#b03442'}
    if nm == 'treestar': slot, bone = 'head', 'attach_head'; parts = [shape(pillow(lambda p: star(p - [0, .15, 0], .15, .072) - .018, -.1, .06, .08), (-.26, -.1, -.24), (.26, .4, .04), .0135, A_)]; col = {'Acc': '#ffd35c'}
    if nm == 'bellband': slot, bone = 'head', 'attach_head'; parts = [*ribbon3((0, .07, -.06), 1.05, A_, .0), *bell((0, .035, .05), .06, C_, 'MAT_Dark')]; col = {'Acc': '#b03442', 'AccMetal': '#f3c85c', 'Dark': '#8a5a2c'}
    if nm == 'elfhat':
        slot, bone = 'head', 'attach_head'; o = T([0, 0, -.1]); rib = lambda p: bumps(p, .006); top_ = lambda p: smin(smin(ellipsoid(p, o + [0, -.02, 0], (.31, .2, .29)), cone(p, o + [.01, .06, 0], o + [.1, .3, 0], .2, .1), .06), cone(p, o + [.1, .3, 0], o + [.3, .34, .03], .1, .035), .05)
        parts = [shape(lambda p: smax(top_(p), -.05 - p[:, 1], .02), (-.4, -.1, -.46), (.45, .52, .26), .0165, A_), shape(lambda p: np.hypot(np.maximum(np.abs(np.hypot(p[:, 0] / 1.05, p[:, 2] + .1) - .31) - .012, 0), np.maximum(np.abs(p[:, 1] + .02) - .032, 0)) - .02, (-.42, -.12, -.48), (.42, .09, .28), .0135, B_), *bell(o + [.34, .3, .04], .05, C_, 'MAT_Dark')]; col = {'Acc': '#4c7a52', 'AccTrim': '#b03442', 'AccMetal': '#f3c85c', 'Dark': '#8a5a2c'}
    if nm == 'cane':
        slot, bone = 'hand', HANDS; t = -.3; o = T([-.03, -.07, -.02]); c = T([.22, .27, .17]); e = c + spin(0, .1, t); arc_ = [e + spin(-.085 + .085 * math.cos(a), .085 * math.sin(a), t) for a in np.linspace(0, PI * 1.05, 14)]; pts = np.vstack([o + (e - o) * u for u in np.linspace(0, 1, 16)] + arc_); L = np.r_[0, np.cumsum(np.linalg.norm(np.diff(pts, axis=0), axis=1))]
        f = lambda p: M.tube(p, [(*q, .034) for q in pts])
        def along(p): d = np.linalg.norm(p[:, None] - pts[None], axis=2); i = d.argmin(1); return L[i]
        fine = np.vstack([a + (b - a) * u for a, b in zip(pts[:-1], pts[1:]) for u in np.linspace(0, 1, 6, endpoint=False)]); Lf = np.r_[0, np.cumsum(np.linalg.norm(np.diff(fine, axis=0), axis=1))]
        def stripes(p): d = np.linalg.norm(p[:, None] - fine[None], axis=2); i = d.argmin(1); return np.abs(((Lf[i] + (p[:, 2] - fine[i][:, 2]) * .5) % .09) - .045) - .022
        a_ = shape(f, pts.min(0) - .07, pts.max(0) + .07, .0095, B_); parts = paint(a_, f, [(mat(A_), stripes)]); col = {'Acc': '#c43f4c', 'AccTrim': '#fffaf5'}
    if nm in ('gift', 'wreath', 'minitree', 'snowglobe', 'candle', 'xmassock'):
        slot, bone = 'hand', 'world:chest'; o = T([0, .24, .47])
        if nm == 'gift': bx = lambda p: np.linalg.norm(np.maximum(np.abs(p - o) - T([.12, .1, .1]) + .02, 0), axis=1) - .02; parts = [*paint(shape(bx, *about(o, .18), .0115, A_), bx, [(mat(B_), lambda p: np.minimum(np.abs(p[:, 0]) - .022, np.where(np.abs(p[:, 0]) > .1, np.abs(p[:, 2] - o[2]), 9) - .022))]), *ribbon3(o + [0, .125, 0], .55, B_)]; col = {'Acc': '#c43f4c', 'AccTrim': '#f3cb68'}
        if nm == 'wreath':
            o = T([0, .27, .44]); an = lambda p: np.arctan2(p[:, 1] - o[1], p[:, 0]); parts = [furry(lambda p: np.hypot(np.hypot(p[:, 0], p[:, 1] - o[1]) - .125, p[:, 2] - o[2]) - .05 - .009 * np.cos(11 * an(p)), o - [.24, .24, .1], o + [.24, .24, .1], A_, .011), *[blob(o + [.125 * math.cos(t), .125 * math.sin(t), .05], (.0195,) * 3, C_, .0075) for t in np.arange(6) * PI / 3 + .5], *ribbon3(o + [0, -.12, .055], .5, B_, .06)]; col = {'Acc': '#4c7a52', 'AccTrim': '#c43f4c', 'AccMetal': '#f3cb68'}
        if nm == 'minitree':
            rr = lambda p: np.hypot(p[:, 0], p[:, 2] - o[2]); wv = lambda p: .007 * np.cos(9 * np.arctan2(p[:, 0], p[:, 2] - o[2])); f = lambda p: np.min([smax((rr(p) - wv(p) - r * (y + h - p[:, 1]) / h) * .8, y + wv(p) - p[:, 1], .012) for y, h, r in ((.16, .17, .135), (.24, .15, .11), (.32, .14, .085))], 0)
            parts = [shape(f, o - [.2, .13, .2], o + [.2, .26, .2], .0115, A_, 1), shape(lambda p: smax(rr(p) - .035, np.abs(p[:, 1] - .13) - .05, .01), o - [.07, .2, .07], o + [.07, .0, .07], .0095, 'MAT_Wood'), shape(moved(lambda p: star(p, .062, .03) - .006, (0, .478, o[2])), (-.1, .38, o[2] - .08), (.1, .57, o[2] + .08), .0085, C_), *[blob((r * math.sin(t), y, o[2] + r * math.cos(t)), (.0165,) * 3, B_ if i % 2 else C_, .0068) for i, (y, r, t) in enumerate(((.19, .122, 0), (.19, .122, 1.2), (.19, .122, -1.2), (.265, .1, .6), (.265, .1, -.6), (.265, .1, 2), (.265, .1, -2), (.345, .073, 0), (.19, .122, 2.4), (.19, .122, -2.4)))]]; col = {'Acc': '#4c7a52', 'AccTrim': '#c43f4c', 'AccMetal': '#f3cb68', 'Wood': '#8c5340'}
        if nm == 'snowglobe':
            c = o + [0, .05, 0]; rr = lambda p: np.hypot(p[:, 0], p[:, 2] - o[2]); parts = [shape(lambda p: smax(rr(p) - .105 - .15 * np.maximum(0, .2 - p[:, 1]), np.abs(p[:, 1] - .165) - .038, .014), o - [.17, .15, .17], o + [.17, .02, .17], .0105, A_), shape(lambda p: smax(np.linalg.norm(p - c, axis=1) - .138, .235 + .01 * np.cos(30 * p[:, 0]) - p[:, 1], .008) if 0 else np.linalg.norm(p - c, axis=1) - .122, *about(c, .16), .0125, B_), shape(lambda p: smax(np.linalg.norm(p - c, axis=1) - .1255, p[:, 1] - .262 - .012 * np.cos(28 * p[:, 0] + 1) * np.cos(20 * p[:, 2]), .006), *about(c, .16), .0105, 'MAT_Snow'), *[shape(lambda p, y=y, r=r, h=h: smax((np.hypot(p[:, 0], (p[:, 2] - c[2] - .108) * 2.2) - r * (y + h - p[:, 1]) / h) * .7, y - p[:, 1], .006), (-.08, .24, c[2] + .05), (.08, .4, c[2] + .18), .0068, 'MAT_Leaf', 1) for y, h, r in ((.265, .055, .046), (.297, .05, .035))], *[blob(c + T([x, y, math.sqrt(max(.1235 ** 2 - x * x - y * y, 0))]), (.0085,) * 3, 'MAT_Snow', .0045) for x, y in ((-.07, .05), (.06, .07), (-.03, .09), (.085, .0), (-.09, -.0), (.02, .105))]]; col = {'Acc': '#8c5340', 'AccTrim': '#bcd9f3', 'Snow': '#fffdfb', 'Leaf': '#4c7a52'}
        if nm == 'candle': c = o + [0, -.02, 0]; rr = lambda p: np.hypot(p[:, 0], p[:, 2] - o[2]); parts = [shape(lambda p: smax(rr(p) - .13, np.abs(p[:, 1] - .16) - .013, .01), o - [.18, .14, .18], o + [.18, 0, .18], .0105, C_), shape(lambda p: smax(rr(p) - .066 - .009 * step01(.29, .33, p[:, 1]) * np.cos(6 * np.arctan2(p[:, 0], p[:, 2] - o[2])), np.maximum(.165 - p[:, 1], p[:, 1] - .345), .014), o - [.11, .11, .11], o + [.11, .15, .11], .0095, A_), shape(lambda p: smin(ellipsoid(p, (0, .4, o[2]), (.026, .032, .026)), cone(p, T([0, .41, o[2]]), T([0, .465, o[2]]), .018, .003), .01), (-.06, .34, o[2] - .06), (.06, .5, o[2] + .06), .0075, 'MAT_Fire')]; col = {'Acc': '#fff1df', 'AccMetal': '#f3c85c', 'Fire': '#ffb43d'}
        if nm == 'xmassock': f = lambda p: smax(smin(cone(p, o + [-.035, .1, 0], o + [-.035, -.04, 0], .078, .068), cone(p, o + [-.035, -.05, 0], o + [.085, -.075, .01], .07, .062), .03), p[:, 1] - o[1] - .11, .01); parts = [shape(f, o - [.18, .2, .13], o + [.2, .18, .13], .0115, A_), furry(lambda p: np.hypot(np.maximum(np.hypot(p[:, 0] + .035, p[:, 2] - o[2]) - .068, 0), np.maximum(np.abs(p[:, 1] - o[1] - .115) - .018, 0)) - .026, o + [-.18, .04, -.14], o + [.12, .2, .14], B_, .0105)]; col = {'Acc': '#c43f4c', 'AccTrim': '#fffaf5'}
    return slot, bone, parts, col
def wound(f, ph, y, off): d = np.c_[np.sin(ph), 0 * ph, np.cos(ph)]; r = np.linspace(.05, 1., 480); v = np.stack([f(np.c_[0 * y, y, 0 * y] + d * x) for x in r]); r = T([r[np.nonzero(c < 0)[0][-1]] if (c < 0).any() else .3 for c in v.T]); r = np.convolve(np.pad(r, 4, 'edge'), np.ones(9) / 9, 'valid') + off; return np.c_[0 * y, y, 0 * y] + d * r[:, None]
def lights(nm):
    c = A[nm]; f = c['head']; e = c['eye_y']; ys = np.linspace(-.7, 0, 400); lo = ys[np.nonzero(f(np.c_[np.zeros(400), ys, np.zeros(400)]) < 0)[0][0]]; ph = np.linspace(-2.5, 2 * PI + 2.4, 84)
    hi, bot = e + .235, max(lo + .075, min(e - .27, c['mouth_y'] - .115)); y = hi + (bot - hi) * step01(1., 2 * PI - 1., ph) + .07 * step01(-.6, -2.5, ph) + .02 * np.sin(ph * 5) * step01(.2, .9, np.abs(np.sin(ph / 2)))
    return wound(f, ph, y, .014)
def all_lights():
    import json; q = W.skirt_(.13, .075, .235, .02); ph = np.linspace(-1.9, 4 * PI + 1., 100); P = {'body': wound(lambda p: np.minimum(column(p) - .05, q(p) - .034), ph, np.linspace(.385, .135, 100), .014), **{k: lights(k) + UP for k in A}}
    open(os.path.join(os.path.dirname(os.path.abspath(__file__)), '../../src/lights.js'), 'w').write('const LIGHTS=' + json.dumps({k: [int(round(x * 1000)) for x in v.ravel()] for k, v in P.items()}, separators=(',', ':')) + ';\n')
HOODS = ['bearhood', 'rabbithood', 'cathood', 'doghood', 'pandahood', 'dinohood', 'sharkhood', 'foxhood', 'wolfhood', 'unicornhood', 'koalahood', 'reindeerhood']
EXTRA = ['pomtail', 'cattail', 'foxtail', 'wolftail', 'dinotail', 'sharktail', 'unitail', 'angelwings', 'bellcollar', 'bellbow', 'sleepmask', 'eyepatch', 'bandaid', 'starpin', 'heartpin', 'snowpin', 'hollypin', 'antlerband', 'tophat', 'treestar', 'bellband', 'elfhat', 'cane', 'gift', 'wreath', 'minitree', 'snowglobe', 'candle', 'xmassock']
def one(nm):
    if nm == 'lights': all_lights(); return
    if nm in A: hood(nm); return
    bpy.ops.wm.read_factory_settings(use_empty=True); mat(A_); mat(B_); slot, bone, parts, col = ornament(nm) if nm in HOODS else extra(nm)
    mesh('Acc_' + nm, parts); export(f'accessories/{slot}_{nm}', {'MAT_' + k: v for k, v in col.items()}, extras={'name': 'Acc_' + nm, 'slot': slot, 'attach': bone})
if __name__ == '__main__':
    for a in (sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else [*A, 'lights', *HOODS, *EXTRA]): one(a)
