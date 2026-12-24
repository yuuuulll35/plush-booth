import wardrobe as W
from wardrobe import *

A, B, C = 'MAT_Acc', 'MAT_AccTrim', 'MAT_AccMetal'
HANDS, TOPY, R0 = ['attach_hand.L', 'attach_hand.R'], .86, .6
def shape(f, lo, hi, h, m, n=2): return soft(solid(f, lo, hi, h, mat(m)), n)
def poly(pts, n=2): Q = K.rounded(pts, n); return lambda p: K.blob(p, Q)
def slab(d, z, th, r=.014): return lambda p: smax(d(p), np.abs(p[:, 2] - z) - th, r)
def moved(f, o, a=0):
    o = T(o); c, s = math.cos(a), math.sin(a)
    def g(p): q = p - o; return f(np.c_[q[:, 0] * c + q[:, 1] * s, q[:, 1] * c - q[:, 0] * s, q[:, 2]])
    return g
def about(o, r): o = T(o); r = T(r) if np.ndim(r) else T([r] * 3); return o - r, o + r
HEART = [(-.02, -.115), (.0, -.115), (.075, -.045), (.13, .035), (.105, .105), (.045, .11), (.0, .062), (-.02, .062)]
def heart(k): return lambda p: poly(HEART)(p / k) * k
def pillow(d, z, th, r): return lambda p: np.sqrt(np.maximum(d(p) + r, 0) ** 2 + ((p[:, 2] - z) * r / th) ** 2) - r
def stick(a, b, r=.015, m=C): lo = np.minimum(a, b) - .04; hi = np.maximum(a, b) + .04; return solid(lambda p: cone(p, a, b, r, r), lo, hi, .0075, mat(m))
def spin(x, y, a): return T([x * math.cos(a) - y * math.sin(a), x * math.sin(a) + y * math.cos(a), 0])
def polar(t, r, z=0): return T([r * math.cos(t), TOPY + r * math.sin(t), z])
def headband(m): return solid(lambda p: np.maximum(np.hypot(np.hypot(p[:, 0], p[:, 1] - TOPY) - R0, p[:, 2] / 1.35) - .021, TOPY + .06 - p[:, 1]), (-.66, TOPY, -.06), (.66, TOPY + .66, .06), .0125, mat(m))

def prop(nm):
    bpy.ops.wm.read_factory_settings(use_empty=True); mat(A); mat(B); slot, bone, parts, col = 'hand', HANDS, [], {}
    if nm in ('vstick', 'heartstick', 'bubble'):
        t = -.3; o = T([-.03, -.07, -.02]); c = T([.22, .27, .17]); parts = [stick(o, c + spin(0, .02, t))]
    if nm == 'vstick':
        def hand_(p):
            d = ellipsoid(p, (0, .1, 0), (.088, .088, .052))
            for a, b, r in (((-.034, .14, 0), (-.085, .335, 0), .035), ((.034, .14, 0), (.085, .335, 0), .035)): d = smin(d, cone(p, T(a), T(b), r, r * .95), .02)
            for a, b, r in (((.066, .13, .035), (.05, .075, .058), .029), ((.028, .125, .045), (.022, .07, .064), .027), ((-.085, .08, .02), (.022, .082, .076), .027)): d = smin(d, cone(p, T(a), T(b), r, r), .007)
            return smin(d, cone(p, T([0, .03, 0]), T([0, -.005, 0]), .05, .056, .8), .02)
        f = moved(hand_, c, t); cuff_ = moved(lambda p: smax(np.hypot(p[:, 0], p[:, 2] / .85) - .068 - .004 * np.cos(9 * np.arctan2(p[:, 0], p[:, 2])), np.abs(p[:, 1]) - .024, .014), c, t)
        parts += [shape(f, *about(c + spin(0, .15, t), (.22, .28, .13)), .0085, A, 1), shape(cuff_, *about(c, .1), .009, B, 1)]; col = {'Acc': '#ffd766', 'AccTrim': '#f0788c', 'AccMetal': '#fff6ec'}
    if nm == 'heartstick':
        k = 1.35; f = moved(pillow(heart(k), 0, .062, .075), c + spin(0, .13, t), t); g = moved(pillow(heart(.5), .062, .02, .026), c + spin(0, .14, t), t)
        parts += [shape(f, *about(c + spin(0, .13, t), (.25, .25, .1)), .011, A), shape(g, *about(c + spin(0, .14, t), (.12, .12, .1)), .007, B)]; col = {'Acc': '#ef5a72', 'AccTrim': '#ffc3cd', 'AccMetal': '#fff6ec'}
    if nm == 'bubble':
        o = c + T([.02, .13, 0]); d = lambda p: smin(np.linalg.norm(np.maximum(np.abs(p[:, :2]) - [.1, .05], 0), axis=1) - .085, cone(p * [1, 1, 0], T([-.07, -.09, 0]), T([-.14, -.19, 0]), .04, .008), .015)
        parts += [shape(moved(slab(lambda p: d(p) - .014, 0, .017), o), *about(o, (.26, .26, .07)), .0105, B), shape(moved(slab(d, .012, .017), o), *about(o, (.24, .24, .07)), .01, 'MAT_Paper'), shape(moved(pillow(heart(.72), .032, .016, .03), o + [0, .004, 0]), *about(o, (.13, .13, .08)), .0075, A)]; col = {'Acc': '#ef5a72', 'AccTrim': '#f7a9b4', 'Paper': '#fffdf9', 'AccMetal': '#fff6ec'}
    if nm == 'bouquet':
        bone = 'world:chest'; a, b = T([0, .14, .43]), T([0, .385, .5]); ax = (b - a) / np.linalg.norm(b - a); u = T([1, 0, 0]); v = np.cross(ax, u)
        def wrap(p): q = p - a; l = q @ ax; t = np.arctan2(q @ v, q @ u); r = np.hypot(q @ u, q @ v); R = .035 + .5 * np.maximum(l, 0) + .006 * np.cos(11 * t) * np.clip(l / .2, 0, 1); return smax(np.abs(r - R) - .009, np.maximum(-l, l - .235 - .016 * np.cos(11 * t)), .008)
        parts = [shape(wrap, (-.22, .04, .24), (.22, .4, .72), .0095, C, 1)]
        for i, (x, y, r) in enumerate(((0, .02, .062), (-.085, .01, .052), (.085, .01, .052), (-.045, .075, .05), (.045, .075, .05), (-.05, -.055, .048), (.05, -.055, .048))):
            parts.append(rose(b + u * x + v * -y * 0 + T([0, y * .8, -y * .55]) + ax * .0 + T([0, .03, .0]), r, A if i % 2 == 0 else B, (x * 2, .55, 1)))
        for x, y in ((-.13, .06), (.13, .06), (0, .125), (-.115, -.03), (.115, -.03)): o = b + [x, y * .8 + .02, -y * .5 - .01]; parts.append(shape(lambda p, o=o: ellipsoid(p, o, (.042, .038, .025)), *about(o, .06), .009, 'MAT_Leaf'))
        parts += ribbon3((0, .225, .53), .52, 'MAT_Tie'); col = {'Acc': '#f0788c', 'AccTrim': '#ffd98a', 'AccMetal': '#fff6ec', 'Leaf': '#8fc49a', 'Tie': '#e2556b'}
    if nm == 'cake':
        bone = 'world:chest'; o = T([0, .25, .49]); rad = lambda p: np.hypot(p[:, 0], p[:, 2] - o[2]); th = lambda p: np.arctan2(p[:, 0], p[:, 2] - o[2])
        parts = [shape(lambda p: smax(rad(p) - .172, np.abs(p[:, 1] - o[1] + .008) - .007, .006), *about(o, (.2, .04, .2)), .0095, C), shape(lambda p: smax(rad(p) - .13, np.abs(p[:, 1] - o[1] - .05) - .05, .02), *about(o + [0, .05, 0], (.16, .09, .16)), .011, A), shape(lambda p: smax(rad(p) - .137, np.maximum(o[1] + .066 + .017 * np.cos(9 * th(p)) - p[:, 1], p[:, 1] - o[1] - .108), .012), *about(o + [0, .08, 0], (.17, .08, .17)), .0085, 'MAT_Paper')]
        for i in range(6): t = i * PI / 3 + .5; q = o + [.09 * math.sin(t), .118, .09 * math.cos(t)]; parts.append(shape(lambda p, q=q: smin(ellipsoid(p, q, (.026, .024, .026)), cone(p, q, q + [0, .03, 0], .02, .004), .01), *about(q, .06), .0075, B))
        parts += [stick(o + [0, .1, 0], o + [0, .19, 0], .0105, 'MAT_Tie'), shape(lambda p: smin(ellipsoid(p, o + [0, .212, 0], (.0155, .018, .0155)), cone(p, o + [0, .215, 0], o + [0, .245, 0], .011, .002), .008), *about(o + [0, .22, 0], .05), .006, 'MAT_Fire')]
        col = {'Acc': '#ffd2d9', 'AccTrim': '#ef5a62', 'AccMetal': '#fff6ec', 'Paper': '#fffdf9', 'Tie': '#8fbdf0', 'Fire': '#ffb43d'}
    if nm == 'plush':
        bone = 'world:chest'; o = T([0, .235, .46]); h = o + [0, .145, .02]; tw = lambda p: np.c_[np.abs(p[:, 0]), p[:, 1:]]
        fur = lambda p: smin(np.min([ellipsoid(p, h, (.098, .085, .078)), ellipsoid(tw(p), h + [.07, .07, -.005], (.036, .036, .024))], 0), np.min([ellipsoid(p, o, (.078, .085, .066)), cone(tw(p), o + [.055, .035, .01], o + [.11, .005, .04], .027, .028), cone(tw(p), o + [.045, -.06, .02], o + [.075, -.075, .085], .034, .035)], 0), .016)
        parts = [shape(fur, *about(o + [0, .07, .02], (.17, .22, .17)), .0095, A), shape(lambda p: ellipsoid(p, h + [0, -.022, .07], (.038, .029, .024)), *about(h + [0, -.02, .07], .06), .008, B), shape(lambda p: ellipsoid(tw(p), h + [.07, .072, .014], (.02, .02, .012)), *about(h + [0, .07, .01], (.11, .04, .04)), .007, B), shape(lambda p: np.minimum(ellipsoid(tw(p), h + [.043, .008, .072], (.0105, .012, .009)), ellipsoid(p, h + [0, -.012, .094], (.013, .009, .007))), *about(h + [0, 0, .08], (.07, .04, .04)), .0048, 'MAT_Ink', 1), *ribbon3(o + [0, .058, .078], .42, 'MAT_Tie')]; col = {'Acc': '#e3ae7c', 'AccTrim': '#fbe6cd', 'Ink': '#3b2a26', 'Tie': '#ef5a72'}

    if nm in ('bunnyband', 'catband', 'devilband', 'halo', 'heartband'):
        slot, bone = 'head', 'world:head'; m = A if nm in ('catband', 'devilband') else C; parts = [headband(m)]
        for s in (-1, 1):
            if nm == 'bunnyband':
                a, b = polar(PI / 2 - s * .3, R0 - .01), polar(PI / 2 - s * .33, R0 + .37); mid = (a + b) / 2; k = -s * .36; ear = lambda w, h, z, d: moved(lambda p, w=w, h=h, z=z, d=d: ellipsoid(p, (0, 0, z), (w, h, d)), mid, k)
                parts += [shape(ear(.082, .215, 0, .045), *about(mid, (.2, .25, .08)), .012, A), shape(ear(.045, .16, .03, .026), *about(mid, (.16, .2, .08)), .0095, B)]
            if nm == 'catband':
                o = polar(PI / 2 - s * .56, R0 + .1); tri = lambda j: poly([(-.02, -.13), (.175, -.13), (.15, -.02), (.04, .2), (0, .225), (-.02, .225)]) if j else poly([(-.02, -.075), (.1, -.075), (.085, -.01), (.018, .12), (-.02, .125)]); k = -s * .4
                parts += [shape(moved(pillow(tri(1), 0, .06, .075), o, k), *about(o, (.31, .31, .11)), .0125, A), shape(moved(pillow(tri(0), .056, .022, .035), o, k), *about(o, (.21, .21, .12)), .0095, B)]
            if nm == 'devilband':
                q = [polar(PI / 2 - s * x, R0 + r) + T([0, 0, z]) for x, r, z in ((.5, -.03, .085), (.54, .045, .1), (.5, .15, .1))]
                parts.append(shape(lambda p, q=q: smin(cone(p, q[0], q[1], .072, .058), cone(p, q[1], q[2], .058, .014), .02), np.min(q, 0) - .09, np.max(q, 0) + .09, .0095, B))
            if nm == 'heartband':
                a, b = polar(PI / 2 - s * .32, R0), polar(PI / 2 - s * .36, R0 + .2); o = polar(PI / 2 - s * .38, R0 + .27); n = 46; u = (b - a); w = np.cross(u / np.linalg.norm(u), [0, 0, 1]); coil = [(*(a + u * i / n + .026 * (w * math.cos(i * .82) + T([0, 0, 1]) * math.sin(i * .82))), .0075) for i in range(n + 1)]; q = T(coil)
                parts += [solid(lambda p, coil=coil: M.tube(p, coil), q[:, :3].min(0) - .03, q[:, :3].max(0) + .03, .0062, mat(B)), shape(moved(pillow(heart(.92), 0, .045, .05), o, -s * .3), *about(o, (.17, .17, .08)), .0105, A)]
        if nm == 'halo':
            o = T([0, TOPY + R0 + .23, .0]); parts += [shape(lambda p: np.hypot(np.hypot(p[:, 0], (p[:, 2] - o[2]) / .8) - .225, p[:, 1] - o[1] - .14 * p[:, 2]) - .028, *about(o, (.29, .1, .27)), .0115, A), stick(T([0, TOPY + R0, -.01]), T([0, o[1] - .02, -.18]), .009, C)]
        col = {'bunnyband': {'Acc': '#fffaf6', 'AccTrim': '#ffb3bf', 'AccMetal': '#ffb3bf'}, 'catband': {'Acc': '#4a4552', 'AccTrim': '#ffb3bf'}, 'devilband': {'Acc': '#45414c', 'AccTrim': '#e2475a'}, 'halo': {'Acc': '#ffdf7a', 'AccMetal': '#fff6ec'}, 'heartband': {'Acc': '#ef5a72', 'AccTrim': '#fff6ec', 'AccMetal': '#f7a9b4'}}[nm]
    if nm == 'partyhat':
        slot, bone = 'head', 'attach_head'; o = T([.01, -.035, .07]); k = -.08
        f = moved(lambda p: smax((np.hypot(p[:, 0], p[:, 2]) - .2 * (1 - p[:, 1] / .4)) * .9, np.maximum(-.005 - p[:, 1], p[:, 1] - .385), .012), o, k); bx = (o - [.27, .06, .27], o + [.27, .46, .27])
        dots = [(t, y) for y, n, s in ((.07, 7, 0), (.17, 5, .5), (.265, 3, .2)) for t in (np.arange(n) + s) * 2 * PI / n]
        def spots(p):
            q = p - o; c, s = math.cos(k), math.sin(k); q = np.c_[q[:, 0] * c + q[:, 1] * s, q[:, 1] * c - q[:, 0] * s, q[:, 2]]; return np.min([np.linalg.norm(q - T([.2 * (1 - y / .4) * math.sin(t), y, .2 * (1 - y / .4) * math.cos(t)]), axis=1) for t, y in dots], 0) - .029
        tip = o + spin(0, .395, k); parts = [*paint(shape(f, *bx, .0125, A), f, [(mat('MAT_Paper'), spots)]), shape(lambda p: np.linalg.norm(p - tip, axis=1) - .062 - .005 * np.cos(4.2 * (p[:, 0] - tip[0]) / .05) * np.cos(4.2 * (p[:, 1] - tip[1]) / .05) * np.cos(4.2 * (p[:, 2] - tip[2]) / .05), *about(tip, .1), .0095, B), shape(moved(lambda p: np.hypot(np.hypot(p[:, 0], p[:, 2]) - .2, p[:, 1]) - .024 - .006 * np.cos(18 * np.arctan2(p[:, 0], p[:, 2])), o, k), *about(o, (.27, .09, .27)), .0105, B)]; lean = T([[1, 0, 0], [0, math.cos(.3), math.sin(.3)], [0, -math.sin(.3), math.cos(.3)]]); parts = [((np.array(x[0]) - o) @ lean + o, x[1], np.array(x[2]) @ lean, *x[3:]) for x in parts]; col = {'Acc': '#8fbdf0', 'AccTrim': '#ffd766', 'Paper': '#fffdf9'}
    if nm == 'sprout':
        slot, bone = 'head', 'attach_head'; stem = lambda p: M.tube(p, [(0, -.05, -.08, .016), (.004, .05, -.08, .014), (0, .13, -.08, .013)])
        leaf = lambda s: moved(lambda p: np.sqrt((p[:, 0] / .115) ** 2 + (p[:, 1] / (.066 * np.clip(1.05 - .35 * s * p[:, 0] / .115, .4, 1.4))) ** 2 + ((p[:, 2] + 1.6 * p[:, 1] ** 2) / .024) ** 2) * .024 - .024, (s * .1, .175, -.08), s * .42)
        parts = [solid(stem, (-.05, -.09, -.13), (.05, .17, -.03), .0085, mat(B)), *[shape(leaf(s), *about((s * .1, .175, -.08), (.15, .13, .07)), .0085, A) for s in (-1, 1)]]; col = {'Acc': '#8fd08a', 'AccTrim': '#6fb573'}
    if nm == 'santahat':
        slot, bone = 'head', 'attach_head'; o = T([0, 0, -.1]); rib = lambda p: .008 * np.cos(9 * p[:, 0] / .05) * np.cos(9 * p[:, 1] / .05)
        top_ = lambda p: np.min([smin(smin(ellipsoid(p, o + [0, -.02, 0], (.31, .2, .29)), cone(p, o + [.02, .06, 0], o + [.14, .24, 0], .19, .1), .06), cone(p, o + [.14, .24, 0], o + [.31, .19, .03], .098, .04), .05)], 0)
        parts = [shape(lambda p: smax(top_(p), -.05 - p[:, 1], .02), (-.4, -.1, -.46), (.45, .4, .26), .0165, A), shape(lambda p: np.hypot(np.hypot(p[:, 0] / 1.05, p[:, 2] + .1) - .305, (p[:, 1] + .03) / 1.25) - .046 - rib(p) * .6, (-.42, -.12, -.48), (.42, .07, .28), .0145, B), shape(lambda p: np.linalg.norm(p - (o + [.35, .15, .04]), axis=1) - .066 - rib(p) * .6, *about(o + [.35, .15, .04], .11), .011, B)]; col = {'Acc': '#e2475a', 'AccTrim': '#fffaf4'}
    if nm in ('heartglasses', 'starglasses', 'sunglasses'):
        slot, bone = 'face', 'attach_face'; ey = -.05; xs = np.linspace(0, .5, 26); zs = np.array([M.front_z(M.BASE, T([[x, ey]]))[0] for x in xs]); zs = zs - zs[0] + .04
        Z = lambda p: np.interp(np.abs(p[:, 0]), xs, zs)
        if nm == 'heartglasses': lens = lambda p: heart(1.3)(np.c_[np.abs(p[:, 0]) - .205, p[:, 1] - .0, p[:, 2]])
        if nm == 'starglasses': lens = lambda p: star(np.c_[np.abs(p[:, 0]) - .205, p[:, 1] + .005, 0 * p[:, 2]], .165, .05) - .008
        if nm == 'sunglasses': lens = lambda p: smax(np.linalg.norm(np.maximum(np.abs(np.c_[np.abs(p[:, 0]) - .205, p[:, 1] - .0]) - [.085, .06], 0), axis=1) - .06 + .18 * np.maximum(0, -p[:, 1] - .02), p[:, 1] - .092, .02)
        rim = lambda p: smax(np.minimum(np.maximum(lens(p) - .02, -lens(p) - .004), np.maximum(np.abs(p[:, 0]) - .075, np.abs(p[:, 1] - .03) - .016)), np.abs(p[:, 2] - Z(p)) - .02, .012); glass = lambda p: smax(lens(p) - .003, np.abs(p[:, 2] - Z(p)) - .0125, .006); bx = (-.42, -.23, -.2), (.42, .23, .1)
        parts = [shape(rim, *bx, .0095, A, 1), shape(glass, *bx, .0095, B, 1)]
        parts.append(shape(lambda p: np.maximum(np.hypot(np.maximum(np.abs(p[:, 1] - .03) - .008, 0), p[:, 2] - Z(p) - .004) - .0105, .32 - np.abs(p[:, 0])), (-.5, -.02, -.32), (.5, .08, .12), .009, A, 1))
        parts.append(shape(lambda p: smax(np.abs((p[:, 0] - np.sign(p[:, 0]) * .205) * .8 + (p[:, 1] - .03) * -.6 + .035) - .009, np.maximum(np.maximum(lens(p) + .035, np.abs(p[:, 2] - Z(p) - .014) - .004), -.01 - p[:, 1]), .003), *bx, .0062, 'MAT_Shine', 1))
        col = {'heartglasses': {'Acc': '#ef5a72', 'AccTrim': '#ff9fb0', 'Shine': '#ffe3e8'}, 'starglasses': {'Acc': '#ffcf4d', 'AccTrim': '#f58f6c', 'Shine': '#ffe6d6'}, 'sunglasses': {'Acc': '#3b3640', 'AccTrim': '#57505f', 'Shine': '#a9a2b2'}}[nm]
    mesh('Acc_' + nm, parts); export(f'accessories/{slot}_{nm}', {'MAT_' + k: v for k, v in col.items()}, extras={'name': 'Acc_' + nm, 'slot': slot, 'attach': bone})

PROPS = ['vstick', 'heartstick', 'bubble', 'bouquet', 'cake', 'plush', 'bunnyband', 'catband', 'devilband', 'halo', 'heartband', 'partyhat', 'sprout', 'santahat', 'heartglasses', 'starglasses', 'sunglasses']
if __name__ == '__main__':
    for a in (sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else PROPS): prop(a)
