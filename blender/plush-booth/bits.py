from trinkets import *

o0, c0 = T([-.03, -.07, -.02]), T([.22, .27, .17]); HC = T([0, .87, 0]); INK, CHEEK = 'MAT_Ink', 'MAT_Blush'
hf = lambda p: M.BASE(p - T([0, K.HEAD_Y, 0]))
def skin(d, off=0.):
    r = np.linspace(.2, 1., 161); v = np.stack([hf(HC + d * x) for x in r]) - off; return np.array([r[np.nonzero(c < 0)[0][-1]] for c in v.T])
def aim(az, el): return np.c_[np.sin(az) * np.cos(el), np.sin(el), np.cos(az) * np.cos(el)]
def angles(p): q = p - HC; return np.arctan2(q[:, 0], q[:, 2]), np.arctan2(q[:, 1], np.hypot(q[:, 0], q[:, 2]))
def both(p): return np.c_[np.abs(p[:, 0]), p[:, 1:]]
def path(q, r): return lambda p: np.min([cone(p, T(a), T(b), u, v) for a, b, u, v in zip(q, q[1:], r, r[1:])], 0)

def wig(nm):
    big = ((-.92, .3, -.86), (.92, 1.62, .86))
    if nm == 'rainbowwig':
        rows = [(1.45, 1, 0, 'Red'), (1.02, 7, 0, 'Orange'), (.62, 12, 0, 'Yellow'), (.24, 14, .86, 'Green'), (-.12, 14, .98, 'Blue'), (-.46, 12, 1.12, 'Violet')]; parts = []
        for el, n, cut, m in rows:
            az = np.arange(n) * 2 * PI / n + (PI / n if m in ('Yellow', 'Blue') else 0); az = (az + PI) % (2 * PI) - PI; az = az[np.abs(az) >= cut]; d = aim(az, np.full(len(az), el)); c = HC + d * (skin(d) + .045)[:, None]; r = .165 if m == 'Red' else .15
            f = lambda p, c=c, r=r: np.min([np.linalg.norm(p - q, axis=1) - r for q in c], 0); parts.append(shape(f, *big, .024, 'MAT_' + m, 1))
        return parts, {'Red': '#ff7a72', 'Orange': '#ffa052', 'Yellow': '#ffd24d', 'Green': '#86b56a', 'Blue': '#4f8fdc', 'Violet': '#7d62c4'}
    if nm == 'bombwig':
        rng = np.random.RandomState(5); d = rng.normal(size=(2600, 3)); d /= np.linalg.norm(d, axis=1)[:, None]; keep = []
        for v in d:
            if all(v @ w < .963 for w in keep): keep.append(v)
        d = T(keep); az, el = np.arctan2(d[:, 0], d[:, 2]), np.arcsin(d[:, 1]); hole = lambda az, el: (1 - np.sqrt((az / (.9 - .4 * np.minimum(el + .3, 0))) ** 2 + (np.maximum(el + .3, 0) / .66) ** 2)) * .7; ok = (hole(az, el) < -.15) & (el > -.78); d, az = d[ok], az[ok]; r = skin(d); a = HC + d * (r + .02)[:, None]; b = HC + d * (r + .16)[:, None] + np.c_[.05 * np.sin(9 * az), -.05 + .03 * np.cos(7 * az), 0 * az]
        
        def near(p):
            o = np.full(len(p), .4); ok = np.nonzero(np.abs(hf(p) - .09) < .24)[0]; q = p[ok]; v_ = np.full(len(q), .4)
            for u, v in zip(a, b):
                i = np.nonzero(np.sum((q - (u + v) / 2) ** 2, 1) < .09)[0]
                if len(i): v_[i] = np.minimum(v_[i], cone(q[i], u, v, .1, .034))
            o[ok] = v_; return o
        def f(p):
            z, e = angles(p); return smin(smax(np.abs(hf(p) - .035) - .04, np.maximum(hole(z, e) * .45, -.74 - e), .02), near(p), .02)
        o = T([.0, 1.5, -.03]); q = [o + v for v in T([(0, .1, 0), (.015, .16, 0), (.06, .2, 0), (.11, .2, 0)])]
        return [shape(f, *big, .027, A, 1), shape(lambda p: np.linalg.norm(p - o, axis=1) - .115, *about(o, .15), .011, B), shape(lambda p: smax(np.hypot(p[:, 0] - o[0], p[:, 2] - o[2]) - .045, np.abs(p[:, 1] - o[1] - .115) - .02, .008), *about(o + [0, .11, 0], .08), .009, B), shape(path(q, [.013] * 4), *about(o + [.06, .16, 0], .12), .0075, 'MAT_Fuse'), shape(moved(pillow(lambda p: star(p * [1, 1, 0], .062, .03) - .012, 0, .022, .022), o + [.135, .2, 0]), *about(o + [.135, .2, 0], .1), .008, 'MAT_Spark')], {'Acc': '#4a3c38', 'AccTrim': '#3b3842', 'Fuse': '#9a6a45', 'Spark': '#ffb43d'}
    tip = T([-1.6, 1.6, PI]); y0 = T([.66, .66, .62])
    def f(p):
        az, _ = angles(p); d = np.stack([np.abs((az - t + PI) % (2 * PI) - PI) for t in tip]); hem = np.min(y0[:, None] + np.where(d < 1.55, .27 * d ** 2, 9), 0); hem = np.minimum(hem, 1.19 - .16 * np.abs(az)); k = np.clip((.98 - p[:, 1]) / .36, 0, 1.1) ** 1.7; seam = .012 * np.exp(-((d - .86) / .05) ** 2).max(0); o = .05 + .2 * k - seam
        e = np.sqrt((p[:, 0] / .6) ** 2 + (np.maximum(p[:, 1] - .9, 0) / .47) ** 2 + ((p[:, 2] + .0) / .55) ** 2); g = np.where(p[:, 1] > .9, hf(p), hf(np.c_[p[:, 0], np.maximum(p[:, 1], .84), p[:, 2]])); return smax(np.abs(g - o) - .024, (hem - p[:, 1]) * .8, .02)
    o = T([.0, 1.43, 0]); return [shape(f, *big, .02, A, 2), shape(path([o + [0, -.05, 0], o + [.0, .05, 0], o + [.045, .17, 0]], [.085, .055, .05]), *about(o + [.02, .06, 0], .2), .012, B)], {'Acc': '#ffd43f', 'AccTrim': '#7a5138'}

def held(nm):
    b = T([0, .25, .47]); bx = lambda f, r, m, h=.0095, n=1, c=None: shape(f, *about(b if c is None else c, r), h, m, n)
    if nm.startswith('octo'):
        o = b + [0, .045, 0]; mood = nm[4:]; body = lambda p: ellipsoid(p, o, (.142, .132, .13)); legs = []
        for i in range(8):
            t = (i + .5) * PI / 4; u = T([math.sin(t), 0, math.cos(t)]); legs.append(([o + u * .06 + [0, -.085, 0], o + u * .125 + [0, -.128, 0], o + u * .182 + [0, -.128, 0], o + u * .205 + [0, -.108, 0]], [.05, .042, .035, .032]))
        f = lambda p: smin(body(p), np.min([path(*l)(p) for l in legs], 0), .035); z = lambda x, y: at(body, x, o[1] + y); e = lambda p, y, s=(.0165, .02, .012): ellipsoid(both(p), (.055, o[1] + y, z(.055, y)), s)
        curve = lambda s: path([(x, o[1] - .035 + s * 9 * (x * x - .0004), z(x, -.035) + .002) for x in np.linspace(-.024, .024, 7)], [.0055] * 7)
        ink = [lambda p: e(p, .004), curve(1 if not mood else -1)]
        if mood: ink.append((lambda p: cone(both(p), T([.03, o[1] + .03, z(.03, .03) + .003]), T([.082, o[1] + .058, z(.082, .058) + .002]), .0065, .0055)) if mood == 'mad' else (lambda p: cone(both(p), T([.034, o[1] + .05, z(.034, .05) + .002]), T([.076, o[1] + .036, z(.076, .036) + .002]), .0055, .005)))
        parts = [bx(f, .27, A, .0105, 2, o), shape(lambda p: np.min([g(p) for g in ink], 0), o + [-.12, -.08, .02], o + [.12, .09, .17], .0055, INK, 1), shape(lambda p: ellipsoid(p, (.0, 9, 0), (.01,) * 3) if 0 else np.minimum(np.linalg.norm(p - T([-.049, o[1] + .012, z(.055, .004) + .0105]), axis=1), np.linalg.norm(p - T([.061, o[1] + .012, z(.055, .004) + .0105]), axis=1)) - .0055, o + [-.08, -.02, .07], o + [.09, .04, .17], .0035, 'MAT_Glint', 1)]
        if mood == 'sad': parts.append(shape(lambda p: np.minimum(ellipsoid(both(p), (.068, o[1] - .034, z(.068, -.034) + .004), (.011, .016, .009)), cone(both(p), T([.068, o[1] - .03, z(.068, -.03) + .004]), T([.066, o[1] - .012, z(.066, -.012) + .004]), .008, .003)), o + [-.11, -.07, .05], o + [.11, .01, .17], .0048, 'MAT_Tear', 1))
        return parts, {'Acc': {'': '#b48ae0', 'mad': '#f47c80', 'sad': '#85aef0'}[mood], 'Ink': '#33262e', 'Glint': '#ffffff', **({'Tear': '#5cc3f5'} if mood == 'sad' else {})}, 'world:chest'
    if nm == 'skull':
        o = b + [0, .045, 0]; f = lambda p: smin(ellipsoid(p, o, (.158, .14, .145)), rbox(o + [0, -.125, .035], (.082, .045, .07), .03)(p), .03); g = lambda p: smax(f(p), .0, .001)
        groove = lambda p: np.where((p[:, 1] < o[1] - .112) & (p[:, 2] > o[2] + .03), .008 * np.exp(-((np.mod(p[:, 0] + .021, .042) - .021) / .006) ** 2), 0); f2 = lambda p: f(p) + groove(p)
        hole = lambda p: np.min([np.hypot((np.abs(p[:, 0]) - .06) / .046, (p[:, 1] - o[1] + .012) / .048) * .046 - .046, np.maximum(np.abs(p[:, 0]) * 1.4 + (p[:, 1] - o[1] + .058) * .8 - .008, -(p[:, 1] - o[1] + .078))], 0) + 9 * (p[:, 2] < o[2])
        return [*paint(bx(f2, .22, A, .0095, 1, o + [0, -.01, 0]), f2, [(mat(INK), hole)], 2)], {'Acc': '#fbf6f2', 'Ink': '#3a333a'}, 'world:chest'
    if nm == 'snake':
        q = T([(.13, -.2, .06), (.06, -.235, .05), (-.02, -.19, .03), (-.02, -.08, .0), (.05, .03, .03), (.15, .11, .08), (.17, .21, .12), (.12, .3, .15)]); t = np.linspace(0, 7, 29); q = np.c_[[np.interp(t, range(8), q[:, i]) for i in range(3)]].T
        for _ in range(3): q[1:-1] = (q[:-2] + 2 * q[1:-1] + q[2:]) / 4
        q = q + [-.05, .03, -.085] + np.clip((t - 3.3) / 2.4, 0, 1)[:, None] ** 1.3 * [.1, .0, .1]
        r = np.interp(t, [0, 1, 3, 7], [.012, .028, .044, .05]); h = q[-1] + [-.005, .035, .012]; body = path(q, r); head = lambda p: ellipsoid(p, h, (.082, .068, .076)); f = lambda p: smin(body(p), head(p), .03); z = lambda x, y: at(head, h[0] + x, h[1] + y)
        x2 = lambda p: np.c_[np.abs(p[:, 0] - h[0]), p[:, 1:]]; cz = lambda p: np.stack([np.hypot(p[:, 0] - u[0], p[:, 1] - u[1]) for u in q]); belly = lambda p: (lambda D: np.maximum(D.min(0) - .021, np.maximum(q[D.argmin(0), 2] + .012 - p[:, 2], np.maximum(p[:, 1] - h[1] + .05, .06 - p[:, 1]))))(cz(p))
        return [*paint(shape(f, (-.2, -.32, -.2), (.36, .5, .36), .0095, A, 2), f, [(mat(B), belly)]), shape(lambda p: np.minimum(ellipsoid(x2(p), (.036, h[1] + .012, z(.036, .012)), (.011, .014, .009)), path([(h[0] + x, h[1] - .02 + 9 * (x * x - .0003), z(x, -.02) + .001) for x in np.linspace(-.02, .02, 7)], [.0042] * 7)(p)), h + [-.07, -.05, .02], h + [.07, .05, .1], .0048, INK, 1), shape(lambda p: np.minimum(cone(p, T([h[0], h[1] - .026, z(0, -.026)]), T([h[0], h[1] - .05, z(0, -.026) + .018]), .008, .0075), cone(np.c_[np.abs(p[:, 0] - h[0]), p[:, 1:]], T([0, h[1] - .048, z(0, -.026) + .018]), T([.009, h[1] - .064, z(0, -.026) + .021]), .006, .0045)), h + [-.03, -.09, .03], h + [.03, 0, .13], .0045, 'MAT_Tongue', 1)], {'Acc': '#a6d256', 'AccTrim': '#f0dc92', 'Ink': '#33262e', 'Tongue': '#ff7f86'}, HANDS
    if nm == 'bento':
        o = b + [0, -.035, 0]; th = lambda p: np.arctan2(p[:, 0], p[:, 2] - o[2]); f = lambda p: smin((np.sum((np.abs(p - o) / T([.175, .1, .135])) ** 2.7, 1) ** (1 / 2.7) - 1) * .1 + .0045 * np.cos(9 * th(p)) * np.clip((p[:, 1] - o[1]) / .1, 0, 1), ellipsoid(p, o + [0, .1, 0], (.055, .035, .05)), .04)
        c = T([(0, .3), (.62, .34), (-.62, .34), (.32, -.4), (-.36, -.36), (1.25, -.2), (-1.25, -.2), (1.9, .3), (-1.9, .3), (2.5, -.3), (-2.5, -.3), (3.14, .3)])
        def fl(p): a = th(p); y = (p[:, 1] - o[1] + .012) / .1; k = [np.c_[((a - u + PI) % (2 * PI) - PI) * .16, (y - v) * .1] for u, v in c]; return np.min([np.hypot(q[:, 0], q[:, 1]) - .017 - .006 * np.cos(5 * np.arctan2(q[:, 1], q[:, 0])) for q in k], 0) + 9 * (p[:, 1] > o[1] + .075)
        u = o + [0, .128, 0]; ear = lambda p: ellipsoid(moved(lambda q: q, u + [.062, .03, 0], .5)(np.c_[np.abs(p[:, 0]), p[:, 1:]]), (0, 0, 0), (.072, .031, .026))
        return [*paint(shape(f, o - [.23, .14, .19], o + [.23, .17, .19], .0095, A, 1), f, [(mat(P_), fl)], 2), shape(ear, u - [.16, .06, .06], u + [.16, .13, .06], .0095, A, 1), shape(lambda p: ellipsoid(p, u, (.036, .031, .036)), *about(u, .06), .009, A)], {'Acc': '#f3a3ad', 'Paper': '#fff6f2'}, 'world:chest'
    if nm == 'inkbrush':
        d = (c0 - o0) / np.linalg.norm(c0 - o0); at3 = lambda t: o0 + d * t; L = np.linalg.norm(c0 - o0); e = at3(L + .09); w = lambda t0, t1, r0, r1: (lambda p: cone(p, at3(t0), at3(t1), r0, r1)); al = lambda p: (p - o0) @ d
        rad = lambda p: np.linalg.norm(p - o0 - al(p)[:, None] * d, axis=1); prof = lambda p: rad(p) - np.interp(al(p) - L - .1, [-.01, .0, .035, .075, .12, .165, .2], [.03, .04, .058, .06, .046, .02, .0]); bris = lambda p: smax(prof(p) * .8, L + .1 - al(p), .006); q = at3(L + .2)
        loop = at3(-.1); n = T([0, 0, 1.])
        return [shape(w(-.05, L + .07, .021, .023), at3(-.08) - .05, e + .05, .0085, A), shape(lambda p: smax(rad(p) - .036, np.abs(al(p) - L - .085) - .018, .008), e - .08, e + .08, .0085, 'MAT_Dark'), shape(lambda p: smax(rad(p) - .024, np.abs(al(p) + .055) - .012, .006), at3(-.055) - .05, at3(-.055) + .05, .0085, 'MAT_Dark'), shape(lambda p: np.hypot(np.hypot((p - loop) @ d / 1.4, np.linalg.norm(np.cross(p - loop, d) @ np.eye(3)[:, :2], axis=1)) - .022, (p - loop) @ n) - .0065, loop - .06, loop + .06, .006, 'MAT_Dark'), *paint(shape(bris, q - .17, q + .17, .0085, B, 1), bris, [(mat('MAT_Dark'), lambda p: L + .222 + .008 * np.cos(9 * np.arctan2(p[:, 0] - q[0], p[:, 2] - q[2])) - al(p))])], {'Acc': '#8a5a3f', 'AccTrim': '#fbf5ef', 'Dark': '#3d363c'}, HANDS
    y = -.225; flat = nm == 'totebag'; w, h, t = (.135, .095, .05) if flat else (.145, .088, .062)
    body = rbox((0, y, 0), (w, h, t), .022) if flat else (lambda p: ((np.abs(p[:, 0]) / (w - .16 * (p[:, 1] - y))) ** 4 + (np.abs(p[:, 1] - y) / h) ** 4 + (np.abs(p[:, 2]) / (t - .2 * (p[:, 1] - y))) ** 3) ** (1 / 4) * h - h)
    hh, hw = {'totebag': (.12, .058), 'bag': (.105, .072), 'shoulderbag': (.135, .118), 'crossbag': (.15, .122)}[nm]; k = {'shoulderbag': 2.0, 'crossbag': 1.7}.get(nm, 1.); top = y + h - .012
    loop = lambda z: (lambda p: np.maximum(np.hypot(np.hypot(p[:, 0] / hw, (p[:, 1] - top) / hh) * min(hw, hh) - min(hw, hh), np.maximum(np.abs(p[:, 2] - z) - (.012 if k > 1 else 0), 0)) - (.0125 if k > 1 else .0145), top - .02 - p[:, 1])); up = [loop(-.026), loop(.026)] if flat else [loop(0)]
    parts = [shape(body, (-.2, y - h - .04, -.12), (.2, y + h + .04, .12), .0115, A, 1), shape(lambda p: np.min([g(p) for g in up], 0), (-.17, top - .04, -.06), (.17, top + hh + .04, .06), .0095, B, 1)]
    if flat: parts += [z for z in ribbon3((0, y + .035, t + .006), .4, 'MAT_AccTrim', .062, .035, .013)]
    else:
        edge = lambda p: y + .0 + .012 * (p[:, 0] / .1) ** 2; flap = lambda p: smax(np.abs(body(p) - .007) - .0085, np.maximum(edge(p) - p[:, 1], .004 - p[:, 2]), .006); parts.append(shape(flap, (-.21, y - .06, -.01), (.21, y + h + .05, .13), .0095, A, 1)); z = at(lambda p: body(p) - .014, 0, y + .004)
        parts += [shape(lambda p: smax(np.abs(rbox((0, y + .002, z), (.029, .023, .2), .008)(p) + .007) - .007, np.abs(p[:, 2] - z) - .009, .003), (-.05, y - .04, z - .03), (.05, y + .05, z + .03), .0055, M_, 1), shape(rbox((0, y + .002, z - .004), (.024, .019, .008), .004), (-.05, y - .04, z - .03), (.05, y + .05, z + .03), .0065, B, 1)]
    return parts, {'totebag': {'Acc': '#f3e4d0', 'AccTrim': '#b48ae0'}, 'bag': {'Acc': '#b795dc', 'AccTrim': '#a583cf', 'AccMetal': '#e2bb6a'}, 'shoulderbag': {'Acc': '#f3e4d0', 'AccTrim': '#b795dc', 'AccMetal': '#a98f84'}, 'crossbag': {'Acc': '#57505f', 'AccTrim': '#4a4450', 'AccMetal': '#d9a94f'}}[nm], HANDS

def pack():
    sq = lambda c, r, k: (lambda p: (np.sum((np.abs(p - T(c)) / T(r)) ** k, 1) ** (1 / k) - 1) * min(r)); g = lambda p: W.column(p) - .04; body = lambda p: smin(sq((0, .285, -.333), (.185, .175, .1), 3.6)(p), sq((0, .215, -.328), (.215, .08, .075), 3)(p), .012); z = -.5
    strap_ = lambda p: smax(np.abs(g(p) - .004) - .013, np.abs(smax(.15 - np.abs(p[:, 0]), .2 - p[:, 1], .07)) - .024, .008); seam = lambda p: np.maximum(np.abs(p[:, 1] - .345 + .5 * p[:, 0] ** 2) - .0035, p[:, 2] + .348)
    pocket = sq((0, .205, -.418), (.135, .075, .045), 3.2); h = T([0, .275, -.461]); bun = lambda p: np.minimum(ellipsoid(p, h, (.056, .045, .02)), ellipsoid(both(p), h + [.022, .066, 0], (.0165, .038, .014)))
    return [shape(body, (-.26, .06, -.55), (.26, .5, -.17), .0145, A), shape(pocket, (-.18, .1, -.57), (.18, .31, -.34), .0125, A), shape(lambda p: smax(np.abs(body(p)) - .0055, np.maximum(np.abs(p[:, 1] - .345 + .5 * p[:, 0] ** 2) - .006, p[:, 2] + .348), .003), (-.24, .28, -.56), (.24, .38, -.32), .0075, B, 1), shape(strap_, (-.4, .13, -.42), (.4, .56, .42), .0085, B, 1), shape(lambda p: np.hypot(np.hypot(p[:, 0], p[:, 1] - .455) - .042, p[:, 2] + .328) - .0125, (-.08, .43, -.44), (.08, .53, -.28), .009, B), shape(bun, *about(h + [0, .03, 0], (.08, .1, .04)), .0075, P_, 1), shape(lambda p: np.min([ellipsoid(both(p), h + [.022, .004, -.0185], (.006, .007, .005)), ellipsoid(p, h + [0, -.01, -.02], (.0055, .004, .004))], 0), *about(h + [0, 0, -.02], (.05, .03, .02)), .0035, INK, 1), shape(lambda p: ellipsoid(both(p), h + [.022, .066, -.0125], (.0075, .026, .005)), *about(h + [0, .066, -.012], (.05, .05, .02)), .0045, CHEEK, 1)], {'Acc': '#625b6b', 'AccTrim': '#4c4655', 'Paper': '#fffaf6', 'Ink': '#33262e', 'Blush': '#f7b3ba'}

WIGS = ['rainbowwig', 'bombwig', 'bananawig']; HOLDS = ['octo', 'octomad', 'octosad', 'skull', 'snake', 'inkbrush', 'bento', 'totebag', 'shoulderbag', 'crossbag', 'bag']
def run(nm):
    bpy.ops.wm.read_factory_settings(use_empty=True); mat(A); mat(B)
    if nm in WIGS: slot, bone = 'head', 'world:head'; parts, col = wig(nm)
    elif nm == 'backpack': slot, bone = 'back', 'world:chest'; parts, col = pack()
    else: slot = 'hand'; parts, col, bone = held(nm)
    mesh('Acc_' + nm, parts); export(f'accessories/{slot}_{nm}', {'MAT_' + k: v for k, v in col.items()}, extras={'name': 'Acc_' + nm, 'slot': slot, 'attach': bone}); print('MADE', nm, sum(len(x[1]) for x in parts))
if __name__ == '__main__':
    for a in (sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else WIGS + HOLDS + ['backpack']):
        try: run(a)
        except Exception as e: import traceback; print('FAIL', a, traceback.format_exc()[-700:])
