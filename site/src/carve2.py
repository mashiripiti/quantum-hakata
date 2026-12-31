"""Carves four bone tablets. Units: centimetres. One picture of the marked face (colour) and one of its relief (normals) for each, and one plain back."""
import numpy as np, json, os, sys
from PIL import Image
from numpy import pi
P = float(sys.argv[2]) if len(sys.argv) > 2 else 112; W, HT = 4.8, 13.2                      # pixels a cm, picture size in cm
nx, ny = int(W*P), int(HT*P)
X0, Y0 = np.meshgrid(((np.arange(nx)+.5)/P - W/2).astype("float32"), (HT/2 - (np.arange(ny)+.5)/P).astype("float32"))
rng = np.random.default_rng(12)
def blur(a, s):
    s *= P
    if s < .3: return a
    f = np.fft.rfft2(np.pad(a, 64, mode="edge")); h, w = a.shape[0]+128, a.shape[1]+128
    g = np.exp(-2*(pi*s)**2*(np.fft.fftfreq(h)[:,None]**2 + np.fft.rfftfreq(w)[None,:]**2)); return np.fft.irfft2(f*g, (h, w))[64:-64, 64:-64]
from scipy.ndimage import zoom, gaussian_filter
from functools import lru_cache
def field(s, seed, sy=None):
    """Random relief of size s (cm). It is the same relief at every picture size: the grid belongs to the relief, not to the picture."""
    sy = sy or s; gx, gy = min(s*.45, 9), min(sy*.45, 9); mx, my = max(int(W/gx)+3, 6), max(int(HT/gy)+3, 6)
    n = gaussian_filter(np.random.default_rng(seed).standard_normal((my, mx)).astype("float32"), 1.6, mode="reflect")
    yy = (np.arange(ny)+.5)/ny*(my-3)+1; xx = (np.arange(nx)+.5)/nx*(mx-3)+1
    from scipy.interpolate import RectBivariateSpline
    n = n/n.std(); return RectBivariateSpline(np.arange(my), np.arange(mx), n, kx=3, ky=3)(yy, xx).astype("float32")
def noise(s, seed): return field(s, seed)
def seg(X, Y, ax, ay, bx, by):
    dx, dy = bx-ax, by-ay; t = np.clip(((X-ax)*dx+(Y-ay)*dy)/(dx*dx+dy*dy+1e-9), 0, 1); return np.hypot(X-ax-t*dx, Y-ay-t*dy)
def poly(X, Y, pts):                            # signed distance, negative inside
    d = np.full(X.shape, 9.); ins = np.zeros(X.shape, bool); n = len(pts)
    for i in range(n):
        (ax, ay), (bx, by) = pts[i], pts[(i+1) % n]; d = np.minimum(d, seg(X, Y, ax, ay, bx, by))
        if ay != by: ins ^= ((ay > Y) != (by > Y)) & (X < (bx-ax)*(Y-ay)/(by-ay)+ax)
    return np.where(ins, -d, d)
SHAPES = {  # length, half width top and bottom, top bow, notches at the foot
 "chitokwadzima": dict(L=12.4, a=1.78, b=2.08, bow=.34, notch=0), "kwami": dict(L=12.0, a=1.86, b=2.12, bow=.16, notch=0),
 "chirume": dict(L=11.0, a=1.62, b=1.88, bow=.30, notch=1), "nhokwara": dict(L=10.8, a=1.66, b=1.92, bow=.14, notch=2)}
def carve(name, back=False):
    s = SHAPES[name]; L = s["L"]; seed = list(SHAPES).index(name)*10 + 3 + 5*back
    X = X0 + .022*noise(.55, seed) + .007*noise(.12, seed+1); Y = Y0 + .024*noise(.6, seed+2) + .007*noise(.12, seed+4)   # a hand, not a ruler
    v = np.clip(.5 - Y/L, 0, 1); half = s["a"] + (s["b"]-s["a"])*v
    h = np.zeros(X.shape)
    cut = lambda d, w, k: -k*np.clip(1-d/w, 0, 1)            # a V cut: d is the distance from its line
    def chip(pts, k): 
        global_h = -np.clip(-poly(X, Y, pts), 0, 1); return np.maximum(global_h*k, -.17)
    def add(c): nonlocal h; h = np.minimum(h, c)
    if back:
        h += .016*noise(.35, seed+7)*.5
        for i in range(34):                                  # long scrape marks
            r = np.random.default_rng(seed*100+i); x = r.uniform(-1.7, 1.7); y = r.uniform(-5, 5); l = r.uniform(.8, 3)
            h = np.minimum(h, cut(seg(X, Y, x, y-l, x+r.uniform(-.12, .12), y+l), .03, .010))
    else:
        top, foot = L/2-.62, -L/2+(.95 if s["notch"] else .62); edge = half-.30
        n = int((top-foot)/.40)
        for side in (-1, 1):                                 # the border: a zigzag left standing between two rows of cut triangles
            for i in range(n):
                y = foot + (i+.5)*(top-foot)/n; g = (top-foot)/n*.46; hw = s["a"]+(s["b"]-s["a"])*(.5-y/L); e = hw-.27; w = .40
                j = 1 + .16*np.random.default_rng(seed*50+i+int(side)).standard_normal()*.6
                add(chip([(side*e, y-g), (side*e, y+g), (side*(e-w), y)], 1.5*j))
                add(chip([(side*(e-w-.05), y-g*.1+g*.1+(top-foot)/n/2-g*.86), (side*(e-w-.05), y+(top-foot)/n/2+g*.86), (side*(e-.12), y+(top-foot)/n/2)], .95*j)) if i < n-1 else None
            for q in (.74, .82): add(cut(np.abs(np.abs(X)-(half-.27-.40-.05)-.0+ (q-.74)*1.2) + 9*((Y > top) | (Y < foot)) + 9*(X*side < 0), .035, .05))
        for yy in (top+.10, foot-.10): add(cut(np.abs(Y-yy) + 9*(np.abs(X) > half-.27), .05, .07))
        inner = lambda y: s["a"]+(s["b"]-s["a"])*(.5-y/L) - .27-.40-.20    # room left inside the border
        if name == "chitokwadzima":                          # the crocodile, seen from above, standing up out of a sunk ground
            ys = np.linspace(4.35, -4.7, 240); cx = lambda y: .20*np.sin((y-1.2)*.72)*np.clip((2.2-y)/3, 0, 1.4)
            def wid(y): return np.interp(y, [-4.7,-3.6,-2.0,-.9,0,1.2,1.9,2.3,2.7,3.1,3.9,4.35], [.03,.14,.27,.40,.56,.54,.40,.36,.42,.32,.19,.15])
            d = np.full(X.shape, 9.)
            for y in ys: d = np.minimum(d, np.hypot((X-cx(y)), (Y-y))-wid(y))
            legs = []
            for sd in (-1, 1):
                for (y, up) in ((1.35, 1), (-.75, -1)):
                    x0 = cx(y); k = (x0+sd*.86, y+.10*up); f = (x0+sd*.92, y+.62*up)
                    d = np.minimum(d, np.minimum(seg(X, Y, x0+sd*.35, y, *k)-.115, seg(X, Y, *k, *f)-.09))
                    for t in (-.13, 0, .13): d = np.minimum(d, seg(X, Y, *f, f[0]+sd*.02+t, f[1]+.20*up)-.032)
            box = np.maximum(np.abs(X)-(half-.27-.40-.17), np.maximum(Y-top+.22, foot+.22-Y))
            ground = -.15*np.clip(d/.05, 0, 1)*np.clip(-box/.05, 0, 1); ground += .012*noise(.05, seed+9)*(ground < -.05)
            h = np.minimum(h, ground)
            body = np.clip(-d/.30, 0, 1); h = np.where(d < 0, .055*np.sqrt(body), h)
            on = d < -.035
            cX = X - .20*np.sin((Y-1.2)*.72)*np.clip((2.2-Y)/3, 0, 1.4)
            g1 = np.abs(((cX*1.0+Y)/.21) % 1-.5)*.21; g2 = np.abs(((cX*1.0-Y)/.21) % 1-.5)*.21      # scales: crossed cuts on the back
            scal = np.minimum(cut(.105-g1, .030, .05), cut(.105-g2, .030, .05)); h += scal*on*((Y < 1.95) & (Y > -2.6) & (np.abs(cX) < .5))
            ring = cut(np.abs((Y/.26) % 1-.5)*.26, .035, .05); h += ring*on*(Y <= -2.6)
            h += .05*np.clip(1-np.abs(np.abs(cX)-.13)/.05, 0, 1)*on*((Y < 1.8) & (Y > -2.4))*(np.abs((Y/.21) % 1-.5) < .36)
            for sd in (-1, 1):
                e = np.hypot(X-sd*.24, Y-2.72); h = np.where(e < .13, .10-.04*(e/.13)**2, h); h += cut(np.abs(e-.045), .025, .06)*(e < .13); h += cut(np.hypot(X-sd*.07, Y-4.25), .04, .05)
            h += cut(np.abs(np.abs(X)-.13) + 9*((Y < 2.95) | (Y > 4.1)), .025, .04)
        if name == "kwami":                                  # the eye, with the double knot above and below it
            a, b, cy = 1.02, 1.36, 0.
            r = np.hypot(X, (Y-cy))
            lens = np.maximum(np.hypot(X-.0, Y-1.05)-1.62, np.hypot(X, Y+1.05)-1.62)*1.0
            for off, w, k in ((.0, .075, .12), (-.15, .05, .08)): add(cut(np.abs(lens-off), w, k))
            for rr, w, k in ((.44, .06, .10), (.30, .045, .08)): add(cut(np.abs(r-rr), w, k)*(r < .6))
            add(-.15*np.clip((.17-r)/.05, 0, 1))
            for i in range(20):
                t = 2*pi*i/20; x, y = np.cos(t), np.sin(t)*.98
                q = (abs(x)/1.0+abs(y)/1.0)
            for sg in (-1, 1):
                for i in range(7):                           # lashes: short cuts leaving the lid
                    x = (i-3)*.27; y = sg*(np.sqrt(1.62**2-x*x)-1.05+.10); add(chip([(x-.055, y), (x+.055, y), (x*1.12, y+sg*.27)], .9))
            for cyk in (2.95, -2.95): h = np.minimum(h, braid(X, Y-cyk, .98, 1.50, 1, seed))
        if name == "chirume":                                # two bands of lozenges, side by side
            for sg in (-1, 1):
                m = 9; H = top-foot-.36
                for i in range(m):
                    y = foot+.18+(i+.5)*H/m; hy = H/m*.47; c = sg*(inner(y)*.5+.06); w = inner(y)*.50; o = .42
                    for q, k in ((1, .55), (.40, 0)):
                        if k: 
                            big = poly(X, Y, [(c-w, y), (c, y+hy), (c+w, y), (c, y-hy)]); sm = poly(X, Y, [(c-w*o, y), (c, y+hy*o), (c+w*o, y), (c, y-hy*o)])
                            ring = -np.minimum(np.clip(-big, 0, 1), np.clip(sm, 0, 1)); add(np.maximum(ring*1.5, -.15)); add(np.maximum(-np.clip(-poly(X, Y, [(c-w*.17, y), (c, y+hy*.17), (c+w*.17, y), (c, y-hy*.17)]), 0, 1)*2.2, -.15))
            add(cut(np.abs(X) + 9*((Y > top-.12) | (Y < foot+.12)), .05, .10))
        if name == "nhokwara": h = np.minimum(h, braid(X, Y-(top+foot)/2, .86, (top-foot)/2-.16, None, seed))
    # wear and life
    h += .006*noise(.30, seed+5) + .0022*noise(.02, seed+6)
    return h
def braid(X, Y, amp, hl, turns, seed):
    """Interlace: strands left standing, over and under, in a sunk ground."""
    lam = 2*hl/ (turns or max(1, round(2*hl/2.35))); sw = .185; H = np.full(X.shape, -.15); H += .010*noise(.045, seed+30)
    k = 2*pi/lam; strands = []
    for ph in (0, 2*pi/3, 4*pi/3):
        yy = np.linspace(-hl, hl, 420); xx = amp*.80*np.sin(k*yy*1.0+ph+pi/2)
        slope = amp*.80*k*np.cos(k*Y+ph+pi/2); d = np.abs(X-amp*.80*np.sin(k*Y+ph+pi/2))/np.sqrt(1+slope**2)
        z = np.cos(2*(k*Y+ph)+pi/2)                              # which strand is on top where they cross
        strands.append((d, z))
    tops = []
    for d, z in strands:
        prof = np.where(d < sw, .02*np.sqrt(np.clip(1-(d/sw)**2, 0, 1)) - .015, -9.)
        prof = prof + np.where(d < sw, -.045*np.clip(1-np.abs(d-.075)/.03, 0, 1), 0)      # a cut along each side of the strand
        tops.append((prof, z, d))
    order = np.stack([np.where(p > -5, z, -9) for p, z, _ in tops]); win = order.argmax(0); best = order.max(0)
    for i, (p, z, d) in enumerate(tops):
        other = np.min(np.stack([dd for j, (_, _, dd) in enumerate(tops) if j != i]), 0)
        H = np.where((win == i) & (best > -5), p, H)
    for i, (p, z, d) in enumerate(tops):                       # the strand beneath dives before it is crossed
        under = (win != i) & (d < sw+.05); 
    edge = np.max(np.stack([np.where((win == i), 0, 0) for i in range(3)]), 0)
    gap = np.full(X.shape, 0.)
    for i, (p, z, d) in enumerate(tops):
        near = (d >= sw) & (d < sw+.055); higher = z > np.where(best > -5, best, -9); gap = np.where(near & higher & (best > -5), 1, gap)
    H = np.where(gap > 0, -.12, H)
    fade = np.clip((hl-np.abs(Y))/.05, 0, 1)*np.clip((amp+.16-np.abs(X))/.05, 0, 1); return H*fade
def blur1(a, sy, sx):
    f = np.fft.rfft2(a); return np.fft.irfft2(f*np.exp(-2*(pi*sy*P)**2*np.fft.fftfreq(a.shape[0])[:,None]**2)*np.exp(-2*(pi*sx*P)**2*np.fft.rfftfreq(a.shape[1])[None,:]**2), a.shape)
def tools(h, seed):
    """What the hand leaves: chatter on the floors of the cuts, fine scratches from scouring, burrs at the lips."""
    cutfloor = np.clip((-h-.05)/.05, 0, 1); ch = np.sin(2*pi*(Y0/.055 + 1.6*field(.4, seed+80))) * np.clip(field(.25, seed+81)+.3, 0, 1)
    h = h + .0035*ch*cutfloor; r = np.random.default_rng(seed+82); s = np.zeros(h.shape, "float32")
    for _ in range(260):
        x, y, l, a = r.uniform(-2.2, 2.2), r.uniform(-6.2, 6.2), r.uniform(.15, .9), r.normal(0, .5); w = r.uniform(.0035, .009); bx, by = x+l*np.sin(a), y+l*np.cos(a)
        x0, x1 = sorted((x, bx)); y0, y1 = sorted((y, by)); i0, i1 = [int(np.clip((v+W/2)*P, 0, nx)) for v in (x0-.02, x1+.02)]; j0, j1 = [int(np.clip((HT/2-v)*P, 0, ny)) for v in (y1+.02, y0-.02)]
        if i1 > i0 and j1 > j0: S = (slice(j0, j1), slice(i0, i1)); s[S] = np.minimum(s[S], -.004*np.clip(1-seg(X0[S], Y0[S], x, y, bx, by)/max(w, .7/P), 0, 1))
    return h + s*(1-cutfloor)
def finish(h, seed, plain=False):
    soft = blur(h, .006); gy, gx = np.gradient(soft*P); N = np.dstack([-gx, gy, np.ones_like(gx)]).astype("float32"); N /= np.linalg.norm(N, axis=2, keepdims=True)
    cav = np.clip((blur(h, .16)-h)/.085, 0, 1); deep = np.clip(-h/.15, 0, 1); high = np.clip((h-blur(h, .10))/.03, 0, 1); lip = np.clip((h-blur(h, .035))/.02, 0, 1)
    grain = field(.02, seed+60); streak = field(.022, seed+61, .9); fine = field(.012, seed+64, .5); age = noise(1.3, seed+62)*.5 + noise(.45, seed+63)*.3; hand = noise(2.2, seed+65)
    ks = np.clip(np.clip(deep*1.6, 0, 1)**.8*.92+cav*.35, 0, .95)*(1 if not plain else .55); ks = np.clip(ks*(1+.10*age), 0, .96)[..., None]; out = {}
    # bone: ivory to honey, fibres along its length, dark pores
    bone, honey, soot = [np.array(v)/255 for v in ([233, 214, 174.], [192, 144, 82.], [44, 23, 14.])]
    t = np.clip(.26+.17*age+.05*streak+.03*fine, 0, 1)[..., None]; c = bone*(1-t)+honey*t; c = c*(1+.018*grain+.026*streak+.02*fine)[..., None]; pores = np.clip((fine-2.0)*1.4, 0, 1)[..., None]; c = c*(1-.4*pores)+soot*.4*pores
    c = c*(1-ks)+soot*ks; out["bone"] = np.clip(c*(1+.12*high+.10*lip)[..., None], 0, 1)
    # red ivorywood: rose heart, darker rings, long thin vessels, polish where hands held it
    rose, wine, char = [np.array(v)/255 for v in ([188, 104, 74.], [116, 46, 34.], [30, 12, 9.])]
    ring = .5+.5*np.sin(2*pi*(X0/.62 + .55*field(2.6, seed+70, 9)+.03*streak)); t = np.clip(.16+.42*ring**2+.16*age+.07*streak, 0, 1)[..., None]; c = rose*(1-t)+wine*t; c = c*(1+.05*streak+.03*fine+.015*grain)[..., None]
    ves = np.clip((field(.014, seed+71, .22)-1.75)*1.6, 0, 1)[..., None]; c = c*(1-.55*ves)+char*.55*ves; c = c*(1-ks)+char*ks; out["wood"] = np.clip(c*(1+.18*high+.12*lip+.07*np.clip(hand, 0, 1.5))[..., None], 0, 1)
    return out, N
if __name__ == "__main__":
    out = sys.argv[1]; os.makedirs(out, exist_ok=True)
    def save(a, f, q): a.save(f"{out}/{f}.webp", quality=q, method=5)
    def one(n, back):
        h = tools(carve(n, back).astype("float32"), list(SHAPES).index(n)*7+back+300); C, N = finish(h, list(SHAPES).index(n)*7+back, back); tag = n + ("-back" if back else "")
        pics = {m: Image.fromarray((c*255+.5).astype("uint8")) for m, c in C.items()}; pics["n"] = Image.fromarray(((N*.5+.5)*255+.5).astype("uint8"))
        for k, p in pics.items():
            for lv, w in (("1k", 537), ("2k", 1075), ("4k", 2150)):
                if w > nx+2 or (lv == "1k" and P < 200): continue
                q = p if abs(w-nx) < 3 else p.resize((w, round(w*HT/W)), Image.LANCZOS); save(q, f"{lv}/{tag}-{k}", {"1k": 86, "2k": 84, "4k": 76}[lv])
        lo, hi = -.24, .16; Image.fromarray(((np.clip(h, lo, hi)-lo)/(hi-lo)*255+.5).astype("uint8")).resize((384, 1056), Image.LANCZOS).save(f"{out}/{tag}-h.png", optimize=True); print(tag, float(h.min()), float(h.max()), flush=True)
    for d in ("1k", "2k", "4k"): os.makedirs(f"{out}/{d}", exist_ok=True)
    from concurrent.futures import ThreadPoolExecutor
    jobs = [(n, b) for n in SHAPES for b in (False, True)]
    with ThreadPoolExecutor(3) as ex: list(ex.map(lambda j: one(*j), jobs))
