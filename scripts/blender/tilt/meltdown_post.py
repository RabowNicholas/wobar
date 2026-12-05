"""TILT meltdown post v2 (bars 121-139): FEEDBACK ONLY (Nick: chip dive + folds dropped, "just do the feedback loops").
meltdown_post.py <in_dir> <out_dir> [first_frame_number]. Frame 1 = bar 121, 30 fps.
Each frame keeps a copy of the previous output, zoomed in slightly and rotated clockwise (drop 2's spiral), at strength fb:
  out = max(frame, fb * T(prev)).
- fb: 0.90 the WHOLE time (Nick: "keep the feedback strong throughout ... let the components turn off and naturally the
  feedback will be lighter"); trails fade to ~1% in ~1.5 s
- kicks stop pumping at 136 (drums end)
- kicks pump it: each kick pushes the zoom (+0.05) and the twist for ~0.25 s, so the trails lunge on the beat
"""
import sys, os, numpy as np
from PIL import Image
src, out = sys.argv[1], sys.argv[2]; first = int(sys.argv[3]) if len(sys.argv) > 3 else 1
os.makedirs(out, exist_ok=True)
FPS = 30; BAR = 240 / 140; T0 = 120 * BAR
KICKS = np.load(os.path.join(os.path.dirname(os.path.abspath(__file__)), "kick_hits.npy"))
files = sorted(f for f in os.listdir(src) if f.startswith("f_") and f.endswith(".png"))
H, W = np.asarray(Image.open(os.path.join(src, files[0]))).shape[:2]
cy, cx = (H - 1) / 2, (W - 1) / 2
yy, xx = np.mgrid[0:H, 0:W].astype(np.float32); U = xx - cx; V = yy - cy

def sample(img, X, Y):
    X = np.clip(X, 0, W - 1.001); Y = np.clip(Y, 0, H - 1.001); x0 = X.astype(np.int32); y0 = Y.astype(np.int32)
    fx = (X - x0)[..., None]; fy = (Y - y0)[..., None]
    a = img[y0, x0]; b = img[y0, x0 + 1]; c = img[y0 + 1, x0]; d = img[y0 + 1, x0 + 1]
    return (a * (1 - fx) + b * fx) * (1 - fy) + (c * (1 - fx) + d * fx) * fy
def smooth(x): x = np.clip(x, 0, 1); return x * x * (3 - 2 * x)
def kick_pulse(t):
    d = t - KICKS[(KICKS <= t) & (KICKS > t - 0.6)]
    return float(np.sum(np.exp(-d / 0.12))) if len(d) else 0.0

prev = None
for f in files:
    n = int(f[2:6]); t = T0 + (n - 1) / FPS; b = 121 + (n - 1) / FPS / BAR
    img = np.asarray(Image.open(os.path.join(src, f)).convert("RGB")).astype(np.float32) / 255
    fb = 0.90                                                  # constant: the shutdown dims it (fewer lights feed the loop)
    k = min(kick_pulse(t), 1.5) if b < 136 else 0.0
    z = 1.018 + 0.05 * k; rot = -(0.006 + 0.02 * k)              # negative = clockwise on screen
    if prev is not None:
        c, s = np.cos(rot), np.sin(rot)
        X = (c * U - s * V) / z + cx; Y = (s * U + c * V) / z + cy
        img = np.maximum(img, sample(prev, X, Y) * fb)
    prev = img
    Image.fromarray((np.clip(img, 0, 1) * 255).astype(np.uint8)).save(os.path.join(out, f))
print("post done", len(files))
