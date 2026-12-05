"""TILT acid post, GPU port (2026-12-05) of acid_post_fast.py: same look, same CLI, runs on Apple GPU (torch MPS).
acid_post_gpu.py <in_dir> <out_dir> <bar_of_first_frame> [layers=BTHA] [dose_override] [--limit N]
Math is a line-for-line port of acid_post_fast.py (see its docstring for the look). Differences, all sub-visible:
  - float32 everywhere (CPU version used float64 bilinear weights)
  - Gaussian blur is a true separable Gaussian (sigma = PIL radius) instead of PIL's box-blur approximation;
    the uint8 quantisation before/after PIL's blur is kept so levels match.
One process, no chunks: tracer / afterimage history is continuous over the whole section (no preroll seams).
PNG read/write runs on background threads so the GPU is not waiting on disk.
Run with ~/tools/tilt_gpu_venv/bin/python (torch 2.x).
"""
import sys, os, json, time, numpy as np, torch, torch.nn.functional as Fn
from PIL import Image
from concurrent.futures import ThreadPoolExecutor
args = [a for a in sys.argv[1:] if not a.startswith("--")]
LIMIT = int(sys.argv[sys.argv.index("--limit") + 1]) if "--limit" in sys.argv else None
if LIMIT is not None: args.remove(str(LIMIT))
src, out, bar_first = args[0], args[1], float(args[2])
layers = args[3] if len(args) > 3 else "BTHA"; OVR = float(args[4]) if len(args) > 4 else None
os.makedirs(out, exist_ok=True)
HERE = os.path.dirname(os.path.abspath(__file__))
dev = torch.device("mps" if torch.backends.mps.is_available() else "cpu"); f32 = torch.float32
FPS = 30; BAR = 240 / 140; T0 = (bar_first - 1) * BAR
KICKS = np.load(os.path.join(HERE, "kick_hits.npy"))
PTS = json.load(open(os.path.join(HERE, "acid_dose.json")))["points"]; PB, PD = zip(*PTS)
def dose(bar): return OVR if OVR is not None else float(np.interp(bar, PB, PD))
A = dict(breath=0.014, wobble=0.008, kick=0.009, liquid=0.006, drip=0.010, tr_a=0.55, tr_decay=0.62, tr_gap=4,
         fringe=0.007, halo=0.6, halo_r=6, after=0.5, after_decay=0.93, sat=0.25)
files = sorted(f for f in os.listdir(src) if f.startswith("f_") and f.endswith(".png"))
if LIMIT: files = files[:LIMIT]
H, W = np.asarray(Image.open(os.path.join(src, files[0]))).shape[:2]
cy, cx = (H - 1) / 2, (W - 1) / 2; PX = W / 960
Ux = ((torch.arange(W, dtype=f32, device=dev) - cx) / cx).view(1, W)
Vy = ((torch.arange(H, dtype=f32, device=dev) - cy) / cx).view(H, 1)
U = Ux.expand(H, W); V = Vy.expand(H, W)
R = torch.sqrt(U * U + V * V); ANG = torch.atan2(V, U)
ACC = torch.tensor([[160, 133, 174], [193, 122, 78], [74, 123, 157], [184, 153, 88]], dtype=f32, device=dev) / 255
LAV = torch.tensor([160, 133, 174], dtype=f32, device=dev) / 255

def _coords(X, Y):
    X = X.clamp(0, W - 1.001); Y = Y.clamp(0, H - 1.001); x0 = X.floor(); y0 = Y.floor()
    return (y0 * W + x0).long().view(-1), X - x0, Y - y0
def _bilerp(p, i, fx, fy):            # p: (H*W, C) flat image
    a = p[i]; b = p[i + 1]; c = p[i + W]; d = p[i + W + 1]
    fx = fx.reshape(-1, 1); fy = fy.reshape(-1, 1)
    return (a * (1 - fx) + b * fx) * (1 - fy) + (c * (1 - fx) + d * fx) * fy
def sample(img, X, Y):
    i, fx, fy = _coords(X, Y); C = img.shape[-1]
    return _bilerp(img.reshape(-1, C), i, fx, fy).view(H, W, C)
def sample1(ch, X, Y):
    i, fx, fy = _coords(X, Y); return _bilerp(ch.reshape(-1, 1), i, fx, fy).view(H, W)
def kick_pulse(t):
    d = t - KICKS[(KICKS <= t) & (KICKS > t - 0.6)]
    return float(np.sum(np.exp(-d / 0.15))) if len(d) else 0.0
_K = {}
def blur(a, r):                       # a: (H,W,C) in 0..1. Mirrors PIL: uint8 in, Gaussian, uint8 out
    q = torch.floor((a * 255).clamp(0, 255))
    if r not in _K:
        rad = int(np.ceil(3 * r)); x = torch.arange(-rad, rad + 1, dtype=f32, device=dev)
        k = torch.exp(-0.5 * (x / r) ** 2); _K[r] = (k / k.sum(), rad)
    k, rad = _K[r]; C = q.shape[-1]
    x = q.permute(2, 0, 1).unsqueeze(0)
    x = Fn.conv2d(Fn.pad(x, (rad, rad, 0, 0), mode="replicate"), k.view(1, 1, 1, -1).expand(C, 1, 1, -1).contiguous(), groups=C)
    x = Fn.conv2d(Fn.pad(x, (0, 0, rad, rad), mode="replicate"), k.view(1, 1, -1, 1).expand(C, 1, -1, 1).contiguous(), groups=C)
    return torch.round(x[0].permute(1, 2, 0)) / 255

def load(f): return np.array(Image.open(os.path.join(src, f)).convert("RGB"))
def save(arr, f): Image.fromarray(arr).save(os.path.join(out, f), compress_level=1)
rd = ThreadPoolExecutor(3); wr = ThreadPoolExecutor(3); pending = []
futs = {k: rd.submit(load, files[k]) for k in range(min(4, len(files)))}
MAXH = 4 * 8 + 1; hist = []; ghost = None; t_start = time.time()
for k, f in enumerate(files):
    if k + 4 < len(files): futs[k + 4] = rd.submit(load, files[k + 4])
    img = torch.from_numpy(futs.pop(k).result()).to(dev).to(f32) / 255
    t = T0 + k / FPS; bar = t / BAR + 1; bp = (t / BAR) % 1.0; d = dose(bar); deep = max(d - 1.0, 0.0)
    o = img
    if d <= 0.001:
        hist.append(img.half()); hist = hist[-MAXH:]; ghost = None
        pending.append(wr.submit(save, (img * 255 + 0.5).to(torch.uint8).cpu().numpy(), f)); continue
    if "B" in layers:
        wob = (torch.sin(3.1 * Ux + 1.7 * t) * torch.cos(2.3 * Vy - 1.1 * t) + 0.6 * torch.sin(2.0 * ANG + 0.9 * t + 1.5 * R)) / 1.6
        liq = torch.sin(7.3 * Ux - 2.9 * t + 2.0 * torch.sin(5.1 * Vy + 1.3 * t)) * torch.cos(6.1 * Vy + 2.3 * t)
        s = (d * (A["breath"] * np.sin(2 * np.pi * bp) + A["wobble"] * wob + A["kick"] * min(kick_pulse(t), 1.5))
             + deep * A["liquid"] * liq) * R
        tw = d * A["wobble"] * 0.5 * torch.sin(1.3 * t + 2.5 * R)
        ca, sa = torch.cos(tw), torch.sin(tw); Uw = (U * ca - V * sa) * (1 - s); Vw = (U * sa + V * ca) * (1 - s)
        if deep > 0:
            dr = (0.5 + 0.5 * torch.sin(4.0 * Ux + 0.6 * t)) * (0.5 + 0.5 * torch.sin(2.7 * Ux - 1.1 * t + 3.0 * Vy))
            Vw = Vw - deep * A["drip"] * dr * (1.0 + V)
        o = sample(o, cx + Uw * cx, cy + Vw * cx)
        del wob, liq, s, tw, ca, sa, Uw, Vw
    base = o
    if "T" in layers:
        hist.append(base.half()); hist = hist[-MAXH:]
        n = 3 + int(round(min(deep, 2.0) * 2.5)); a = min(A["tr_a"] * d ** 0.5, 0.85)
        for j in range(n):
            idx = len(hist) - 1 - (j + 1) * A["tr_gap"]
            if idx < 0: break
            o = torch.maximum(o, hist[idx].float() * (a * A["tr_decay"] ** j))
    if "H" in layers:
        c = A["fringe"] * d
        r_ = sample1(o[..., 0], cx + U * (1 + c * R) * cx, cy + V * (1 + c * R) * cx)
        b_ = sample1(o[..., 2], cx + U * (1 - c * R) * cx, cy + V * (1 - c * R) * cx)
        o = torch.stack([r_, o[..., 1], b_], -1)
        lum = o.amax(-1, keepdim=True); bright = ((lum - 0.35) / 0.65).clamp(0, 1)
        tint = ACC[int(t / BAR) % len(ACC)]
        glow = blur(bright * tint, A["halo_r"] * PX * (1 + 0.5 * deep)) * min(A["halo"] * d, 1.2)
        o = 1 - (1 - o) * (1 - glow.clamp(0, 1))
    if "A" in layers:
        lum = base.amax(-1, keepdim=True); bright = ((lum - 0.3) / 0.7).clamp(0, 1) * base
        dec = min(A["after_decay"] + 0.02 * min(deep, 1.5), 0.97)
        ghost = bright if ghost is None else torch.maximum(ghost * dec, bright)
        left = (ghost - bright).clamp(0, 1).amax(-1, keepdim=True)
        comp = 1 - ghost / (ghost.amax(-1, keepdim=True) + 1e-4); comp = 0.5 * comp + 0.5 * LAV
        o = o + blur(left * comp, 2 * PX) * min(A["after"] * d, 1.3)
    if deep > 0:
        m = o.mean(-1, keepdim=True); o = m + (o - m) * (1 + A["sat"] * deep)
    pending.append(wr.submit(save, (o * 255).clamp(0, 255).to(torch.uint8).cpu().numpy(), f))
    if len(pending) > 6: pending.pop(0).result()
    if k % 100 == 0 or LIMIT: print(f"acid {bar:.2f} dose {d:.2f}  {(time.time() - t_start) / (k + 1):.2f}s/f", flush=True)
for p in pending: p.result()
print(f"acid post done {layers} {len(files)}  total {time.time() - t_start:.1f}s  {(time.time() - t_start) / len(files):.2f}s/f")
