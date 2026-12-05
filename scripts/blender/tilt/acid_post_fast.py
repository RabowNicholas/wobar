"""TILT acid post v2, speed pass 2026-12-04 (acid_post_fast.py; same look as acid_post.py, see test note at end of docstring).
Original docstring:
TILT acid post v2 (2026-12-03). Nick liked "everything" (breathing + tracers + halos + afterimages + shader colour flow)
and wants it pushed: drop 1 = level 1, drop 2 = deeper level 2, meltdown = lost in psychedelia (level 3). NO geometric
patterns. Dose per frame comes from acid_dose.json (written by maze_acid.py: one curve for the whole song).
acid_post.py <in_dir> <out_dir> <bar_of_first_frame> [layers=BTHA] [dose_override]
Everything scales with dose d. From d > 1 (drop 2, meltdown) the deeper layers come in:
  - LIQUID: a finer, faster flowing warp on top of the breathing (surfaces start to swim)
  - DRIP: a slow downward smear field (the board starts to melt)
  - INTENSITY: saturation lift
  - more and longer tracer echoes
Speed pass (2026-12-04), output checked against acid_post.py on the same frames:
  1. fringe resamples only the channel it keeps   2. PNG compress_level 1 (lossless)
  3. sin/cos terms that depend only on x or only on y are computed on one row / one column and broadcast
  4. tracer history stored as float16   5. bilinear resample one channel at a time (lower peak memory)
"""
import sys, os, json, numpy as np
from PIL import Image, ImageFilter
src, out, bar_first = sys.argv[1], sys.argv[2], float(sys.argv[3])
layers = sys.argv[4] if len(sys.argv) > 4 else "BTHA"; OVR = float(sys.argv[5]) if len(sys.argv) > 5 else None
os.makedirs(out, exist_ok=True)
HERE = os.path.dirname(os.path.abspath(__file__))
FPS = 30; BAR = 240 / 140; T0 = (bar_first - 1) * BAR
KICKS = np.load(os.path.join(HERE, "kick_hits.npy"))
PTS = json.load(open(os.path.join(HERE, "acid_dose.json")))["points"]; PB, PD = zip(*PTS)
def dose(bar): return OVR if OVR is not None else float(np.interp(bar, PB, PD))
A = dict(breath=0.014, wobble=0.008, kick=0.009, liquid=0.006, drip=0.010, tr_a=0.55, tr_decay=0.62, tr_gap=4,
         fringe=0.007, halo=0.6, halo_r=6, after=0.5, after_decay=0.93, sat=0.25)
files = sorted(f for f in os.listdir(src) if f.startswith("f_") and f.endswith(".png"))
H, W = np.asarray(Image.open(os.path.join(src, files[0]))).shape[:2]
cy, cx = (H - 1) / 2, (W - 1) / 2; PX = W / 960   # pixel-sized params were tuned at 960x540 (width-based so the square master matches 16:9)
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); U = (xx - cx) / cx; V = (yy - cy) / cx
R = np.sqrt(U * U + V * V); ANG = np.arctan2(V, U)
Ux = U[0:1, :].copy(); Vy = V[:, 0:1].copy(); del yy, xx   # U varies only along x, V only along y
ACC = np.array([[160, 133, 174], [193, 122, 78], [74, 123, 157], [184, 153, 88]], np.float32) / 255
LAV = np.array([160, 133, 174], np.float32) / 255

def _coords(X, Y):
    X = np.clip(X, 0, W - 1.001); Y = np.clip(Y, 0, H - 1.001); x0 = X.astype(np.int32); y0 = Y.astype(np.int32)
    return (y0 * W + x0).ravel(), X - x0, Y - y0   # float64 weights, as the original (int32 subtraction promotes)
def _bilerp(ch, i, fx, fy):
    p = np.ascontiguousarray(ch).ravel()
    a = p[i].reshape(H, W); b = p[i + 1].reshape(H, W); c = p[i + W].reshape(H, W); d = p[i + W + 1].reshape(H, W)
    return (a * (1 - fx) + b * fx) * (1 - fy) + (c * (1 - fx) + d * fx) * fy
def sample(img, X, Y):
    i, fx, fy = _coords(X, Y); out = np.empty((H, W, 3), np.float32)
    for c in range(3): out[..., c] = _bilerp(img[..., c], i, fx, fy)
    return out
def sample1(ch, X, Y):
    i, fx, fy = _coords(X, Y); return _bilerp(ch, i, fx, fy)
def kick_pulse(t):
    d = t - KICKS[(KICKS <= t) & (KICKS > t - 0.6)]
    return float(np.sum(np.exp(-d / 0.15))) if len(d) else 0.0
def blur(a, r):
    return np.asarray(Image.fromarray(np.clip(a * 255, 0, 255).astype(np.uint8)).filter(ImageFilter.GaussianBlur(r)), np.float32) / 255

hist = []; ghost = None; MAXH = 4 * 8 + 1
for k, f in enumerate(files):
    t = T0 + k / FPS; bar = t / BAR + 1; bp = (t / BAR) % 1.0; d = dose(bar); deep = max(d - 1.0, 0.0)
    img = np.asarray(Image.open(os.path.join(src, f)).convert("RGB"), np.float32) / 255
    o = img
    if d <= 0.001:
        hist.append(img.astype(np.float16)); hist = hist[-MAXH:]; ghost = None
        Image.fromarray((img * 255 + 0.5).astype(np.uint8)).save(os.path.join(out, f), compress_level=1); continue
    if "B" in layers:
        wob = (np.sin(3.1 * Ux + 1.7 * t) * np.cos(2.3 * Vy - 1.1 * t) + 0.6 * np.sin(2.0 * ANG + 0.9 * t + 1.5 * R)) / 1.6
        liq = np.sin(7.3 * Ux - 2.9 * t + 2.0 * np.sin(5.1 * Vy + 1.3 * t)) * np.cos(6.1 * Vy + 2.3 * t)
        s = (d * (A["breath"] * np.sin(2 * np.pi * bp) + A["wobble"] * wob + A["kick"] * min(kick_pulse(t), 1.5))
             + deep * A["liquid"] * liq) * R
        tw = d * A["wobble"] * 0.5 * np.sin(1.3 * t + 2.5 * R)
        ca, sa = np.cos(tw), np.sin(tw); Uw = (U * ca - V * sa) * (1 - s); Vw = (U * sa + V * ca) * (1 - s)
        if deep > 0:                                     # DRIP: slow downward smear that wanders across the frame
            dr = (0.5 + 0.5 * np.sin(4.0 * Ux + 0.6 * t)) * (0.5 + 0.5 * np.sin(2.7 * Ux - 1.1 * t + 3.0 * Vy))
            Vw = Vw - deep * A["drip"] * dr * (1.0 + V)
        o = sample(o, cx + Uw * cx, cy + Vw * cx)
    base = o
    if "T" in layers:
        hist.append(base.astype(np.float16)); hist = hist[-MAXH:]
        n = 3 + int(round(min(deep, 2.0) * 2.5)); a = min(A["tr_a"] * d ** 0.5, 0.85)
        for j in range(n):
            idx = len(hist) - 1 - (j + 1) * A["tr_gap"]
            if idx < 0: break
            o = np.maximum(o, hist[idx].astype(np.float32) * a * A["tr_decay"] ** j)
    if "H" in layers:
        c = A["fringe"] * d
        r_ = sample1(o[..., 0], cx + U * (1 + c * R) * cx, cy + V * (1 + c * R) * cx)
        b_ = sample1(o[..., 2], cx + U * (1 - c * R) * cx, cy + V * (1 - c * R) * cx)
        o = np.stack([r_, o[..., 1], b_], -1)
        lum = o.max(-1, keepdims=True); bright = np.clip((lum - 0.35) / 0.65, 0, 1)
        tint = ACC[int(t / BAR) % len(ACC)]
        glow = blur(bright * tint, A["halo_r"] * PX * (1 + 0.5 * deep)) * min(A["halo"] * d, 1.2)
        o = 1 - (1 - o) * (1 - np.clip(glow, 0, 1))
    if "A" in layers:
        lum = base.max(-1, keepdims=True); bright = np.clip((lum - 0.3) / 0.7, 0, 1) * base
        dec = min(A["after_decay"] + 0.02 * min(deep, 1.5), 0.97)
        ghost = bright if ghost is None else np.maximum(ghost * dec, bright)
        left = np.clip(ghost - bright, 0, 1).max(-1, keepdims=True)
        comp = 1 - ghost / (ghost.max(-1, keepdims=True) + 1e-4); comp = 0.5 * comp + 0.5 * LAV
        o = o + blur(left * comp, 2 * PX) * min(A["after"] * d, 1.3)
    if deep > 0:                                         # INTENSITY: saturation lift
        m = o.mean(-1, keepdims=True); o = m + (o - m) * (1 + A["sat"] * deep)
    Image.fromarray(np.clip(o * 255, 0, 255).astype(np.uint8)).save(os.path.join(out, f), compress_level=1)
    if k % 100 == 0: print("acid", round(bar, 2), "dose", round(d, 2), flush=True)
print("acid post done", layers, len(files))
