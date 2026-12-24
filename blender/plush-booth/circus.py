import street as R
from street import *
from street import W, BOX
import trinkets as Z

RED, NAVY, WHITE_, GOLD_ = '#d64550', '#3f4a7c', '#fdf7f0', '#eec66a'
def balloon(g=.03, r=.045, y0=.07, y1=.2): return lambda p: smax(lower(p) - g - r * np.sqrt(np.clip(1 - ((p[:, 1] - (y0 + y1) / 2) / ((y1 - y0) * .62)) ** 2, 0, 1)) - .004 * np.cos(12 * np.arctan2(np.abs(p[:, 0]) - .13, p[:, 2])), between(p, .035, .24), .016)
def legs_apart(f, k=.012): return lambda p: smax(f(p), np.where(p[:, 1] < .12, k - np.abs(p[:, 0]), -1), .016)
def ankle(y, r, m): return soft(solid(legs_apart(lambda p: smax(np.abs(lower(p) - .03 - .02 * np.clip((y + .02 - p[:, 1]) / .04, 0, 1) - .008 * np.cos(14 * np.arctan2(np.abs(p[:, 0]) - .13, p[:, 2]))) - .011, np.abs(p[:, 1] - y) - r, .008)), (-.56, y - .06, -.52), (.56, y + .06, .52), .0115, mat(m), outside), 1)
def pom(g, y, m, r=.034): z = at(g, 0, y); c = T([0, y, z + r * .55]); return furry(lambda p: np.linalg.norm(p - c, axis=1) - r, c - r * 1.7, c + r * 1.7, m, .0075)
def collar(m='MAT_Frill', edge='MAT_Cloth'):
    g = lambda p: smin(column(p) - .05, armf(p, .05), .09)
    return [ruffle(g, .388, .482, .058, .022, 15, m, .0135), ruffle(g, .43, .492, .036, .015, 15, m, .0125), hem_(g, .376, .398, .069, .022, 15, edge)]
def wedge(n, k=.5): return lambda p: np.where(np.mod(np.arctan2(p[:, 0], p[:, 2]) * n / PI + k, 2) < 1, -.1, .1)
def lozenge(f, nx, h): return lambda p: np.abs(np.mod(np.arctan2(p[:, 0], p[:, 2]) * nx / PI, 2) - 1) + np.abs(np.mod((p[:, 1] - .44) / h, 2) - 1) - 1

def costume_(nm):
    if nm == 'pierrot':
        g = wall(.044, .0, .2); up_ = lambda p: smin(smax(column(p) - .044, between(p, .17, .5), .02), smin(sleeve(p, .05, .2), puff(p, .19, .034), .03), .04); f = lambda p: smin(up_(p), balloon()(p), .04)
        parts = [cloth(legs_apart(f), 'MAT_Frill', .0175, **BOX), *collar(), *[pom(g, y, 'MAT_Cloth') for y in (.315, .235)], ankle(.045, .02, 'MAT_Cloth'), ends(.044, .195, .011, 'MAT_Cloth'), soft(solid(lambda p: smax(np.abs(armf(p, .058 + 0)) - .011 - .006 * np.cos(11 * np.arctan2(p[:, 2], p[:, 1] - .33)), np.abs(lateral2(p) - .216) - .02, .008), LO, HI, .0115, mat('MAT_Frill'), outside), 1)]
        return 'one', 0, g, parts, {'Cloth': RED, 'ClothTrim': '#b7343f', 'Frill': WHITE_}
    if nm == 'frillclown':
        q0 = skirt_(.17, .075, .235, .02); q = lambda p: q0(p) - fold(p, 15, .007); wl = wall(.038, .004, .2); g = lambda p: np.where(p[:, 1] > .225, wl(p), np.minimum(wl(p), q(p)))
        sf = lambda p: smax(q(p) * .92, between(p, .1, .238), .013); fb = lambda p: smin(smax(column(p) - .038, between(p, .19, .5), .02), puff(p, .17, .05), .03)
        parts = [*paints(cloth(fb, 'MAT_Frill', .0155), fb, ('Cloth', lambda p: np.maximum(wedge(9)(p), np.abs(p[:, 0]) - .2))), *paints(cloth(sf, 'MAT_Frill', .0155, **BOX), sf, ('Cloth', wedge(12))), ruffle(q, .07, .125, .024, .013, 24, 'MAT_Frill'), hem_(q, .062, .08, .034, .013, 24, 'MAT_Cloth'), *collar(), frillcuff(.024, .18, .03, .01, 'MAT_Frill'), rib_(wl, .234, .014, 'MAT_Cloth'), *[pom(g, y, 'MAT_Cloth', .03) for y in (.32, .262)], pom(q, .175, 'MAT_Frill', .03), *backed(tie(wl, .24, 1.15, 'MAT_Cloth', .12, .05, .026))]
        return 'one', .8, g, parts, {'Cloth': RED, 'ClothTrim': '#b7343f', 'Frill': WHITE_}
    if nm == 'circuscoat':
        w_ = lambda p: .075 + .1 * step01(.36, .1, p[:, 1]); f0 = coat(.064, .095, .235, .075, .07); f = opened(f0, w_, .014); g = wall(.064, .075, .095); fr = lambda p: np.where(p[:, 2] > 0, w_(p) - np.abs(p[:, 0]), -9.)
        edge = raised(g, lambda p: np.maximum(np.abs(np.abs(p[:, 0]) - w_(p) - .014) - .0105, np.maximum(between(p, .1, .47), .02 - p[:, 2])), (-.34, .05, .02), (.34, .5, .56), 'MAT_Line1', .012, .0095)
        parts = [*paints(cloth(f, h=.0155, **BOX), f, ('ClothTrim', lambda p: np.where(p[:, 2] > 0, np.maximum(np.abs(p[:, 0]) - w_(p) - .1, .02 - p[:, 2]), np.minimum(gem(p, 0, .25, .085, .115), gem(np.abs(p) * [1, 0, 0] + p * [0, 1, 1], .17, .25, .06, .08))))), edge, raised(g, lambda p: np.maximum(np.abs(p[:, 1] - .112) - .0105, fr(p)), (-.62, .06, -.6), (.62, .17, .6), 'MAT_Line1', .012, .0105, False), ends(.07, .226, .014, 'MAT_Line1'),
            *[bead(g, s * (w_(T([[0, y, 0]]))[0] + .055), y, .0135, 'MAT_Line1', .9) for s in (-1, 1) for y in (.34, .285, .23)]]
        return 'outer', 0, g, parts, {'Cloth': NAVY, 'ClothTrim': '#a93443', 'Line1': GOLD_}
    if nm == 'stripepants':
        f = legs_apart(balloon(.026, .034)); g = lambda p: lower(p) - .05; a = lambda p: np.arctan2(np.abs(p[:, 0]) - .13, p[:, 2])
        parts = [*paints(cloth(f, 'MAT_Frill', .0145, **BOX), f, ('Cloth', lambda p: np.where(np.mod(a(p) * 5 / PI + .5, 1) < .5, -.1, .1))), ankle(.045, .016, 'MAT_Cloth'), rib_(lambda p: column(p) - .02, .222, .013, 'MAT_Cloth')]
        return 'bottom', 0, g, parts, {'Cloth': RED, 'ClothTrim': '#b7343f', 'Frill': WHITE_}
def gem(p, x, y, a, b): return (np.abs(p[:, 0] - x) / a + np.abs(p[:, 1] - y) / b - 1) * .06
def loop_(y, R, ry, rr_, tilt, sway=0., deep=1.03): 
    def f(p):
        t = np.arctan2(p[:, 0], p[:, 2]); c = y - tilt * np.cos(t) + sway * np.sin(t); d = np.hypot(p[:, 0], p[:, 2] * deep) - R
        k = ((np.abs(d) / rr_) ** 3.2 + (np.abs(p[:, 1] - c) / ry) ** 3.2) ** (1 / 3.2); return (k - 1) * min(ry, rr_) - .0022 * np.cos(40 * t)
    return lambda p: f(p)
def tail_(g, x, top, end, w, lean, back=False, m='MAT_Acc'):
    s = -1 if back else 1; G = (lambda p: g(p * [1, 1, -1])) if back else g; cx = lambda y: x + lean * (top - y) / (top - end); wide = lambda y: w * (.72 + .28 * step01(top, end, y)); q = lambda p: p * [1, 1, s]
    flat = lambda p, t, o: np.abs(G(q(p)) - o) - t; box_ = lambda p, lo, hi: np.maximum(np.abs(p[:, 0] - cx(p[:, 1])) - wide(p[:, 1]), np.maximum(lo - p[:, 1], p[:, 1] - hi)); half = lambda p: np.where(p[:, 2] * s > .02, -9, .05)
    z = (-.6, .05) if back else (-.05, .6); lo, hi = (x + min(0, lean) - w - .04, end - .07, z[0]), (x + max(0, lean) + w + .04, top + .04, z[1])
    rib = lambda p: .0024 * np.cos((p[:, 0] - cx(p[:, 1])) * 2 * PI / .033)
    body_ = lambda p: smax(smax(flat(p, .019, .018) - rib(p), box_(p, end, top), .014), half(p), .01)
    bands = lambda p: smax(smax(flat(p, .0235, .018) - rib(p), np.minimum(*[box_(p, end + a, end + a + .015) for a in (.018, .05)]), .006), half(p), .01)
    n = 5; fr = lambda p: np.min([np.hypot(np.hypot(p[:, 0] - cx(end) - (k - 2) * w * .42, np.maximum(np.abs(p[:, 1] - end + .012) - .024, 0)), G(q(p)) - .018) for k in range(n)], 0) - .0125
    return [soft(solid(body_, lo, hi, .0105, mat(m)), 1), solid(bands, lo, hi, .0068, mat('MAT_AccTrim')), solid(fr, lo, hi, .0085, mat('MAT_AccTrim'))]
def wraps(nm):
    bpy.ops.wm.read_factory_settings(use_empty=True); [mat(m) for m in ('MAT_Acc', 'MAT_AccTrim')]; g = wall(.066, .0, .2); ring = lambda f, lo=.28, hi=.56: soft(solid(f, (-.46, lo, -.46), (.46, hi, .46), .0125, mat('MAT_Acc')), 1)
    if nm == 'scarf':
        z = at(g, .1, .38); knot = lambda p: ellipsoid((p - T([.1, .405, z + .02])) @ T([[1, -.25, 0], [.25, 1, 0], [0, 0, 1]]), (0, 0, 0), (.058, .068, .05)) - .003 * np.cos((p[:, 0] - .1) * 190)
        parts = [ring(loop_(.468, .262, .047, .055, .012)), ring(loop_(.42, .288, .047, .055, .03, -.008)), soft(solid(knot, (.0, .3, z - .08), (.2, .5, z + .12), .0105, mat('MAT_Acc')), 1), *tail_(g, .075, .39, .165, .058, -.035), *tail_(lambda p: g(p) - .012, .135, .39, .215, .055, .045)]; col = {'Acc': '#f28f7c', 'AccTrim': '#fff1e4'}
    else:
        parts = [ring(loop_(.475, .272, .056, .062, .014, .012), .3, .6), ring(loop_(.418, .305, .058, .066, .03, -.018), .25, .55), *tail_(g, -.15, .4, .13, .075, -.012), *tail_(g, .15, .4, .17, .075, .0, True)]; col = {'Acc': '#7f6f92', 'AccTrim': '#b7a9c6'}
    mesh('Acc_' + nm, parts); export(f'accessories/neck_{nm}', {'MAT_' + k: v for k, v in col.items()}, extras={'name': 'Acc_' + nm, 'slot': 'neck', 'attach': 'world:chest'})
def hats(nm):
    bpy.ops.wm.read_factory_settings(use_empty=True); A, B, F = 'MAT_Acc', 'MAT_AccTrim', 'MAT_AccFrill'; [mat(m) for m in (A, B, F)]; hat, rr = Z.hat, Z.rr
    if nm == 'conehat':
        r = lambda y: .235 * (1 - np.clip((y + .02) / .5, 0, 1)) + .035; f = lambda p: smax((rr(p) - r(p[:, 1])) * .9, np.maximum(-.03 - p[:, 1], p[:, 1] - .44), .012); t = lambda p: np.arctan2(p[:, 0], p[:, 2])
        dots = [(y, k * 2 * PI / n + o) for y, n, o in ((.09, 5, 0), (.21, 4, .6), (.32, 3, 0)) for k in range(n)]
        spot = lambda p: np.min([np.linalg.norm(p - T([0, 0, -.1]) - T([math.sin(a) * r(y), y, math.cos(a) * r(y)]), axis=1) for y, a in dots], 0) - .038
        wave = lambda R_, y, am, n: (lambda p: smax(np.abs(p[:, 1] - y + .25 * (rr(p) - .24) - am * np.cos(n * t(p)) * np.clip((rr(p) - .22) / .1, 0, 1)) - .012, np.maximum(rr(p) - R_, .2 - rr(p)), .008))
        parts = [*paint(hat(f, F, y1=.52, h=.0125), lambda p: f(p - T([0, 0, -.1])), [(mat(A), spot)]), hat(wave(.355, -.015, .02, 17), F, r=.46, h=.0125), hat(lambda p: np.hypot(rr(p) - .357, p[:, 1] + .015 + .25 * (rr(p) - .24) - .02 * np.cos(17 * t(p))) - .0125, A, r=.46, h=.0095), hat(lambda p: np.hypot(rr(p) - .262, p[:, 1] - .025) - .017, A, r=.4, h=.0095)]
        c = T([0, .455, -.1]); parts.append(furry(lambda p: np.linalg.norm(p - c, axis=1) - .075, c - .13, c + .13, A, .011)); col = {'Acc': RED, 'AccTrim': '#b7343f', 'AccFrill': WHITE_}
    mesh('Acc_' + nm, parts); export(f'accessories/head_{nm}', {'MAT_' + k: v for k, v in col.items()}, extras={'name': 'Acc_' + nm, 'slot': 'head', 'attach': 'attach_head'})
WORN, HATS, WRAPS = ['pierrot', 'frillclown', 'circuscoat', 'stripepants'], ['conehat'], ['scarf', 'muffler']
W.DRESSES = [*W.DRESSES, 'frillclown']; W.PARTY_WEAR = [*W.PARTY_WEAR, *WORN]
before = W.make4
W.make4 = lambda nm: costume_(nm) if nm in WORN else before(nm)
if __name__ == '__main__':
    for a in (sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else WORN + HATS + WRAPS):
        try: (hats if a in HATS else wraps if a in WRAPS else W.make)(a); print('MADE', a)
        except Exception as e: import traceback; print('FAIL', a, traceback.format_exc()[-700:])
