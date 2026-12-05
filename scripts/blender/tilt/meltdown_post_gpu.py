"""TILT meltdown feedback, GPU port (2026-12-05) of meltdown_post.py: same look, same CLI, torch MPS, one process (no chunks,
so the loop is continuous over all 926 frames). See meltdown_post.py for the design notes.
meltdown_post_gpu.py <in_dir> <out_dir> [first_frame_number]. Run with ~/tools/tilt_gpu_venv/bin/python
"""
import sys, os, time, numpy as np, torch
from PIL import Image
from concurrent.futures import ThreadPoolExecutor
src, out = sys.argv[1], sys.argv[2]
os.makedirs(out, exist_ok=True)
dev = torch.device("mps" if torch.backends.mps.is_available() else "cpu"); f32 = torch.float32
FPS = 30; BAR = 240 / 140; T0 = 120 * BAR
KICKS = np.load(os.path.join(os.path.dirname(os.path.abspath(__file__)), "kick_hits.npy"))
files = sorted(f for f in os.listdir(src) if f.startswith("f_") and f.endswith(".png"))
H, W = np.asarray(Image.open(os.path.join(src, files[0]))).shape[:2]
cy, cx = (H - 1) / 2, (W - 1) / 2
U = (torch.arange(W, dtype=f32, device=dev) - cx).view(1, W).expand(H, W)
V = (torch.arange(H, dtype=f32, device=dev) - cy).view(H, 1).expand(H, W)
def sample(img, X, Y):
    X = X.clamp(0, W - 1.001); Y = Y.clamp(0, H - 1.001); x0 = X.floor(); y0 = Y.floor()
    i = (y0 * W + x0).long().view(-1); fx = (X - x0).reshape(-1, 1); fy = (Y - y0).reshape(-1, 1); p = img.reshape(-1, 3)
    return ((p[i] * (1 - fx) + p[i + 1] * fx) * (1 - fy) + (p[i + W] * (1 - fx) + p[i + W + 1] * fx) * fy).view(H, W, 3)
def kick_pulse(t):
    d = t - KICKS[(KICKS <= t) & (KICKS > t - 0.6)]
    return float(np.sum(np.exp(-d / 0.12))) if len(d) else 0.0
def load(f): return np.array(Image.open(os.path.join(src, f)).convert("RGB"))
def save(arr, f): Image.fromarray(arr).save(os.path.join(out, f), compress_level=1)
rd = ThreadPoolExecutor(3); wr = ThreadPoolExecutor(3); pending = []
futs = {k: rd.submit(load, files[k]) for k in range(min(4, len(files)))}
prev = None; t_start = time.time()
for k, f in enumerate(files):
    if k + 4 < len(files): futs[k + 4] = rd.submit(load, files[k + 4])
    img = torch.from_numpy(futs.pop(k).result()).to(dev).to(f32) / 255
    n = int(f[2:6]); t = T0 + (n - 1) / FPS; b = 121 + (n - 1) / FPS / BAR
    fb = 0.90
    kk = min(kick_pulse(t), 1.5) if b < 136 else 0.0
    z = 1.018 + 0.05 * kk; rot = -(0.006 + 0.02 * kk)
    if prev is not None:
        c, s = np.cos(rot), np.sin(rot)
        X = (c * U - s * V) / z + cx; Y = (s * U + c * V) / z + cy
        img = torch.maximum(img, sample(prev, X, Y) * fb)
    prev = img
    pending.append(wr.submit(save, (img.clamp(0, 1) * 255).to(torch.uint8).cpu().numpy(), f))
    if len(pending) > 6: pending.pop(0).result()
    if k % 100 == 0: print(f"fb frame {n}  {(time.time() - t_start) / (k + 1):.2f}s/f", flush=True)
for p in pending: p.result()
print(f"post done {len(files)}  {(time.time() - t_start) / len(files):.2f}s/f")
