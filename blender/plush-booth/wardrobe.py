import bpy
if hasattr(bpy.utils, 'expose_bundled_modules'): bpy.utils.expose_bundled_modules()
import build as K
from build import *

T = np.array
INK, WHITE, METAL = '#4b3f42', '#fffaf4', '#d9c9a8'
def ang2(p): return np.arctan2(np.abs(p[:, 0]), p[:, 2])
def bend(x, xs, ys): return np.mean([np.interp(x + o, xs, ys) for o in (-.03, -.015, 0, .015, .03)], 0)
def flared(p, hem, fl): return fl * (1 - step01(hem, .44, p[:, 1]))
def torso(g, hem, fl=0, top_=.5): return lambda p: smax(column(p) - g - flared(p, hem, fl), between(p, hem, top_), .025)
def coat(g, hem, L, fl=0, sg=None): return lambda p: smin(torso(g, hem, fl)(p), sleeve(p, g if sg is None else sg, L), .05)
def wall(g, fl=0, hem=.15): return lambda p: column(p) - g - flared(p, hem, fl)
def soft(a, n=3): P, F, N, uv, m = a; P, N = K.relax(P, F, N, n); return P, F, N, uv, m
def cloth(f, m='MAT_Cloth', h=.021, lo=LO, hi=HI): return soft(solid(f, lo, hi, h, mat(m), outside), 2)
def band(f, y, r=.012, m='MAT_ClothTrim'): return solid(ring(f, y, r), (-.6, y - .06, -.6), (.6, y + .06, .6), .013, mat(m), outside)
def ends(g, L, r=.012, m='MAT_ClothTrim'): return solid(cuff(g, L, r), LO, HI, .012, mat(m), outside)
def raised(f, d, lo, hi, m, t=.011, h=.011, front=True):
    return soft(solid(lambda p: smax(np.abs(f(p)) - t, np.maximum(d(p), .02 - p[:, 2]) if front else d(p), .012), lo, hi, h, mat(m), lambda p: f(p) > -.012), 4 if t > .012 else 2)
def at(f, x, y): return M.front_z(f, T([[x, y]]))[0]
def bead(f, x, y, r, m='MAT_Button', k=.55):
    z = at(f, x, y); return solid(lambda p: ellipsoid(p, (x, y, z), (r, r, r * k)), (x - 2 * r, y - 2 * r, z - 2 * r), (x + 2 * r, y + 2 * r, z + 2 * r), r / 2.6, mat(m), lambda p: f(p) > -.002)
def thread(f, pts, r, m, lift=.004):
    q = [(x, y, at(f, x, y) + lift, r) for x, y in pts]; a = T(q); return solid(lambda p: M.tube(p, q), a[:, :3].min(0) - .03, a[:, :3].max(0) + .03, max(.0045, r * .7), mat(m), lambda p: f(p) > -.002)
def neck(f, xs, ys, m='MAT_ClothTrim', t=.017, top_=.5, cut=None, h=.0135): return raised(f, (cut or (lambda d: d))(lambda p: np.maximum(bend(ang2(p), xs, ys) - p[:, 1], p[:, 1] - top_)), (-.42, min(ys) - .04, -.42), (.42, .55, .42), m, t, h, False)
def box(x, y, w, h, r=.012): return lambda p: np.hypot(np.maximum(np.abs(p[:, 0] - x) - w + r, 0), np.maximum(np.abs(p[:, 1] - y) - h + r, 0)) - r
def twin(d): return lambda p: d(np.c_[np.abs(p[:, 0]), p[:, 1:]])
def strip(x, w, lo, hi): return lambda p: np.maximum(np.abs(p[:, 0] - x) - w, between(p, lo, hi))
def tie(f, y, k, m, tail=.1, drop=.03, r=.017):
    z = at(f, 0, y) + .02; o = T([0, y, z]); b, g = K.bow(k); e = .27 * k
    a = [solid(lambda p: b(p - o), o - [e, e / 2, .06], o + [e, e / 2, .07], .0095, mat(m)), solid(lambda p: g(p - o), o - .06, o + .06, .009, mat(m))]
    if tail:
        end = T([drop + .02, y - tail, at(f, drop, y - tail) + .012])
        a.append(solid(lambda p: cone(np.c_[np.abs(p[:, 0]), p[:, 1:]], (.008, y - .01, z - .005), end, r * .75, r, .6), (-.1, y - tail - .04, z - .12), (.1, y + .02, z + .12), .0085, mat(m)))
    return a
SHIRT_X, SHIRT_Y = [0, .035, .07, .34, .47, .9, 1.6, 3.2], [.5, .485, .45, .382, .404, .425, .434, .434]
ROUND_X, ROUND_Y = [0, .04, .1, .22, .38, .5, .58, .9, 1.6, 3.2], [.5, .475, .425, .39, .39, .408, .42, .43, .434, .434]
STAND_X, STAND_Y = [0, .05, .07, 3.2], [.5, .5, .43, .433]
def opened(f, w, r=.02, k=1): return lambda p: smax(f(p), np.minimum(w(p) - np.abs(p[:, 0]), p[:, 2] + .02) * k, r)
class Vee:
    def __init__(o, y0, w=.085, y1=.455): o.y0, o.k, o.c = y0, w / (y1 - y0), math.cos(math.atan(w / (y1 - y0)))
    def v(o, p): return o.k * (p[:, 1] - o.y0)
    def cut(o, f): return opened(f, lambda p: np.minimum(o.v(p), o.k * .15) * o.c, .008)
    def off(o, p, s): return (s * p[:, 0] - o.v(p)) * o.c
    def strip(o, g, s, a, b, lo, m, t): return raised(g, lambda p: np.maximum(np.maximum(a - o.off(p, s), o.off(p, s) - b), lo - p[:, 1] - .25 * s * p[:, 0]), (-.24, .2, .02), (.24, .52, .45), m, t, .0058)
    def back(o, g, y, m, t): return neck(g, [0, .3, .36, .6, 1.2, 1.9, 2.5, 3.2], [.6, .6, y + .036, y + .045, y + .05, y + .035, y + .006, y], m, max(t, .013), h=.009)
    def open(o, f): return lambda p: smax(f(p), np.where(p[:, 2] > 0, (np.minimum(o.v(p), .2) - np.abs(p[:, 0])) * o.c, -9.), .008)
    def even(o, g, m, w=.022, t=.01): return [raised(g, lambda p: np.maximum(-.002 - (np.abs(p[:, 0]) - o.v(p)) * o.c, (np.abs(p[:, 0]) - o.v(p)) * o.c - w), (-.24, .2, .02), (.24, .52, .45), m, t, .0075), o.back(g, .424, m, t)]
    def wrap(o, g, m, w=.032, end=.27, white=None):
        a = [o.strip(g, -1, -.002, w, o.y0 - .03, m, .011), o.strip(g, 1, -.002, w, end, m, .016), o.back(g, .42, m, .013)]
        return a + ([o.strip(g, -1, -.006, .011, o.y0 - .004, white, .016), o.strip(g, 1, -.006, .011, o.y0 - .012, white, .021), o.back(g, .443, white, .018)] if white else [])
def lapel(f, m, x0=.05, tip=.15, lo=.24): return raised(f, twin(lambda p: K.blob(p, K.rounded([(x0 - .015, .5), (x0 - .015, lo + .02), (x0 + .01, lo), (tip, .37), (tip - .02, .385), (tip + .015, .41), (tip, .5)], 1))), (-.26, lo - .03, .05), (.26, .54, .45), m, .017)

def bear_print(f, y=.3, s=1.25):
    shape = lambda p: np.minimum(np.hypot(p[:, 0] / (.066 * s), (p[:, 1] - y) / (.053 * s)) * .06 - .06, np.hypot(np.abs(p[:, 0]) - .046 * s, p[:, 1] - y - .045 * s) - .02 * s)
    return [raised(f, shape, (-.12, y - .1, .1), (.12, y + .11, .42), 'MAT_Print', .0055, .0085)] + [bead(f, x, y + v, r, 'MAT_Ink', 1.2) for x, v, r in ((-.027, .008, .0075), (.027, .008, .0075), (0, -.01, .0095))]

def two(part, f, *regions): return paint(part, f, [(mat('MAT_' + m), d) for m, d in regions])

def skirt_(R, lo=.075, y1=.235, g0=.018): return lambda p: column(np.c_[p[:, 0], np.maximum(p[:, 1], .17), p[:, 2]]) - g0 - R * (1 - step01(lo - .04, y1, p[:, 1])) ** 1.15
def ruffle(base, y0, y1, out=.03, amp=.012, n=26, m='MAT_Frill', h=.0145, w=.62):
    def f(p):
        t = np.clip((y1 - p[:, 1]) / (y1 - y0), 0, 1.2); a = np.arctan2(p[:, 0], p[:, 2]); return smax((base(p) - out * t - amp * t * np.cos(n * a)) * .85, between(p, y0 + .006 * np.cos(n * a), y1), .01)
    return soft(solid(f, (-w, y0 - .04, -w), (w, y1 + .03, w), h, mat(m), lambda p: base(p) > -.004), 1)
def hem_(base, y0, y1, off, amp=.012, n=22, m='MAT_Frill'):
    def f(p): c = np.cos(n * np.arctan2(p[:, 0], p[:, 2])); return smax((base(p) - off - amp * c) * .85, between(p, y0 + .006 * c, y1), .009)
    return soft(solid(f, (-.62, y0 - .04, -.62), (.62, y1 + .03, .62), .013, mat(m), lambda p: base(p) > off - .03), 1)
def frillcuff(g, L, r=.026, amp=.01, m='MAT_Frill', n=9, wide=.022):
    def f(p):
        q = np.c_[np.abs(p[:, 0]), p[:, 1:]]; l = lateral(q); u = (q[:, 1] - SH[1]) * HAND[0] - (q[:, 0] - SH[0]) * HAND[1]; a = np.arctan2(p[:, 2], u); t = np.clip((l - L + wide) / (2 * wide), 0, 1)
        return smax((armf(p, g) - r * (.35 + .65 * t) - amp * t * np.cos(n * a)) * .85, np.abs(l - L) - wide, .009)
    return soft(solid(f, LO, HI, .0125, mat(m), outside), 1)
def frillneck(g, y=.452, out=.03, n=22, m='MAT_Frill', drop=.035): return ruffle(g, y - drop, y + .03, out, .009, n, m, .0125, .45)
def puff(p, L=.15, r=.045): q = np.c_[np.abs(p[:, 0]), p[:, 1:]]; l = lateral(q); return smax(armf(p, .02) - r * np.sqrt(np.clip(1 - ((l - L * .5) / (L * .62)) ** 2, 0, 1)) - .003 * np.cos(9 * np.arctan2(p[:, 2], p[:, 1] - .38)), l - L, .015)
def yawed(a, o, t): P, F, N, uv, m = a; c, s = math.cos(t), math.sin(t); R = np.array([[c, 0, -s], [0, 1, 0], [s, 0, c]]); return (P - o) @ R + o, F, N @ R, uv, m
def turned(a): P, F, N, uv, m = a; return P * [-1, 1, -1], F, N * [-1, 1, -1], uv, m
def outline(g, d, lo, hi, m, w=.0085, t=.009, h=.009): return raised(g, lambda p: np.abs(d(p)) - w, lo, hi, m, t, h, False)
def laceup(f, ys, w, m, r=.006): return [thread(f, [(-w, a), (w, b)], r, m, .006) for y in ys for a, b in ((y, y - .035), (y - .035, y))]

def make2(nm):
    slot, skirt, col = 'top', 0, {}
    if nm in ('gothic', 'peter', 'frillblouse', 'china', 'cafe'):
        g = wall(.034, .004, .205); L = {'gothic': .15, 'peter': .2, 'frillblouse': .2, 'china': .165, 'cafe': .15}[nm]; body_ = torso(.034, .205, .004)
        f = lambda p: smin(body_(p), puff(p, L, .03 if nm in ('peter', 'china') else .042), .035); parts = [cloth(f, h=.0175)]
        if nm != 'china': parts.append(frillcuff(.02, L + .012))
        if nm == 'gothic': parts += [frillneck(g), *raised_rows(g, .088, .215, .43), *[bead(g, 0, y, .0095, k=1.1) for y in (.27, .235)], *tie(g, .415, .52, 'MAT_ClothTrim', .058, .034, .015)]; col = {'Cloth': '#4d4855', 'ClothTrim': '#3e3a46', 'Button': '#efe7e6'}
        if nm == 'cafe':
            stripe = lambda p: np.maximum(np.abs((np.abs(p[:, 0]) + .012) % .036 - .018) - .0075, .02 - p[:, 2]); front = lambda p: np.maximum(np.abs(p[:, 0]) - .13, .03 - p[:, 2])
            parts[0:1] = two(parts[0], f, ('Print', lambda p: np.maximum(front(p), -stripe(p))), ('Tie', front)); parts += [neck(g, SHIRT_X, SHIRT_Y, 'MAT_Frill'), *tie(g, .418, .46, 'MAT_Tie', .08, .025, .014)]; col = {'Cloth': '#4d4855', 'ClothTrim': '#3e3a46', 'Print': '#fbf3ee', 'Tie': '#a5434d'}
        if nm == 'peter': parts += [neck(g, [0, .03, .2, .45, .62, .9, 1.6, 3.2], [.5, .465, .372, .372, .408, .415, .412, .412], 'MAT_Frill', .018), *[bead(g, 0, y, .0095, k=1.1) for y in (.3, .26, .225)], raised(g, strip(0, .02, .21, .4), (-.05, .17, .1), (.05, .43, .4), 'MAT_ClothTrim', .006, .0095)]; col = {'Cloth': '#4d4855', 'ClothTrim': '#413d49', 'Button': '#efe7e6'}
        if nm == 'frillblouse': parts += [frillneck(g), *raised_rows(g, .05, .215, .43, .017), *[bead(g, 0, y, .0095, k=1.1) for y in (.4, .345, .29, .235)]]; col = {'Cloth': WHITE, 'ClothTrim': '#e9dfda', 'Button': '#b9adb0'}
        if nm == 'china':
            diag = lambda p: np.where(p[:, 2] > 0, p[:, 1] - (.434 - .62 * np.clip(p[:, 0], 0, .2) - 4 * np.maximum(0, p[:, 0] - .1) ** 2), .5); seam = lambda p: np.maximum(np.abs(diag(p)) * .8 - .0085, np.maximum(-p[:, 0], p[:, 0] - .2))
            knot = lambda x, y, s: [bead(g, x, y, .0125, 'MAT_Tie', 1), *[raised(g, lambda p, d=d: np.abs(np.hypot((p[:, 0] - x - d * .03) / 1.5, p[:, 1] - y - d * s * .02) - .012) - .0045, (x - .08, y - .06, .05), (x + .08, y + .06, .42), 'MAT_Tie', .007, .0065) for d in (-1, 1)]]
            parts += [raised(g, seam, (-.03, .18, .02), (.24, .45, .42), 'MAT_Line1', .0085, .0085), neck(g, [0, .03, .06, 3.2], [.5, .475, .436, .436], 'MAT_ClothTrim', .015), band(g, .432, .0125, 'MAT_Line1'), band(g, .212, .0125, 'MAT_Line1'), ends(.022, L, .015, 'MAT_Line1'), *knot(0, .404, 0), *knot(.085, .364, .6)]; col = {'Cloth': '#4a4552', 'ClothTrim': '#3d3945', 'Line1': '#bb4450', 'Tie': '#e2bb6a'}
        if nm != 'china': parts.append(band(g, .213, .012))
        col['Frill'] = '#fbf4f0'
    if nm == 'corset':
        slot = 'outer'; g = wall(.052, .0, .16); up = lambda p: .335 + .02 * np.cos(2 * np.arctan2(p[:, 0], p[:, 2])) - .03 * np.exp(-(p[:, 0] / .05) ** 2) * (p[:, 2] > 0); f = lambda p: smax(column(p) - .05 + .012 * np.exp(-((p[:, 1] - .25) / .05) ** 2), np.maximum(.165 - p[:, 1], p[:, 1] - up(p)), .012); g = lambda p: column(p) - .05 + .012 * np.exp(-((p[:, 1] - .25) / .05) ** 2)
        parts = [cloth(f, h=.0165), *laceup(g, (.315, .265, .215), .034, 'MAT_Frill'), *[thread(g, [(s * x, .325), (s * x * .88, .25), (s * x, .18)], .0055, 'MAT_ClothTrim') for s in (-1, 1) for x in (.06, .13)], raised(g, lambda p: np.abs(p[:, 1] - up(p) + .008) - .008, (-.42, .28, -.42), (.42, .4, .42), 'MAT_Frill', .012, .0105, False), band(g, .172, .0095)]; col = {'Cloth': '#4d4855', 'ClothTrim': '#3a3642', 'Frill': '#fbf4f0'}
    if nm in ('cape', 'vampcape'):
        slot = 'outer'; v = nm == 'vampcape'; fl = lambda p: 1 - step01(.2, .46, p[:, 1]); fold = lambda p: .008 * fl(p) * np.cos(12 * np.arctan2(p[:, 0], p[:, 2])); g = lambda p: column(np.c_[p[:, 0], np.maximum(p[:, 1], .24), p[:, 2]]) - .062 - .085 * fl(p) - fold(p)
        gap = (lambda p: .1 + .5 * (.44 - p[:, 1])) if v else (lambda p: .02 + .35 * np.maximum(0, .42 - p[:, 1])); lo = lambda p: .07 if v else .27
        f = lambda p: smax(smin(np.abs(g(p)) - .013, smax(sleeve(p, .075, .16), -g(p) - .03, .02) if not v else np.full(len(p), 9.), .03), np.maximum(np.maximum(lo(p) - p[:, 1], p[:, 1] - .5), np.minimum(gap(p) - np.abs(p[:, 0]), p[:, 2] + .02) * .6), .012)
        rim = lambda p: np.where(p[:, 2] > 0, np.abs(np.abs(p[:, 0]) - gap(p) - .012) - .011, 1.); parts = two(cloth(f, h=.0175, lo=(-.56, .02, -.56), hi=(.56, .54, .5)), f, ('Line1', lambda p: np.minimum(np.maximum(rim(p), p[:, 1] - .45), p[:, 1] - lo(p) - .02)))
        if v: parts.append(neck(lambda p: column(p) - .075, [0, .3, .42, 3.2], [.5, .5, .42, .42], 'MAT_Line1', .016))
        else: parts += [neck(lambda p: column(p) - .07, [0, .06, .14, 3.2], [.5, .5, .43, .43], 'MAT_ClothTrim', .015), *tie(lambda p: column(p) - .08, .418, .55, 'MAT_Line1', .1)]
        col = {'Cloth': '#4c465c', 'ClothTrim': '#3e394b', 'Line1': '#b5404c' if v else '#efe4dd'}
    if nm == 'waistcoat':
        slot = 'outer'; g = wall(.056, .004, .165); v = lambda p: .1 * (p[:, 1] - .3) / .13; hole = lambda p: .02 - (np.hypot((p[:, 1] - .39) / 1.25, p[:, 2]) - .105)
        f0 = lambda p: smax(torso(.056, .165, .004)(p), np.where(np.abs(p[:, 0]) > .12, hole(p), -.1), .012); f = opened(f0, v, .012); lap = twin(lambda p: K.blob(p, K.rounded([(.002, .305), (.1, .43), (.13, .5), (.165, .5), (.15, .42), (.062, .335)], 1)))
        parts = [cloth(f, h=.0175), raised(g, lap, (-.2, .27, .05), (.2, .53, .42), 'MAT_ClothTrim', .011, .009), *[bead(g, x, y, .0105, k=1.1) for x in (-.03, .03) for y in (.27, .23, .19)], raised(g, twin(box(.13, .235, .03, .0065, .005)), (-.2, .2, .05), (.2, .27, .42), 'MAT_ClothTrim', .008, .008), band(g, .175, .0095)]; col = {'Cloth': '#4d4855', 'ClothTrim': '#3c3844', 'Button': '#d9c9a8'}
    if nm == 'tailcoat':
        slot = 'outer'; g = wall(.06, .012, .165); f1 = coat(.06, .165, .246, .012, .062); wd = lambda y: .035 + (y - .2) * .36
        cut = lambda p: smax(f1(p), np.where(p[:, 2] > 0, .165 + .22 * np.maximum(0, np.abs(p[:, 0]) - .06) - p[:, 1], -1), .01); tail_ = lambda p: smax(np.abs(column(np.c_[p[:, 0], np.maximum(p[:, 1], .17), p[:, 2]]) - .05 - .05 * (1 - step01(.03, .2, p[:, 1]))) - .014, np.maximum(np.maximum(.035 + .55 * np.maximum(0, np.abs(p[:, 0]) - .15) - p[:, 1], p[:, 1] - .23), np.maximum(np.maximum(p[:, 2] + .1, np.abs(p[:, 0]) - .235), .011 - np.abs(p[:, 0]))), .009)
        f = lambda p: np.minimum(opened(cut, lambda p: wd(p[:, 1]), .012)(p), np.where(p[:, 1] < .235, tail_(p), 9)); lap = twin(lambda p: K.blob(p, K.rounded([(.035, .205), (wd(.5), .5), (.215, .5), (.185, .425), (.15, .412), (.172, .372), (.12, .28)], 1)))
        parts = [cloth(f, h=.0165, lo=(-.56, 0, -.5)), raised(g, lap, (-.28, .17, .05), (.28, .54, .45), 'MAT_ClothTrim', .015, .0098), neck(g, [0, .3, .5, .9, 1.6, 3.2], [.5, .48, .44, .428, .425, .425]), ends(.06, .238, .013), *[bead(g, s * .1, y, .0105, k=1.1) for s in (-1, 1) for y in (.25, .215)], raised(g, box(.16, .31, .024, .013, .004), (.1, .27, .05), (.22, .36, .45), 'MAT_Frill', .0085, .008)]; col = {'Cloth': '#4a4653', 'ClothTrim': '#37333f', 'Button': '#d9c9a8', 'Frill': '#fbf4f0'}
    if nm in ('frillskirt', 'tierskirt', 'petticoat', 'asymskirt', 'highskirt'):
        slot, skirt = 'bottom', .8; R = {'frillskirt': .13, 'tierskirt': .15, 'petticoat': .125, 'asymskirt': .12, 'highskirt': .13}[nm]; lo = .14; g = skirt_(R); wave = lambda p: .009 * (1 - step01(.06, .2, p[:, 1])) * np.cos(13 * np.arctan2(p[:, 0], p[:, 2]))
        box_ = dict(lo=(-.6, -.03, -.56), hi=(.6, .42, .56)); waist = band(lambda p: column(p) - .018, .222, .012); col = {'Cloth': '#4d4855', 'ClothTrim': '#3e3a46', 'Frill': '#fbf4f0'}; shape = lambda lo_: (lambda p: smax((g(p) - wave(p)) * .9, np.maximum(lo_(p) - p[:, 1], p[:, 1] - .235), .012))
        if nm in ('frillskirt', 'highskirt'): parts = [cloth(shape(lambda p: lo), h=.0165, **box_), ruffle(lambda p: g(p) + .012, .097, .158, .016, .012, 26), band(lambda p: g(p) - wave(p), lo + .03, .007, 'MAT_Frill'), waist]
        if nm == 'highskirt': h_ = lambda p: column(p) - .046; parts += [cloth(lambda p: smax(h_(p), between(p, .2, .315), .012), h=.0165), band(h_, .312, .0125, 'MAT_Frill'), *[bead(h_, s * .045, y, .0105, 'MAT_Frill', 1.1) for s in (-1, 1) for y in (.285, .245)], *laceup(h_, (.295, .262), .028, 'MAT_ClothTrim', .005)]
        if nm == 'tierskirt': parts = [cloth(shape(lambda p: .14), h=.0175, **box_), *[x for y0, y1, o in ((.172, .215, .014), (.133, .18, .012), (.095, .142, .01)) for x in (ruffle(lambda p: g(p) - .012, y0, y1, o + .012, .012, 22, 'MAT_Cloth'), hem_(lambda p: g(p) - .012, y0 - .014, y0 + .01, o + .019))], waist]
        if nm == 'petticoat': parts = [cloth(shape(lambda p: .14), h=.0175, **box_), ruffle(g, .14, .19, .02, .013, 24, 'MAT_Cloth'), ruffle(g, .095, .152, .024, .015, 24, 'MAT_ClothTrim'), waist]; col = {'Cloth': '#fbf4f0', 'ClothTrim': '#efe5e1'}
        if nm == 'asymskirt':
            slant = lambda p: .142 + .11 * p[:, 0]; parts = [cloth(shape(slant), h=.0165, **box_), soft(solid(lambda p: smax((g(p) - .012 - .013 * np.cos(26 * np.arctan2(p[:, 0], p[:, 2]))) * .85, np.maximum(slant(p) - .036 - p[:, 1], p[:, 1] - slant(p) - .014), .01), (-.62, -.03, -.6), (.62, .3, .6), .0145, mat('MAT_Frill'), lambda p: g(p) > -.01), 1), waist]
    if nm in ('gloves', 'frillcuffs'):
        slot = 'hand'; g = wall(.0); hand_ = lambda p: smax(armf(p, .008), .175 - lateral(np.c_[np.abs(p[:, 0]), p[:, 1:]]), .01)
        parts = [cloth(hand_, h=.0135, lo=(-.6, .1, -.2), hi=(.6, .56, .2)), frillcuff(.01, .182, .014, .007, 'MAT_Frill', 9, .015)] if nm == 'gloves' else [frillcuff(.012, .215, .022, .011, 'MAT_Cloth', 9, .024), frillcuff(.012, .235, .014, .01, 'MAT_ClothTrim', 9, .02)]; col = {'Cloth': '#4d4855', 'ClothTrim': '#3e3a46', 'Frill': '#fbf4f0'} if nm == 'gloves' else {'Cloth': '#fbf4f0', 'ClothTrim': '#f3e9e4'}
    return slot, skirt, g, parts, col
def raised_rows(g, x, lo, hi, w=.014): return [soft(solid(lambda p, s=s: smax(np.abs(g(p) - .006) - .008, np.maximum(np.abs(p[:, 0] - s * x - .006 * np.cos(90 * p[:, 1])) - w, np.maximum(between(p, lo, hi), .02 - p[:, 2])), .007), (s * x - .05, lo - .03, .05), (s * x + .05, hi + .03, .42), .0095, mat('MAT_Frill'), lambda p: g(p) > -.008), 1) for s in (-1, 1)]

FORMAL, DRESSES = ['hskirt', 'officedress', 'evening', 'party', 'slim'], ('sailordress', 'officedress', 'evening', 'party', 'santadress', 'santagirl', 'xmasdress', 'treedress', 'belldress', 'angeldress')
def tiers(g, rows, m1='MAT_Cloth', m2='MAT_Frill'): return [x for i, (y0, y1, o) in enumerate(rows) for x in (ruffle(lambda p: g(p) - .012, y0, y1, o + .014, .014, 20, m1 if i % 2 == 0 or m1 == m2 else m2), hem_(lambda p: g(p) - .012, y0 - .013, y0 + .009, o + .022, .014, 20, m2 if i % 2 == 0 else m1))]
def make3(nm):
    slot, skirt = 'one', .8; box_ = dict(lo=(-.62, -.03, -.58), hi=(.62, .54, .58)); sk = lambda R, g0=.018: skirt_(R, .075, .235, g0); fold = lambda p, n, a: a * (1 - step01(.06, .2, p[:, 1])) * np.cos(n * np.arctan2(p[:, 0], p[:, 2]))
    if nm == 'hskirt':
        slot = 'bottom'; g = sk(.032, .02); parts = [cloth(lambda p: smax(g(p), between(p, .092, .232), .014), h=.0165, **box_), band(lambda p: column(p) - .022, .218, .012), band(g, .103, .008, 'MAT_Cloth'), turned(raised(lambda p: g(p * [1, 1, -1]), strip(0, .004, .095, .15), (-.03, .07, .1), (.03, .18, .5), 'MAT_ClothTrim', .006, .007))]; col = {'Cloth': '#4d4855', 'ClothTrim': '#3e3a46'}
    if nm == 'officedress':
        q = sk(.1, .02); wl = wall(.036, .004, .2); g = lambda p: np.where(p[:, 1] > .225, wl(p), np.minimum(wl(p), q(p))); f = lambda p: smin(coat(.036, .205, .19, .004, .04)(p), smax((q(p) - fold(p, 11, .008)) * .92, between(p, .105, .24), .014), .012)
        parts = [cloth(f, h=.0175, **box_), neck(wl, SHIRT_X, SHIRT_Y), *[bead(wl, 0, y, .0095, k=1.1) for y in (.35, .305, .26)], raised(wl, strip(0, .017, .235, .43), (-.05, .2, .1), (.05, .46, .4), 'MAT_ClothTrim', .005, .0095), solid(lambda p: np.hypot(wl(p) - .004, (p[:, 1] - .222) / 1.7) - .0115, (-.46, .17, -.46), (.46, .28, .46), .0105, mat('MAT_Line1')), solid(lambda p: np.maximum(np.abs(K_box(p, .222) + .006) - .006, np.abs(p[:, 2] - at(wl, 0, .222) - .006) - .016), (-.06, .17, .2), (.06, .28, .45), .0075, mat('MAT_Button')), ends(.04, .185, .014)]; col = {'Cloth': '#4d4a5c', 'ClothTrim': '#3d3a4b', 'Line1': '#38343f', 'Button': '#d9c9a8'}
    if nm == 'evening':
        wl = wall(.034, .004, .2); q = sk(.12); g = lambda p: np.where(p[:, 1] > .225, wl(p), np.minimum(wl(p), q(p))); up = lambda p: .345 - .028 * np.exp(-(p[:, 0] / .045) ** 2) * (p[:, 2] > 0)
        bod = lambda p: smax(column(p) - .032, np.maximum(.2 - p[:, 1], p[:, 1] - up(p)), .012); ax = lambda p: lateral(np.c_[np.abs(p[:, 0]), p[:, 1:]])
        parts = [cloth(bod, h=.0165), soft(solid(lambda p: smax(np.abs(wl(p) - .006) - .017 - .004 * np.cos(20 * np.arctan2(p[:, 0], p[:, 2])), np.maximum(up(p) - .042 - p[:, 1], p[:, 1] - up(p) - .012), .012), (-.44, .26, -.44), (.44, .4, .44), .0125, mat('MAT_ClothTrim'), lambda p: column(p) > .01), 1), cloth(lambda p: smax(armf(p, .022) - .004 * np.cos(9 * np.arctan2(p[:, 2], p[:, 1] - .38)), np.maximum(np.abs(ax(p) - .135) - .034, p[:, 1] - .385), .013), 'MAT_ClothTrim', .0125), cloth(lambda p: smax(q(p), between(p, .15, .235), .012), h=.0175, **box_), *tiers(q, ((.165, .222, .02), (.125, .178, .016), (.092, .138, .012)), 'MAT_Cloth', 'MAT_Line1'), band(wl, .222, .0115, 'MAT_ClothTrim'), *[bead(wl, 0, y, .0105, 'MAT_Button', 1.2) for y in (.285, .25)]]; col = {'Cloth': '#4a4458', 'ClothTrim': '#5b546c', 'Line1': '#a99cc0', 'Button': '#efe7f4'}
    if nm == 'party':
        wl = wall(.034, .004, .2); q = sk(.12); g = lambda p: np.where(p[:, 1] > .225, wl(p), np.minimum(wl(p), q(p))); body_ = torso(.034, .205, .004)
        parts = [cloth(lambda p: smin(body_(p), puff(p, .15, .045), .035), h=.0175), frillcuff(.02, .162), frillneck(wl), *raised_rows(wl, .08, .23, .43), *tie(wl, .41, .62, 'MAT_ClothTrim', .1, .035, .017), cloth(lambda p: smax(q(p), between(p, .15, .235), .012), h=.0175, **box_), *tiers(q, ((.165, .222, .02), (.125, .178, .016), (.092, .138, .012))), band(wl, .222, .012)]; col = {'Cloth': '#f7c0cb', 'ClothTrim': '#ee93a6', 'Frill': '#fffaf6'}
    if nm == 'slim':
        q = sk(.075, .026); wl = wall(.028); g = lambda p: np.where(p[:, 1] > .225, wl(p), np.minimum(wl(p), q(p))); up = lambda p: np.where(p[:, 2] > 0, .3 + .058 * np.clip(np.abs(p[:, 0]) / .09, 0, 1) ** 1.2 - .5 * np.maximum(0, np.abs(p[:, 0]) - .13), .285)
        up2 = lambda p: np.where(p[:, 2] > 0, up(p), .27) * step01(-.06, .1, p[:, 2]) + .27 * (1 - step01(-.06, .1, p[:, 2]))
        f = lambda p: smin(smax(column(p) - .028, np.maximum(.19 - p[:, 1], p[:, 1] - up2(p)), .012), smax((q(p) - fold(p, 7, .007)) * .93, between(p, .072, .232), .013), .02)
        parts = [cloth(f, h=.0165, **box_), raised(wl, lambda p: np.abs(p[:, 1] - up2(p) + .006) - .0075, (-.42, .24, -.42), (.42, .4, .42), 'MAT_ClothTrim', .01, .0095, False), *[thread(wl, [(s * .1, .35), (s * .112, .39), (s * .118, .43)], .0095, 'MAT_ClothTrim') for s in (-1, 1)], *[turned(thread(wl, [(s * .15, .265), (s * .06, .325), (-s * .035, .375), (-s * .11, .425)], .0095, 'MAT_ClothTrim')) for s in (-1, 1)]]; col = {'Cloth': '#6d2f45', 'ClothTrim': '#572336'}
    return slot, skirt, g, parts, col
PARTY_WEAR = ['onesie', 'gingersuit', 'snowsuit', 'santa', 'santadress', 'santagirl', 'xmasdress', 'furcape', 'treedress', 'giftbox', 'elf', 'nordic', 'belldress', 'angeldress']
WIDE_ONE = ['santadress', 'santagirl', 'xmasdress', 'treedress', 'belldress', 'angeldress']
def bumps(p, k=.005): return k * (np.sin(46 * p[:, 0] + 1) * np.sin(46 * p[:, 1]) * np.cos(46 * p[:, 2]) + .5 * np.sin(83 * p[:, 0]) * np.cos(83 * p[:, 2] + 83 * p[:, 1]))
def furry(f, lo, hi, m='MAT_Frill', h=.0125, keep=None): return soft(solid(lambda p: f(p) - bumps(p), lo, hi, h, mat(m), keep), 1)
def fur_ring(g, y, r=.023, w=.62): return furry(lambda p: np.hypot(g(p), (p[:, 1] - y) / 1.15) - r, (-w, y - .07, -w), (w, y + .07, w), keep=outside)
def fur_ends(g, L, r=.02): return furry(cuff(g, L, r), LO, HI, h=.0115, keep=outside)
def fur_strip(g, x, w, lo, hi): return furry(lambda p: smax(np.abs(g(p)) - .017, np.maximum(strip(x, w, lo, hi)(p), .02 - p[:, 2]), .012), (x - .07, lo - .04, .05), (x + .07, hi + .04, .5), h=.0105)
def buckle(g, y, m='MAT_Button', w=.04, h=.03): z = at(g, 0, y) + .016; return solid(lambda p: np.maximum(np.maximum(box(0, y, w, h, .008)(p), -box(0, y, w - .013, h - .013, .005)(p)), np.abs(p[:, 2] - z) - .013), (-.08, y - .06, z - .04), (.08, y + .06, z + .04), .0068, mat(m))
def belt_(g, y, m='MAT_Line1'): return solid(lambda p: np.hypot(np.maximum(np.abs(g(p) - .004) - .004, 0), np.maximum(np.abs(p[:, 1] - y) - .014, 0)) - .009, (-.6, y - .05, -.6), (.6, y + .05, .6), .0105, mat(m), outside)
def bell(o, r, m='MAT_Button', slit='MAT_Line1'):
    o = T(o); f = lambda p: smin(np.linalg.norm(p - o, axis=1) - r, np.hypot(np.linalg.norm(p - (o + [0, r * 1.12, 0]), axis=1), 0) - r * .3, .01); rim = lambda p: np.hypot(np.hypot(p[:, 0] - o[0], p[:, 2] - o[2]) - r, p[:, 1] - o[1]) - r * .13
    return [solid(lambda p: np.minimum(f(p), rim(p)), o - r * 1.4, o + r * 1.6, r / 7, mat(m)), solid(lambda p: np.minimum(np.linalg.norm(p - (o + [0, -r * .45, r * .87]), axis=1) - r * .2, cone(p, o + [0, -r * .5, r * .86], o + [0, -r * .95, r * .3], r * .08, r * .08)), o - r * 1.4, o + r * 1.4, r / 11, mat(slit))]
def make4(nm):
    slot, skirt = 'one', .8; box_ = dict(lo=(-.62, -.03, -.58), hi=(.62, .54, .58)); sk = lambda R, g0=.02: skirt_(R, .075, .235, g0); fold = lambda p, n, a: a * (1 - step01(.06, .2, p[:, 1])) * np.cos(n * np.arctan2(p[:, 0], p[:, 2])); RED, FUR = '#b03442', '#fffaf5'
    if nm in ('onesie', 'gingersuit', 'snowsuit'):
        skirt = 0; fat = .046 if nm == 'snowsuit' else .036; f = lambda p: smin(smax(smax(lower(p) - fat, between(p, -.02, .5), .024), -(np.hypot(p[:, 0] / .012, (p[:, 1] + .02) / .105) - 1) * .012, .03), armf(p, fat + .002), .045); g = lambda p: column(p) - fat; leg = lambda p: lower(p) - fat; parts = [cloth(f, h=.019, lo=(-.62, -.06, -.42), hi=(.62, .54, .42))]
        if nm == 'onesie': parts += [raised(g, lambda p: ell2(p, 0, .27, .18, .185), (-.26, .04, .05), (.26, .5, .45), 'MAT_Print', .009, .0095)]; col = {'Cloth': '#f3dcc0', 'ClothTrim': '#e6cba9', 'Print': '#fff8f0'}
        if nm == 'gingersuit':
            ice = lambda p: np.hypot(leg(p), p[:, 1] - .07 - .013 * np.cos(15 * np.arctan2(np.abs(p[:, 0]) - .13, p[:, 2]))) - .0105
            def arm_ice(p): q = np.c_[np.abs(p[:, 0]), p[:, 1:]]; a = np.arctan2(p[:, 2], (q[:, 1] - SH[1]) * HAND[0] - (q[:, 0] - SH[0]) * HAND[1]); return np.hypot(armf(p, fat + .002), lateral(q) - .225 - .012 * np.cos(9 * a)) - .0105
            parts += [solid(ice, (-.5, .02, -.45), (.5, .12, .45), .0095, mat('MAT_Frill'), outside), solid(arm_ice, LO, HI, .0095, mat('MAT_Frill'), outside), *[bead(g, 0, y, .021, k=.8) for y in (.3, .225)]]; col = {'Cloth': '#c17f45', 'ClothTrim': '#a96a35', 'Frill': '#fff6ea', 'Button': '#7a4a2c'}
        if nm == 'snowsuit': parts += [*[bead(g, 0, y, .022, k=.8) for y in (.33, .26, .19)]]; col = {'Cloth': '#fdfaf8', 'ClothTrim': '#e9e6ea', 'Button': '#ef8f4a'}
        return slot, skirt, g, parts, col
    if nm in ('santa', 'elf'):
        slot, skirt = 'top', 0; e = nm == 'elf'; lo = .125 if e else .15; fl = .034 if e else .018; g = wall(.042, fl, lo); f = coat(.042, lo, .235, fl); parts = [cloth(f, h=.019), belt_(g, .222), buckle(g, .222)]
        if e:
            zig = lambda p: .405 + .026 * np.abs(((ang2(p) * 9 / PI + .5) % 1) - .5) * 2; parts += [raised(g, lambda p: np.maximum(zig(p) - p[:, 1], p[:, 1] - .5), (-.42, .3, -.42), (.42, .55, .42), 'MAT_ClothTrim', .015, .0105, False), fur_strip(g, 0, .013, .245, .36), fur_ring(g, lo + .012, .018), fur_ends(.04, .232, .017), *[x for x in bell((0, .352, at(g, 0, .352) + .02), .022)]]; col = {'Cloth': '#4c7a52', 'ClothTrim': RED, 'Frill': FUR, 'Line1': '#4a4048', 'Button': '#f0c55c'}
        else: parts += [fur_ring(g, lo + .015), fur_ends(.04, .232), fur_strip(g, 0, .019, .17, .46), furry(lambda p: np.hypot(g(p) - .004, (p[:, 1] - .472) / 1.25) - .026, (-.45, .38, -.45), (.45, .54, .45), keep=outside)]; col = {'Cloth': RED, 'ClothTrim': '#8f2733', 'Frill': FUR, 'Line1': '#453d46', 'Button': '#f0c55c'}
        return slot, skirt, g, parts, col
    if nm == 'nordic':
        slot, skirt = 'top', 0; g = wall(.042, .008, .17); f = coat(.042, .17, .236, .008, .036); th = lambda p: np.arctan2(p[:, 0], p[:, 2]); tri = lambda p, n: np.abs(((th(p) * n / (2 * PI)) % 1) - .5) * 2; L_ = lambda p: lateral(np.c_[np.abs(p[:, 0]), p[:, 1:]])
        body_ = lambda p: np.where(armf(p) < .06, np.where(L_(p) > .06, 1, 0), 0)
        def motif(p):
            y = p[:, 1]; star_ = lambda y0, n: np.hypot((tri(p, n) - 0) * PI / n * .33, y - y0); x = tri(p, 13) * PI / 13 * .33
            snow = np.minimum(np.maximum(np.abs(x) - .0052, np.abs(y - .3) - .026), np.minimum(np.maximum(np.abs(.5 * x + .866 * (y - .3)) - .0052, np.hypot(x, y - .3) - .026), np.maximum(np.abs(.5 * x - .866 * (y - .3)) - .0052, np.hypot(x, y - .3) - .026)))
            d = np.min([np.abs(y - .355 - .014 * tri(p, 26)) - .0052, np.abs(y - .245 + .014 * tri(p, 26)) - .0052, np.abs(y - .215) - .0045, snow], 0); return np.maximum(d, L_(p) - .07)
        sl = lambda p: np.maximum(np.minimum(np.abs(L_(p) - .185) - .008, np.abs(L_(p) - .15) - .0045), .12 - L_(p))
        parts = [*two(cloth(f, h=.0165), f, ('Print', lambda p: np.minimum(motif(p), sl(p)))), ends(.034, .226, .018), band(g, .184, .021), band(g, .458, .017)]; col = {'Cloth': RED, 'ClothTrim': '#9c2c39', 'Print': '#fff6ec'}
        return slot, skirt, g, parts, col
    if nm == 'furcape':
        slot, skirt = 'outer', 0; fl = lambda p: 1 - step01(.2, .46, p[:, 1]); g = lambda p: column(np.c_[p[:, 0], np.maximum(p[:, 1], .24), p[:, 2]]) - .062 - .085 * fl(p); gap = lambda p: .02 + .35 * np.maximum(0, .42 - p[:, 1]); shell_ = lambda p: smin(np.abs(g(p)) - .013, smax(sleeve(p, .075, .16), -g(p) - .03, .02), .03)
        f = lambda p: smax(shell_(p), np.maximum(np.maximum(.25 - p[:, 1], p[:, 1] - .5), np.minimum(gap(p) - np.abs(p[:, 0]), p[:, 2] + .02) * .6), .012); out_ = lambda p: smin(g(p), sleeve(p, .075, .16), .03); cut = lambda p: np.minimum(gap(p) - np.abs(p[:, 0]), p[:, 2] + .02)
        parts = [cloth(f, h=.0165, lo=(-.56, .02, -.56), hi=(.56, .54, .5)), furry(lambda p: np.maximum(np.hypot(np.minimum(out_(p) + .008, 9), (p[:, 1] - .262) / 1.2) - .024, cut(p)), (-.6, .19, -.6), (.6, .34, .6), keep=lambda p: out_(p) > -.02), furry(lambda p: np.hypot(column(p) - .078, (p[:, 1] - .44) / 1.3) - .028, (-.48, .36, -.48), (.48, .53, .48)), *tie(lambda p: column(p) - .098, .415, .6, 'MAT_ClothTrim', .1)]; col = {'Cloth': RED, 'ClothTrim': '#8f2733', 'Frill': FUR, 'Line1': '#8f2733'}
        return slot, skirt, g, parts, col
    if nm == 'giftbox':
        bx = lambda p: np.linalg.norm(np.maximum(np.abs(p - [0, .232, 0]) - T([.325, .148, .3]) + .035, 0), axis=1) - .035; g = bx; lid = lambda p: np.linalg.norm(np.maximum(np.abs(p - [0, .355, 0]) - T([.345, .032, .32]) + .02, 0), axis=1) - .02; rb = lambda p: np.minimum(np.abs(p[:, 0]), np.where(np.abs(p[:, 0]) > .3, np.abs(p[:, 2]), 9)) - .036
        parts = [*two(solid(bx, (-.4, .04, -.4), (.4, .42, .4), .0165, mat('MAT_Cloth')), bx, ('Print', rb)), *two(solid(lid, (-.4, .28, -.4), (.4, .43, .4), .0145, mat('MAT_Cloth')), lid, ('Print', rb)), *tie(lid, .345, .9, 'MAT_Line1', .13, .045, .02), *[turned(x) for x in tie(lid, .345, .9, 'MAT_Line1', .13, .045, .02)]]; col = {'Cloth': RED, 'ClothTrim': '#8f2733', 'Print': '#f3cb68', 'Line1': '#d8505f'}
        return slot, skirt, g, parts, col
    wl = wall(.036, .004, .2); R = {'santadress': .11, 'santagirl': .11, 'xmasdress': .14, 'treedress': .13, 'belldress': .125, 'angeldress': .12}[nm]; q = sk(R); g = lambda p: np.where(p[:, 1] > .225, wl(p), np.minimum(wl(p), q(p))); lo = .1; amp, n = {'xmasdress': (.012, 12), 'angeldress': (.009, 13)}.get(nm, (.004, 11))
    ax = lambda p: lateral(np.c_[np.abs(p[:, 0]), p[:, 1:]]); q2 = lambda p: q(p) - fold(p, n, amp); skirt_f = lambda p, y0=lo: smax(q2(p) * .92, between(p, y0, .238), .013); sleeves = lambda L, gg=.036: (lambda p: smin(smax(column(p) - .036, between(p, .19, .5), .02), sleeve(p, gg, L), .04)); off = nm in ('santagirl', 'xmasdress')
    if off:
        up = lambda p: .36 - .012 * np.exp(-(p[:, 0] / .06) ** 2) * (p[:, 2] > 0); fur_neck = lambda p: np.hypot(smin(column(p) - .02, armf(p, .004), .04) - .012, (p[:, 1] - .356 + .1 * np.clip(np.abs(p[:, 0]) - .2, 0, .2)) / 1.35) - .027
        parts = [cloth(lambda p: smax(column(p) - .034, np.maximum(.19 - p[:, 1], p[:, 1] - up(p)), .012), h=.0165), cloth(lambda p: smax(smax(armf(p, .02), np.abs(ax(p) - .13) - .06, .013), p[:, 1] - .37, .01), 'MAT_Cloth', .0145), furry(lambda p: np.maximum(fur_neck(p), ax(p) - .17), (-.48, .24, -.46), (.48, .43, .46))]
        if nm == 'xmasdress': parts = parts[:1] + parts[2:] + [cloth(lambda p: smax(smax(armf(p, .024), np.abs(ax(p) - .14) - .075, .013), p[:, 1] - .37, .01), 'MAT_Cloth', .0145), *tie(wl, .33, .62, 'MAT_ClothTrim', .11, .035, .017)]
        else: parts += [fur_ends(.018, .19, .016)]
    else: parts = [cloth(sleeves(.225 if nm != 'angeldress' else .2, .036 if nm != 'angeldress' else .042), h=.0175)]
    parts.append(cloth(skirt_f, h=.0175, **box_)); col = {'Cloth': RED, 'ClothTrim': '#8f2733', 'Frill': FUR, 'Line1': '#453d46', 'Button': '#f0c55c'}
    if nm in ('santadress', 'santagirl'): parts += [fur_ring(q2, lo + .012, .024), belt_(wl, .228), buckle(wl, .228)]
    if nm == 'santadress': parts += [fur_ends(.034, .222), fur_strip(wl, 0, .019, .25, .46), furry(lambda p: np.hypot(wl(p) - .004, (p[:, 1] - .472) / 1.25) - .026, (-.45, .38, -.45), (.45, .54, .45), keep=outside)]
    if nm == 'xmasdress': parts += [band(wl, .23, .014, 'MAT_ClothTrim'), ruffle(lambda p: q(p) - .012, lo - .012, lo + .035, .026, .013, 20, 'MAT_Cloth')]; col['Line1'] = '#c94453'
    if nm == 'treedress':
        rows = ((.172, .232, .022), (.128, .19, .02), (.09, .145, .018)); parts += [x for y0, y1, o in rows for x in (ruffle(lambda p: q(p) - .012, y0, y1, o + .016, .012, 16, 'MAT_Cloth'), hem_(lambda p: q(p) - .012, y0 - .008, y0 + .008, o + .024, .012, 16, 'MAT_ClothTrim'))]
        orn = lambda y, o, k, s: [(lambda c: solid(lambda p: np.linalg.norm(p - c, axis=1) - .017, c - .03, c + .03, .0065, mat('MAT_Button' if (i + s) % 2 else 'MAT_Line1')))(np.array([math.sin(t), 0, math.cos(t)]) * r + [0, y, 0]) for i in range(k) for t in [(i + .5 * s) * 2 * PI / k] for r in [ray_(lambda p: q(p) - o, t, y)]]
        parts += orn(.195, .012, 11, 0) + orn(.15, .013, 12, 1) + orn(.108, .012, 13, 0) + [neck(wl, ROUND_X, ROUND_Y, 'MAT_Line1'), ends(.036, .222, .015, 'MAT_Line1'), *[bead(wl, x, y, .014, 'MAT_Button' if i % 2 else 'MAT_Line1', 1) for i, (x, y) in enumerate(((-.13, .29), (.13, .29), (-.06, .26), (.06, .26)))]]; col = {'Cloth': '#4c7a52', 'ClothTrim': '#6b9a62', 'Line1': '#c43f4c', 'Button': '#f3cb68'}
    if nm == 'belldress': parts += [fur_ring(q2, lo + .01, .026), neck(wl, ROUND_X, [y - .045 for y in ROUND_Y], 'MAT_Line1', .016), belt_(wl, .232, 'MAT_Line1'), fur_ends(.034, .222, .018), *tie(wl, .405, .62, 'MAT_ClothTrim', .1, .035, .017), *bell((0, .332, at(wl, 0, .332) + .045), .034)]; col = {'Cloth': '#f3c659', 'ClothTrim': '#c43f4c', 'Frill': FUR, 'Line1': '#8c5340', 'Button': '#ffd873'}
    if nm == 'angeldress': parts += [neck(wl, ROUND_X, ROUND_Y, 'MAT_Frill'), band(wl, .232, .013, 'MAT_Button'), band(q2, lo + .012, .0095, 'MAT_Button'), ends(.042, .196, .011, 'MAT_Button'), *tie(wl, .412, .5, 'MAT_Button', .09, .03, .013)]; col = {'Cloth': '#fdf9f6', 'ClothTrim': '#efe6e2', 'Frill': FUR, 'Button': '#eec66a'}
    return slot, skirt, g, parts, col
def ray_(f, t, y):
    r = np.linspace(.1, .6, 500); p = np.c_[r * math.sin(t), np.full(500, y), r * math.cos(t)]; return r[np.nonzero(f(p) > 0)[0][0]]
def K_box(p, y): return box(0, y, .032, .026)(p)

def make(nm):
    rig = new_rig('bear'); mat('MAT_Cloth'); mat('MAT_ClothTrim'); skirt = 0; col = {}; slot = 'top'
    def w(p):
        if slot == 'bottom' or nm in ('vest', 'corset', 'waistcoat', 'cape', 'vampcape', 'slim', 'giftbox', 'furcape', 'tacvest', 'basket', 'cheer', 'swimsuit', 'melon', 'tutu', 'ballgown', 'mermaid', 'princess', 'minigown'): return body_w(K.skin(p), skirt, lambda _: np.full(len(p), -1.))
        p = p - np.c_[0 * p[:, 1], .05 * (1 - step01(.15, .27, p[:, 1])), 0 * p[:, 1]] if nm in DRESSES else p; q = K.skin(p); wide = np.minimum(K.flare(p), g(p)) if nm in DRESSES else g(p); t = step01(.2, .31, p[:, 1]); m = np.c_[np.abs(q[:, 0]), q[:, 1:]]; cuff = step01(.09, .15, lateral(m)) * (1 - step01(.05, .09, armf(m))); wide = wide * (1 - cuff) + .1 * cuff; q = q.copy(); q[:, 1] = q[:, 1] * (1 - cuff) + np.maximum(q[:, 1], .23) * cuff; low = np.concatenate([np.full(len(x[0]), x[0][:, 1].max() < .262) for x in parts]); q[:, 1] = np.where((nm in DRESSES or nm in ('santa', 'elf')) & low, np.minimum(q[:, 1], .15), q[:, 1]); return body_w(q, skirt, lambda _: wide * (1 - t) + column(q) * t)
    if nm == 'hoodie':
        f = lambda p: smin(coat(.036, .165, .238)(p), smin(ellipsoid(p, (0, .465, -.17), (.27, .085, .15)), ellipsoid(p, (0, .43, -.255), (.15, .09, .085)), .05), .05); g = wall(.036)
        pocket = lambda p: np.maximum(np.abs(p[:, 0]) - .12 - .35 * np.minimum(0, .24 - p[:, 1]), between(p, .195, .295))
        parts = [cloth(f, h=.022, lo=(-.56, .02, -.46), hi=(.56, .62, .42)), raised(g, pocket, (-.2, .16, .1), (.2, .33, .4), 'MAT_ClothTrim'), ends(.034, .23, .016), band(g, .175, .016), *[thread(g, [(s * .05, .44), (s * .055, .39), (s * .05, .33)], .0085, 'MAT_Print', .008) for s in (-1, 1)]]; col = {'Cloth': '#b9b6c0', 'ClothTrim': '#a8a4b0', 'Print': WHITE}
    if nm == 'sweat':
        g = wall(.036, .012, .17); parts = [cloth(coat(.036, .17, .238, .012)), ends(.034, .23, .015), band(g, .18, .016), band(g, .463, .012), *bear_print(g)]; col = {'Cloth': '#f3dfc0', 'ClothTrim': '#e8d0ab', 'Print': '#fff6ea', 'Ink': INK}
    if nm == 'knit':
        g = wall(.042, .008, .17); parts = [cloth(coat(.042, .17, .236, .008, .036)), ends(.034, .226, .018), band(g, .184, .021), band(g, .458, .017)]; col = {'Cloth': '#f1ddc0', 'ClothTrim': '#e6cda9'}
    if nm == 'over':
        g = wall(.046, .04, .125); parts = [cloth(coat(.046, .125, .262, .04, .046)), ends(.044, .252, .016), band(g, .14, .018), band(g, .458, .014)]; col = {'Cloth': '#e6dcdf', 'ClothTrim': '#d6c9ce'}
    if nm in ('shirt', 'blouse', 'shirtroll'):
        s = nm != 'blouse'; roll = nm == 'shirtroll'; g = wall(.032, .012, .175); f = coat(.032, .175, .135 if roll else .235 if s else .222, .012, .032 if s else .04)
        parts = [cloth(f), neck(g, SHIRT_X if s else ROUND_X, SHIRT_Y if s else ROUND_Y), raised(g, strip(0, .02, .18, .43), (-.05, .15, .1), (.05, .46, .4), 'MAT_Cloth', .006, .0095), *([cloth(lambda p: smax(np.abs(armf(p, .043)) - .013, np.abs(lateral(np.c_[np.abs(p[:, 0]), p[:, 1:]]) - y) - w, .01), m, .0105) for y, w, m in ((.128, .024, 'MAT_Cloth'),)] + [ends(.05, .106, .0065)] if roll else [ends(.03 if s else .037, .228 if s else .215, .013, 'MAT_Cloth')])]
        parts += [bead(g, 0, y, .0095, k=1.1) for y in ((.345, .285, .225) if s else (.265, .21))]
        if not s: parts += tie(g, .418, .5, 'MAT_Tie', .115)
        col = {'Cloth': WHITE, 'ClothTrim': '#e9dfda', 'Button': '#b9adb0', 'Tie': '#4f4a63'}
    if nm == 'track':
        g = wall(.036, .01, .17); f = coat(.036, .17, .238, .01)
        line = lambda p: np.where((np.abs(p[:, 0]) > .13) & (p[:, 1] > .3), np.minimum(np.abs(p[:, 2] + .026), np.abs(p[:, 2] - .026)) - .0095, .05)
        parts = [*two(cloth(f), f, ('ClothTrim', lambda p: np.maximum(np.maximum(line(p), .36 - p[:, 1]), lateral(np.c_[np.abs(p[:, 0]), p[:, 1:]]) - .2))), neck(g, STAND_X, STAND_Y, 'MAT_Cloth'), raised(g, strip(0, .012, .175, .5), (-.04, .14, .1), (.04, .54, .4), 'MAT_ClothTrim', .009, .009), band(g, .18, .011), ends(.034, .23, .014, 'MAT_Cloth'), raised(g, box(.13, .325, .036, .012, .006), (.07, .28, .1), (.19, .37, .4), 'MAT_ClothTrim', .007, .007)]; col = {'Cloth': '#4c4a57', 'ClothTrim': WHITE}
    if nm == 'jersey':
        g = wall(.036, .01, .205); f = coat(.036, .205, .225, .01); hrt = K.rounded([(0, -.032), (.036, .002), (.034, .024), (.017, .032), (0, .018), (-.017, .032), (-.034, .024), (-.036, .002)], 2); q = lambda p: p[:, :2] - [.125, .315]; z = at(g, 0, .372)
        def line(p): x = np.abs(p[:, 0]); u = (p[:, 1] - SH[1]) * HAND[0] - (x - SH[0]) * HAND[1]; t = np.arctan2(p[:, 2], u); return np.where(x > .13, np.minimum(np.abs(t - .62), np.abs(t - 1.02)) * .12 - .0125, .05)
        parts = [*two(cloth(f), f, ('ClothTrim', lambda p: np.maximum(line(p), lateral(np.c_[np.abs(p[:, 0]), p[:, 1:]]) - .19))), neck(g, STAND_X, STAND_Y, 'MAT_Cloth', .02), raised(g, strip(0, .0095, .21, .5), (-.04, .17, .1), (.04, .54, .4), 'MAT_ClothTrim', .009, .0085), solid(lambda p: np.hypot(np.hypot(p[:, 0], p[:, 1] - .36) - .024, p[:, 2] - z - .018) - .007, (-.05, .3, z - .03), (.05, .42, z + .06), .0065, mat('MAT_ClothTrim')), outline(g, lambda p: K.blob(q(p), hrt), (.06, .25, .1), (.19, .38, .42), 'MAT_ClothTrim', .0055, .007, .0065), band(g, .213, .012, 'MAT_Cloth'), ends(.034, .215, .015, 'MAT_Cloth')]; col = {'Cloth': '#5a4566', 'ClothTrim': '#ecdff5'}
    if nm == 'zipup':
        g = wall(.036, .01, .17); f = coat(.036, .17, .238, .01)
        rag = lambda p: np.maximum(.115 + .55 * (.45 - p[:, 1]) - np.abs(p[:, 0]), .06 - lateral(np.c_[np.abs(p[:, 0]), p[:, 1:]]) - .09)
        parts = [*two(cloth(f), f, ('ClothTrim', rag)), neck(g, SHIRT_X, [v + (.012 if v < .45 else 0) for v in SHIRT_Y], 'MAT_ClothTrim'), raised(g, strip(0, .007, .175, .5), (-.03, .14, .1), (.03, .54, .4), 'MAT_Zip', .008, .008), raised(g, box(0, .36, .009, .022, .006), (-.03, .32, .1), (.03, .4, .42), 'MAT_Zip', .015, .007), band(g, .18, .014, 'MAT_Cloth'), ends(.034, .23, .014)]; col = {'Cloth': '#efe4dc', 'ClothTrim': '#56525f', 'Zip': '#a79fa8'}
    if nm in ('trackopen', 'zipopen'):
        slot = 'outer'; t = nm == 'trackopen'; g = wall(.061, .012, .165); w_ = lambda p: .075 + .03 * step01(.36, .47, p[:, 1]) + .022 * step01(.3, .17, p[:, 1]); f = opened(coat(.061, .165, .246, .012, .063), w_, .014); front = lambda p: np.where(p[:, 2] > 0, w_(p) - np.abs(p[:, 0]), -9.)
        line = lambda p: np.maximum(np.maximum(np.where((np.abs(p[:, 0]) > .13) & (p[:, 1] > .3), np.minimum(np.abs(p[:, 2] + .026), np.abs(p[:, 2] - .026)) - .0095, .05), .36 - p[:, 1]), lateral(np.c_[np.abs(p[:, 0]), p[:, 1:]]) - .215)
        rag = lambda p: np.maximum(.115 + .55 * (.45 - p[:, 1]) - np.abs(p[:, 0]), .06 - lateral(np.c_[np.abs(p[:, 0]), p[:, 1:]]) - .09)
        zip_ = raised(g, lambda p: np.maximum(np.abs(np.abs(p[:, 0]) - w_(p) - .01) - .0075, between(p, .178, .47)), (-.2, .13, .05), (.2, .54, .46), 'MAT_ClothTrim' if t else 'MAT_Zip', .01, .0088)
        hem = raised(g, lambda p: np.maximum(np.abs(p[:, 1] - .18) - .016, front(p)), (-.42, .13, -.42), (.42, .23, .45), 'MAT_Cloth', .013, .0125, False)
        parts = [*two(cloth(f), f, ('ClothTrim', line if t else rag)), neck(g, [0, .27, .36, 3.2], [.5, .5, .434, .434], 'MAT_Cloth' if t else 'MAT_ClothTrim', .019), zip_, hem, ends(.061, .238, .015, 'MAT_Cloth' if t else 'MAT_ClothTrim')]
        if t: parts.append(raised(g, box(.165, .325, .03, .011, .006), (.1, .28, .05), (.23, .37, .42), 'MAT_ClothTrim', .007, .007))
        col = {'Cloth': '#4c4a57', 'ClothTrim': WHITE} if t else {'Cloth': '#efe4dc', 'ClothTrim': '#56525f', 'Zip': '#a79fa8'}
    if nm == 'cardigan':
        slot = 'outer'; g = wall(.062, .012, .16); w_ = lambda p: .085 - .02 * step01(.3, .15, p[:, 1]); f = opened(coat(.062, .16, .246, .012, .064), w_); inner = lambda p: np.abs(np.abs(p[:, 0]) - w_(p) - .016) - .013
        parts = [cloth(f), raised(g, lambda p: np.maximum(inner(p), between(p, .165, .5)), (-.16, .13, .05), (.16, .54, .45), 'MAT_ClothTrim', .01, .0105), ends(.062, .238, .016), *[bead(g, .097, y, .012, k=1.2) for y in (.37, .3, .23)]]; col = {'Cloth': '#a797a6', 'ClothTrim': '#988697', 'Button': '#f2e6e4'}
    if nm == 'vest':
        slot = 'outer'; g = wall(.058, .006, .165); v = lambda p: .115 * (p[:, 1] - .315) / .135
        hole = lambda p: .02 - (np.hypot((p[:, 1] - .39) / 1.25, p[:, 2]) - .1)
        f0 = lambda p: smax(torso(.058, .165, .006)(p), np.where(np.abs(p[:, 0]) > .12, hole(p), -.1), .012); f = opened(f0, v, .012)
        edge = lambda a, b: (lambda p: np.where(p[:, 2] > 0, np.maximum(a - (np.abs(p[:, 0]) - v(p)) * .76, (np.abs(p[:, 0]) - v(p)) * .76 - b), np.maximum(.445 - a - p[:, 1], p[:, 1] - .445 + b)))
        parts = [*two(cloth(f, h=.018), f, ('Line1', edge(.013, .025)), ('Line2', edge(.036, .046))), band(g, .178, .018)]; col = {'Cloth': '#ecd3b3', 'ClothTrim': '#dfc29d', 'Line1': '#4c4a63', 'Line2': '#c5505a'}
    if nm == 'bolero':
        slot = 'outer'; g = wall(.06, .02, .215); w_ = lambda p: .012 + .24 * np.maximum(0, (.37 - p[:, 1]) / .155) ** 2.2; f = opened(coat(.06, .215, .225, .02, .06), w_, .02, .5)
        parts = [cloth(f), neck(g, ROUND_X, ROUND_Y), *tie(g, .415, .6, 'MAT_Tie', .1), ends(.058, .217, .013, 'MAT_Cloth')]; col = {'Cloth': '#565260', 'ClothTrim': '#474350', 'Tie': '#d9b5bd'}
    if nm in ('coat', 'trench'):
        slot = 'outer'; t = nm == 'trench'; g = wall(.062, .035, .09); f = opened(coat(.062, .09, .25, .035, .066), lambda p: np.where(p[:, 1] > .27, (p[:, 1] - .27) * .42, -.01), .012)
        parts = [cloth(f), lapel(g, 'MAT_ClothTrim', .03 if t else .035, .17 if t else .155, .26), neck(g, [0, .3, .42, .8, 1.6, 3.2], [.5, .48, .435, .415, .415, .415]), raised(g, strip(0, .004, .095, .265), (-.03, .065, .1), (.03, .3, .45), 'MAT_ClothTrim', .005, .007), raised(g, twin(box(.15, .19 if not t else .135, .042, .011)), (-.23, .09, .05), (.23, .23, .45), 'MAT_ClothTrim', .009, .0085), ends(.064, .24, .013)]
        parts += [bead(g, x, y, .0125, k=1.1) for x in ((-.055, .055) if t else (.03,)) for y in ((.245, .14) if t else (.235, .165))]
        if t: parts += [band(g, .195, .018), raised(g, lambda p: np.abs(box(0, .195, .032, .026)(p) + .006) - .006, (-.07, .14, .1), (.07, .25, .46), 'MAT_Button', .022, .008)]
        col = {'Cloth': '#d2b697' if t else '#7d737d', 'ClothTrim': '#b8997a' if t else '#655c67', 'Button': '#6d5648' if t else '#453f48'}
    if nm == 'padding':
        slot = 'outer'; bump = lambda p: .014 * np.abs(np.sin(PI * (p[:, 1] - .135) / .0755)) ** .6
        def f(p):
            q = np.c_[np.abs(p[:, 0]), p[:, 1:]]; s = smax(armf(p, .062) - .014 * np.abs(np.sin(PI * (lateral(q) + .03) / .075)) ** .6, lateral(q) - .246, .03); return smin(smax(column(p) - .056 - bump(p), between(p, .135, .5), .035), s, .025)
        g = lambda p: column(p) - .056 - bump(p); parts = [cloth(f, h=.018), neck(wall(.06), [0, 3.2], [.43, .43], t=.024), raised(g, strip(0, .009, .145, .5), (-.04, .11, .1), (.04, .54, .46), 'MAT_ClothTrim', .009, .008), ends(.06, .238, .013)]; col = {'Cloth': '#f0e4e3', 'ClothTrim': '#c9b7ba'}
    if nm in ('bomber', 'rider', 'fleece'):
        slot = 'outer'; g = wall(.062, .012, .165); f0 = coat(.062, .165, .246, .012, .064)
        if nm == 'bomber': parts = [cloth(f0), neck(g, [0, 3.2], [.435, .435], 'MAT_ClothTrim', .017), band(g, .18, .023), ends(.06, .235, .022), raised(g, strip(0, .007, .19, .5), (-.03, .11, .1), (.03, .54, .46), 'MAT_Zip', .009, .008), raised(g, twin(lambda p: seg2(np.abs(p[:, 0]), p[:, 1], (.13, .22), (.165, .285), .008, .008)), (-.2, .19, .05), (.2, .31, .45), 'MAT_ClothTrim', .007, .0075)]; col = {'Cloth': '#5b5867', 'ClothTrim': '#45424f', 'Zip': METAL}
        if nm == 'rider':
            f = opened(f0, lambda p: np.where(p[:, 1] > .3, (p[:, 1] - .3) * .5, -.01), .012); zipl = lambda p: np.maximum(np.abs(p[:, 0] - .045) - .007, between(p, .175, .3))
            parts = [cloth(f), lapel(g, 'MAT_ClothTrim', .03, .175, .285), neck(g, [0, .3, .42, .8, 1.6, 3.2], [.5, .48, .435, .418, .418, .418]), raised(g, zipl, (-.0, .11, .1), (.09, .33, .46), 'MAT_Zip', .009, .008), raised(g, twin(lambda p: seg2(np.abs(p[:, 0]), p[:, 1], (.125, .225), (.18, .26), .0065, .0065)), (-.22, .17, .05), (.22, .3, .45), 'MAT_Zip', .007, .0075), band(g, .185, .017), raised(g, lambda p: np.abs(box(0, .185, .03, .023)(p) + .005) - .006, (-.07, .13, .1), (.07, .24, .46), 'MAT_Zip', .021, .008), ends(.062, .238, .012), *[bead(g, s * .15, .385, .009, 'MAT_Zip') for s in (-1, 1)]]; col = {'Cloth': '#4a4650', 'ClothTrim': '#3b3841', 'Zip': '#cfcad2'}
        if nm == 'fleece': parts = [cloth(f0), neck(g, [0, 3.2], [.43, .43], 'MAT_Cloth', .021), raised(g, strip(0, .008, .17, .5), (-.03, .11, .1), (.03, .54, .46), 'MAT_ClothTrim', .009, .008), raised(g, twin(lambda p: seg2(np.abs(p[:, 0]), p[:, 1], (.115, .21), (.15, .28), .0075, .0075)), (-.2, .18, .05), (.2, .31, .45), 'MAT_ClothTrim', .007, .0075), band(g, .175, .014), ends(.062, .238, .014)]; col = {'Cloth': '#f2dfbf', 'ClothTrim': '#cfae85'}
    if nm in ('pants', 'trackpants'):
        slot = 'bottom'; f = lambda p: smax(lower(p) - .017, between(p, .026, .2), .02); g = lambda p: lower(p) - .017; parts = [cloth(f, h=.018), band(g, .19, .012), band(g, .036, .011, 'MAT_Cloth')]; col = {'Cloth': '#5d5a6a', 'ClothTrim': '#4a4755'}
        if nm == 'trackpants': line = lambda p: np.where(np.abs(p[:, 0]) > .15, np.minimum(np.abs(p[:, 2] + .026), np.abs(p[:, 2] - .026)) - .0095, .05); parts = [*two(parts[0], f, ('ClothTrim', line)), band(g, .19, .012), band(g, .036, .011, 'MAT_Cloth')]; col = {'Cloth': '#4c4a57', 'ClothTrim': WHITE}
    if nm in ('skirt', 'pleats', 'longskirt', 'miniskirt', 'jerseyskirt'):
        slot = 'bottom'; skirt = .8; n, am, lo, R = {'skirt': (0, 0, .12, .085), 'pleats': (18, .02, .108, .105), 'longskirt': (13, .02, .065, .11), 'miniskirt': (18, .02, .13, .1), 'jerseyskirt': (18, .02, .105, .11)}[nm]
        def g(p): a = np.arctan2(p[:, 0], p[:, 2]); t = 1 - step01(lo - .045, .2, p[:, 1]); saw = np.abs(((a * n / (2 * PI)) % 1) * 2 - 1) if n else 0; return np.maximum(column(np.c_[p[:, 0], np.maximum(p[:, 1], .17), p[:, 2]]) - .016 - R * t * .85 - am * t * (2 * saw - 1), -9)
        f = lambda p: smax(g(p), between(p, lo, .22), .016); c = cloth(f, h=.0155 if n else .0175, lo=(-.58, -.03, -.54), hi=(.58, .3, .54))
        if nm in ('pleats', 'miniskirt'): c = two(c, f, ('ClothTrim', lambda p: np.maximum(np.abs(((np.arctan2(p[:, 0], p[:, 2]) * n / (2 * PI) + .5) % 1) - .5) * 2 * PI / n * .4 - .008, p[:, 1] - .19)))
        if nm == 'jerseyskirt': c = two(c, f, ('Frill', lambda p: np.abs(p[:, 1] - lo - .027) - .008))
        parts = [*(c if nm in ('pleats', 'miniskirt', 'jerseyskirt') else [c]), band(lambda p: column(p) - .016, .205, .012)]
        if nm == 'skirt': parts.append(band(g, lo + .012, .01))
        col = {'Cloth': '#54566f', 'ClothTrim': '#45475e'}
        if nm == 'jerseyskirt': col = {'Cloth': '#5a4566', 'ClothTrim': '#4c3a57', 'Frill': '#ecdff5'}
    if nm == 'overalls':
        slot = 'bottom'; g = lambda p: lower(p) - .054 * step01(.1, .2, p[:, 1]) - .02
        edge = lambda p: bend(ang2(p), [0, .5, .62, .95, 1.6, 2.2, 2.7, 3.2], [.355, .355, .33, .23, .205, .25, .33, .34])
        f = lambda p: smax(g(p), np.maximum(.028 - p[:, 1], (p[:, 1] - edge(p)) * .8), .016); h_ = lambda p: column(p) - .05
        strap = lambda p: np.maximum(np.abs(np.abs(p[:, 0]) - .115) - .02, .31 - p[:, 1])
        parts = [cloth(f, h=.018, hi=(.56, .54, .42)), raised(h_, strap, (-.2, .27, -.4), (.2, .55, .42), 'MAT_Cloth', .012, .012, False), raised(lambda p: g(p) - .002, box(0, .265, .07, .042, .02), (-.12, .19, .1), (.12, .33, .46), 'MAT_ClothTrim', .009, .0095), *[bead(lambda p: column(p) - .076, s * .115, .335, .016, k=.8) for s in (-1, 1)]]; col = {'Cloth': '#5e6a86', 'ClothTrim': '#4f5a75', 'Button': '#f1e3c4'}
    if nm == 'jumpsuit':
        slot = 'one'; f = lambda p: smin(smax(lower(p) - .03, between(p, .028, .5), .02), sleeve(p, .034, .235), .045); g = lambda p: column(p) - .03
        parts = [cloth(f), neck(g, SHIRT_X, SHIRT_Y), raised(g, strip(0, .006, .1, .5), (-.03, .07, .1), (.03, .54, .4), 'MAT_ClothTrim', .007, .0075), raised(g, twin(box(.115, .32, .04, .03, .01)), (-.2, .26, .05), (.2, .38, .4), 'MAT_ClothTrim', .007, .0085), band(g, .2, .013), raised(g, box(0, .2, .02, .018, .006), (-.05, .15, .1), (.05, .25, .42), 'MAT_Button', .017, .008), ends(.032, .228, .013), *[bead(lambda p: g(p) - .008, s * .115, .337, .0085) for s in (-1, 1)]]; col = {'Cloth': '#76727f', 'ClothTrim': '#625e6b', 'Button': METAL}
    if nm == 'sailordress':
        slot = 'one'; skirt = .8; f = lambda p: smin(smax(smin(K.flare(p), column(p) - .024, .03), between(p, .125, .5), .02), sleeve(p, .038, .2), .04); g = wall(.026)
        X, Y = [0, .04, .32, .5, .75, 1.3, 2.2, 2.55, 3.2], [.312, .32, .354, .365, .385, .385, .37, .345, .345]; line = lambda p: np.abs(p[:, 1] - bend(ang2(p), X, Y) - .02) - .006
        V = Vee(.362, .075); c = neck(g, X, Y, 'MAT_ClothTrim', .015, cut=V.open); parts = [cloth(V.cut(f), h=.018, lo=(-.56, .02, -.45), hi=(.56, .54, .45)), *paint((*c[:4], mat('MAT_ClothTrim')), lambda p: np.abs(g(p)) - .015, [(mat('MAT_Print'), line)]), *tie(g, .39, .8, 'MAT_ClothTrim', .13, .04, .026), solid(ring(K.flare, .135, .013), (-.6, .07, -.6), (.6, .2, .6), .013, mat('MAT_Cloth'), outside), ends(.036, .193, .012, 'MAT_ClothTrim')]; col = {'Cloth': '#efe6e8', 'ClothTrim': '#56608c', 'Print': WHITE}
    if nm in PARTY_WEAR: slot, skirt, g, parts, col = make4(nm)
    if nm in FORMAL: slot, skirt, g, parts, col = make3(nm)
    if nm in LACE: slot, skirt, g, parts, col = make2(nm)
    if nm == 'sailor':
        g = wall(.036, .014, .17); f = coat(.036, .17, .236, .014)
        X, Y = [0, .04, .32, .5, .75, 1.3, 2.2, 2.55, 3.2], [.31, .318, .352, .365, .385, .385, .36, .335, .335]; line = lambda p: np.abs(p[:, 1] - bend(ang2(p), X, Y) - .021) - .0062
        V = Vee(.362, .075); c = neck(g, X, Y, 'MAT_ClothTrim', .015, cut=V.open); cuff_ = lambda p: np.abs(lateral(np.c_[np.abs(p[:, 0]), p[:, 1:]]) - .2) - .006
        parts = [cloth(V.cut(f), h=.0175), *paint((*c[:4], mat('MAT_ClothTrim')), lambda p: np.abs(g(p)) - .015, [(mat('MAT_Print'), line)]), band(g, .18, .012, 'MAT_Cloth'), ends(.035, .228, .016)]; col = {'Cloth': '#fbf5f0', 'ClothTrim': '#47527a', 'Print': WHITE}
    if nm == 'sailorcollar':
        slot = 'outer'; g = wall(.082, .012, .16)
        X, Y = [0, .04, .32, .5, .75, 1.3, 2.2, 2.55, 3.2], [.31, .318, .35, .362, .385, .385, .36, .335, .335]; line = lambda p: np.abs(p[:, 1] - bend(ang2(p), X, Y) - .021) - .0062
        V = Vee(.362, .075); c = neck(g, X, Y, 'MAT_ClothTrim', .015, cut=V.open); parts = [*paint((*c[:4], mat('MAT_ClothTrim')), lambda p: np.abs(g(p)) - .015, [(mat('MAT_Print'), line)]), solid(lambda p: ellipsoid(p, (0, .3, 0), (.03, .03, .03)), (-.05, .25, -.05), (.05, .35, .05), .02, mat('MAT_Cloth'))]; col = {'Cloth': '#fbf5f0', 'ClothTrim': '#47527a', 'Print': WHITE}
    if nm in ('blazer', 'suit', 'gakuran', 'gakuranopen', 'vneck'):
        slot = 'outer'; g = wall(.06, .014, .165); f0 = coat(.06, .165, .246, .014, .062)
        if nm in ('blazer', 'suit'):
            wd = lambda y: (y - .225) * .4; f = opened(f0, lambda p: np.where(p[:, 1] > .225, wd(p[:, 1]), -.01), .01); lap = twin(lambda p: K.blob(p, K.rounded([(.004, .235), (wd(.5), .5), (.2, .5), (.18, .425), (.142, .412), (.166, .372), (.12, .3)], 1)))
            parts = [cloth(f), raised(g, lap, (-.27, .19, .05), (.27, .54, .45), 'MAT_ClothTrim', .015, .0098), neck(g, [0, .3, .5, .9, 1.6, 3.2], [.5, .48, .44, .428, .425, .425]), ends(.06, .238, .013), raised(g, twin(box(.155, .225, .038, .008, .006)), (-.23, .19, .05), (.23, .26, .45), 'MAT_ClothTrim', .009, .0085), raised(g, box(.15, .3, .026, .007, .005), (.09, .27, .05), (.21, .33, .45), 'MAT_ClothTrim', .008, .0085), *[bead(g, .012, y, .0115, k=1.1) for y in (.215, .185)]]; col = {'Cloth': '#46517a', 'ClothTrim': '#394366', 'Button': '#dcc78f'}
            if nm == 'suit': col = {'Cloth': '#4a4653', 'ClothTrim': '#393541', 'Button': '#2f2b36'}
        if nm == 'gakuran': parts = [cloth(f0), neck(g, [0, .03, .06, 3.2], [.5, .5, .433, .433], 'MAT_ClothTrim', .018), raised(g, strip(.022, .004, .17, .43), (-.01, .14, .1), (.06, .46, .45), 'MAT_ClothTrim', .007, .0075), *[bead(g, 0, y, .0135, k=1.1) for y in (.375, .315, .255, .2)], ends(.06, .238, .013), raised(g, twin(box(.155, .23, .036, .007, .005)), (-.23, .19, .05), (.23, .27, .45), 'MAT_ClothTrim', .008, .0085)]
        if nm == 'gakuranopen':
            w_ = lambda p: .07 + .055 * step01(.4, .18, p[:, 1]); f = opened(f0, w_, .02, .5); inner = lambda p: np.abs(np.abs(p[:, 0]) - w_(p) - .012) - .009
            parts = [cloth(f), raised(g, lambda p: np.maximum(inner(p), between(p, .17, .5)), (-.18, .13, .05), (.18, .54, .45), 'MAT_ClothTrim', .009, .0095), neck(g, [0, .22, .3, 3.2], [.5, .5, .433, .433], 'MAT_ClothTrim', .018), *[bead(g, .118 + (.375 - y) * .2, y, .0125, k=1.1) for y in (.365, .31, .255, .2)], ends(.06, .238, .013)]
        if nm.startswith('gakuran'): col = {'Cloth': '#4b4753', 'ClothTrim': '#3a3742', 'Button': '#e8c066'}
        if nm == 'vneck':
            g = wall(.06, .03, .14); v = lambda p: .1 * (p[:, 1] - .335) / .1; f = opened(coat(.06, .14, .25, .03, .06), v, .012)
            edge = lambda p: np.where(p[:, 2] > 0, np.abs((np.abs(p[:, 0]) - v(p)) * .7 - .012) - .012, .425 - p[:, 1])
            parts = [cloth(f), raised(g, lambda p: np.maximum(edge(p), .3 - p[:, 1]), (-.42, .28, -.42), (.42, .55, .45), 'MAT_ClothTrim', .01, .0125, False), band(g, .156, .018), ends(.058, .24, .017)]; col = {'Cloth': '#a39da6', 'ClothTrim': '#8d8791'}
    if nm in ('slacks', 'widepants'):
        slot = 'bottom'; k = .03 if nm == 'widepants' else .017; g = lambda p: lower(p) - k + (k - .017) * step01(.08, .2, p[:, 1]); f = lambda p: smax(g(p), between(p, .012 if k > .02 else .022, .2), .014)
        crease = twin(lambda p: np.maximum(np.abs(np.abs(p[:, 0]) - .125) - .0035, between(p, .04, .18))); parts = [cloth(f, h=.018, lo=(-.5, -.03, -.42)), band(g, .19, .012), raised(g, crease, (-.16, .02, .05), (.16, .2, .42), 'MAT_ClothTrim', .004, .0065)]; col = {'Cloth': '#8c8790', 'ClothTrim': '#77727c'}
        if k > .02: parts.append(band(g, .028, .012, 'MAT_Cloth')); col = {'Cloth': '#55525f', 'ClothTrim': '#454250'}
    if nm in ('socks', 'loosesocks', 'stocking', 'stripesocks'):
        slot = 'sock'; hi = {'socks': .105, 'loosesocks': .13, 'stocking': .2, 'stripesocks': .13}[nm]; k = .006 if nm == 'stocking' else .009
        puff = (lambda p: .011 + .009 * np.sin(150 * p[:, 1] + 1.4 * np.sin(5 * p[:, 0]) + 2 * p[:, 2])) if nm == 'loosesocks' else (lambda p: 0)
        f = lambda p: smax(lower(p) - k - puff(p) * step01(.0, .03, p[:, 1]), p[:, 1] - hi, .008); g = lambda p: lower(p) - k
        parts = [cloth(f, h=.0145, lo=(-.45, -.05, -.4), hi=(.45, .26, .42))]
        if nm == 'stripesocks': parts = two(parts[0], f, ('Frill', lambda p: np.minimum(np.abs(p[:, 1] - .1), np.abs(p[:, 1] - .064)) - .0085))
        if nm == 'socks': parts.append(band(g, hi - .008, .0085))
        if nm == 'stripesocks': col = {'Cloth': '#5a4566', 'Frill': '#ecdff5'}
        else: col = {'Cloth': '#4b4852' if nm != 'loosesocks' else '#fbf6f1', 'ClothTrim': '#3e3b45'}
    mesh('Cloth_' + nm, parts, rig, w)
    hides = {'top': ['Body_Upper', 'Belly', 'Back_Marks'], 'one': ['Body_Upper', 'Body_Lower', 'Belly', 'Back_Marks'], 'bottom': [] if skirt else ['Body_Lower'], 'outer': [], 'sock': [], 'hand': []}[slot]
    if nm in ('evening', 'slim', 'santagirl', 'xmasdress'): hides = ['Body_Lower']
    if nm == 'giftbox': hides = []
    if nm in VEES: hides = [h for h in hides if h not in ('Body_Upper', 'Belly')]
    if nm in BARE: hides = ['Body_Lower'] if nm in LONG else []
    if nm in ('onesie', 'gingersuit', 'snowsuit'): hides = hides + ['Tail', 'Feet', 'Curl']
    export('clothes/' + nm, {'MAT_' + k: v for k, v in col.items()}, extras={'name': 'Cloth_' + nm, 'slot': 'top' if slot == 'one' else slot, 'hides': hides})

BARE, LONG = [], ['ballgown', 'mermaid', 'princess', 'minigown', 'offshoulder', 'asymdress', 'tutu', 'melon']
VEES = ['hanbok', 'hanfu', 'kimono', 'dopo', 'baseball', 'scrub', 'wraptop', 'sailor', 'sailordress']
HY = HEAD_Y
def around(d, y, r, sq=1.): return lambda p: np.hypot(d(p), (p[:, 1] - y) / sq) - r
def ribbon3(o, k, m, tails=0, spread=.05, r=.02):
    o = T(o); b_, g_ = K.bow(k); e = .27 * k; q = [solid(lambda p: b_(p - o), o - [e, e / 2, .07], o + [e, e / 2, .08], .0105, mat(m)), solid(lambda p: g_(p - o), o - .06, o + .06, .01, mat(m))]
    if tails: q += [soft(solid(lambda p, s=s: cone(p, o + [0, -.01, 0], o + [s * spread, -tails, .012], r * .7, r, .5), np.minimum(o, o + [s * spread, -tails, 0]) - .05, np.maximum(o, o + [s * spread, -tails, 0]) + .05, .011, mat(m)), 1) for s in (-1, 1)]
    return q
def arc_frill(z0, y0, r0, r1, th, n, m, amp=.014, h=.0145):
    def f(p):
        r = np.hypot(p[:, 0], p[:, 1] - y0); a = np.arctan2(p[:, 1] - y0, p[:, 0]); u = np.clip((r - r0) / (r1 - r0), 0, 1); side = np.maximum(th - a, a - PI + th) * r
        return smax(np.maximum((np.abs(p[:, 2] - z0 - 1.1 * amp * u * np.sin(n * a)) - .013) * .8, r0 - r), np.maximum(r - r1 - amp * np.cos(n * a), np.where(p[:, 1] < y0 - .3, 1, side)), .01)
    return soft(solid(f, (-r1 - .05, y0 - .2, z0 - .07), (r1 + .05, y0 + r1 + .05, z0 + .07), h, mat(m)), 1)
def arc_band(z0, y0, r, w, th, m, t=.012):
    return solid(lambda p: np.maximum(np.hypot(np.maximum(np.abs(np.hypot(p[:, 0], p[:, 1] - y0) - r) - t * .4, 0), np.maximum(np.abs(p[:, 2] - z0) - w, 0)) - t * .8, (th - np.arctan2(p[:, 1] - y0, np.abs(p[:, 0]))) * r), (-r - .05, y0 - .2, z0 - w - .03), (r + .05, y0 + r + .05, z0 + w + .03), .0125, mat(m))
def crossbar(o, k, m, z, h=.0065): return solid(lambda p: smax(np.minimum(np.maximum(np.abs(p[:, 0] - o[0]) - .011 * k, np.abs(p[:, 1] - o[1]) - .05 * k), np.maximum(np.abs(p[:, 0] - o[0]) - .031 * k, np.abs(p[:, 1] - o[1] - .016 * k) - .011 * k)), np.abs(p[:, 2] - z) - .009, .006), (o[0] - .06 * k, o[1] - .08 * k, z - .03), (o[0] + .06 * k, o[1] + .08 * k, z + .03), h, mat(m))
def rose(o, r, m, d=(0, 0, 1)):
    o, d = T(o), T(d) / np.linalg.norm(d); u = np.cross([0, 1, 0], d); u /= np.linalg.norm(u); v = np.cross(d, u)
    def f(p): q = p - o; x, y, z = q @ u, q @ v, q @ d; a, l = np.arctan2(y, x), np.hypot(x, y); return np.minimum(np.sqrt(x * x + y * y + (z / .55) ** 2) - r * (.86 + .14 * np.abs(np.cos(2.5 * a))), np.sqrt(x * x + y * y + ((z - r * .35) / .8) ** 2) - r * .5 * (.88 + .12 * np.cos(3 * a + 1)))
    return solid(f, o - r * 1.4, o + r * 1.4, r / 8, mat(m))
def tassel(o, L, m, k):
    o = T(o); return [solid(lambda p: np.minimum(cone(p, o, o - [0, L * .35, 0], .006, .006), ellipsoid(p, o - [0, L * .4, 0], (.017, .02, .017))), o - [.04, L * .6, .04], o + .04, .007, mat(k)), solid(lambda p: smax(cone(p, o - [0, L * .5, 0], o - [0, L, 0], .015, .027) - .002 * np.cos(9 * np.arctan2(p[:, 0] - o[0], p[:, 2] - o[2])), o[1] - L - p[:, 1], .005), o - [.05, L * 1.15, .05], o + [.05, -L * .35, .05], .0085, mat(m))]
LACE_ACC = ['headdress', 'bonnet', 'sidebows', 'bigbow', 'minihat', 'veil', 'flowerpins', 'choker', 'brooch', 'cross', 'jabot', 'tassel', 'chain', 'pocketwatch', 'apron', 'waistapron', 'backbow', 'towel', 'twinbows', 'stickers', 'halfapron', 'idcard', 'earrings', 'pearls', 'stole']
def whole(f, h, m, lo, hi): return soft(solid(f, lo, hi, h, mat(m)), 2)
def accessory2(nm, a, b, c):
    Y0, R0, F = .86, .6, 'MAT_AccFrill'; mat(F); slot, bone, col = 'head', 'world:head', {}; col_ = lambda g: (lambda p: column(p) - g)
    if nm == 'headdress':
        lobes = [(t, k) for t, k in zip(np.linspace(.3, PI - .3, 7), (.72, .88, 1, 1.1, 1, .88, .72))]
        def puffs(p):
            d = np.full(len(p), 9.); r = np.hypot(p[:, 0], p[:, 1] - Y0); t = np.arctan2(p[:, 1] - Y0, p[:, 0])
            for u, k in lobes: l = np.c_[(t - u) * r, r - R0 - .055 * k, p[:, 2] - .06 + .35 * (r - R0)]; e = (.135 * k, .115 * k, .062); q = np.sqrt((l[:, 0] / e[0]) ** 2 + (l[:, 1] / e[1]) ** 2 + (l[:, 2] / e[2]) ** 2); d = smin(d, (q - 1) * .062 * k, .006)
            return smax(d, R0 - .035 - r, .01)
        parts = [solid(puffs, (-.86, .72, -.12), (.86, 1.72, .19), .0165, mat(F)), solid(lambda p: np.hypot(np.maximum(np.abs(np.hypot(p[:, 0], p[:, 1] - Y0) - R0 + .018) - .014, 0), p[:, 2] - .118) - .016 + 9 * np.maximum(0, .16 - np.arctan2(p[:, 1] - Y0, np.abs(p[:, 0]))), (-.7, .8, .05), (.7, 1.52, .2), .0125, mat(a))]; col = {'Acc': '#4d4855', 'AccFrill': '#fbf4f0'}
    if nm == 'twinbows':
        slot = 'ear'; parts = []
        for s in (-1, 1):
            o = T([s * .6, Y0 + .16, .14]); q = ribbon3(o, 1.0, a, .3, .11, .05) + [solid(lambda p: smax(cone(p, o + [0, -.02, -.03], o + [s * .03, -.42, -.03], .04, .075), np.abs(p[:, 2] - o[2] + .03) - .013, .012), o - [.13, .53, .1], o + [.13, .06, .08], .0125, mat(b))]
            parts += [yawed(x, o, s * .75) for x in q]
        col = {'Acc': '#54405f', 'AccTrim': '#cda9e6'}
    if nm == 'stickers':
        slot = 'cheek'; G = .17; hrt = lambda k: K.rounded([(0, -.05 * k), (.052 * k, .0), (.05 * k, .034 * k), (.026 * k, .046 * k), (0, .026 * k), (-.026 * k, .046 * k), (-.05 * k, .034 * k), (-.052 * k, .0)], 2); star_ = K.rounded([(math.sin(i * PI / 5) * (.052 if i % 2 == 0 else .029), math.cos(i * PI / 5) * (.052 if i % 2 == 0 else .029)) for i in range(10)], 1)
        bar = lambda q, a_, L, w: np.hypot(np.maximum(np.abs(q[:, 0] * math.cos(a_) + q[:, 1] * math.sin(a_)) - L, 0), q[:, 1] * math.cos(a_) - q[:, 0] * math.sin(a_)) - w
        cndy = lambda q, k=1: np.minimum(np.hypot(q[:, 0] / 1.25, q[:, 1]) - .026 * k, np.maximum(np.abs(np.abs(q[:, 0]) - .05 * k) - .016 * k, np.abs(q[:, 1]) - .35 * np.abs(q[:, 0]) - .006 * k))
        hd = lambda k: (lambda q: K.blob(q, hrt(k)))
        kinds = [(b, lambda q: np.minimum(hd(.85)(q), np.maximum(np.abs(np.abs(q[:, 0]) - .056) - .014, np.abs(q[:, 1] - .005) - .3 * np.abs(q[:, 0]) - .004)), 1), (b, lambda q: np.minimum(bar(q, PI / 2, .042, .015), bar(q - [0, .012], 0, .03, .015)), 0), (a, lambda q: np.minimum(bar(q, .75, .055, .0155), bar(q, -.75, .055, .0155)), 0), (c, lambda q: K.blob(q, star_), 0), (a, hd(1.15), 1), (b, cndy, 0)]
        parts = []
        for i, (m, d, inner) in enumerate(kinds):
            o = T([(i % 3) * G, -(i // 3) * G, 0]); body = lambda p, d=d, o=o: smax(d((p - o)[:, :2]) , np.abs(p[:, 2] - .004) - .013, .011)
            parts.append(solid(body, o - [.09, .085, .03], o + [.09, .085, .04], .0065, mat(m)))
            if inner: parts.append(solid(lambda p, d=d, o=o: np.hypot(d((p - o)[:, :2]) + .017, p[:, 2] - .0165) - .0035, o - [.08, .08, .0], o + [.08, .08, .04], .005, mat(F)))
        col = {'Acc': '#f39bc9', 'AccTrim': '#c3a0e4', 'AccMetal': '#f6bd5c', 'AccFrill': '#fde9f6'}
    if nm == 'bonnet': parts = [arc_frill(.13, Y0, R0 - .02, R0 + .12, .2, 27, F, .017), arc_frill(.06, Y0, R0 - .02, R0 + .075, .2, 27, a, .014), arc_band(.1, Y0, R0 + .01, .036, .2, a), *[x for s in (-1, 1) for x in ribbon3((s * .62, Y0 + .1, .17), .5, b, .2, .035)]]; col = {'Acc': '#f3e6ea', 'AccTrim': '#f0a9b8', 'AccFrill': '#fbf4f0'}
    if nm == 'sidebows': slot = 'ear'; parts = [x for s in (-1, 1) for x in ribbon3((s * .56, Y0 + .27, .16), .72, a, .34, .04, .03)]; col = {'Acc': '#4d4855'}
    if nm == 'bigbow': bone = 'attach_head'; parts = ribbon3((0, .1, .02), 1.75, a, .0) + [soft(solid(lambda p, s=s: cone(p, T([s * .02, .08, .02]), T([s * .2, -.035, .17]), .035, .06, .5), (min(0, s * .3) - .02, -.2, -.1), (max(0, s * .3) + .02, .16, .27), .0145, mat(b)), 1) for s in (-1, 1)]; col = {'Acc': '#8fa6e6', 'AccTrim': '#7e95d8'}
    if nm == 'minihat':
        bone = 'attach_head'; o = T([.13, .035, .0]); k = -.2
        def tn(p): q = p - o; return np.c_[q[:, 0] * math.cos(k) + q[:, 1] * math.sin(k), q[:, 1] * math.cos(k) - q[:, 0] * math.sin(k), q[:, 2]]
        rad = lambda p: np.hypot(tn(p)[:, 0], tn(p)[:, 2]); Yt = lambda p: tn(p)[:, 1]; bx = (o - [.27, .2, .27], o + [.27, .27, .27])
        parts = [solid(lambda p: smax(rad(p) - .215, np.abs(Yt(p) - .06 * np.maximum(0, rad(p) - .12)) - .012, .012), *bx, .0135, mat(a)), solid(lambda p: smax(rad(p) - .13 + .05 * (Yt(p) - .05), np.maximum(-.01 - Yt(p), Yt(p) - .14), .02), *bx, .0135, mat(a)), solid(lambda p: smax(rad(p) - .1365, np.abs(Yt(p) - .035) - .02, .006), *bx, .0125, mat(b)), *ribbon3(o + [.0, .035, .16], .42, b)]; col = {'Acc': '#4b4a63', 'AccTrim': '#efc3b8'}
    if nm == 'veil':
        def E(p, k=0): y = np.maximum(p[:, 1], .9); fl = .06 * np.clip((.9 - p[:, 1]) / .5, 0, 1); q = np.sqrt((p[:, 0] / (.625 + fl)) ** 2 + ((y - .9) / .54) ** 2 + ((p[:, 2] + .03) / (.52 + fl)) ** 2); return (q - 1) * .55 - .006 * np.cos(16 * np.arctan2(p[:, 0], p[:, 2])) * np.clip((.8 - p[:, 1]) / .3, 0, 1)
        op = lambda p: np.where(p[:, 2] > -.05, np.where(p[:, 1] > .82, .5 * (1 - np.hypot(p[:, 0] / .53, (p[:, 1] - .82) / .43)), .53 - np.abs(p[:, 0])), -.5)
        f = lambda p: smax(np.abs(E(p)) - .012, np.maximum(op(p), .4 - p[:, 1]), .01); v = whole(f, .0195, a, (-.75, .34, -.68), (.75, 1.52, .6)); parts = [*paint((*v[:4], mat(a)), f, [(mat(F), lambda p: np.maximum(-op(p) - .085, .86 - p[:, 1]))])]; col = {'Acc': '#4d4855', 'AccFrill': '#fbf4f0'}
    if nm == 'flowerpins': slot = 'ear'; parts = [x for s in (-1, 1) for x in [rose((s * .56, Y0 + .27, .16), .085, a, (s * .4, .1, 1)), rose((s * .625, Y0 + .16, .16), .055, a, (s * .5, 0, 1)), *tassel((s * .6, Y0 + .12, .19), .22, a, c)]]; col = {'Acc': '#c2434f', 'AccMetal': '#e2bb6a'}
    if nm == 'choker': slot, bone = 'chain', 'world:chest'; g = col_(.056); y = .462; z = at(g, 0, y); parts = [solid(lambda p: np.hypot(np.maximum(np.abs(g(p)) - .003, 0), np.maximum(np.abs(p[:, 1] - y) - .012, 0)) - .006, (-.4, .4, -.4), (.4, .52, .42), .0105, mat(a)), solid(lambda p: np.hypot(np.hypot(p[:, 0], p[:, 1] - y + .03) - .02, p[:, 2] - z - .012) - .0055, (-.05, y - .08, z - .03), (.05, y + .02, z + .05), .006, mat(c))]; col = {'Acc': '#45414c', 'AccMetal': '#d9c9a8'}
    if nm == 'brooch': slot, bone = 'chain', 'world:chest'; y = .412; z = at(col_(.066), 0, y); parts = [solid(lambda p: ellipsoid(p, (0, y, z), (.044, .054, .016)) - .004 * np.cos(10 * np.arctan2(p[:, 0], p[:, 1] - y)), (-.08, y - .08, z - .04), (.08, y + .08, z + .05), .0075, mat(c)), solid(lambda p: ellipsoid(p, (0, y, z + .012), (.029, .038, .018)), (-.05, y - .06, z - .02), (.05, y + .06, z + .06), .007, mat(a))]; col = {'Acc': '#b5323f', 'AccMetal': '#e2bb6a'}
    if nm == 'cross': slot, bone = 'chain', 'world:chest'; g = col_(.072); y = lambda p: .38 + .06 * (1 - np.cos(ang2(p))); z = at(g, 0, .335); parts = [solid(lambda p: np.hypot(g(p), p[:, 1] - y(p)) - .006, (-.42, .31, -.42), (.42, .53, .42), .0085, mat(a)), crossbar((0, .335), 1.1, a, z + .014)]; col = {'Acc': '#d9c9a8'}
    if nm == 'jabot':
        slot, bone = 'neck', 'world:chest'; g = col_(.05); w = lambda y: .035 + .3 * np.clip(.435 - y, 0, .2); tier = lambda y1, y0: soft(solid(lambda p: smax(np.abs(g(p) - .012 - .1 * np.clip(y1 - p[:, 1], 0, .1) - .008 * np.cos(75 * p[:, 0])) - .011, np.maximum(np.abs(p[:, 0]) - w(p[:, 1]), np.maximum(y0 + .008 * np.cos(75 * p[:, 0]) - p[:, 1], p[:, 1] - y1)), .009), (-.15, y0 - .04, .05), (.15, y1 + .03, .46), .0095, mat(a)), 1)
        parts = [tier(.37, .27), tier(.41, .315), tier(.445, .365), solid(lambda p: ellipsoid(p, (0, .438, at(g, 0, .438) + .015), (.034, .026, .026)), (-.06, .39, .15), (.06, .49, .45), .009, mat(a))]; col = {'Acc': '#fbf4f0'}
    if nm == 'tassel': slot, bone = 'waist', 'world:spine'; z = at(col_(.066), .13, .25); parts = [solid(lambda p: np.hypot(np.hypot((p[:, 0] - .13), p[:, 1] - .24) - .02, p[:, 2] - z - .01) - .007, (.08, .19, z - .04), (.18, .29, z + .06), .0065, mat(c)), *tassel((.13, .222, z + .02), .15, a, c)]; col = {'Acc': '#c2434f', 'AccMetal': '#e2bb6a'}
    if nm == 'chain': slot, bone = 'waist', 'world:pelvis'; pts = [(.05 + .2 * t, .235 - .32 * t * (1 - t) * 1.1 - .01) for t in np.linspace(0, 1, 13)]; g = col_(.075); parts = [solid(lambda p, x=x, y=y, i=i, z=at(g, x, y): np.abs(np.hypot((p[:, 0] - x) / 1.25, p[:, 1] - y) - .011) + np.abs(p[:, 2] - z) * .7 - .0055, (x - .03, y - .03, at(g, x, y) - .03), (x + .03, y + .03, at(g, x, y) + .03), .0055, mat(a)) for i, (x, y) in enumerate(pts)]; col = {'Acc': '#cfc7cf'}
    if nm == 'pocketwatch':
        slot, bone = 'chain', 'world:spine'; g = col_(.07); x, y = .1, .245; z = at(g, x, y); d = lambda p: np.hypot(p[:, 0] - x, p[:, 1] - y); parts = [solid(lambda p: smax(d(p) - .036, np.abs(p[:, 2] - z) - .011, .006), (x - .07, y - .07, z - .04), (x + .07, y + .07, z + .05), .0075, mat(a)), solid(lambda p: smax(d(p) - .027, np.abs(p[:, 2] - z - .006) - .009, .003), (x - .05, y - .05, z - .02), (x + .05, y + .05, z + .04), .0065, mat(F)), thread(g, [(x, y + .036), (x - .03, .3), (x - .07, .305), (.01, .34)], .0055, a)]; col = {'Acc': '#e2bb6a', 'AccFrill': '#fff8f0'}
    if nm in ('apron', 'waistapron', 'halfapron'):
        slot, bone, full, half = 'apron', 'world:spine', nm != 'waistapron', nm == 'halfapron'; q = skirt_(.13) if full else (lambda p: column(np.c_[p[:, 0], np.maximum(p[:, 1], .17), p[:, 2]]) - .02); g = lambda p: q(p) - .036; W, lo = (.2, .148) if half else (.235, .14) if full else (.2, .055)
        edge = (lambda p: np.where(p[:, 1] < lo + .07, (np.hypot(p[:, 0] / W, (p[:, 1] - lo - .07) / .07) - 1) * .07, np.abs(p[:, 0]) - W + .5 * np.maximum(0, p[:, 1] - lo - .07))) if full else (lambda p: np.maximum(np.abs(p[:, 0]) - W, lo - p[:, 1]))
        parts = [solid(lambda p: smax(np.abs(g(p)) - .009, np.maximum(np.maximum(edge(p), p[:, 1] - .235), .03 - p[:, 2]), .008), (-.36, lo - .05, .0), (.36, .28, .56), .0135, mat(a))]
        if full:
            ys = np.linspace(.225, lo + .07, 40); run = np.r_[np.c_[W - .5 * (ys - lo - .07), ys], [(W * math.cos(t), lo + .07 - .07 * math.sin(t)) for t in np.linspace(0, PI / 2, 80)[1:]]]; run = np.r_[run, (run * [-1, 1])[::-1][1:]]
            L_ = np.r_[0, np.cumsum(np.hypot(*np.diff(run, axis=0).T))]; k_ = int(round(L_[-1] / .046)); dots = np.c_[np.interp((np.arange(k_) + .5) * L_[-1] / k_, L_, run[:, 0]), np.interp((np.arange(k_) + .5) * L_[-1] / k_, L_, run[:, 1])]
            scal = lambda p: np.min([np.hypot(p[:, 0] - x, p[:, 1] - y) for x, y in dots], 0)
            parts.append(solid(lambda p: np.where(p[:, 2] > .02, (np.sqrt((scal(p) / .032) ** 2 + ((g(p) - .004) / .02) ** 2) - 1) * .02, 1.), (-.33, lo - .07, .0), (.33, .275, .56), .0115, mat(a)))
        gb = col_(.05); parts += [solid(lambda p: np.hypot(np.maximum(np.abs(gb(p)) - .004, 0), np.maximum(np.abs(p[:, 1] - .235) - .016, 0)) - .007, (-.44, .19, -.44), (.44, .28, .44), .0125, mat(a)), *[turned(x) for x in ribbon3((0, .24, .375), .95 if full else .6, a, .17, .055, .032 if full else .022)]]
        if half: parts += [yawed(x, T([s * .185, .222, .335]), s * .6) for s in (-1, 1) for x in ribbon3((s * .185, .222, .335), .3, a)]
        elif full: parts += [raised(gb, box(0, .29, .085, .065, .02), (-.14, .2, .05), (.14, .39, .44), a, .008, .0105), *[soft(solid(lambda p, s=s: smax(np.abs(gb(p) - .006) - .009, np.maximum(np.abs(p[:, 0] - s * .115 - .008 * np.cos(75 * p[:, 1] + 60 * p[:, 2])) - .024, .225 - p[:, 1]), .008), (min(s * .06, s * .17) - .02, .2, -.42), (max(s * .06, s * .17) + .02, .54, .44), .012, mat(b)), 1) for s in (-1, 1)]]
        col = {'Acc': '#fbf5f1', 'AccTrim': '#f3e8e4'}
    if nm == 'backbow': slot, bone = 'back', 'world:spine'; parts = [turned(x) for x in ribbon3((0, .27, .38), 1.05, a, .19, .065, .034)]; col = {'Acc': '#4d4855'}
    if nm == 'towel':
        slot, bone = 'wrist', 'world:forearm.L'; ax = lambda p: np.c_[np.abs(p[:, 0]), p[:, 1:]]; f = lambda p: smax(np.where(p[:, 1] > .32, np.abs(armf(p, .055)) - .011, np.abs(np.abs(p[:, 2] - .01) - .148) - .011), np.maximum(np.maximum(np.abs(p[:, 0] + .33) - .065, np.where(p[:, 2] > 0, .13, .18) - p[:, 1]), p[:, 0] + .2), .009); parts = [whole(f, .0125, a, (-.45, .08, -.2), (-.2, .56, .22))]; col = {'Acc': '#fbf5f1'}
    if nm == 'idcard':
        slot, bone = 'chain', 'world:spine'; g = col_(.074); z = at(g, 0, .27) + .012; parts = [solid(lambda p: np.maximum(np.hypot(np.maximum(np.abs(g(p)) - .003, 0), np.maximum(np.abs(np.abs(p[:, 0]) - .012 - .62 * np.maximum(p[:, 1] - .3, 0)) - .009, 0)) - .0045, np.maximum(.3 - p[:, 1], -p[:, 2])), (-.2, .27, .05), (.2, .52, .46), .0075, mat(a)), whole(lambda p: smax(box(0, .262, .042, .05, .012)(p), np.abs(p[:, 2] - z) - .008, .005), .0065, F, (-.07, .19, z - .04), (.07, .34, z + .04)), solid(lambda p: np.maximum(np.min([box(0, .243, .026, .004, .003)(p), box(0, .228, .02, .004, .003)(p), np.hypot(p[:, 0], p[:, 1] - .275) - .0145], 0), np.abs(p[:, 2] - z - .008) - .004), (-.05, .2, z - .02), (.05, .31, z + .03), .0055, mat(b)), solid(lambda p: np.maximum(box(0, .31, .013, .008, .004)(p), np.abs(p[:, 2] - z) - .01), (-.03, .28, z - .03), (.03, .34, z + .03), .0055, mat(c))]; col = {'Acc': '#6a5a94', 'AccTrim': '#8f82b4', 'AccMetal': '#d9d3df'}
    if nm == 'earrings': slot = 'ear'; parts = [x for s in (-1, 1) for x in (whole(lambda p: np.linalg.norm(p - T([s * .572, .7, .17]), axis=1) - .021, .0075, c, (s * .572 - .05, .65, .12), (s * .572 + .05, .75, .22)), whole(lambda p: ellipsoid(p, (s * .575, .635, .175), (.032, .042, .032)), .0085, a, (s * .575 - .06, .57, .11), (s * .575 + .06, .7, .24)))]; col = {'Acc': '#fbf6f4', 'AccMetal': '#e2bb6a'}
    if nm == 'pearls':
        slot, bone = 'chain', 'world:chest'; g = col_(.05); n = 30; pts = []
        for i in range(n):
            t = (i + .5) * 2 * PI / n; d = T([math.sin(t), 0, math.cos(t)]); y = .408 + .03 * (1 - math.cos(t)); r = np.linspace(.1, .5, 400); q = d * r[:, None] + [0, y, 0]; pts.append(q[np.nonzero(g(q) > 0)[0][0]])
        P_ = T(pts); parts = [solid(lambda p: np.min([np.linalg.norm(p - q, axis=1) for q in P_], 0) - .0185, (-.42, .33, -.42), (.42, .5, .42), .0095, mat(a)), whole(lambda p: ellipsoid(p, (0, .371, at(g, 0, .371) + .008), (.026, .032, .022)), .0075, c, (-.05, .31, .2), (.05, .43, .42))]; col = {'Acc': '#fdf8f6', 'AccMetal': '#e6d3c0'}
    if nm == 'stole':
        slot, bone = 'back', 'world:chest'; base = lambda p: smin(column(p), armf(p), .05); fuzz = lambda p: .011 * np.sin(38 * p[:, 0]) * np.sin(38 * p[:, 1] + 1) * np.cos(38 * p[:, 2]); gap = lambda p: np.where(p[:, 2] > 0, .03 + .5 * np.maximum(0, .39 - p[:, 1]) - np.abs(p[:, 0]), -1)
        parts = [soft(solid(lambda p: smax(np.hypot(np.maximum(np.abs(base(p) - .06) - .014, 0), np.maximum(np.abs(p[:, 1] - .378 + .06 * (np.abs(p[:, 0]) > .2) * (np.abs(p[:, 0]) - .2)) - .034, 0)) - .044 - fuzz(p), np.maximum(gap(p), lateral(np.c_[np.abs(p[:, 0]), p[:, 1:]]) - .12), .03), (-.52, .2, -.46), (.52, .52, .46), .0155, mat(a)), 1)]; col = {'Acc': '#f8ecee'}
    return slot, bone, parts, col
def accessory(nm):
    bpy.ops.wm.read_factory_settings(use_empty=True); a, b, c = 'MAT_Acc', 'MAT_AccTrim', 'MAT_AccMetal'; mat(a); mat(b); C = T([0, HY, 0])
    hf = lambda p: M.BASE(p - C); g = lambda p: column(p) - .066; big = lambda y0, y1, w=.64: ((-w, y0, -w), (w, y1, w)); whole = lambda f, h, m, lo, hi: soft(solid(f, lo, hi, h, mat(m)), 2); col = {}
    if nm in ('beanie', 'cap', 'beret'): slot, bone, o = 'head', 'attach_head', T([0, 0, -.1])
    if nm == 'beanie':
        rib = lambda p: .006 * np.cos(26 * np.arctan2(p[:, 0], p[:, 2] + .1)); dome = lambda p: ellipsoid(p, o + [0, -.03, 0], (.33, .29, .31)) - rib(p)
        parts = [whole(lambda p: smax(dome(p), -.06 - p[:, 1], .02), .016, a, (-.4, -.1, -.46), (.4, .3, .26)), whole(lambda p: np.hypot(np.hypot(p[:, 0] / 1.05, p[:, 2] + .1) - .318, (p[:, 1] + .035) / 1.5) - .035 - rib(p) * .7, .014, b, (-.42, -.12, -.48), (.42, .06, .28))]; col = {'Acc': '#b7b3be', 'AccTrim': '#9f9aa8'}
    if nm == 'cap':
        dome = lambda p: smax(ellipsoid(p, o + [0, -.05, 0], (.33, .29, .31)), -.05 - p[:, 1], .015); brim = lambda p: np.maximum(np.abs(p[:, 1] + .03 + .55 * np.maximum(0, p[:, 2] - .15) ** 1.5 + .5 * p[:, 0] ** 2) - .012, np.hypot(p[:, 0] / .27, (p[:, 2] - .12) / .3) * .27 - .27)
        parts = [whole(dome, .017, a, (-.4, -.1, -.46), (.4, .28, .26)), whole(lambda p: np.maximum(brim(p), .08 - p[:, 2]), .0125, b, (-.33, -.32, .06), (.33, .04, .46)), whole(lambda p: ellipsoid(p, o + [0, .24, 0], (.026, .018, .026)), .008, b, (-.05, .19, -.16), (.05, .28, -.04))]; col = {'Acc': '#fbeceb', 'AccTrim': '#8d8794'}
    if nm == 'beret':
        def turn(p): q = p - o; k = .17; return np.c_[q[:, 0] * math.cos(k) + q[:, 1] * math.sin(k), q[:, 1] * math.cos(k) - q[:, 0] * math.sin(k), q[:, 2]]
        parts = [whole(lambda p: ellipsoid(turn(p), (.03, .075, 0), (.37, .115, .33)), .018, a, (-.46, -.14, -.5), (.48, .32, .3)), whole(lambda p: np.hypot(np.hypot(turn(p)[:, 0], turn(p)[:, 2]) - .28, turn(p)[:, 1] + .015) - .024, .012, b, (-.4, -.14, -.46), (.4, .14, .26)), whole(lambda p: cone(turn(p), (.03, .18, 0), (.045, .235, 0), .013, .016), .007, b, (-.05, .14, -.16), (.13, .3, -.04))]; col = {'Acc': '#5b5663', 'AccTrim': '#474350'}
    if nm in ('earmuffs', 'headphones'):
        slot, bone = 'ear', 'world:head'; m = nm == 'earmuffs'; R = .6; ab = lambda p: np.c_[np.abs(p[:, 0]), p[:, 1:]]
        arc_ = lambda p: np.maximum(np.hypot(np.hypot((p[:, 0]) / (R + .0), (p[:, 1] - HY + .06) / .6) * .59 - .59, p[:, 2] / 1.3) - (.017 if m else .026), HY - .06 - p[:, 1])
        parts = [whole(arc_, .013, b, (-.68, HY - .12, -.08), (.68, HY + .64, .08)), whole(lambda p: ellipsoid(ab(p), (.6, HY - .07, 0), (.085 if m else .07, .15, .15)), .017, a, (-.76, HY - .28, -.2), (.76, HY + .14, .2))]
        if not m: parts.append(whole(lambda p: ellipsoid(ab(p), (.665, HY - .07, 0), (.03, .085, .085)), .012, b, (-.74, HY - .2, -.12), (.74, HY + .06, .12)))
        col = {'Acc': '#f6d9da', 'AccTrim': '#c9b7bd'} if m else {'Acc': '#6d6876', 'AccTrim': '#4c4854'}
    if nm == 'necklace':
        slot, bone = 'chain', 'world:chest'; y = lambda p: .385 + .07 * (1 - np.cos(ang2(p))) / 2 * 2; f = lambda p: np.hypot(g(p), p[:, 1] - y(p)) - .0075; z = at(g, 0, .355) + .012
        parts = [solid(f, (-.4, .34, -.4), (.4, .56, .42), .0085, mat(a)), whole(lambda p: ellipsoid(p, (0, .35, z), (.026, .03, .016)), .008, b, (-.05, .3, z - .04), (.05, .4, z + .04))]; col = {'Acc': '#d9bf86', 'AccTrim': '#f4f0f2'}
    if nm == 'belt':
        slot, bone = 'waist', 'world:spine'; y = .235; f = lambda p: np.hypot(g(p) / 1., (p[:, 1] - y) / 2.) - .0125; z = at(g, 0, y)
        parts = [solid(f, (-.46, .18, -.46), (.46, .29, .46), .011, mat(a)), solid(lambda p: np.maximum(np.abs(box(0, y, .038, .032)(p) + .006) - .0065, np.abs(p[:, 2] - z) - .024), (-.07, .17, z - .05), (.07, .3, z + .05), .008, mat(c))]; col = {'Acc': '#57515c', 'AccMetal': '#d5cdc4'}
    if nm == 'watch':
        slot, bone = 'wrist', 'world:hand.R'; L = .245; q = SH + K.HAND * L; n = T([-K.HAND[1], K.HAND[0], 0]); f = lambda p: np.hypot(armf(p, .012), (lateral(p) - L) / 1.8) - .011; o = T([.4, .32, .02]) * 0 + q
        k = next(t for t in np.linspace(.02, .3, 140) if armf(T([q + T([0, .35, .94]) * t]), .02)[0] > 0); d = T([0, .35, .94]); o = q + d * k; face = lambda r, h: (lambda p: np.maximum(np.linalg.norm(np.cross(p - o, d), axis=1) - r, np.abs((p - o) @ d) - h) - .004)
        parts = [solid(f, (.25, .1, -.2), (.6, .55, .22), .0105, mat(a), lambda p: p[:, 0] > .2), solid(face(.042, .01), o - .08, o + .08, .0075, mat(a)), solid(lambda p: face(.031, .006)(p - d * .012), o - .08, o + .1, .0075, mat(b))]; col = {'Acc': '#6c6672', 'AccTrim': '#fffaf4'}
    if nm == 'backpack':
        slot, bone = 'back', 'world:chest'; bx = lambda c0, r, k: (lambda p: (np.sum((np.abs(p - T(c0)) / T(r)) ** k, 1) ** (1 / k) - 1) * min(r)); body_ = bx((0, .29, -.40), (.175, .165, .1), 3.4)
        strap = lambda p: smax(np.abs(g(p) - .004) - .012, np.maximum(np.abs(np.abs(p[:, 0]) - .15) - .024, .23 - p[:, 1]), .008)
        parts = [whole(body_, .018, a, (-.24, .08, -.56), (.24, .5, -.24)), whole(bx((0, .235, -.485), (.115, .075, .05), 3), .014, b, (-.17, .13, -.57), (.17, .34, -.4)), solid(strap, (-.24, .18, -.42), (.24, .56, .42), .0125, mat(b)), whole(lambda p: np.hypot(np.hypot(p[:, 0], p[:, 1] - .455) - .04, p[:, 2] + .4) - .011, .009, b, (-.08, .43, -.44), (.08, .53, -.36))]; col = {'Acc': '#8b8798', 'AccTrim': '#6f6b7c'}
    if nm == 'bag':
        slot, bone = 'hand', ['attach_hand.L', 'attach_hand.R']; y = -.215; bx = lambda p: ((np.abs(p[:, 0]) / (.13 - .12 * (p[:, 1] - y))) ** 3.4 + np.abs((p[:, 1] - y) / .095) ** 3.4 + np.abs(p[:, 2] / .06) ** 2.6) ** (1 / 3) - 1
        parts = [whole(lambda p: bx(p) * .055, .013, a, (-.19, -.34, -.09), (.19, -.09, .09)), *[solid(lambda p, z=z: np.maximum(np.hypot(np.hypot(p[:, 0] / .072, (p[:, 1] + .14) / .125) * .1 - .1, p[:, 2] - z) - .0095, -.15 - p[:, 1]), (-.12, -.17, z - .03), (.12, .01, z + .03), .0085, mat(b)) for z in (-.026, .026)], whole(lambda p: np.maximum(box(0, y + .02, .1, .03, .012)(p), np.abs(p[:, 2] - .053) - .012) - .003, .01, b, (-.13, -.26, .02), (.13, -.13, .09))]; col = {'Acc': '#efd9cd', 'AccTrim': '#a98c80'}
    if nm in ('necktie', 'schoolbow', 'sailorknot', 'bolotie'):
        slot, bone = 'neck', 'world:chest'; g = wall(.046)
        if nm == 'necktie':
            half = lambda q: twin(lambda p: K.blob(p, K.rounded(q, 1))); parts = [raised(g, half([(-.03, .43), (.013, .43), (.036, .275), (0, .23), (-.03, .23)]), (-.07, .19, .1), (.07, .47, .42), a, .009, .0085), raised(g, half([(-.03, .47), (.032, .47), (.018, .415), (-.03, .415)]), (-.07, .38, .1), (.07, .5, .42), b, .017, .0085)]; col = {'Acc': '#b5404c', 'AccTrim': '#9b3440'}
        if nm == 'schoolbow': parts = tie(wall(.058), .418, .7, a, .1, .035, .018); col = {'Acc': '#b5404c'}
        if nm == 'sailorknot': parts = tie(wall(.05), .41, .66, a, .14, .06, .027); col = {'Acc': '#b5404c'}
        if nm == 'bolotie': z = at(g, 0, .412); parts = [*[thread(g, [(s * .075, .49), (s * .03, .445), (s * .006, .405), (s * .02, .31), (s * .034, .245)], .0075, a, .006) for s in (-1, 1)], whole(lambda p: ellipsoid(p, (0, .41, z + .012), (.03, .036, .016)), .0085, b, (-.05, .36, z - .03), (.05, .47, z + .05)), *[whole(lambda p, s=s: ellipsoid(p, (s * .035, .24, at(g, .035, .24) + .006), (.01, .02, .01)), .006, c, (s * .035 - .02, .21, .2), (s * .035 + .02, .27, .42)) for s in (-1, 1)]]; col = {'Acc': '#6a4a40', 'AccTrim': '#a9694f', 'AccMetal': '#d9c9a8'}
    if nm == 'waistknit':
        slot, bone = 'waist', 'world:pelvis'; lo = .085
        def g(p): a_ = np.arctan2(p[:, 0], p[:, 2]); t = 1 - step01(.03, .21, p[:, 1]); return column(np.c_[p[:, 0], np.maximum(p[:, 1], .17), p[:, 2]]) - .052 - .115 * t + .009 * t * np.cos(9 * a_)
        f = opened(lambda p: smax(g(p), between(p, lo, .245), .02), lambda p: np.where(p[:, 1] < .22, .03 + (.22 - p[:, 1]) * 1.5, -.02), .02, .6); z = at(lambda p: column(p) - .06, 0, .22)
        parts = [whole(f, .0165, a, (-.6, .03, -.56), (.6, .3, .56)), whole(lambda p: ellipsoid(p, (0, .222, z), (.05, .038, .036)), .012, a, (-.09, .16, z - .06), (.09, .28, z + .07)), *[whole(lambda p, s=s: cone(p, (s * .012, .215, z + .012), (s * .07, .085, z + .075), .024, .036, .7), .012, a, (min(0, s * .13), .02, z - .06), (max(0, s * .13), .28, z + .15)) for s in (-1, 1)], *[whole(lambda p, s=s: cone(p, (s * .066, .098, z + .07), (s * .072, .08, z + .078), .04, .041, .72), .012, b, (min(s * .01, s * .14), .02, z - .02), (max(s * .01, s * .14), .15, z + .16)) for s in (-1, 1)]]; col = {'Acc': '#f3b9c2', 'AccTrim': '#e9a3ae'}
    if nm == 'sash':
        slot, bone = 'waist', 'world:spine'; g = lambda p: column(p) - .052 - .004 * np.sin(110 * p[:, 1] + 1.5 * p[:, 0] / .3)
        parts = [solid(lambda p: smax(g(p), between(p, .19, .305), .012), (-.44, .15, -.44), (.44, .35, .44), .0155, mat(a), lambda p: column(p) > .01)]; col = {'Acc': '#b5404c'}
    if nm in LACE_ACC: slot, bone, parts, col = accessory2(nm, a, b, c)
    mesh('Acc_' + nm, parts); export(f'accessories/{slot}_{nm}', {'MAT_' + k: v for k, v in col.items()}, extras={'name': 'Acc_' + nm, 'slot': slot, 'attach': bone})

ACC = ['beanie', 'cap', 'beret', 'earmuffs', 'headphones', 'necklace', 'belt', 'watch', 'backpack', 'bag', 'necktie', 'schoolbow', 'sailorknot', 'bolotie', 'waistknit', 'sash']
LACE = ['gothic', 'peter', 'frillblouse', 'china', 'cafe', 'corset', 'cape', 'vampcape', 'waistcoat', 'tailcoat', 'frillskirt', 'tierskirt', 'petticoat', 'asymskirt', 'highskirt', 'gloves', 'frillcuffs']
TOPS = ['hoodie', 'sweat', 'knit', 'over', 'shirt', 'blouse', 'track', 'zipup', 'jumpsuit', 'sailordress', 'sailor', 'jersey', 'shirtroll', 'sailorcollar']
OUTERS = ['suit', 'cardigan', 'vest', 'bolero', 'coat', 'trench', 'padding', 'bomber', 'rider', 'fleece', 'blazer', 'gakuran', 'gakuranopen', 'vneck', 'trackopen', 'zipopen']
BOTTOMS = ['pants', 'trackpants', 'skirt', 'pleats', 'longskirt', 'overalls', 'miniskirt', 'slacks', 'widepants', 'socks', 'loosesocks', 'stocking', 'jerseyskirt', 'stripesocks']
if __name__ == '__main__':
    for a in (sys.argv[sys.argv.index('--') + 1:] if '--' in sys.argv else TOPS + OUTERS + BOTTOMS + LACE + FORMAL + PARTY_WEAR + ACC + LACE_ACC): (accessory if a in ACC + LACE_ACC else make)(a)
